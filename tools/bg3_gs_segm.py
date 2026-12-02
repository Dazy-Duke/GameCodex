import re,html
def segmente(d):
    """HTML-Beschreibung → Liste von Absätzen; jeder Absatz = (typ, [Sätze]) mit Platzhaltern ⟨L⟩ und ⟪…⟫."""
    links=[]
    def lk(m):
        links.append((m.group(1),html.unescape(re.sub(r'<[^>]+>','',m.group(2))))); return '⟨L⟩'
    d=re.sub(r'<a [^>]*?href="([^"]*)"[^>]*>(.*?)</a>',lk,d or '',flags=re.S)
    d=re.sub(r'<a [^>]*>(.*?)</a>',lambda m:(links.append(('',html.unescape(m.group(1)))) or '⟨L⟩'),d,flags=re.S)
    d=re.sub(r'<strong>(.*?)</strong>',lambda m:'⟪'+re.sub(r'<[^>]+>','',m.group(1))+'⟫',d,flags=re.S)
    d=re.sub(r'<(?:em|i)>(.*?)</(?:em|i)>',r'*\1*',d,flags=re.S)
    abs_=[]
    for m in re.finditer(r'<(p|li)[^>]*>(.*?)</\1>',d,flags=re.S):
        t=html.unescape(re.sub(r'<[^>]+>','',m.group(2))).strip()
        if not t: continue
        t=re.sub(r'\b(Lv|No|e\.g|i\.e|vs|approx|St|Mr|Mrs)\.\s',lambda x:x.group(1)+'. ',t)
        s=[x for x in re.split(r'(?<=[.!?])\s+',t) if x.strip()]
        abs_.append((m.group(1),s))
    if not abs_ and d.strip():
        t=html.unescape(re.sub(r'<[^>]+>','',d)).strip()
        if t: abs_.append(('p',[x for x in re.split(r'(?<=[.!?])\s+',t) if x.strip()]))
    return abs_,links
