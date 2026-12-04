import json,os,re
W=re.compile(r'[^\W_]+')
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'company','bored':'game'}
def w(s):return W.findall(s)
def n(s):return[x for x in w(s)if x[0].isupper()and x!='I']
e=os.environ.get
i=e('MAKEFUN_INPUT_DIR','/input');o=e('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(i):
 if f.endswith('.in'):
  c=json.load(open(os.path.join(i,f),encoding='utf-8'))
  m=c['message'];g={x.lower()for x in w(m)if len(x)>2};r=[]
  for h in c['history']:
   if h[:6]=='user: 'and g&{x.lower()for x in w(h[6:])if len(x)>2}:r+=n(h[6:])
  r=list(dict.fromkeys(r))
  p=f"{c['name']}, {M[c['mood']]}! always here"+(f", thinking of {' and '.join(r)}"if r else'')+'.'
  l=[x[11:]for x in c['history']if x[:11]=='companion: ']
  while l and[x.lower()for x in w(p)]==[x.lower()for x in w(l[-1])]:p=p[:-1]+' again.'
  open(os.path.join(o,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':p,'remember':list(dict.fromkeys(n(m)))})+'\n')
