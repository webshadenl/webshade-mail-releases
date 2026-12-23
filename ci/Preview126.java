package nl.webshade.mail;
import android.app.*;
import android.content.*;
import android.os.*;
import android.service.notification.StatusBarNotification;
import org.json.*;

class StartupBrand { static Holiday currentHoliday(Context c){return Holiday.NONE;} }

public class Preview126 extends Instrumentation {
    public void onCreate(Bundle b){super.onCreate(b);start();}
    private Context context;
    private void send(int uid,Object subject) throws Exception {
        JSONObject preview=new JSONObject().put("uid",uid).put("sender","Testafzender").put("subject",subject).put("text","Een privébericht 📮");
        JSONObject row=new JSONObject().put("key","0123456789abcdef0123456789abcdef").put("max",uid).put("unread",new JSONArray().put(uid)).put("preview",preview);
        NativeNotifications.handle(context,"notifications.plan",new JSONObject().put("inboxes",new JSONArray().put(row)));
    }
    private Notification read(int wanted,String expected) throws Exception {
        for(int i=0;i<50;i++){
            for(StatusBarNotification posted:context.getSystemService(NotificationManager.class).getActiveNotifications()){
                Notification n=posted.getNotification();
                if(posted.getId()==wanted&&expected.equals(n.extras.getString(Notification.EXTRA_TITLE)))return n;
            }
            Thread.sleep(100);
        }
        throw new AssertionError("Not posted: "+expected);
    }
    private String describe(){
        StringBuilder out=new StringBuilder();
        for(StatusBarNotification item:context.getSystemService(NotificationManager.class).getActiveNotifications())
            out.append(item.getId()).append(":").append(item.getTag()).append(":").append(item.getNotification().getGroup()).append(" ");
        return out.toString();
    }
    public void onStart(){
        Bundle result=new Bundle();
        try{
            context=getTargetContext();
            JSONObject config=new JSONObject().put("mail",true).put("calendar",false).put("lead",15).put("mailPreview",true);
            NativeNotifications.configure(context,config);
            send(1,"Baseline");
            send(2,"Onderwerp");
            Notification n=read(74,"Testafzender");
            if(n.publicVersion==null||n.publicVersion.publicVersion!=null||
                !"Webshade Mail".equals(n.publicVersion.extras.getString(Notification.EXTRA_TITLE))||
                !"Je hebt een nieuw bericht.".equals(n.publicVersion.extras.getString(Notification.EXTRA_TEXT))||
                !"Onderwerp".equals(n.extras.getString(Notification.EXTRA_TEXT))||
                !n.extras.getCharSequence(Notification.EXTRA_BIG_TEXT).toString().contains("privébericht"))throw new AssertionError("private/public preview");
            Thread.sleep(1500);
            send(3,new JSONArray());
            if(read(74,"Webshade Mail").publicVersion!=null)throw new AssertionError("fallback");
            Thread.sleep(1500);
            send(4,"A".repeat(256));
            if(read(74,"Testafzender").extras.getString(Notification.EXTRA_TEXT).length()!=120)throw new AssertionError("limit");
            NativeNotifications.configure(context,config.put("mailPreview",false));
            Thread.sleep(2000);
            send(5,"Hidden");
            if(read(71,"Webshade Mail").publicVersion!=null)throw new AssertionError("opt-out");
            Thread.sleep(2200);
            NativeNotifications.configure(context,config.put("mailPreview",true));
            JSONArray unread=new JSONArray(),parts=new JSONArray();
            for(int i=12;i>=6;i--){
                unread.put(i);
                parts.put(new JSONObject().put("uid",i).put("sender","Afzender "+i).put("subject","Onderwerp "+i).put("text","Tekst "+i));
            }
            JSONObject row=new JSONObject().put("key","0123456789abcdef0123456789abcdef").put("max",12).put("unread",unread).put("previews",parts);
            JSONObject plan=new JSONObject().put("inboxes",new JSONArray().put(row));
            NativeNotifications.handle(context,"notifications.plan",plan);
            Thread.sleep(2500);
            result.putString("posted",describe());
            for(int i=6;i<=12;i++){
                Notification child=read(74,"Afzender "+i);
                if(!("Onderwerp "+i).equals(child.extras.getString(Notification.EXTRA_TEXT))||
                   !child.extras.getCharSequence(Notification.EXTRA_BIG_TEXT).toString().contains("Tekst "+i)||
                   child.getGroupAlertBehavior()!=Notification.GROUP_ALERT_SUMMARY||
                   child.publicVersion==null||child.publicVersion.publicVersion!=null)throw new AssertionError("child "+i);
            }
            Notification summary=read(71,"Webshade Mail");
            if((summary.flags&Notification.FLAG_GROUP_SUMMARY)==0||!"7 nieuwe berichten.".equals(summary.extras.getString(Notification.EXTRA_TEXT)))throw new AssertionError("summary "+summary.extras.getString(Notification.EXTRA_TEXT));
            result.putString("before",describe());
            NativeNotifications.handle(context,"notifications.plan",plan);
            Thread.sleep(800);
            result.putString("after",describe());
            boolean sizeOK=context.getSystemService(NotificationManager.class).getActiveNotifications().length==8;
            NativeNotifications.configure(context,config.put("mailPreview",false));
            Thread.sleep(800);
            result.putString("cleared",describe());
            if(!sizeOK)throw new AssertionError("unexpected group size");
            if(context.getSystemService(NotificationManager.class).getActiveNotifications().length!=0)throw new AssertionError("privacy");
            NativeNotifications.configure(context,config.put("calendar",true));
            long now=System.currentTimeMillis(), start=now+900000L;
            JSONObject alarm=new JSONObject().put("key","fedcba9876543210fedcba9876543210").put("due",now-1000L).put("start",start);
            NativeNotifications.handle(context,"notifications.plan",new JSONObject().put("lead",15).put("alarms",new JSONArray().put(alarm)));
            Notification calendar=read(72,"Webshade Mail");
            startActivitySync(new Intent(context,MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));
            Thread.sleep(800);
            calendar.contentIntent.send();
            for(int i=0;i<50&&MainActivity.when==0;i++)Thread.sleep(100);
            if(start!=MainActivity.when)throw new AssertionError("Calendar target missing");
            result.putString("calendar","TAP_WITH_START_OK");
            result.putString("result","PREVIEW_TEST_PASSED");finish(Activity.RESULT_OK,result);
        }catch(Throwable failure){result.putString("error",android.util.Log.getStackTraceString(failure));finish(Activity.RESULT_CANCELED,result);}
    }
}

