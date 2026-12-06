import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * Empfänger: validieren und idempotent speichern
 * Folie: VL 6, Empfänger: validieren und idempotent speichern   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: PostgreSQL mit 01_ddl.sql (Ordner beispiele/sql); JDBC-Treiber. Die MQTT-Nachrichten werden simuliert, ein Broker ist nicht nötig.
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java -cp postgresql-<version>.jar Vl06Empfaenger.java   (JDBC-Treiber von jdbc.postgresql.org herunterladen)
 */
public class Vl06Empfaenger {

    /** Sucht den Ordner "daten" im aktuellen Ordner oder darüber. */
    static Path datenOrdner() {
        Path p = Paths.get("").toAbsolutePath();
        for (; p != null; p = p.getParent())
            if (Files.isDirectory(p.resolve("daten"))) return p.resolve("daten");
        throw new RuntimeException("Ordner 'daten' nicht gefunden. Bitte das ZIP komplett entpacken.");
    }

    /** Liest eine CSV-Datei (Komma, Felder in Anführungszeichen erlaubt), erste Zeile = Kopf. */
    static List<String[]> csv(String datei) throws IOException {
        List<String[]> out = new ArrayList<>();
        for (String z : Files.readAllLines(datenOrdner().resolve(datei), StandardCharsets.UTF_8)) {
            if (z.isBlank()) continue;
            List<String> f = new ArrayList<>(); StringBuilder sb = new StringBuilder(); boolean q = false;
            for (char c : z.toCharArray()) {
                if (c == '"') q = !q;
                else if (c == ',' && !q) { f.add(sb.toString()); sb.setLength(0); }
                else sb.append(c);
            }
            f.add(sb.toString());
            out.add(f.toArray(new String[0]));
        }
        return out;
    }

    // --- Zugang zur Datenbank: HIER DEINE WERTE EINTRAGEN -------------------------------
    static final String DB_HOST = "localhost";
    static final int    DB_PORT = 5432;
    static final String DB_NAME = "DEINE_DATENBANK";   // z. B. "hasetal"
    static final String DB_USER = "DEIN_BENUTZER";     // Benutzername der Datenbank
    static final String DB_PASSWORD = "DEIN_PASSWORT"; // Passwort (nie in ein öffentliches Repository hochladen!)
    // -------------------------------------------------------------------------------------

    static java.sql.Connection con;

    static void ablehnen(String topic, String text, String grund) throws Exception {
        try (var ps = con.prepareStatement("INSERT INTO messung_abgelehnt(topic, payload, grund) VALUES (?,?,?)")) {
            ps.setString(1, topic); ps.setString(2, text); ps.setString(3, grund); ps.executeUpdate();
        }
        System.out.println("abgelehnt: " + grund);
    }

    static void onMessage(String topic, String text) throws Exception {
        var m = java.util.regex.Pattern.compile("\"ts\"\\s*:\\s*\"([^\"]+)\".*\"vwc\"\\s*:\\s*([0-9.]+)").matcher(text);
        if (!m.find()) { ablehnen(topic, text, "ungültiges Format"); return; }
        String[] t = topic.split("/");                         // hof/hasetal/schlag3/bodenfeuchte/30cm
        String sensor = t[2] + "_" + t[4];
        try (var ps = con.prepareStatement("INSERT INTO messung(sensor_id, ts, vwc) VALUES (?, ?::timestamptz, ?) "
                + "ON CONFLICT (sensor_id, ts) DO NOTHING")) {
            ps.setString(1, sensor); ps.setString(2, m.group(1)); ps.setDouble(3, Double.parseDouble(m.group(2)));
            System.out.println((ps.executeUpdate() > 0 ? "gespeichert: " : "schon vorhanden, übersprungen: ") + sensor + " " + m.group(1));
        } catch (java.sql.SQLException e) {
            if ("23514".equals(e.getSQLState())) ablehnen(topic, text, "Wert außerhalb des Bereichs");   // CHECK-Verstoß
            else throw e;
        }
    }

    public static void main(String[] args) throws Exception {
        // Verbindung aufbauen (die Werte stehen oben bei DB_...)
        con = java.sql.DriverManager.getConnection("jdbc:postgresql://" + DB_HOST + ":" + DB_PORT + "/" + DB_NAME, DB_USER, DB_PASSWORD);
        String T = "hof/hasetal/schlag3/bodenfeuchte/30cm";
        onMessage(T, "{\"ts\": \"2026-06-01T00:00:00Z\", \"vwc\": 0.31}");
        onMessage(T, "{\"ts\": \"2026-06-01T00:00:00Z\", \"vwc\": 0.31}");   // doppelt geliefert
        onMessage(T, "{\"ts\": \"2026-06-01T00:10:00Z\", \"vwc\": 1.9}");    // Ausreißer
        onMessage(T, "{kaputt");
        con.close();
    }
}
