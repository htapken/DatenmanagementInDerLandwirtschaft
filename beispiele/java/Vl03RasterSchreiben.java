import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * Raster schreiben und lesen (ESRI-ASCII-Grid)
 * Folie: VL 3, Raster schreiben und lesen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: nur das JDK, keine zusätzlichen Pakete (Java ohne GDAL: das ASCII-Grid ist ein einfaches Textformat, das QGIS öffnet)
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl03RasterSchreiben.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl03RasterSchreiben {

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
        int zeilen = 47, spalten = 34;
        Random rnd = new Random(1);
        StringBuilder sb = new StringBuilder();
        sb.append("ncols ").append(spalten).append("\nnrows ").append(zeilen)
          .append("\nxllcorner 434980\nyllcorner 5793990\ncellsize 10\nNODATA_value -9999\n");
        for (int r = 0; r < zeilen; r++) {
            for (int c = 0; c < spalten; c++) sb.append(String.format(Locale.ROOT, "%.1f ", 85 + 8 * rnd.nextGaussian()));
            sb.append('\n');
        }
        Path ziel = Paths.get("ertrag_10m.asc");
        Files.writeString(ziel, sb.toString());
        List<String> z = Files.readAllLines(ziel);
        System.out.println("Kopf: " + z.get(0) + " | " + z.get(1) + " | " + z.get(4) + "  Datenzeilen: " + (z.size() - 6));
    }
}
