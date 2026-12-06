import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * Pipeline: Bronze, Silber, Gold, wiederholbar (idempotent)
 * Folie: VL 13, Struktur der Pipeline   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: nur das JDK, keine zusätzlichen Pakete
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl13Pipeline.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl13Pipeline {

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

    static String sha(Path p) throws Exception {
        byte[] h = java.security.MessageDigest.getInstance("SHA-256").digest(Files.readAllBytes(p));
        return HexFormat.of().formatHex(h);
    }

    static void pipeline(int jahr) throws Exception {
        Path quelle = datenOrdner().resolve("ertrag_schlag1.csv");
        Path lake = Paths.get("lake");
        for (String o : new String[]{"bronze", "silber", "gold"}) Files.createDirectories(lake.resolve(o));
        Path br = lake.resolve("bronze/ertrag_" + jahr + "_schlag1.csv");
        String a = "übersprungen";
        if (!Files.exists(br) || !sha(br).equals(sha(quelle))) { Files.copy(quelle, br, StandardCopyOption.REPLACE_EXISTING); a = "geschrieben"; }
        List<String> zeilen = Files.readAllLines(br), ok = new ArrayList<>(List.of(zeilen.get(0)));
        double summe = 0;
        for (String z : zeilen.subList(1, zeilen.size())) {
            String[] f = z.split(",");
            double g = Double.parseDouble(f[3]), e = Double.parseDouble(f[4]);
            if (e >= 1 && e <= 200 && g >= 1 && g <= 20) { ok.add(z); summe += e; }
        }
        Files.write(lake.resolve("silber/ertrag_" + jahr + "_schlag1.csv"), ok);
        double mittel = summe / (ok.size() - 1);
        Files.writeString(lake.resolve("gold/kennzahlen_" + jahr + ".csv"),
                String.format(Locale.ROOT, "jahr,ertrag_mittel_dt_ha%n%d,%.1f%n", jahr, mittel));
        System.out.printf(Locale.ROOT, "bronze: %s | silber: %d von %d Zeilen | gold: Ertrag Ø %.1f dt/ha%n", a, ok.size() - 1, zeilen.size() - 1, mittel);
    }

    public static void main(String[] args) throws Exception {
        pipeline(2026);
        pipeline(2026);        // zweiter Lauf: gleiches Ergebnis, keine Dubletten (idempotent)
    }
}
