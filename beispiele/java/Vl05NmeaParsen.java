import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * NMEA-Satz parsen und prüfen
 * Folie: VL 5, NMEA-Satz parsen und prüfen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: nur das JDK, keine zusätzlichen Pakete
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl05NmeaParsen.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl05NmeaParsen {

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

    static String pruefsumme(String body) {
        int x = 0;
        for (char c : body.toCharArray()) x ^= c;            // XOR aller Zeichen zwischen $ und *
        return String.format("%02X", x);
    }

    public static void main(String[] args) {
        String body = "GPGGA,100001.00,5217.5565,N,00803.0894,E,4,12,0.8,60.1,M,45.5,M,,";
        String satz = "$" + body + "*" + pruefsumme(body);
        System.out.println(satz);
        String[] t = satz.substring(1).split("\\*");
        boolean ok = pruefsumme(t[0]).equals(t[1]);
        String[] f = t[0].split(",");
        double lat = Integer.parseInt(f[2].substring(0, 2)) + Double.parseDouble(f[2].substring(2)) / 60;
        double lon = Integer.parseInt(f[4].substring(0, 3)) + Double.parseDouble(f[4].substring(3)) / 60;
        System.out.printf(Locale.ROOT, "%b %.6f %.6f Qualität %s Satelliten %s HDOP %s%n", ok, lat, lon, f[6], f[7], f[8]);
    }
}
