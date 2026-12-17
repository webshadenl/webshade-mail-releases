package nl.webshade.mail;

import android.app.Activity;
import android.graphics.Typeface;
import android.os.Bundle;
import android.util.Log;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import java.util.Arrays;
import java.util.List;
import java.util.TreeSet;
import org.json.JSONArray;

public final class FontProbe extends Activity {
    private static final String TAG = "WebshadeFontTest";

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        NativeFonts.list(name -> !Typeface.DEFAULT.equals(Typeface.create(name, Typeface.NORMAL)))
            .whenComplete((names, error) -> runOnUiThread(() -> {
                if (error != null) Log.e(TAG, "FAIL enumeration", error);
                else check(names);
            }));
    }

    private void check(List<String> names) {
        TreeSet<String> unique = new TreeSet<>(String.CASE_INSENSITIVE_ORDER);
        unique.addAll(names);
        Log.i(TAG, "Families " + new JSONArray(names));
        // Times New Roman is an XML alias and cannot come from the fallback probe.
        if (unique.size() != names.size() || names.size() > 512 || !unique.containsAll(Arrays.asList(
                "sans-serif", "serif", "monospace", "sans-serif-condensed", "times new roman"))) {
            Log.e(TAG, "FAIL missing system family or alias, or duplicate names");
            return;
        }
        WebView view = new WebView(this);
        setContentView(view);
        view.getSettings().setJavaScriptEnabled(true);
        view.getSettings().setAllowFileAccess(false);
        view.getSettings().setAllowContentAccess(false);
        view.setWebViewClient(new WebViewClient() {
            @Override public void onPageFinished(WebView page, String url) {
                String script = "(()=>{const names=" + new JSONArray(names) + ";"
                    + "const ctx=document.createElement('canvas').getContext('2d');"
                    + "function width(name){ctx.font='48px '+JSON.stringify(name);return ctx.measureText('WWW iii Mail 12345').width;}"
                    + "const w=names.filter(s=>['sans-serif','monospace','serif','sans-serif-condensed'].includes(s)).map(width);"
                    + "return w.length===4 && new Set(w).size===4 && w.every(n=>n>0);})()";
                page.evaluateJavascript(script, result -> {
                    if ("true".equals(result)) Log.i(TAG, "PASS families=" + names.size() + " distinctWebViewWidths=4");
                    else Log.e(TAG, "FAIL WebView font measurements " + result);
                    finish();
                });
            }
        });
        view.loadData("<html><body></body></html>", "text/html", "utf-8");
    }
}
