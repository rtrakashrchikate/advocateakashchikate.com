import json,re,subprocess,html,random,sys
from concurrent.futures import ThreadPoolExecutor
sys.path[:0]=['.']; from fixes import F
A={x[1]:x for x in json.load(open('all.json'))}
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
bad=r'8\+ years|८\+|161 BNSS|352 BNSS|S\.77 BNS|Section 77 BNS|292 BNS|498A BNS|४९८अ BNS|65B IT Act|vast majority|Enrolled at the Bombay|336-338|10\.85|3 working days|right to remain silent|a cognisable offence punishable'
def g(u): return subprocess.run(['curl','-s','-L','-m','40','-A',UA,'-w','\n@@%{http_code}',u],capture_output=True,text=True).stdout
def f(i):
    h=g(A[i][2]+'?v=%d'%random.randrange(10**8)); t=html.unescape(re.sub('<[^>]+>',' ',h)); new=[re.sub('<[^>]+>','',(x[2] if x[0]=='RE' else x[1]))[:25] for x in F[i]]
    n=re.sub(r'\s+',' ',t); return i,h[-3:],len(re.findall('<h1',h)),re.findall(bad,h),sum(1 for w in new if w and re.sub(r'\s+',' ',html.unescape(w)).strip() in n),len([w for w in new if w])
with ThreadPoolExecutor(6) as ex:
    for r in ex.map(f,F): print(*r)
x=g('https://advocateakashchikate.com/llms.txt'); print('llms',x[-3:],re.findall(bad,x))
