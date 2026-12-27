package io.kunj.ringtone
import org.junit.Assert.*
import org.junit.Test
class BoundaryTest {
    @Test fun messagesRequireLocalMainFrame(){
        val o=PortalPolicy.ORIGIN
        val p=PortalPolicy.ENTRY
        assertTrue(PortalPolicy.bridge(o,true,p))
        assertFalse(PortalPolicy.bridge(o,false,p))
        assertFalse(PortalPolicy.bridge(o,true,null))
        assertFalse(PortalPolicy.bridge(o,true,p+"?other"))
        assertFalse(PortalPolicy.bridge(o+".invalid",true,p))
        assertFalse(PortalPolicy.bridge(o+":8443",true,p))
    }
    @Test fun navigationRequiresIntent(){
        val url="https://example.org/path"
        assertTrue(PortalPolicy.external(url,true,true))
        assertFalse(PortalPolicy.external(url,false,true))
        assertFalse(PortalPolicy.external(url,true,false))
        listOf("file:///x","content://provider/x","http://example.org","https://user@example.org","https://example.org:88",PortalPolicy.ENTRY).forEach {
            assertFalse(PortalPolicy.external(it,true,true))
        }
    }
}
