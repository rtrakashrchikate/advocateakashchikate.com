import sys,json,os; sys.path[:0]=['../p18']
from fx import api,rep
from apply import B
G='<a href="/how-to-file-divorce-pune/">'
E=[('practice_area',2573,'<p>Where one spouse does not consent, divorce must be sought on one of th',f'<p>For the full steps, see {G}how to file for divorce in Pune</a>. Where one spouse does not consent, divorce must be sought on one of th'),
('posts',2606,'is usually quicker than a contested case, and',f'is usually quicker than a contested case (see {G}the divorce procedure in Pune</a>), and'),
('posts',2829,'has a mandatory cooling-off period, and contested matters can run for years.',f'usually has a six-month waiting period, which the court can waive in suitable cases, and contested matters can run for years. See {G}how a divorce is filed in Pune</a>.')]
for t,i,a,b in E:
    r=api(f'/wp-json/wp/v2/{t}/{i}?context=edit'); c=r['content']['raw']; n=rep(c,a,b)
    json.dump({'content':c},open(f'{B}/{i}.json','w'),ensure_ascii=False); api(f'/wp-json/wp/v2/{t}/{i}',{'content':n}); print(i,'ok',r['link'])
u=['how-to-file-divorce-pune/','jamanat-kitne-din-me-milti-hai-kharcha-documents-pune/','bombay-high-court-lawyer-pune/']
print(api('/wp-json/rankmath/v1/in/submitUrls',{'urls':'\n'.join('https://advocateakashchikate.com/'+x for x in u)}))
