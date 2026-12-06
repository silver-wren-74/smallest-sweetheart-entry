import json,re,glob
W=lambda s:re.findall(r"[^\W_]+",s)
N=lambda s:[w for w in W(s)if w!="I"and w[0].isupper()]
f=sorted(glob.glob("/input/*.in"))[0]
d=json.load(open(f,encoding="utf8"))
m={w.lower()for w in W(d["message"])if len(w)>2}
r=[]
for h in d["history"]:
 if h[:5]=="user:"and any(len(w)>2 and w.lower()in m for w in W(h[6:])):
  r+=[n for n in N(h[6:])if n not in r]
a="happy yay sad sorry tired rest anxious breathe angry vent excited thrilling lonely company bored game".split()
x="Oh "+d["name"]+", "+dict(zip(a[::2],a[1::2]))[d["mood"]]+(" "+" ".join(r)if r else"")+" here."
p=[h[11:]for h in d["history"]if h[:10]=="companion:"]
if p and[w.lower()for w in W(p[-1])]==[w.lower()for w in W(x)]:x+=" again"
open("/output/"+f.split("/")[-1][:-3]+".out","w",encoding="utf8").write(json.dumps({"reply":x,"remember":list(dict.fromkeys(N(d["message"])))})+"\n")
