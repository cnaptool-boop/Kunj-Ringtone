package io.kunj.ringtone

import android.Manifest
import android.app.*
import android.content.*
import android.content.pm.PackageManager
import android.os.Build
import androidx.core.content.ContextCompat
import java.time.LocalDateTime
import java.time.ZoneId

object JapReminders {
    private fun prefs(c: Context)=c.getSharedPreferences("kunj", Context.MODE_PRIVATE)
    fun schedule(c: Context, id: String, hour: Int, minute: Int, mantra: String) {
        require(hour in 0..23 && minute in 0..59)
        prefs(c).edit().putString("reminder", "$id|$hour|$minute|$mantra").apply()
        scheduleSaved(c)
    }
    private fun alarm(c: Context)= c.getSystemService(AlarmManager::class.java)
    private fun intent(c: Context)=PendingIntent.getBroadcast(c, 99, Intent(c, ReminderReceiver::class.java), PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT)
    fun cancel(c: Context) { prefs(c).edit().remove("reminder").apply(); alarm(c).cancel(intent(c)) }
    fun scheduleSaved(c: Context) {
        val r=prefs(c).getString("reminder",null)?.split("|",limit=4) ?: return
        if(r.size!=4) return
        val h=r[1].toIntOrNull() ?: return; val m=r[2].toIntOrNull() ?: return
        if(h !in 0..23 || m !in 0..59) return
        val now=LocalDateTime.now(); var next=now.withHour(h).withMinute(m).withSecond(0).withNano(0)
        if(!next.isAfter(now)) next=next.plusDays(1)
        // Inexact and idle-aware: a devotional reminder may be delayed by Android.
        alarm(c).setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP,next.atZone(ZoneId.systemDefault()).toInstant().toEpochMilli(),intent(c))
    }
    fun message(c: Context)=prefs(c).getString("reminder",null)?.split("|",limit=4)?.getOrNull(3)
}
class RebootReceiver: BroadcastReceiver() { override fun onReceive(c:Context,i:Intent){ JapReminders.scheduleSaved(c) } }
class ReminderReceiver: BroadcastReceiver() {
    override fun onReceive(c:Context,i:Intent) {
        val msg=JapReminders.message(c) ?: return
        if(Build.VERSION.SDK_INT<33 || ContextCompat.checkSelfPermission(c,Manifest.permission.POST_NOTIFICATIONS)==PackageManager.PERMISSION_GRANTED){
            val manager=c.getSystemService(NotificationManager::class.java)
            manager.createNotificationChannel(NotificationChannel("jap","Naam Jap reminders",NotificationManager.IMPORTANCE_DEFAULT))
            val pi=PendingIntent.getActivity(c,98,Intent(c,MainActivity::class.java),PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT)
            manager.notify(99,Notification.Builder(c,"jap").setContentTitle("नाम जप का समय").setContentText(msg).setSmallIcon(android.R.drawable.ic_dialog_info).setContentIntent(pi).setAutoCancel(true).build())
        }
        JapReminders.scheduleSaved(c)
    }
}
