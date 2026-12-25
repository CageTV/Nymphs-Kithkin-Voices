"""Copies the recorded lines into the mod folder under the names the game looks for.
Uses audio/xwm (packed as .fuz) when every clip has been encoded, otherwise plain audio/wav."""
import csv,os,shutil,struct,sys
R=os.path.dirname(os.path.abspath(__file__));P='NymphsKithkinVoices.esp'
rows=list(csv.DictReader(open(os.path.join(R,'script','voice_files.csv'))))
src=lambda i,k:os.path.join(R,'audio',k,i.split('_')[0],f'{i}.{k}')
ids={r['LineID'] for r in rows}
kind='xwm' if all(os.path.exists(src(i,'xwm')) for i in ids) else 'wav'
miss=[i for i in ids if not os.path.exists(src(i,kind))]
if miss:sys.exit(f'{len(miss)} clips missing from audio/{kind}')
for r in rows:
    d=os.path.join(R,'release','Nymphs - Kithkin Voices','Sound','Voice',P,r['VoiceType']);os.makedirs(d,exist_ok=True);o=os.path.join(d,r['VoiceFile'])
    if kind=='wav':shutil.copyfile(src(r['LineID'],'wav'),o+'.wav')
    else:open(o+'.fuz','wb').write(b'FUZE'+struct.pack('<II',1,0)+open(src(r['LineID'],'xwm'),'rb').read())
print(len(rows),'voice files written as',kind if kind=='wav' else 'fuz')
