package io.kunj.ringtone
import org.junit.Test
import org.junit.Assert.*
class PcmTest{
 @Test fun roundTrip(){val a=FloatArray(24000){if(it%2==0).2f else -.2f};val b=Pcm.readWav(Pcm.wav(a));assertEquals(a.size,b.size);assertEquals(a[0],b[0],.001f)}
 @Test fun trim(){val x=Pcm.mix(FloatArray(48000){.1f},.5f,1.5f,null,1f,0f);assertEquals(24000,x.size);assertEquals(0f,x.first(),.0001f);assertEquals(0f,x.last(),.0001f)}
 @Test(expected=IllegalArgumentException::class) fun reject(){Pcm.readWav(ByteArray(45))}
 @Test fun validateWithoutDecode(){Pcm.validateWav(Pcm.wav(FloatArray(24000){.1f}))}
 @Test(expected=IllegalArgumentException::class) fun truncated(){val b=Pcm.wav(FloatArray(24000){.1f});Pcm.validateWav(b.copyOf(b.size-1))}
 @Test(expected=IllegalArgumentException::class) fun invalidAlignment(){val b=Pcm.wav(FloatArray(24000){.1f});b[32]=4;Pcm.validateWav(b)}
 @Test(expected=IllegalArgumentException::class) fun nan(){Pcm.wav(floatArrayOf(Float.NaN))}
 @Test(expected=IllegalArgumentException::class) fun emptyBed(){Pcm.mix(FloatArray(24000),0f,1f,floatArrayOf(),1f,.4f)}
}
