package nl.webshade.mail;

import android.app.Activity;
import android.view.*;
import android.widget.*;
import android.os.Bundle;
import org.json.*;

public final class WidgetProbe extends Activity {
    private int dp(int n){return Math.round(getResources().getDisplayMetrics().density*n);}
    @Override public void onCreate(Bundle b){
        super.onCreate(b);
        try{
            int id=9891;
            long now=System.currentTimeMillis();
            JSONObject data=new JSONObject().put("at",now).put("mail",8).put("tasks",3).put("agenda",2);
            JSONArray events=new JSONArray(),messages=new JSONArray(),tasks=new JSONArray();
            for(int n=0;n<3;n++){
                events.put(new JSONObject().put("title",new String[]{"Projectoverleg","Teamoverleg","Presentatie"}[n]).put("at",now+3600000L*(n+1)));
                messages.put(new JSONObject().put("title",new String[]{"Planning volgende week","Nieuwe offerte","Uitnodiging voor overleg"}[n]).put("sender",new String[]{"Sanne","Pieter","Marit"}[n]).put("tag","01ab01ab01ab01ab01ab01ab01ab01ab"+"."+(n+1)));
                tasks.put(new JSONObject().put("title",new String[]{"Klant terugbellen","Offerte versturen","Verslag afronden"}[n]).put("at",now+3600000L*(n-1)));
            }
            data.put("events",events).put("messages",messages).put("deadlines",tasks);
            LinearLayout parent=new LinearLayout(this);
            parent.setBackgroundColor(0xffdee8f4);
            parent.setPadding(dp(14),dp(45),dp(14),0);
            parent.setOrientation(LinearLayout.VERTICAL);
            for(int k=0;k<4;k++){
                for(int h:new int[]{56,186,336}){
                    for(boolean show:new boolean[]{false,true}){
                        RemoteViews remote=DayWidget.layout(this,id,k,h,data,show);
                        View widget=remote.apply(this,parent);
                        LinearLayout rows=widget.findViewById(R.id.day_rows);
                        int expected=h==56?0:!show?1:h==336&&k==0?7:3;
                        if(rows.getChildCount()!=expected)throw new AssertionError(k+" / "+h+": "+rows.getChildCount()+" vs "+expected);
                        if(!show&&h>56&&((TextView)rows.getChildAt(0).findViewById(R.id.widget_text)).getText().toString().contains("Planning"))throw new AssertionError("privacy");
                        if(show&&h==336&&k==0){
                            TextView title=rows.getChildAt(1).findViewById(R.id.widget_text);
                            if(!title.getText().toString().equals("Planning volgende week"))throw new AssertionError("order");
                        }
                    }
                }
            }
            for(int k=0;k<=2;k++){
                int height=k==0?336:186;
                getSharedPreferences("widget-style",MODE_PRIVATE).edit().putInt("color"+id,k==1?5:k).apply();
                View widget=DayWidget.layout(this,id,k,height,data,true).apply(this,parent);
                LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(-1,dp(height));lp.bottomMargin=dp(12);
                parent.addView(widget,lp);
            }
            setContentView(parent);
            android.util.Log.i("WidgetProbe","PASS 24 layouts");
        }catch(Throwable failure){android.util.Log.e("WidgetProbe","FAIL",failure);finish();}
    }
}
