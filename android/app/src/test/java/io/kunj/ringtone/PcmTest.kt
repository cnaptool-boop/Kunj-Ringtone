package io.kunj.ringtone
import org.junit.Test
import org.junit.Assert.*
class PcmTest{
 @Test fun roundTrip(){val a=FloatArray(24000){if(it%2==0).2f else -.2f};val b=Pcm.readWav(Pcm.wav(a));assertEquals(a.size,b.size);assertEquals(a[0],b[0],.001f)}
 @Test fun trim(){val x=Pcm.mix(FloatArray(48000){.1f},.5f,1.5f,null,1f,0f);assertEquals(24000,x.size);assertEquals(0f,x.first(),.0001f);assertEquals(0f,x.last(),.0001f)}
 @Test(expected=IllegalArgumentException::class) fun reject(){Pcm.readWav(ByteArray(45))}
}
