import json,re,sys,os
from bs4 import BeautifulSoup
SRC=sys.argv[1]; OUT=sys.argv[2]
def soup(p): return BeautifulSoup(open(os.path.join(SRC,'pages',p),encoding='utf-8',errors='replace').read(),'html.parser')
def files(p):
    h=open(os.path.join(SRC,'pages',p),encoding='utf-8',errors='replace').read()
    d={}
    for m in re.finditer(r'var\s+sound(\d+)([fm]?)\s*=\s*createsoundbite\(\s*["\']([^"\']+)["\']',h):
        d.setdefault(m.group(1),{})[m.group(2) or 'x']=os.path.basename(m.group(3))
    return d
def T(e):
    t=re.sub(r'\s+',' ',e.get_text(' ')).strip()
    t=re.sub(r'\s+([,.;:)!?])',r'\1',t);t=re.sub(r'\(\s+',r'(',t)
    return t
def num(a):
    m=re.search(r'playThis\((\d+)\)',a.get('href',''));return m.group(1) if m else None
order=['alpha','beta','gamma','delta','epsilon','zeta','eta','theta','iota','kappa','lambda','mu','nu','xi','omicron','pi','rho','sigma','tau','upsilon','phi','chi','psi','omega']
guide=[]
for name in order+['breathings']:
    p=name+'U.html';s=soup(p);F=files(p)
    rows=[];seen=set()
    for tr in s.find_all('tr'):
        anchors=[a for a in tr.find_all('a') if num(a)]
        if not anchors: continue
        if tr.find('tr'): continue  # skip outer rows
        cells=[T(td) for td in tr.find_all('td',recursive=False)]
        clips=[]
        for a in anchors:
            n=num(a);lab=T(a)
            ex=[c for c in clips if c['n']==n]
            if ex:
                if lab and ex[0]['old']: ex[0].update(label=lab,old=False)
                continue
            clips.append({'n':n,'label':lab or 'Classical Attic','old':not lab,'f':F.get(n,{}).get('f'),'m':F.get(n,{}).get('m')})
        key=tuple(cells)
        if key in seen: continue
        seen.add(key);rows.append({'cells':[c for c in cells if c],'clips':clips})
    notes=[T(n) for n in s.select('p.note')]
    guide.append({'id':name,'rows':rows,'notes':notes})
# consonants
s=soup('consonantsU.html');F=files('consonantsU.html');cons=[]
for a in s.find_all('a'):
    n=num(a)
    if not n:continue
    img=a.find('img');cons.append({'label':T(a) or 'Old Attic '+(img.get('alt','').replace('inscription','').strip() if img else ''),'f':F[n].get('f'),'m':F[n].get('m')})
vow=files('vowelsU.html')
practice=[]
for u in range(3,9):
    p=f'practiceUnit{u}.html';s=soup(p);F=files(p);words=[]
    for a in s.find_all('a'):
        n=num(a)
        if not n:continue
        w=T(a);cell=a.find_parent('td');g=T(cell) if cell else ''
        g=g[len(w):].strip() if g.startswith(w) else g.replace(w,'',1).strip()
        words.append({'n':int(n),'w':w,'g':g,'f':F[n].get('f'),'m':F[n].get('m')})
    words.sort(key=lambda x:x['n'])
    practice.append({'unit':u,'words':words})
s=soup('pronunc_practice.html');pnote=' '.join(T(p) for p in s.find_all('p') if len(T(p))>120)
s=soup('pronunc_guide.html');gnote=' '.join(T(p) for p in s.find_all('p') if len(T(p))>120)
json.dump({'guide':guide,'consonants':cons,'vowels':vow,'practice':practice,'practiceNote':pnote,'guideNote':gnote},open(OUT,'w'),ensure_ascii=False,indent=0)
# report
used=set()
def add(o):
    for k in ('f','m'):
        if o.get(k): used.add(o[k])
for g in guide:
    for r in g['rows']:
        for c in r['clips']: add(c)
for c in cons: add(c)
for v in vow.values(): add(v)
for u in practice:
    for w in u['words']: add(w)
have=set(os.listdir(os.path.join(SRC,'audio')))
print('clips used',len(used),'missing',sorted(used-have)[:10],'unused',len(have-used))
print('practice words',sum(len(u['words']) for u in practice))
print('vowels',json.dumps(vow)[:500])
for g in guide[:3]+[guide[7]]:
    print(g['id'],json.dumps(g,ensure_ascii=False)[:900])
print('PNOTE',pnote[:1200]);print('GNOTE',gnote[:1500])
