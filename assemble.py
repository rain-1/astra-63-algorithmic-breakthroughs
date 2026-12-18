from pypdf import PdfReader,PdfWriter
from pypdf.generic import NameObject,NumberObject,ArrayObject
from pathlib import Path
import os
os.chdir(Path(__file__).parent)
out=PdfWriter()
parts=[('I/finite-costs.pdf','I   The finite cost of a better exponent'),('II/finite-II.pdf','II   When does a better exponent cost more?'),('III/finite-III.pdf','III   What one more multiplication buys'),('IV/finite-IV.pdf','IV   How fast can the coefficient grow?')]
expected=[]
links=[]
for filename,title in parts:
    src=PdfReader(filename)
    offset=len(out.pages)
    out.append(src,import_outline=False)
    parent=out.add_outline_item(title,offset)
    expected.append((title,offset))
    for d in src.outline:
        if isinstance(d,list):continue
        target=offset+src.get_destination_page_number(d)
        out.add_outline_item(d.title,target,parent=parent)
        expected.append((d.title,target))
    for j,page in enumerate(src.pages):
        for idx,ann in enumerate(page.get('/Annots',[])):
            a=ann.get_object().get('/A')
            if a and a.get('/S')=='/GoTo' and isinstance(a['/D'],str):
                dst=src.named_destinations[a['/D']]
                target=offset+src.get_destination_page_number(dst)
                action=out.pages[offset+j]['/Annots'][idx].get_object()['/A']
                action[NameObject('/D')]=ArrayObject([out.pages[target].indirect_reference,NameObject('/Fit')])
                links.append((offset+j,idx,target))
out.add_metadata({'/Title':'The price of a gate  |  Collected research notes, I–IV'})
out.write('the-price-of-a-gate.pdf')
r=PdfReader('the-price-of-a-gate.pdf')
assert len(r.pages)==52
def walk(items):
    for d in items:
        if isinstance(d,list):yield from walk(d)
        else: yield d.title,r.get_destination_page_number(d)
assert list(walk(r.outline))==expected
for pg,i,t in links:
    assert r.pages[pg]['/Annots'][i].get_object()['/A']['/D'][0].idnum==r.pages[t].indirect_reference.idnum
assert [t+1 for pg,i,t in links if pg==27]==[29,33,35,38,42,46,50]
print(len(r.pages),'pages,',len(expected),'outline entries,',len(links),'internal destinations verified')
