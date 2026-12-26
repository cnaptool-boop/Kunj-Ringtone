package io.kunj.ringtone
import java.nio.ByteBuffer
import java.nio.ByteOrder
import kotlin.math.*
object Pcm {
    const val RATE=24000
    // Reads standard mono/stereo PCM16 RIFF, bounded input. Converts to mono 24 kHz for editing.
    fun readWav(bytes:ByteArray):FloatArray{
        require(bytes.size in 44..(30*1024*1024))
        val b=ByteBuffer.wrap(bytes).order(ByteOrder.LITTLE_ENDIAN)
        fun tag(p:Int)=String(bytes,p,4,Charsets.US_ASCII)
        require(tag(0)=="RIFF"&&tag(8)=="WAVE")
        var pos=12;var rate=0;var ch=0;var offset=-1;var length=0
        while(pos+8<=bytes.size){
            val size=b.getInt(pos+4);require(size>=0&&size<=bytes.size-pos-8)
            if(tag(pos)=="fmt "){require(size>=16&&b.getShort(pos+8).toInt()==1&&b.getShort(pos+22).toInt()==16);ch=b.getShort(pos+10).toInt();rate=b.getInt(pos+12)}
            if(tag(pos)=="data"){offset=pos+8;length=size}
            pos+=8+size+(size and 1)
        }
        require(ch in 1..2&&rate in 8000..96000&&offset>=0&&length%(ch*2)==0)
        val frames=length/(ch*2);require(frames.toLong()*1000/rate in 350..300000)
        return FloatArray((frames.toLong()*RATE/rate).toInt()){i->
            val src=(i.toLong()*rate/RATE).toInt().coerceAtMost(frames-1)
            (0 until ch).sumOf{k->b.getShort(offset+(src*ch+k)*2).toInt()}.toFloat()/(32768*ch)
        }
    }
    fun mix(a:FloatArray,start:Float,end:Float,bed:FloatArray?,volume:Float,bedVolume:Float):FloatArray{
        require(start>=0&&end>start&&end-start<=30.001f)
        val p=(start*RATE).toInt(); val q=min(a.size,(end*RATE).toInt());require(q>p)
        val n=q-p; val x=FloatArray(n){i->val e=min(1f,min(i.toFloat()/(RATE*.08f),(n-1-i).toFloat()/(RATE*.15f)));(a[p+i]*volume+(bed?.get(i%bed.size)?:0f)*bedVolume)*e}
        val peak=x.maxOf{abs(it)}; val rms=sqrt(x.sumOf{(it*it).toDouble()}/x.size).toFloat()
        val gain=min(4f,min(.85f/max(peak,.00001f),.14f/max(rms,.00001f)))
        return FloatArray(n){(x[it]*gain).coerceIn(-1f,1f)}
    }
    fun wav(a:FloatArray):ByteArray{
        val b=ByteBuffer.allocate(44+a.size*2).order(ByteOrder.LITTLE_ENDIAN)
        b.put("RIFF".toByteArray());b.putInt(36+a.size*2);b.put("WAVEfmt ".toByteArray());b.putInt(16);b.putShort(1.toShort());b.putShort(1.toShort());b.putInt(RATE);b.putInt(RATE*2);b.putShort(2.toShort());b.putShort(16.toShort());b.put("data".toByteArray());b.putInt(a.size*2);a.forEach{b.putShort((it.coerceIn(-1f,1f)*32767).roundToInt().toShort())}
        return b.array()
    }
}
