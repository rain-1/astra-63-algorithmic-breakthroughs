from pypdf import PdfReader, PdfWriter
from pathlib import Path
out=PdfWriter()
for filename,title in [('I/finite-costs.pdf','I   The finite cost of a better exponent'),('II/finite-II.pdf','II   When does a better exponent cost more?'),('III/finite-III.pdf','III   What one more multiplication buys')]:
    out.append(filename,outline_item=title)
out.add_metadata({'/Title':'The price of a gate  |  Collected research notes, I–III'})
out.write('the-price-of-a-gate.pdf')
r=PdfReader('the-price-of-a-gate.pdf')
assert len(r.pages)==27
print(len(r.pages),[i.title for i in r.outline if not isinstance(i,list)])
