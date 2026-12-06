import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * NDVI aus Rot- und Nahinfrarotband
 * Folie: VL 8, Szenen suchen und NDVI für einen Schlag berechnen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: nur das JDK, keine zusätzlichen Pakete (Java ohne GeoTIFF-Bibliothek: die Pixel von Schlag 1 stehen in daten/szenen/s2_20260412_schlag1.csv; die STAC-Suche zeigt das Python-Beispiel)
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl08StacNdvi.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl08StacNdvi {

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

    public static void main(String[] args) throws Exception {
        List<String[]> z = csv("szenen/s2_20260412_schlag1.csv");
        double summe = 0; int n = 0;
        for (String[] r : z.subList(1, z.size())) {
            double red = Double.parseDouble(r[0]), nir = Double.parseDouble(r[1]);
            summe += (nir - red) / (nir + red);                // NDVI = (NIR - Rot) / (NIR + Rot)
            n++;
        }
        System.out.printf(Locale.ROOT, "NDVI Schlag 1 (%d Pixel): %.3f%n", n, summe / n);
    }
}
