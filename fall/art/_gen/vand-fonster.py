# Speglar kupéns insida i ruta 3, 5 och 7 så att säng och lampa ligger rätt mot foto-hytt4 (där ser man inifrån).
# Körs en gång efter scener-rutor.mjs. Tidkoden ligger som eget lager och rörs inte.
import re
B={3:(69,334,80,275),5:(74,340,79,275),7:(80,346,78,273)}
for i,(x0,x1,y0,y1) in B.items():
    p=f'fall/art/ruta-{i}.html'; s=open(p).read()
    if 'id="inre"' in s: continue
    m=re.search(r'<image (href="data:image/webp;base64,[^"]+") width="420" height="360"/>',s)
    r=20
    clip=f'<clipPath id="inre"><path d="M{x0+r} {y0}H{x1-r}Q{x1} {y0} {x1} {y0+r}V{y1}H{x0}V{y0+r}Q{x0} {y0} {x0+r} {y0}Z"/></clipPath>'
    ny=f'<defs>{clip}<image id="bas" {m.group(1)} width="420" height="360"/></defs><use href="#bas"/><g clip-path="url(#inre)"><use href="#bas" transform="translate({x0+x1} 0) scale(-1 1)"/></g>'
    open(p,'w').write(s[:m.start()]+ny+s[m.end():])
