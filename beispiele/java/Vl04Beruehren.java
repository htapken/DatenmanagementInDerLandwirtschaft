import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * Berühren ist nicht Überlappen
 * Folie: VL 4, Berühren ist nicht Überlappen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: nur das JDK, keine zusätzlichen Pakete (zwei Rechtecke, achsenparallel)
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl04Beruehren.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl04Beruehren {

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

    public static void main(String[] args) {
        double[] q1 = {0, 0, 100, 100};       // xmin, ymin, xmax, ymax
        double[] q2 = {100, 0, 200, 100};     // teilt nur die Kante x = 100 mit q1
        double breite = Math.min(q1[2], q2[2]) - Math.max(q1[0], q2[0]);
        double hoehe = Math.min(q1[3], q2[3]) - Math.max(q1[1], q2[1]);
        boolean intersects = breite >= 0 && hoehe >= 0;
        boolean overlaps = breite > 0 && hoehe > 0;
        System.out.println("intersects=" + intersects + " touches=" + (intersects && !overlaps) + " overlaps=" + overlaps);
        System.out.println("Fläche der Überlappung: " + Math.max(0, breite) * Math.max(0, hoehe));
    }
}
