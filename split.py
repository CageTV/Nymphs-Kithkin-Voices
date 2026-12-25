"""Cuts Kithkin_all_voices.flac into one 44.1 kHz mono WAV per line: audio/wav/<voice>/<ID>.wav
Usage: python3 split.py <path to flac>   (needs ffmpeg)"""
import csv,os,subprocess,sys,wave
R=os.path.dirname(os.path.abspath(__file__))
pcm=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','44100','-f','s16le','-'],capture_output=True,check=True).stdout
rows=list(csv.DictReader(open(os.path.join(R,'script','all_cuts.csv'))))
assert len(pcm)//2==49775670,'unexpected length: wrong or incomplete file'
for r in rows:
    a,n=int(r['StartSample']),int(r['LengthSamples']);d=os.path.join(R,'audio','wav',r['ID'].split('_')[0]);os.makedirs(d,exist_ok=True)
    with wave.open(os.path.join(d,r['ID']+'.wav'),'wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(44100);w.writeframes(pcm[a*2:(a+n)*2])
print(len(rows),'lines written')
