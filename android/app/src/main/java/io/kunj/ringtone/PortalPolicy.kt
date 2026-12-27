package io.kunj.ringtone

import java.net.URI

/** Exact allowlist for the bundled portal and explicit read-only scripture lookup. */
object PortalPolicy {
    const val ORIGIN = "https://appassets.androidplatform.net"
    const val ENTRY = "$ORIGIN/assets/web/index.html"
    private fun parse(raw:String):URI? = runCatching { URI(raw) }.getOrNull()
    private fun https(u:URI,host:String) = u.scheme=="https" && u.host==host &&
        u.rawUserInfo==null && (u.rawAuthority==host || u.rawAuthority=="$host:443") &&
        (u.port==-1 || u.port==443) && u.rawQuery==null && u.rawFragment==null
    fun local(raw:String):Boolean = parse(raw)?.let { https(it,"appassets.androidplatform.net") && it.rawPath=="/assets/web/index.html" } ?: false
    fun micOrigin(raw:String):Boolean = parse(raw)?.let { https(it,"appassets.androidplatform.net") && (it.rawPath.isNullOrEmpty() || it.rawPath=="/") } ?: false
    fun verse(raw:String):Boolean = parse(raw)?.let {
        https(it,"vedicscriptures.github.io") &&
        Regex("/bhagavad-gita/(?:[1-9]|1[0-8])/[1-9][0-9]{0,2}/").matches(it.rawPath.orEmpty())
    } ?: false
    fun bridge(origin:String, main:Boolean, page:String?) =
        main && micOrigin(origin) && page != null && local(page)
    fun external(raw:String, main:Boolean, gesture:Boolean):Boolean =
        main && gesture && parse(raw)?.let { it.scheme=="https" && !it.host.isNullOrBlank() &&
            it.rawUserInfo==null && it.port in listOf(-1,443) && it.host!="appassets.androidplatform.net" } == true
}
