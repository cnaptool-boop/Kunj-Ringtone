package io.kunj.ringtone

import android.Manifest
import androidx.webkit.WebViewCompat
import androidx.webkit.WebViewFeature
import org.json.JSONArray
import android.content.ContentValues
import android.content.Intent
import android.content.pm.PackageManager
import android.media.RingtoneManager
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.provider.AlarmClock
import android.provider.MediaStore
import android.provider.Settings
import android.util.Base64
import android.view.ViewGroup
import android.webkit.*
import android.widget.FrameLayout
import android.widget.Toast
import androidx.activity.ComponentActivity
import androidx.activity.OnBackPressedCallback
import androidx.activity.result.contract.ActivityResultContracts
import androidx.core.content.FileProvider
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import kotlinx.coroutines.*
import java.io.File

/** All privileged actions are exposed only to the bundled, local Kunj UI. */
class PortalActivity: ComponentActivity() {
    private val entry = PortalPolicy.ENTRY
    @Volatile private var chosenContent: Set<String> = emptySet()
    private lateinit var web: WebView
    private val scope = CoroutineScope(SupervisorJob()+Dispatchers.Main.immediate)
    private var chooser: ValueCallback<Array<Uri>>? = null
    private var micRequest: PermissionRequest? = null
    private var pendingExport: ByteArray? = null
    private val pickFile = registerForActivityResult(ActivityResultContracts.StartActivityForResult()) { r ->
        val uris=WebChromeClient.FileChooserParams.parseResult(r.resultCode,r.data)?.filter { it.scheme=="content" }?.take(1)?.toTypedArray()
        chosenContent=uris?.map { it.toString() }?.toSet() ?: emptySet()
        if(web.url?.let(PortalPolicy::local)!=true)chosenContent=emptySet()
        chooser?.onReceiveValue(uris?.takeIf { chosenContent.isNotEmpty() })
        chooser=null
    }
    private val micPermission = registerForActivityResult(ActivityResultContracts.RequestPermission()) { ok ->
        micRequest?.let { if(ok && PortalPolicy.bridge(it.origin.toString(),true,web.url) && it.resources.contentEquals(arrayOf(PermissionRequest.RESOURCE_AUDIO_CAPTURE)))it.grant(arrayOf(PermissionRequest.RESOURCE_AUDIO_CAPTURE)) else it.deny() }
        micRequest=null
    }
    private val notificationPermission = registerForActivityResult(ActivityResultContracts.RequestPermission()) { ok ->
        message(if(ok)"Phone reminders enabled. Android may delay alerts." else "Notifications denied. Use the in-app reminder or calendar export.")
    }
    private val export = registerForActivityResult(ActivityResultContracts.StartActivityForResult()) { r ->
        val bytes=pendingExport
        pendingExport=null
        val uri=r.data?.data
        if(r.resultCode==RESULT_OK&&uri!=null&&bytes!=null)scope.launch {
            val ok=runCatching{withContext(Dispatchers.IO){
                contentResolver.openOutputStream(uri,"w")?.use{it.write(bytes)}?:error("Write unavailable")
            }}.isSuccess
            message(if(ok)"File saved" else "File could not be saved")
        }
    }
    private fun message(s:String){Toast.makeText(this,s,Toast.LENGTH_LONG).show()}
    private fun local(u:Uri):Boolean=PortalPolicy.local(u.toString())
    private fun external(u:Uri) {
        if(u.scheme=="https"&&!u.host.isNullOrBlank()&&u.userInfo==null)runCatching {
            startActivity(Intent(Intent.ACTION_VIEW,u))
        }.onFailure{message("No browser found")}
    }
    override fun onCreate(saved:Bundle?) {
        super.onCreate(saved)
        web=WebView(this)
        val container=FrameLayout(this)
        container.addView(web,FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT,ViewGroup.LayoutParams.MATCH_PARENT))
        ViewCompat.setOnApplyWindowInsetsListener(container){v,insets->
            val b=insets.getInsets(WindowInsetsCompat.Type.systemBars() or WindowInsetsCompat.Type.displayCutout())
            v.setPadding(b.left,b.top,b.right,b.bottom);insets
        }
        setContentView(container)
        WebView.setWebContentsDebuggingEnabled(false)
        web.settings.apply {
            javaScriptEnabled=true;domStorageEnabled=true;allowFileAccess=false
            allowContentAccess=true;mediaPlaybackRequiresUserGesture=true
            mixedContentMode=WebSettings.MIXED_CONTENT_NEVER_ALLOW
            setSupportMultipleWindows(false)
        }
        web.webViewClient=object: WebViewClient(){
            override fun shouldInterceptRequest(view:WebView,request:WebResourceRequest):WebResourceResponse? {
                val raw=request.url.toString()
                if(request.isForMainFrame && request.method=="GET" && local(request.url))
                    return WebResourceResponse("text/html","UTF-8",assets.open("web/index.html"))
                if(!request.isForMainFrame && request.method=="GET" &&
                    (PortalPolicy.verse(raw) || request.url.scheme=="data" || request.url.scheme=="blob" ||
                        (request.url.scheme=="content" && raw in chosenContent))) return null
                return WebResourceResponse("text/plain","UTF-8",403,"Blocked",emptyMap(),java.io.ByteArrayInputStream(ByteArray(0)))
            }
            override fun shouldOverrideUrlLoading(view:WebView,request:WebResourceRequest):Boolean {
                if(request.isForMainFrame && request.method=="GET" && local(request.url))return false
                if(request.method=="GET" && PortalPolicy.external(request.url.toString(),request.isForMainFrame,request.hasGesture()))external(request.url)
                return true
            }
        }
        web.webChromeClient=object: WebChromeClient() {
            override fun onShowFileChooser(view:WebView,callback:ValueCallback<Array<Uri>>,params:FileChooserParams):Boolean {
                if(view.url?.let(PortalPolicy::local)!=true){callback.onReceiveValue(null);return true}
                chooser?.onReceiveValue(null);chooser=callback
                runCatching{pickFile.launch(params.createIntent())}.onFailure{chooser?.onReceiveValue(null);chooser=null;message("No audio picker available")}
                return true
            }
            override fun onPermissionRequest(request:PermissionRequest) {
                runOnUiThread{
                    if(!PortalPolicy.bridge(request.origin.toString(),true,web.url)||!request.resources.contentEquals(arrayOf(PermissionRequest.RESOURCE_AUDIO_CAPTURE))) {request.deny();return@runOnUiThread}
                    if(checkSelfPermission(Manifest.permission.RECORD_AUDIO)==PackageManager.PERMISSION_GRANTED)request.grant(arrayOf(PermissionRequest.RESOURCE_AUDIO_CAPTURE))
                    else{micRequest?.deny();micRequest=request;micPermission.launch(Manifest.permission.RECORD_AUDIO)}
                }
            }
            override fun onPermissionRequestCanceled(request:PermissionRequest){if(micRequest==request)micRequest=null}
        }
        if(WebViewFeature.isFeatureSupported(WebViewFeature.WEB_MESSAGE_LISTENER)){
            val device=Device()
            WebViewCompat.addWebMessageListener(web,"KunjPort",setOf(PortalPolicy.ORIGIN)){ view,msg,origin,main,_ ->
                if(PortalPolicy.bridge(origin.toString(),main,view.url)){
                    val raw=runCatching { msg.data }.getOrNull()
                    if(raw!=null && raw.length in 1..(24*1024*1024+4096)){
                        scope.launch(Dispatchers.Default){
                            runCatching {
                                val a=JSONArray(raw)
                                when(a.getString(0)){
                                    "openTools" -> { require(a.length()==1);device.openTools() }
                                    "exportFile" -> { require(a.length()==4);device.exportFile(a.getString(1),a.getString(2),a.getString(3)) }
                                    "shareTone" -> { require(a.length()==3);device.shareTone(a.getString(1),a.getString(2)) }
                                    "writeTone" -> { require(a.length()==6);require(device.writeTone(a.getString(1),a.getString(2),a.getInt(3),a.getInt(4),a.getInt(5))=="pending") }
                                    "syncReminders" -> { require(a.length()==2);device.syncReminders(a.getString(1)) }
                                    else -> error("Unsupported action")
                                }
                            }.onFailure { withContext(Dispatchers.Main){message("Invalid audio or device request")} }
                        }
                    } else message("Unsupported or oversized request")
                }
            }
        } else message("Update Android System WebView to enable phone audio tools")
        web.loadUrl(entry)
        onBackPressedDispatcher.addCallback(this,object:OnBackPressedCallback(true){
            override fun handleOnBackPressed(){
                web.evaluateJavascript("(()=>{if(document.querySelector('dialog[open]')){document.querySelector('dialog[open]').close();return true}if(typeof tab!=='undefined'&&tab!==0){go(0);return true}return false})()"){ if(it!="true")finish() }
            }
        })
    }
    override fun onDestroy(){
        chooser?.onReceiveValue(null);chooser=null;micRequest?.deny();micRequest=null
        scope.cancel();web.destroy()
        super.onDestroy()
    }
    private fun decode(encoded:String):ByteArray {
        require(encoded.length in 1..(24*1024*1024))
        return Base64.decode(encoded,Base64.DEFAULT).also{require(it.size in 1..(18*1024*1024))}
    }
    private fun cleanName(name:String,ext:String):String {
        val stem=name.substringBeforeLast('.',name).replace(Regex("[^\\p{L}\\p{M}\\p{N} ._-]"),"_").trim().trim('.').take(75)
        return (stem.ifBlank{"Kunj"})+"."+ext
    }
    private fun type(mime:String)=when(mime.substringBefore(';').lowercase()){
        "audio/wav","audio/x-wav"->"audio/wav" to "wav"
        "text/calendar"->"text/calendar" to "ics"
        "text/plain"->"text/plain" to "txt"
        "application/json"->"application/json" to "json"
        else->null
    }
    private fun saveDocument(bytes:ByteArray,name:String,mime:String){
        if(pendingExport!=null){message("Finish the current save first");return}
        pendingExport=bytes
        runCatching{export.launch(Intent(Intent.ACTION_CREATE_DOCUMENT).setType(mime).addCategory(Intent.CATEGORY_OPENABLE).putExtra(Intent.EXTRA_TITLE,name))}
            .onFailure{pendingExport=null;message("File picker unavailable")}
    }
    private inner class Device {
        fun openTools(){runOnUiThread{startActivity(Intent(this@PortalActivity,MainActivity::class.java))}}
        fun exportFile(encoded:String,name:String,mime:String){
            val format=type(mime)?:run { runOnUiThread{message("Unsupported export format")};return }
            val bytes=runCatching{decode(encoded).also{if(format.first=="audio/wav")Pcm.validateWav(it)}}.getOrNull()
                ?:run { runOnUiThread{message("Invalid or oversized export")};return }
            runOnUiThread{saveDocument(bytes,cleanName(name,format.second),format.first)}
        }
        fun shareTone(encoded:String,name:String){
            val bytes=runCatching{decode(encoded).also{Pcm.validateWav(it)}}.getOrNull()?:run { runOnUiThread{message("Invalid or oversized WAV")};return }
            runOnUiThread{scope.launch{
                runCatching{
                    val file=withContext(Dispatchers.IO){val dir=File(cacheDir,"shared").apply{mkdirs()};File(dir,cleanName(name,"wav")).apply{writeBytes(bytes)}}
                    val uri=FileProvider.getUriForFile(this@PortalActivity,"$packageName.files",file)
                    startActivity(Intent.createChooser(Intent(Intent.ACTION_SEND).setType("audio/wav").putExtra(Intent.EXTRA_STREAM,uri).addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION),"Share Kunj audio"))
                }.onFailure{message("Unable to share audio")}
            }}
        }
        fun writeTone(encoded:String,name:String,mode:Int,hour:Int,minute:Int):String {
            if(mode !in 0..1||hour !in 0..23||minute !in 0..59)return "error"
            val bytes=runCatching{decode(encoded).also{Pcm.validateWav(it)}}.getOrNull()?:return "error"
            runOnUiThread{
                if(Build.VERSION.SDK_INT<29){message("Save the WAV and choose it in your phone's sound settings");saveDocument(bytes,cleanName(name,"wav"),"audio/wav");return@runOnUiThread}
                if(mode==0&&!Settings.System.canWrite(this@PortalActivity)){
                    runCatching{startActivity(Intent(Settings.ACTION_MANAGE_WRITE_SETTINGS,Uri.parse("package:$packageName")))}.onFailure{message("Allow system sound settings manually")}
                    message("Allow system settings, return, then tap Ringtone again");return@runOnUiThread
                }
                scope.launch {
                    val uri=runCatching{withContext(Dispatchers.IO){
                        val values=ContentValues().apply{
                            put(MediaStore.Audio.Media.DISPLAY_NAME,cleanName(name,"wav"))
                            put(MediaStore.Audio.Media.MIME_TYPE,"audio/wav")
                            put(MediaStore.Audio.Media.RELATIVE_PATH,if(mode==0)"Ringtones/Kunj" else "Alarms/Kunj")
                            put(MediaStore.Audio.Media.IS_RINGTONE,mode==0);put(MediaStore.Audio.Media.IS_ALARM,mode==1)
                            put(MediaStore.Audio.Media.IS_MUSIC,false);put(MediaStore.Audio.Media.IS_PENDING,1)
                        }
                        val item=contentResolver.insert(MediaStore.Audio.Media.EXTERNAL_CONTENT_URI,values)?:error("Unavailable")
                        try{
                            contentResolver.openOutputStream(item)?.use{it.write(bytes)}?:error("Write failed")
                            contentResolver.update(item,ContentValues().apply{put(MediaStore.Audio.Media.IS_PENDING,0)},null,null)
                            if(mode==0)RingtoneManager.setActualDefaultRingtoneUri(this@PortalActivity,RingtoneManager.TYPE_RINGTONE,item)
                            item
                        }catch(e:Exception){contentResolver.delete(item,null,null);throw e}
                    }}.getOrNull()
                    if(uri==null){message("Could not set the system sound. Export the WAV instead.")}
                    else if(mode==0){message("Phone ringtone updated")}
                    else runCatching{
                        startActivity(Intent(AlarmClock.ACTION_SET_ALARM).putExtra(AlarmClock.EXTRA_HOUR,hour).putExtra(AlarmClock.EXTRA_MINUTES,minute).putExtra(AlarmClock.EXTRA_MESSAGE,"Kunj Ringtone").putExtra(AlarmClock.EXTRA_RINGTONE,uri.toString()).putExtra(AlarmClock.EXTRA_SKIP_UI,false))
                    }.onSuccess{message("Confirm the alarm and tone in Clock")}.onFailure{message("Audio saved in Alarms. Select it in Clock manually.")}
                }
            }
            return "pending"
        }
        fun syncReminders(json:String){
            if(json.length>30000)return
            runOnUiThread{
                val enabled=runCatching{PortalReminders.replace(this@PortalActivity,json)}.getOrElse{message("Reminder could not be saved");return@runOnUiThread}
                if(enabled&&Build.VERSION.SDK_INT>=33&&checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS)!=PackageManager.PERMISSION_GRANTED)
                    notificationPermission.launch(Manifest.permission.POST_NOTIFICATIONS)
            }
        }
    }
}

