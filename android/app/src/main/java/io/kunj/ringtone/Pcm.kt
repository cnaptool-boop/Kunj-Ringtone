package io.kunj.ringtone
import java.nio.ByteBuffer
import java.nio.ByteOrder
import kotlin.math.*
object Pcm {
    const val RATE=24000
    // Reads standard mono/stereo PCM16 RIFF, bounded input. Converts to mono 24 kHz for editing.
    private data class Header(val rate:Int,val ch:Int,val offset:Int,val frames:Int)
    private fun header(bytes:ByteArray):Header {
        require(bytes.size in 44..(30*1024*1024))
        val b=ByteBuffer.wrap(bytes).order(ByteOrder.LITTLE_ENDIAN)
        fun tag(p:Int)=String(bytes,p,4,Charsets.US_ASCII)
        require(tag(0)=="RIFF"&&tag(8)=="WAVE")
        val limit=b.getInt(4).toLong()+8
        require(limit in 44L..bytes.size.toLong())
        var pos=12;var rate=0;var ch=0;var offset=-1;var length=0;var align=0;var byteRate=0
        while(pos.toLong()+8<=limit){
            val size=b.getInt(pos+4)
            require(size>=0&&pos.toLong()+8+size<=limit)
            if(tag(pos)=="fmt "){
                require(rate==0&&size>=16&&b.getShort(pos+8).toInt()==1&&b.getShort(pos+22).toInt()==16)
                ch=b.getShort(pos+10).toInt();rate=b.getInt(pos+12)
                byteRate=b.getInt(pos+16);align=b.getShort(pos+20).toInt()
            }
            if(tag(pos)=="data"){require(offset<0);offset=pos+8;length=size}
            val next=pos.toLong()+8+size+(size and 1)
            require(next<=limit);pos=next.toInt()
        }
        require(pos.toLong()==limit&&ch in 1..2&&rate in 8000..96000&&offset>=0&&align==2*ch&&byteRate==rate*align&&length%align==0)
        val frames=length/align;require(frames.toLong()*1000/rate in 350..300000)
        return Header(rate,ch,offset,frames)
    }
    /** Validation for export/share must not allocate a resampled FloatArray. */
    fun validateWav(bytes:ByteArray){header(bytes)}
    fun readWav(bytes:ByteArray):FloatArray{
        val h=header(bytes)
        val b=ByteBuffer.wrap(bytes).order(ByteOrder.LITTLE_ENDIAN)
        return FloatArray((h.frames.toLong()*RATE/h.rate).toInt()){i->
            val src=(i.toLong()*h.rate/RATE).toInt().coerceAtMost(h.frames-1)
            (0 until h.ch).sumOf{k->b.getShort(h.offset+(src*h.ch+k)*2).toInt()}.toFloat()/(32768*h.ch)
        }
    }
    fun mix(a:FloatArray,start:Float,end:Float,bed:FloatArray?,volume:Float,bedVolume:Float):FloatArray{
        require(start.isFinite()&&end.isFinite()&&start>=0&&end>start&&end-start<=30.001f)
        require(volume.isFinite()&&bedVolume.isFinite()&&volume in 0f..1.5f&&bedVolume in 0f..1.5f&&(bed==null||bed.isNotEmpty()))
        val p=(start*RATE).toInt(); val q=min(a.size,(end*RATE).toInt());require(q>p)
        val n=q-p; val x=FloatArray(n){i->val e=min(1f,min(i.toFloat()/(RATE*.08f),(n-1-i).toFloat()/(RATE*.15f)));(a[p+i]*volume+(bed?.get(i%bed.size)?:0f)*bedVolume)*e}
        require(x.all{it.isFinite()});val peak=x.maxOf{abs(it)}; val rms=sqrt(x.sumOf{(it*it).toDouble()}/x.size).toFloat()
        val gain=min(4f,min(.85f/max(peak,.00001f),.14f/max(rms,.00001f)))
        return FloatArray(n){(x[it]*gain).coerceIn(-1f,1f)}
    }
    fun wav(a:FloatArray):ByteArray{
        require(a.size in 1..(RATE*300)&&a.all{it.isFinite()})
        val b=ByteBuffer.allocate(44+a.size*2).order(ByteOrder.LITTLE_ENDIAN)
        b.put("RIFF".toByteArray());b.putInt(36+a.size*2);b.put("WAVEfmt ".toByteArray());b.putInt(16);b.putShort(1.toShort());b.putShort(1.toShort());b.putInt(RATE);b.putInt(RATE*2);b.putShort(2.toShort());b.putShort(16.toShort());b.put("data".toByteArray());b.putInt(a.size*2);a.forEach{b.putShort((it.coerceIn(-1f,1f)*32767).roundToInt().toShort())}
        return b.array()
    }
}
