"""Builds NymphsKithkinVoices.esp (light plugin), its SEQ file, the SkyPatcher voice assignments and
script/voice_files.csv (which recorded line goes to which in-game voice file).
Run from anywhere: python3 plugin/build_plugin.py
Add --kithkin-only for the edition that needs only Kithkins.esp: same voices and form IDs, no spawn lists, no Dawi master."""
import csv,os,struct,collections,sys
ONLY='--kithkin-only' in sys.argv
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESP='NymphsKithkinVoices.esp';QEDID='KithkinVoices'
MASTERS=['Skyrim.esm','Kithkins.esp'] if ONLY else ['Skyrim.esm','Dawi_NPC_Encounters.esp','Kithkins.esp'];ME=len(MASTERS)
SK,DW,KI=0,1<<24,2<<24
VOICES=collections.OrderedDict([('MR1',('KithkinMaleRogue',0)),('MR2',('KithkinMaleRogueYoung',0)),('OB1',('KithkinMaleOld',0)),
 ('MH1',('KithkinMaleHunter',0)),('VG1',('KithkinMaleGuard',0)),('FR1',('KithkinFemaleRogue',1)),('FH1',('KithkinFemaleHunter',1)),('VW1',('KithkinFemaleVillager',1))])
# which Kithkin NPC (form ID in Kithkins.esp) speaks with which voice
NPCS={'MR1':[0x019D12,0x00FB0A,0x0C60B9,0x0CB1C4],'MR2':[0x019D13,0x0CB1BF],'OB1':[0x00FB05,0x00AA03,0x0CB1C2],
 'MH1':[0x033214,0x033216,0x093690,0x0A7A97,0x0CB1C0],'VG1':[0x0B1CA3,0x0ACBA0,0x0CB1C6],
 'FR1':[0x019D0C,0x019D0B,0x0CB1C3],'FH1':[0x019D0D,0x033215,0x033217,0x0CB1C1],'VW1':[0x0A7A95,0x0A7A96,0x0CB1C5]}
# topic signature: (category, subtype number, reset hours, script sections used)
T=collections.OrderedDict([
 ('HELO',(7,79,0x0555,['Greets you'])),('IDLE',(7,94,0x0AAA,['Idle'])),
 ('NOTC',(5,59,0,['Spots you','Spots a threat'])),('ALTC',(5,58,0,['Spots you','Spots a threat'])),('LOTC',(5,64,0,['Spots you','Spots a threat'])),
 ('COLO',(5,62,0,['Loses you'])),('LOIL',(5,56,0,['Loses you'])),('ALTN',(5,60,0,['Loses you'])),('LOTN',(5,63,0,['Loses you'])),
 ('COTN',(5,61,0,['Wins'])),('TAUT',(3,36,0,['Fighting'])),('HIT_',(3,29,0,['Gets hit'])),('FLEE',(3,30,0,['Runs away'])),
 ('ALKL',(3,37,0,['Friend dies'])),('DETH',(3,33,0,['Dies']))])
def sub(t,d):return t.encode()+struct.pack('<H',len(d))+d
def rec(t,fid,subs,fl=0):
    b=b''.join(sub(a,d) for a,d in subs);return t.encode()+struct.pack('<IIIIHH',len(b),fl,fid,0,44,0)+b
def grp(label,typ,body):return b'GRUP'+struct.pack('<I',24+len(body))+label+struct.pack('<iII',typ,0,0)+body
def zs(s):return s.encode('cp1252')+b'\0'
nid=0x800;nrec=0
def new():
    global nid;i=nid;nid+=1;assert i<=0xFFF;return ME<<24|i
rows=list(csv.DictReader(open(os.path.join(R,'script','kithkin_script.csv'),encoding='utf-8-sig')))
# voice types
quest=new();vt={k:new() for k in VOICES}
vtyp=b''.join(rec('VTYP',vt[k],[('EDID',zs(e)),('DNAM',bytes([2 if f else 0]))]) for k,(e,f) in VOICES.items())
# spawn lists
def lv(fid,edid,ents):
    assert len(ents)<256
    return rec('LVLN',fid,[('EDID',zs(edid)),('OBND',bytes(12)),('LVLD',b'\0'),('LVLF',b'\3'),('LLCT',bytes([len(ents)]))]+[('LVLO',struct.pack('<HHIHH',l,0,f,1,0)) for l,f in sorted(ents,key=lambda e:e[0])])
