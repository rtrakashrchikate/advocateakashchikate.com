import sys,json,re,os; sys.path.insert(0,'../p18')
from fx import api, P
BK='/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/v24-bhc-keywords/internal-links'
os.makedirs(BK,exist_ok=True)
SH='/criminal-lawyer/criminal-lawyer-shivajinagar-pune/'; PC='/criminal-lawyer/criminal-lawyer-pimpri-chinchwad/'; CD='/practice-areas/criminal-defence/'
def en(x,a): return f'<strong>Facing this in Pune?</strong> See <a href="{CD}">criminal lawyer in Pune</a> and <a href="{x}">{a}</a>. The office is in <a href="{SH}">Shivajinagar, Pune</a>, and <a href="{PC}">Pimpri-Chinchwad</a> cases are handled too.'
def hi(x,a): return f'<strong>पुणे में ऐसे मामले के लिए वकील चाहिए?</strong> देखें: <a href="{CD}">पुणे में क्रिमिनल वकील</a> और <a href="{x}">{a}</a>। ऑफिस <a href="{SH}">शिवाजीनगर, पुणे</a> में है; <a href="{PC}">पिंपरी-चिंचवड</a> के मामले भी देखे जाते हैं।'
def mr(x,a): return f'<strong>पुण्यात अशा प्रकरणासाठी वकील हवा आहे?</strong> पहा: <a href="{CD}">पुण्यातील फौजदारी वकील</a> आणि <a href="{x}">{a}</a>. कार्यालय <a href="{SH}">शिवाजीनगर, पुणे</a> येथे आहे; <a href="{PC}">पिंपरी-चिंचवड</a> येथील प्रकरणेही हाताळली जातात.'
M={3082:en('/practice-areas/anticipatory-bail/','anticipatory bail'),
2598:en('/practice-areas/eow-financial-crimes-defence/','EOW and MPID Act defence'),
2918:en('/practice-areas/discharge-application/','discharge application'),
3068:en('/practice-areas/bail-application/','bail application in Pune'),
2920:en('/practice-areas/discharge-application/','discharge application'),
3054:en('/practice-areas/anticipatory-bail/','anticipatory bail'),
3055:en('/practice-areas/fir-quashing/','FIR quashing'),
2914:en('/practice-areas/police-notice-section-35-bnss/','reply to a Section 35 BNSS notice'),
2923:hi('/practice-areas/bail-application/','जमानत अर्जी'),
2919:hi('/practice-areas/bail-application/','जमानत अर्जी'),
3325:hi('/practice-areas/bail-application/','जमानत अर्जी'),
3334:hi('/practice-areas/eow-financial-crimes-defence/','धोखाधड़ी और EOW मामले'),
2984:hi('/practice-areas/anticipatory-bail/','अग्रिम जमानत'),
2921:mr('/practice-areas/bail-application/','जामीन अर्ज'),
2939:mr('/practice-areas/cyber-it-law/','सायबर गुन्हे'),
2933:mr('/practice-areas/ndps-drug-offence-defence/','NDPS प्रकरणे'),
2938:mr('/practice-areas/pocso-defence/','POCSO प्रकरणे'),
2930:mr('/practice-areas/498a-domestic-violence-defence/','498A प्रकरणे')}
FAQ=re.compile(r'<h2[^>]*>[^<]*(Frequently [Aa]sked [Qq]uestions|अक्सर पूछे जाने वाले सवाल|वारंवार विचारले जाणारे प्रश्न)[^<]*</h2>')
for i,txt in M.items():
    d=api(f'/wp-json/wp/v2/posts/{i}?context=edit'); r=d['content']['raw']
    json.dump(d,open(f'{BK}/posts-{i}-before.json','w'),ensure_ascii=False)
    if CD in r: print(i,'skip, already linked'); continue
    ms=list(FAQ.finditer(r)); assert len(ms)==1,(i,len(ms))
    pos=ms[0].start()
    k=r.rfind('<!-- wp:heading',0,pos)
    if k!=-1 and pos-k<80: new=r[:k]+P(txt)+'\n\n'+r[k:]
    else: new=r[:pos]+'<p>'+txt+'</p>\n'+r[pos:]
    api(f'/wp-json/wp/v2/posts/{i}',dict(content=new))
    g=api(f'/wp-json/wp/v2/posts/{i}?context=edit'); assert g['content']['raw']==new
    print(i,'ok',d['slug'][:40],'block' if (k!=-1 and pos-k<80) else 'inline')
