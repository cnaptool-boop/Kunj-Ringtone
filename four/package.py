from pathlib import Path
import subprocess,shutil,csv
def duration(path):
 return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',path]))
try: d=duration('screen.webm')
except ValueError:
 d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','packet=pts_time','-of','csv=p=0','screen.webm']).splitlines()[-1])+0.04
offset=max(0,duration('audio.wav')-d)
subprocess.run(['ffmpeg','-loglevel','error','-i','screen.webm','-ss',str(offset),'-i','audio.wav','-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart','out/Journey.mp4'],check=True)
import array
a=array.array('h',subprocess.check_output(['ffmpeg','-loglevel','error','-i','out/Journey.mp4','-vn','-ac','1','-ar','8000','-f','s16le','-']))
assert max(a)>500 and sum(abs(x)>100 for x in a)>8000
print('Movie seconds, peak',d,max(a))
shutil.copy('four/Navigation.md','out/Navigation.md')
m=Path('out/Matrix.csv')
rows=list(csv.reader(m.open(encoding='utf-8-sig')))
assert len(rows)==24
print(rows[0])
Path('out/Results.md').write_text("""# Internal review only
Open Kunj-Four.html locally in Chrome. Expand Home routes to inspect the plan. Choose स्वाध्याय → Gita → chapter 2 → 47 → पाठ सुनें. Journey.mp4 captures the browser and virtual audio output, including pause, repeat, missing 48 and selection 50. Approximate synchronization. No phone microphone or speaker was involved.

Passed in offline desktop Chrome: Study archive integrity and 31 MP3 hash checks, all 31 individual media clocks advancing, both 2.47 and 2.50 via UI, no Play on 2.48, paused time stable, resume, actual repeat boundary, return clears player, 18 chapter selectors, width checks at 320 and 430, external destination origin check, no native bridge globals. Video decoded with non-silent samples. Initial CI 52097886809 stopped before video capture due to missing Playwright FFmpeg. Installed the required recorder. No failed assertions in the generating run. No inference of correct pronunciation or physical sound.

Physical Study 0.6-study.1: model and Android unavailable. All 23 NOT RUN, no observations or evidence. Use Matrix.csv and Checklist.md together. Prioritize 2,14–17,19,21,22 with the passage steps. Record interruptions, background and lock separately. No pass on an unsupported route.

Coverage uses app numbering only. Rights.csv records source pointers, not verified editions or licences. Every unlisted excerpt is unavailable. No commercial use. Require signed edition and variant checks, Hindi meaning and any English translation, competent Hindi/Sanskrit listening review including Vedic accents, provenance of voice/model and output rights, platform/territory permissions and approval tied to each hash. No reviewer or licence grant on file in this package. No production approval.""")
