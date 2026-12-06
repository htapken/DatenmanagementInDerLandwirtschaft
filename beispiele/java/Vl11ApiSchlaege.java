import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/**
 * Schnittstelle mit dem JDK-Webserver
 * Folie: VL 11, Schnittstelle (Java-Entsprechung zu FastAPI)   (Modul Datenmanagement in der Landwirtschaft, Prof. Dr. Heiko Tapken)
 * Voraussetzung: JDK 17 oder neuer. Starten, dann im Browser http://127.0.0.1:8000/schlaege/3 öffnen (Beenden mit Strg+C).
 * Lizenz:        CC BY 4.0, Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück
 * Aufruf:        java Vl11ApiSchlaege.java        (im Ordner dieser Datei; JDK 17 oder neuer)
 */
public class Vl11ApiSchlaege {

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

    /** WKT "POLYGON ((x y, x y, ...))" oder "LINESTRING (...)" -> Koordinatenliste {x, y}. */
    static double[][] wkt(String w) {
        String s = w.substring(w.indexOf('(')).replace("(", "").replace(")", "").trim();
        String[] p = s.split(",");
        double[][] k = new double[p.length][2];
        for (int i = 0; i < p.length; i++) {
            String[] xy = p[i].trim().split("\\s+");
            k[i][0] = Double.parseDouble(xy[0]); k[i][1] = Double.parseDouble(xy[1]);
        }
        return k;
    }

    /** Fläche nach der Gaußschen Trapezformel (Shoelace), Einheit Quadratmeter bei metrischen Koordinaten. */
    static double flaeche(double[][] k) {
        double a = 0;
        for (int i = 0; i < k.length - 1; i++) a += k[i][0] * k[i + 1][1] - k[i + 1][0] * k[i][1];
        return Math.abs(a) / 2;
    }

    /** Punkt-in-Polygon (Strahlverfahren). */
    static boolean innen(double[][] k, double x, double y) {
        boolean in = false;
        for (int i = 0, j = k.length - 1; i < k.length; j = i++)
            if ((k[i][1] > y) != (k[j][1] > y) && x < (k[j][0] - k[i][0]) * (y - k[i][1]) / (k[j][1] - k[i][1]) + k[i][0]) in = !in;
        return in;
    }

    /** Abstand eines Punkts von einer Strecke a-b. */
    static double abstand(double px, double py, double[] a, double[] b) {
        double dx = b[0] - a[0], dy = b[1] - a[1];
        double t = Math.max(0, Math.min(1, ((px - a[0]) * dx + (py - a[1]) * dy) / (dx * dx + dy * dy)));
        return Math.hypot(px - (a[0] + t * dx), py - (a[1] + t * dy));
    }

    static double abstandLinie(double[][] l, double x, double y) {
        double d = Double.MAX_VALUE;
        for (int i = 0; i < l.length - 1; i++) d = Math.min(d, abstand(x, y, l[i], l[i + 1]));
        return d;
    }

    static boolean streckenSchneiden(double[] a, double[] b, double[] c, double[] d) {
        double d1 = (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]);
        double d2 = (b[0]-a[0])*(d[1]-a[1]) - (b[1]-a[1])*(d[0]-a[0]);
        double d3 = (d[0]-c[0])*(a[1]-c[1]) - (d[1]-c[1])*(a[0]-c[0]);
        double d4 = (d[0]-c[0])*(b[1]-c[1]) - (d[1]-c[1])*(b[0]-c[0]);
        return d1 * d2 < 0 && d3 * d4 < 0;
    }

    /** Schneidet die Linie das Polygon? (Kreuzung einer Kante oder Linienpunkt innerhalb) */
    static boolean schneidet(double[][] poly, double[][] linie) {
        for (int i = 0; i < poly.length - 1; i++)
            for (int j = 0; j < linie.length - 1; j++)
                if (streckenSchneiden(poly[i], poly[i + 1], linie[j], linie[j + 1])) return true;
        return innen(poly, linie[0][0], linie[0][1]);
    }

    static double atanh(double x) { return 0.5 * Math.log((1 + x) / (1 - x)); }

    /** WGS84 (Länge, Breite in Grad) -> UTM Zone 32N (EPSG:25832), Krüger-Reihe. */
    static double[] nachUtm32(double lon, double lat) {
        double a = 6378137.0, f = 1 / 298.257222101, k0 = 0.9996, lon0 = Math.toRadians(9);
        double e2 = f * (2 - f), n = f / (2 - f), p = Math.toRadians(lat), l = Math.toRadians(lon) - lon0;
        double A = a / (1 + n) * (1 + n*n/4 + n*n*n*n/64);
        double t = Math.sinh(atanh(Math.sin(p)) - Math.sqrt(e2) * atanh(Math.sqrt(e2) * Math.sin(p)));
        double xi = Math.atan(t / Math.cos(l)), eta = atanh(Math.sin(l) / Math.sqrt(1 + t * t));
        double[] al = {n/2 - 2*n*n/3 + 5*n*n*n/16, 13*n*n/48 - 3*n*n*n/5, 61*n*n*n/240};
        double X = xi, Y = eta;
        for (int j = 1; j <= 3; j++) {
            X += al[j-1] * Math.sin(2*j*xi) * Math.cosh(2*j*eta);
            Y += al[j-1] * Math.cos(2*j*xi) * Math.sinh(2*j*eta);
        }
        return new double[]{500000 + k0 * A * Y, k0 * A * X};
    }

    public static void main(String[] args) throws Exception {
        List<String[]> z = csv("schlaege.csv");
        var server = com.sun.net.httpserver.HttpServer.create(new java.net.InetSocketAddress("127.0.0.1", 8000), 0);
        server.createContext("/schlaege/", ex -> {
            String id = ex.getRequestURI().getPath().substring("/schlaege/".length());
            String json; int code = 200;
            Optional<String[]> r = z.stream().skip(1).filter(s -> s[0].equals(id)).findFirst();
            if (r.isPresent()) {
                String[] s = r.get();
                json = String.format(Locale.ROOT, "{\"schlag_id\": %s, \"bezeichnung\": \"%s\", \"kultur_2026\": \"%s\", \"flaeche_ha\": %.1f}",
                        s[0], s[1], s[2], flaeche(wkt(s[3])) / 10_000);
            } else { code = 404; json = "{\"detail\": \"Schlag nicht gefunden\"}"; }
            byte[] b = json.getBytes(StandardCharsets.UTF_8);
            ex.getResponseHeaders().add("Content-Type", "application/json; charset=utf-8");
            ex.sendResponseHeaders(code, b.length);
            try (OutputStream o = ex.getResponseBody()) { o.write(b); }
        });
        server.start();
        System.out.println("Läuft auf http://127.0.0.1:8000/schlaege/3 (Beenden mit Strg+C)");
    }
}
