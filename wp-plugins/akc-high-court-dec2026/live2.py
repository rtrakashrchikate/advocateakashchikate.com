import sys,re; sys.path[:0]=['../p18']; from fx import api
c=api('/wp-json/wp/v2/pages/2814?context=edit')['content']['raw']
m=re.search(r'<!-- akc-hc-index -->.*?<!-- /akc-hc-index -->',c,re.S)
rows=re.findall(r'<tr><td>(.*?)</td><td><a href="(.*?)">(.*?)</a></td></tr>',m[0]); assert len(rows)==10
d='<!-- akc-hc-index -->\n<h2>Bombay High Court matters: find your page</h2>\n<ul style="list-style:none;margin:0 0 28px;padding:0;border-top:2px solid #C9A227;">\n'+'\n'.join(f'<li style="margin:0;padding:12px 2px;border-bottom:1px solid #d9dee8;line-height:1.5;">{a}<br><a href="{u}" style="font-weight:600;">{t}</a></li>' for a,u,t in rows)+'\n</ul>\n<!-- /akc-hc-index -->'
r=api('/wp-json/wp/v2/pages/2814',dict(content=c[:m.start()]+d+c[m.end():])); print(r['status'])
