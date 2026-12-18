"""Optional. Pass the pinned repository root, which contains Submission/."""
import json,re, pathlib,hashlib,sys
root=pathlib.Path(sys.argv[1])/'Submission'
files=['Joint/FinalParams','Joint/FinalSchedule','Joint/Final','Paint/Parameters','Phase/Typical','Phase/Trial','Phase/Bills','Offset/FinishLift','Boost/LiftCore','Boost/CompTime']
data={f:(root/(f+'.lean')).read_text() for f in files}
s=data['Joint/FinalParams']
a,c,d,o,p,y=map(int,re.findall(r'\d{15,}',s[s.index('theorem potential_bits'):s.index('theorem potential_lt')]))
E=int(re.search(r'def meter .*?\^(\d{20,})',data['Joint/FinalSchedule'])[1])
u,v=map(int,re.findall(r'\d{15,}',next(l for l in data['Joint/Final'].splitlines() if 'a < ((' in l)))
print(json.dumps(dict(commit='ed5aa45c3e3636a1e04d7ddba72863fae1351e86',D=d+1,E=E,color=c,position=p,other=o,old_r=a,record_num=u,record_den=v,sha256={k:hashlib.sha256(t.encode()).hexdigest() for k,t in data.items()}),indent=2))
