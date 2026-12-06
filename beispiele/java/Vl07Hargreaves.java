import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * Referenzverdunstung nach Hargreaves
 * Folie: VL 7, Referenzverdunstung nach Hargreaves   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: nur das JDK, keine zusätzlichen Pakete
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl07Hargreaves.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl07Hargreaves {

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

    static double raMm(double lat, int doy) {                 // extraterrestrische Strahlung in mm/Tag
        double phi = Math.toRadians(lat);
        double dr = 1 + 0.033 * Math.cos(2 * Math.PI * doy / 365);
        double dec = 0.409 * Math.sin(2 * Math.PI * doy / 365 - 1.39);
        double ws = Math.acos(-Math.tan(phi) * Math.tan(dec));
        double ra = 24 * 60 / Math.PI * 0.0820 * dr
                * (ws * Math.sin(phi) * Math.sin(dec) + Math.cos(phi) * Math.cos(dec) * Math.sin(ws));
        return ra * 0.408;
    }

    public static void main(String[] args) {
        double tmax = 24, tmin = 11; int doy = 150;
        double tmean = (tmax + tmin) / 2;
        double et0 = 0.0023 * (tmean + 17.8) * Math.sqrt(tmax - tmin) * raMm(52.3, doy);
        System.out.printf(Locale.ROOT, "%.2f mm/Tag Referenzverdunstung%n", et0);
    }
}
