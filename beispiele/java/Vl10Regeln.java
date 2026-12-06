import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * Regeln als Code prüfen
 * Folie: VL 10, Regeln als Code prüfen mit pandera (Java-Entsprechung)   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: nur das JDK, keine zusätzlichen Pakete
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl10Regeln.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl10Regeln {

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
        List<String[]> z = csv("ertrag_schlag1.csv");
        int ertragFalsch = 0, geschwFalsch = 0;
        for (String[] r : z.subList(1, z.size())) {
            double geschw = Double.parseDouble(r[3]), ertrag = Double.parseDouble(r[4]);
            if (ertrag < 0 || ertrag > 200) ertragFalsch++;
            if (geschw < 1 || geschw > 20) geschwFalsch++;
        }
        System.out.println("ertrag_dt_ha außerhalb 0..200: " + ertragFalsch);
        System.out.println("geschw_kmh außerhalb 1..20:    " + geschwFalsch);
    }
}
