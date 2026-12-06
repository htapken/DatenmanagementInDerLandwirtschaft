import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * Protokoll laden
 * Folie: VL 5, Protokoll laden und georeferenzieren   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: nur das JDK, keine zusätzlichen Pakete
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl05ProtokollLaden.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl05ProtokollLaden {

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
        List<String[]> z = csv("protokoll_schlag3.csv");
        double summe = 0;
        for (String[] r : z.subList(1, z.size())) summe += Double.parseDouble(r[4]);
        System.out.println((z.size() - 1) + " Punkte, von " + z.get(1)[0] + " bis " + z.get(z.size() - 1)[0]);
        System.out.printf(Locale.ROOT, "Mittel Ausbringmenge: %.1f kg/ha%n", summe / (z.size() - 1));
    }
}
