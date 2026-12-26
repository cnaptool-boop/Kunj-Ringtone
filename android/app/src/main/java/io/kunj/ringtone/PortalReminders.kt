package io.kunj.ringtone

import android.Manifest
import android.app.AlarmManager
import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.net.Uri
import android.os.Build
import androidx.core.content.ContextCompat
import org.json.JSONArray
import java.time.ZonedDateTime

object PortalReminders {
    private data class Reminder(val id:String,val hour:Int,val minute:Int,val title:String)
    private fun prefs(c:Context)=c.getSharedPreferences("kunj_portal",Context.MODE_PRIVATE)
    private fun rows(json:String):List<Reminder> {
        val a=JSONArray(json)
        require(a.length()<=50)
        val list=mutableListOf<Reminder>()
        for(i in 0 until a.length()){
            val r=a.getJSONObject(i)
            val id=r.getString("id");val time=r.getString("time")
            require(id.matches(Regex("[A-Za-z0-9_-]{1,65}"))&&time.matches(Regex("(?:[01]\\d|2[0-3]):[0-5]\\d")))
            if(r.optBoolean("on"))list.add(Reminder(id,time.substring(0,2).toInt(),time.substring(3).toInt(),r.optString("title").take(160)))
        }
        require(list.map{it.id}.toSet().size==list.size)
        return list
    }
    private fun saved(c:Context)=runCatching{rows(prefs(c).getString("reminders","[]")?:"[]")}.getOrDefault(emptyList())
    private fun intent(c:Context,id:String)=PendingIntent.getBroadcast(c,103,
        Intent(c,PortalReminderReceiver::class.java).setData(Uri.parse("kunj://reminder/$id")),
        PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT)
    private fun schedule(c:Context,r:Reminder){
        val now=ZonedDateTime.now()
        var next=now.withHour(r.hour).withMinute(r.minute).withSecond(0).withNano(0)
        if(!next.isAfter(now))next=next.plusDays(1)
        c.getSystemService(AlarmManager::class.java).setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP,next.toInstant().toEpochMilli(),intent(c,r.id))
    }
    fun replace(c:Context,json:String):Boolean{
        val list=rows(json)
        val alarm=c.getSystemService(AlarmManager::class.java)
        saved(c).forEach{alarm.cancel(intent(c,it.id))}
        prefs(c).edit().putString("reminders",json).apply()
        list.forEach{schedule(c,it)}
        return list.isNotEmpty()
    }
    fun restore(c:Context){saved(c).forEach{schedule(c,it)}}
    fun fire(c:Context,id:String){
        val r=saved(c).find{it.id==id}?:return
        if(Build.VERSION.SDK_INT<33||ContextCompat.checkSelfPermission(c,Manifest.permission.POST_NOTIFICATIONS)==PackageManager.PERMISSION_GRANTED){
            val manager=c.getSystemService(NotificationManager::class.java)
            manager.createNotificationChannel(NotificationChannel("portal_jap","Naam Jap reminders",NotificationManager.IMPORTANCE_DEFAULT))
            val tap=PendingIntent.getActivity(c,104,Intent(c,PortalActivity::class.java),PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT)
            manager.notify(id.hashCode(),Notification.Builder(c,"portal_jap").setContentTitle("Kunj Ringtone · Naam Jap").setContentText(r.title).setSmallIcon(android.R.drawable.ic_dialog_info).setContentIntent(tap).setAutoCancel(true).build())
        }
        schedule(c,r)
    }
}
class PortalReminderReceiver:BroadcastReceiver(){
    override fun onReceive(c:Context,i:Intent){i.data?.lastPathSegment?.let{PortalReminders.fire(c,it)}}
}
class PortalRebootReceiver:BroadcastReceiver(){
    override fun onReceive(c:Context,i:Intent){PortalReminders.restore(c)}
}
