package io.kunj.ringtone
import org.junit.Test
import org.junit.Assert.*
class PortalPolicyTest {
    @Test fun localExact() {
        assertTrue(PortalPolicy.local(PortalPolicy.ENTRY))
        assertTrue(PortalPolicy.local("https://appassets.androidplatform.net:443/assets/web/index.html"))
        for (u in listOf("http://appassets.androidplatform.net/assets/web/index.html",
            "https://appassets.androidplatform.net:444/assets/web/index.html",
            "https://appassets.androidplatform.net.evil.example/assets/web/index.html",
            "https://user@appassets.androidplatform.net/assets/web/index.html",
            PortalPolicy.ENTRY+"?remote=1",PortalPolicy.ENTRY+"#frame",
            "https://appassets.androidplatform.net/assets/web/%69ndex.html",
            "https://appassets.androidplatform.net/assets/web/../web/index.html",
            "https://appassets.androidplatform.net/assets/web/other.html")) assertFalse(u,PortalPolicy.local(u))
    }
    @Test fun verseOnly() {
        assertTrue(PortalPolicy.verse("https://vedicscriptures.github.io/bhagavad-gita/2/47/"))
        for(u in listOf("https://vedicscriptures.github.io/","https://vedicscriptures.github.io:444/bhagavad-gita/2/47/",
            "https://vedicscriptures.github.io/bhagavad-gita/2/47/?private=true",
            "https://vedicscriptures.github.io/bhagavad-gita/19/47/","https://vedicscriptures.github.io.evil.example/bhagavad-gita/2/47/"))
            assertFalse(u,PortalPolicy.verse(u))
    }
    @Test fun microphoneOrigin() {
        assertTrue(PortalPolicy.micOrigin(PortalPolicy.ORIGIN))
        assertTrue(PortalPolicy.micOrigin(PortalPolicy.ORIGIN+"/"))
        assertFalse(PortalPolicy.micOrigin(PortalPolicy.ENTRY))
        assertFalse(PortalPolicy.micOrigin("https://appassets.androidplatform.net:444"))
    }
}
