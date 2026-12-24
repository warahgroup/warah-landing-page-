"""Builds ../index.html from page.html. Text is written once as [[key|English|Tamil]]."""
import re,json,pathlib
here=pathlib.Path(__file__).parent;s=(here/'page.html').read_text();ta={}
def f(m):
    k,e,t=m.groups()
    if t:
        assert k not in ta,k
        ta[k]=t
    return f' data-t="{k}">{e}'
s=re.sub(r'>\[\[(\w+)\|([^|\]]*)\|([^|\]]*)\]\]',f,s);assert '[[' not in re.sub(r'<script.*?</script>','',s,flags=re.S)
s=s.replace('/*TA*/',json.dumps(ta,ensure_ascii=False,indent=0)).replace('HOTSCRIPT',(here/'restore.html').read_text())
(here.parent/'index.html').write_text(s);print(len(ta),'texts')
