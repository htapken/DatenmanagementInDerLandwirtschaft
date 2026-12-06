import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * Zeitreihe bereinigen, interpolieren, glätten
 * Folie: VL 9, Bereinigen, interpolieren, glätten   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: nur das JDK, keine zusätzlichen Pakete (ohne Savitzky-Golay, das zeigt das Python-Beispiel)
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl09ZeitreiheGlaetten.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl09ZeitreiheGlaetten {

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
        List<String[]> z = csv("ndvi_schlag1.csv"); z = z.subList(1, z.size());
        int n = z.size();
        double[] v = new double[n]; int[] tag = new int[n];
        for (int i = 0; i < n; i++) {
            String[] r = z.get(i);
            tag[i] = (int) java.time.LocalDate.parse(r[0]).toEpochDay();
            v[i] = r[2].equals("1") ? Double.NaN : Double.parseDouble(r[1]);       // Wolke = keine Beobachtung
        }
        double[] roh = v.clone();
        for (int i = 0; i < n; i++) {                                              // Ausreißer: Abstand zum 3er-Median > 0.15
            if (Double.isNaN(roh[i])) continue;
            double[] f = {roh[Math.max(0, i - 1)], roh[i], roh[Math.min(n - 1, i + 1)]};
            double[] g = Arrays.stream(f).filter(x -> !Double.isNaN(x)).sorted().toArray();
            if (Math.abs(roh[i] - g[g.length / 2]) > 0.15) v[i] = Double.NaN;
        }
        int von = tag[0], bis = tag[n - 1]; double[] tages = new double[bis - von + 1];
        for (int t = von; t <= bis; t++) {                                         // lineare Interpolation auf Tagesraster
            int a = -1, b = -1;
            for (int i = 0; i < n; i++) if (!Double.isNaN(v[i])) { if (tag[i] <= t) a = i; if (tag[i] >= t && b < 0) b = i; }
            tages[t - von] = (a == b) ? v[a] : v[a] + (v[b] - v[a]) * (t - tag[a]) / (tag[b] - tag[a]);
        }
        for (int t = 0; t < tages.length; t += 20) {                               // gleitender 7-Tage-Mittelwert
            double s = 0; int c = 0;
            for (int k = Math.max(0, t - 3); k <= Math.min(tages.length - 1, t + 3); k++) { s += tages[k]; c++; }
            System.out.printf(Locale.ROOT, "%s  täglich %.3f  Mittel7 %.3f%n", java.time.LocalDate.ofEpochDay(von + t), tages[t], s / c);
        }
    }
}
