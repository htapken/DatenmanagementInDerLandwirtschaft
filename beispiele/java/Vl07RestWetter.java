import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * Abruf einer REST-API: Wetterdaten von Bright Sky
 * Folie: VL 7, Abruf über eine REST-API   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: JDK 17 oder neuer; Internetzugang (sonst werden die Beispieldaten aus daten/ verwendet)
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl07RestWetter.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl07RestWetter {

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
        String url = "https://api.brightsky.dev/weather?lat=52.28&lon=8.05&date=2026-05-01&last_date=2026-05-31";
        try {
            var client = java.net.http.HttpClient.newHttpClient();
            var req = java.net.http.HttpRequest.newBuilder(java.net.URI.create(url)).timeout(java.time.Duration.ofSeconds(15)).build();
            var antwort = client.send(req, java.net.http.HttpResponse.BodyHandlers.ofString());
            if (antwort.statusCode() != 200) throw new IOException("HTTP " + antwort.statusCode());
            System.out.println("Antwort der API, " + antwort.body().length() + " Zeichen JSON");
        } catch (Exception e) {
            System.out.println("API nicht erreichbar (" + e.getClass().getSimpleName() + "), verwende Beispieldaten aus daten/");
            System.out.println(csv("wetter_stunden.csv").size() - 1 + " Stundenwerte");
        }
    }
}
