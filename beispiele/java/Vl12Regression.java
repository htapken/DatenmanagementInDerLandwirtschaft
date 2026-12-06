import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * Ertragsmodell mit schlagweiser Kreuzvalidierung
 * Folie: VL 12, Random Forest mit gruppierter Kreuzvalidierung   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: nur das JDK, keine zusätzlichen Pakete (vereinfacht: lineare Regression statt Random Forest; leave-one-field-out entspricht der gruppierten Kreuzvalidierung)
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl12Regression.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl12Regression {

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

    /** Kleinste Quadrate über die Normalengleichungen (Gauß-Elimination). */
    static double[] fit(List<double[]> X, List<Double> y) {
        int p = X.get(0).length; double[][] a = new double[p][p + 1];
        for (int n = 0; n < X.size(); n++)
            for (int i = 0; i < p; i++) {
                for (int j = 0; j < p; j++) a[i][j] += X.get(n)[i] * X.get(n)[j];
                a[i][p] += X.get(n)[i] * y.get(n);
            }
        for (int i = 0; i < p; i++) {
            int m = i; for (int r = i + 1; r < p; r++) if (Math.abs(a[r][i]) > Math.abs(a[m][i])) m = r;
            double[] t = a[i]; a[i] = a[m]; a[m] = t;
            for (int r = 0; r < p; r++) if (r != i) { double f = a[r][i] / a[i][i]; for (int c = i; c <= p; c++) a[r][c] -= f * a[i][c]; }
        }
        double[] b = new double[p]; for (int i = 0; i < p; i++) b[i] = a[i][p] / a[i][i];
        return b;
    }

    public static void main(String[] args) throws Exception {
        List<String[]> z = csv("historie.csv"); z = z.subList(1, z.size());
        double se = 0; int n = 0;
        for (int aus = 1; aus <= 12; aus++) {                 // jeweils einen ganzen Schlag aus dem Training lassen
            List<double[]> X = new ArrayList<>(); List<Double> y = new ArrayList<>(); List<String[]> test = new ArrayList<>();
            for (String[] r : z) {
                if (Integer.parseInt(r[0]) == aus) { test.add(r); continue; }
                X.add(new double[]{1, Double.parseDouble(r[2]), Double.parseDouble(r[3]) / 1000, Double.parseDouble(r[4]) / 100, Double.parseDouble(r[5]) / 10});
                y.add(Double.parseDouble(r[6]));
            }
            double[] b = fit(X, y);
            for (String[] r : test) {
                double[] x = {1, Double.parseDouble(r[2]), Double.parseDouble(r[3]) / 1000, Double.parseDouble(r[4]) / 100, Double.parseDouble(r[5]) / 10};
                double pred = 0; for (int i = 0; i < b.length; i++) pred += b[i] * x[i];
                se += Math.pow(pred - Double.parseDouble(r[6]), 2); n++;
            }
        }
        System.out.printf(Locale.ROOT, "RMSE %.2f dt/ha (%d Beobachtungen)%n", Math.sqrt(se / n), n);
    }
}
