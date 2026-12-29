"""Parse Erich's Packing Center pages (saved html) into CSV: n,value,value_text,author,date,raw.
Cells are paired in document order: labels "<n>.<br><img" and captions containing 'Trivial|Found by|Proved|...'."""
import re,sys,html,csv,os
VAL=re.compile(r'(\d*\.\d+|\d+)\s*\+?\s*$')
def clean(s):
    s=re.sub(r'(?i)<br\s*/?>','\n',s); s=re.sub(r'<[^>]+>',' ',s); s=html.unescape(s).replace('\xa0',' ')
    return '\n'.join(x for x in (re.sub(r'\s+',' ',l).strip() for l in s.split('\n')) if x)
def parse(path):
    t=open(path,'rb').read()
    try: t=t.decode('utf8')
    except UnicodeDecodeError: t=t.decode('latin1')
    # tokens in document order: labels "12." right before an image, and caption lines
    out=[]
    for tab in re.findall(r'(?is)<table.*?</table>',t):
        labs=[int(m.group(1)) for m in re.finditer(r'(?is)>\s*(\d+)\.\s*(?:</[^>]*>\s*)*(?:<br>)?\s*(?:<a[^>]*>)?\s*<img',tab)]
        cells=[clean(c) for c in re.split(r'(?i)<td[^>]*>|</tr>',re.sub(r'(?is)<img[^>]*>','',tab))]
        caps=[]
        for c in cells:
            c=re.sub(r'^\d+\.\s*\n?','',c)
            if re.search(r'=|Trivial|Found|Proved|Conjectur',c): caps.append(c)
        if labs and len(labs)==len(caps): out+=list(zip(labs,caps))
        elif labs: out+=[(n,'??PARSE '+' || '.join(caps)) for n in labs]
    rows=[]
    for n,c in out:
        first=c.split('\n')[0]
        m=VAL.search(first.rstrip('. '))
        val=m.group(1) if m else ''
        am=re.findall(r'(?:Found|Improved|Modified|Adapted) by ([^\n]*(?:\n(?!in )[^\n]*)*?)\s*\n?\s*in ((?:[A-Z][a-z]+ ?)*\d{4})',c)
        a='; '.join(x[0].replace('\n',' ') for x in am) or ('Trivial' if 'rivial' in c else '')
        d=am[-1][1] if am else ''
        rows.append((n,val,first,a,d,c.replace('\n',' | ')))
    return rows
if __name__=='__main__':
    src,dst=sys.argv[1:3]
    for f in sorted(os.listdir(src)):
        r=parse(os.path.join(src,f))
        with open(os.path.join(dst,f[:-5]+'.csv'),'w',newline='') as g:
            w=csv.writer(g); w.writerow('n value value_text author date raw'.split()); w.writerows(r)
        ns=[x[0] for x in r]; A=set(p for x in r if x[3] and x[3]!='Trivial' for p in x[3].split('; '))
        gaps=[i for i in range(1,max(ns or [0])+1) if i not in ns]
        ds=[x[4] for x in r if x[4]]; old=sum(1 for d in ds if '2026' not in d)
        print(f"{f[:-5]:10} rows {len(r):3} maxn {max(ns or [0]):3} gaps {gaps[:12]} noval {sum(1 for x in r if not x[1])} parse? {sum('??PARSE' in x[5] for x in r)} pre2026 {old} authors {len(A)}")
