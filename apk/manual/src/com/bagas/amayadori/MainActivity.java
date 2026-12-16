package com.bagas.amayadori;
import android.app.Activity;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
public class MainActivity extends Activity {
  private WebView web;

  // Bridge untuk popup keluar di dalam game: JS memanggil
  // AndroidBridge.exitApp() hanya setelah pemain konfirmasi keluar.
  @JavascriptInterface
  public void exitApp() {
    finish();
  }

  // Immersive sederhana, kompatibel semua SDK 26+.
  // Sengaja TIDAK memakai WindowInsetsController / setDecorFitsSystemWindows
  // (API 30+) karena diduga penyebab force close di HP Bagas.
  private void applyImmersiveFullscreen() {
    try {
      getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON
          | WindowManager.LayoutParams.FLAG_FULLSCREEN);
      View decor = getWindow().getDecorView();
      if (decor != null) {
        decor.setSystemUiVisibility(
            View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
            | View.SYSTEM_UI_FLAG_FULLSCREEN
            | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
            | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_LAYOUT_STABLE);
      }
    } catch (Exception ignored) {
      // Fullscreen gagal tidak boleh menjatuhkan aplikasi.
    }
  }

  @Override protected void onCreate(Bundle b){
    super.onCreate(b);
    web = new WebView(this);
    WebSettings s = web.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setMediaPlaybackRequiresUserGesture(false);
    s.setAllowFileAccess(true);
    s.setLoadWithOverviewMode(true);
    s.setUseWideViewPort(true);
    s.setSupportZoom(false);
    web.setWebViewClient(new WebViewClient());
    web.addJavascriptInterface(this, "AndroidBridge");
    setContentView(web);
    applyImmersiveFullscreen();
    web.loadUrl("file:///android_asset/public/index.html");
  }

  @Override public void onWindowFocusChanged(boolean hasFocus){
    super.onWindowFocusChanged(hasFocus);
    if (hasFocus) applyImmersiveFullscreen();
  }

  @Override protected void onResume(){
    super.onResume();
    applyImmersiveFullscreen();
  }

  // Tombol back HP diteruskan ke game (tutup overlay / popup keluar),
  // TIDAK langsung finish. Keluar beneran hanya lewat AndroidBridge.exitApp().
  @Override public void onBackPressed(){
    if (web != null) {
      web.evaluateJavascript("window.__vnBack && window.__vnBack()", null);
    } else {
      super.onBackPressed();
    }
  }
}
