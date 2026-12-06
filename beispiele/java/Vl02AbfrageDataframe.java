import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * SQL-Abfrage mit JDBC ausführen
 * Folie: VL 2, Abfrage (Java-Entsprechung zum DataFrame)   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: PostgreSQL mit 01_ddl.sql und 02_inserts.sql (Ordner beispiele/sql); JDBC-Treiber
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java -cp postgresql-<version>.jar Vl02AbfrageDataframe.java   (JDBC-Treiber von jdbc.postgresql.org herunterladen)
 */
public class Vl02AbfrageDataframe {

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

    public static void main(String[] args) throws Exception {
        // Verbindung aufbauen (die Werte stehen oben bei DB_...)
        String url = "jdbc:postgresql://" + DB_HOST + ":" + DB_PORT + "/" + DB_NAME;
        String sql = "SELECT k.name AS kultur, SUM(s.flaeche_ha) AS ha FROM schlag s "
                   + "JOIN anbau a USING (schlag_id) JOIN kultur k USING (kultur_id) GROUP BY k.name ORDER BY 1";
        try (java.sql.Connection con = java.sql.DriverManager.getConnection(url, DB_USER, DB_PASSWORD);
             java.sql.Statement st = con.createStatement();
             java.sql.ResultSet rs = st.executeQuery(sql)) {
            while (rs.next())
                System.out.println(rs.getString("kultur") + "  " + rs.getDouble("ha"));
        }
    }
}
