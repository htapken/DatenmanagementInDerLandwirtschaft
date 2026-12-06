import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * Mapping auf eine Codeliste
 * Folie: VL 11, Mapping auf eine Codeliste   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: nur das JDK, keine zusätzlichen Pakete
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl11Codeliste.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl11Codeliste {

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
        List<String> ser = List.of("WW", "W-Weizen", "Weizen (Winter)", "ZR", "Wiese", "Mais", "WW", "Gerste");
        Map<String, String> mapping = Map.of("WW", "Winterweizen", "W-Weizen", "Winterweizen",
                "Weizen (Winter)", "Winterweizen", "ZR", "Zuckerrüben", "Wiese", "Grünland", "Mais", "Silomais");
        Set<String> nichtZugeordnet = new TreeSet<>(), werte = new TreeSet<>();
        for (String s : ser) { String m = mapping.get(s); if (m == null) nichtZugeordnet.add(s); else werte.add(m); }
        System.out.println(new HashSet<>(ser).size() + " Schreibweisen -> " + werte.size() + " Werte");
        System.out.println("nicht zugeordnet: " + nichtZugeordnet + " -> Codeliste erweitern");
    }
}
