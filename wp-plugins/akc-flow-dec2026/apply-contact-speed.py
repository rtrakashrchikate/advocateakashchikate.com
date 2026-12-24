import sys,json,re; sys.path[:0]=['../p39','../p18']
from slot import run
P='/home/user/advocateakashchikate.com/'; old=json.load(open('tpl.json')); c=old['page-contact.php'].replace('\r\n','\n'); 
a=c.index('<iframe'); b=c.index('</iframe>')+9
U='https://www.google.com/maps/embed?origin=mfe&amp;pb=!1m3!3m2!1m1!4s2771672946981232004!3m1!1sen!5m1!1sen'
A='width="100%" height="380" style="border:0;" allowfullscreen="" referrerpolicy="no-referrer-when-downgrade" title="Office location — Ekbote Complex, Shivajinagar, Pune"'
c=c[:a]+f'''<iframe id="akc-map" data-src="{U}" {A}></iframe>
      <noscript><iframe src="{U}" {A}></iframe></noscript>
      <script>
      /* Load the map only when the visitor scrolls near it: it slowed the whole page. */
      (function(){{var f=document.getElementById('akc-map');function go(){{if(f&&!f.src){{f.src=f.getAttribute('data-src');}}}}
      if('IntersectionObserver' in window){{var o=new IntersectionObserver(function(e){{if(e[0].isIntersecting){{o.disconnect();go();}}}},{{rootMargin:'300px'}});o.observe(document.getElementById('map'));}}else{{go();}}}})();
      </script>'''+c[b:]
n=c.count('color:var(--gray-400)'); c=c.replace('color:var(--gray-400)','color:var(--gray-600)'); print('grey',n)
m='<!-- MAP SECTION -->'; assert c.count(m)==1; c=c.replace(m,'<style>.contact-grid h5,.contact-item a[href*="maps.google"]{color:#7d5f12!important}</style>\n'+m)
s=old['single.php']; assert s.count('Learn More')==1; s=s.replace('Learn More','View This Service')
new={'page-contact.php':c,'single.php':s}
r=run(r"""$d=get_template_directory();$o=array();foreach($q['new'] as $f=>$c)token_get_all($c,TOKEN_PARSE);foreach($q['new'] as $f=>$c){$o[$f]=file_get_contents("$d/$f");}if($q['chk']!==$o)return array('err'=>'changed');foreach($q['new'] as $f=>$c)file_put_contents("$d/$f",$c);if(function_exists('opcache_reset'))opcache_reset();return $o;""",{'new':new,'chk':{k:old[k] for k in new}})
assert 'err' not in r,r; json.dump(r,open(P+'advocateakashchikate.com-audit/backups/a11y-24dec/files2.json','w'),ensure_ascii=False,indent=1); print('saved')
