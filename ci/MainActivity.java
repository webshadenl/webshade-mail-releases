package nl.webshade.mail;
import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
public class MainActivity extends Activity {
    static volatile long when;
    private void read(Intent intent){
        if("nl.webshade.mail.OPEN_CALENDAR".equals(intent.getAction()))when=intent.getLongExtra("calendarStart",0L);
    }
    public void onCreate(Bundle b){super.onCreate(b);read(getIntent());}
    protected void onNewIntent(Intent i){super.onNewIntent(i);read(i);}
}
