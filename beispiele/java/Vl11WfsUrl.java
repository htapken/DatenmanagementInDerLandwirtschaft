import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * WFS-Abfrage: GetFeature-URL bauen
 * Folie: VL 11, WFS-Abfrage: GetFeature-URL bauen   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: JDK; example.org ist ein Platzhalter, die URL wird nur gebaut und angezeigt
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl11WfsUrl.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl11WfsUrl {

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
        Map<String, String> p = new LinkedHashMap<>();
        p.put("service", "WFS"); p.put("version", "2.0.0"); p.put("request", "GetFeature");
        p.put("typeNames", "agrar:schlaege"); p.put("outputFormat", "application/json");
        p.put("srsName", "EPSG:25832"); p.put("count", "5");
        StringJoiner q = new StringJoiner("&");
        p.forEach((k, v) -> q.add(k + "=" + java.net.URLEncoder.encode(v, StandardCharsets.UTF_8)));
        System.out.println("https://example.org/geoserver/wfs?" + q);      // Platzhalter-Server
    }
}
