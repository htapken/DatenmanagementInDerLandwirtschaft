import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * TASKDATA.XML einlesen
 * Folie: VL 5, TASKDATA.XML mit Python einlesen (Java-Entsprechung)   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: nur das JDK, keine zusätzlichen Pakete
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl05TaskdataLesen.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl05TaskdataLesen {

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
        org.w3c.dom.Document doc = javax.xml.parsers.DocumentBuilderFactory.newInstance().newDocumentBuilder()
                .parse(datenOrdner().resolve("TASKDATA.XML").toFile());
        org.w3c.dom.NodeList kinder = doc.getDocumentElement().getChildNodes();
        Map<String, Integer> zaehler = new TreeMap<>();
        for (int i = 0; i < kinder.getLength(); i++)
            if (kinder.item(i) instanceof org.w3c.dom.Element e) zaehler.merge(e.getTagName(), 1, Integer::sum);
        System.out.println(zaehler);
        System.out.println(doc.getElementsByTagName("PNT").getLength() + " Grenzpunkte");
    }
}