OATH=DW|0x04FF70;TIER=[1,5,9,14,19,25]
kMelee,kTank,kArch=new(),new(),new()
def mix(subs,kith):return [(l,SK|s) for l,s in zip(TIER,subs) for _ in(0,1)]+[(5,OATH)]*2+[(l,kith) for l in TIER]
lvln=lv(kMelee,'KithkinBanditMelee',[(1,KI|x) for x in(0x019D12,0x019D13,0x00FB05,0x019D0C)])
lvln+=lv(kTank,'KithkinBanditTank',[(1,KI|x) for x in(0x019D12,0x00FB0A,0x019D0C)])
lvln+=lv(kArch,'KithkinBanditArcher',[(1,KI|x) for x in(0x00AA03,0x019D0D)])
lvln+=lv(0x01E770,'LCharBanditMissile',mix([0x039D71,0x039D72,0x039D73,0x039D74,0x039D75,0x039D76],kArch))
lvln+=lv(0x039CFC,'LCharBanditMelee1H',mix([0x039D26,0x039D27,0x039D28,0x039D29,0x039D2A,0x039D2B],kMelee))
lvln+=lv(0x03DEC9,'LCharBanditMelee1HTank',mix([0x03DEB7,0x03DEBA,0x03DEBD,0x03DEC0,0x03DEC4,0x03DEC6],kTank))
lvln+=lv(0x03DECD,'LCharBanditMeleeAny',[(1,SK|0x039CFC)]*2+[(1,SK|0x03DEC8)]*2+[(5,OATH)]*2+[(1,kMelee)])
SONS=0x0  # filled below: Stormcloak list = Sons of Skyrim's entries plus the three Dawi soldiers
sons=[0x01716A,0x01716B,0x01716C,0x0770AF,0x0770B0,0x0770B1,0x017167,0x017168,0x017169]
lvln+=lv(int(open(os.path.join(R,'plugin','sons_list_id.txt')).read(),16),'LCharSoldierSons',[(1,SK|x) for x in sons+sons[:6]]+[(1,DW|x) for x in(0x04B02A,0x04B02D,0x04B02E)])
# dialogue
dial=b'';files=[];ntop=ninf=0
for sig,(cat,num,reset,secs) in T.items():
    tid=new();body=b'';prev=0;n=0
    for v in VOICES:
        L=[r for r in rows if r['ID'].startswith(v+'_') and r['When'] in secs]
        if sig=='HELO' and not L:L=[r for r in rows if r['ID'].startswith(v+'_') and r['When']=='Idle']  # bandit types have no greetings
        assert L,(sig,v)
        for j,r in enumerate(L):
            i=new();fl=0x02|(0x20 if j==len(L)-1 else 0)
            ct=struct.pack('<BBHfHHIIIIi',0,0,0,1.0,426,0,vt[v],0,0,0,-1);assert len(ct)==32
            body+=rec('INFO',i,[('ENAM',struct.pack('<HH',fl,reset)),('PNAM',struct.pack('<I',prev)),('CNAM',b'\0'),
              ('TRDT',bytes.fromhex('000000003200000000000000010000000000000001000000')),('NAM1',zs(r['Line'])),('NAM2',b'\0'),('NAM3',b'\0'),('CTDA',ct)])
            files.append((r['ID'],VOICES[v][0],f'{QEDID}__{i&0xFFF:08X}_1',sig));prev=i;n+=1
    dial+=rec('DIAL',tid,[('PNAM',struct.pack('<f',50.0)),('QNAM',struct.pack('<I',quest)),('DATA',struct.pack('<BBH',0,cat,num)),('SNAM',sig.encode()),('TIFC',struct.pack('<I',n))])+grp(struct.pack('<I',tid),7,body)
    ntop+=1;ninf+=n
qust=rec('QUST',quest,[('EDID',zs(QEDID)),('DNAM',bytes.fromhex('110046ff0000000000000000')),('NEXT',b''),('ANAM',struct.pack('<I',0))])
nrec=8+ntop+ninf+1+3+ntop if ONLY else 8+3+5+ntop+ninf+1+4+ntop
hdr=rec('TES4',0,[('HEDR',struct.pack('<fII',1.7,nrec,nid)),('CNAM',zs('Nymph Nerds')),('SNAM',zs("New voices and lines for the Kithkin of 'Kithkins (Halfling-Hobbit) creature mod' (Nexus 140009). "+("Load after Kithkins." if ONLY else "Load after Kithkins, Dawi NPC Encounters and Sons of Skyrim.")))]
  +[x for m in MASTERS for x in(('MAST',zs(m)),('DATA',bytes(8)))],0x200)
out=os.path.join(R,'release','Nymphs - Kithkin Voices'+(' (Kithkin only)' if ONLY else ''));os.makedirs(out+'/Seq',exist_ok=True)
open(os.path.join(out,ESP),'wb').write(hdr+grp(b'VTYP',0,vtyp)+(b'' if ONLY else grp(b'LVLN',0,lvln))+grp(b'DIAL',0,dial)+grp(b'QUST',0,qust))
open(out+'/Seq/'+ESP[:-4]+'.seq','wb').write(struct.pack('<I',quest))
sp=out+'/SKSE/Plugins/SkyPatcher/npc';os.makedirs(sp,exist_ok=True)
with open(sp+'/'+ESP[:-4]+'.ini','w',newline='\r\n') as f:
    f.write('; Gives each Kithkin its own voice type. No NPC records are edited.\n')
    for v,ids in NPCS.items():f.write(f'\n;{VOICES[v][0]}\nfilterByNpcs='+','.join(f'Kithkins.esp|0x{i:06X}' for i in ids)+f':voiceType={ESP}|{vt[v]&0xFFF:03X}\n')
with open(os.path.join(R,'script','voice_files.csv'),'w',newline='') as f:
    w=csv.writer(f);w.writerow(['LineID','VoiceType','VoiceFile','Topic']);w.writerows(files)
print('topics',ntop,'lines',ninf,'form ids used',nid-0x800,'NPCs',sum(map(len,NPCS.values())))
