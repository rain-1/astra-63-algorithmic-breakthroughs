"""Generate the standalone TeX source from the seven archived notes."""
import re, subprocess, os
from pathlib import Path
os.chdir(Path(__file__).parent)
chapters=[
 ('weighted-xor/proof.md','One output and an exact gate count'),
 ('galactic-law/law.md','A test for galactic coefficients'),
 ('reversible-frontier/proof.md','The cost of reversible checkpointing'),
 ('reversible-frontier/generalization.md','From chains to arbitrary memory'),
 ('reversible-frontier/explicit.md','When an algorithm must reread'),
 ('reversible-frontier/coded-frontier.md','Storing partial answers'),
 ('3sum-frontier/README.md','What the 3SUM bounds measure')]
tex=Path('opening.tex').read_text()
for i,(file,title) in enumerate(chapters,1):
    p=Path(file)
    src=p.read_text().split('\n',1)[1]
    src=re.sub(r'!\[.*?\]\(frontier.png\)',r'\\begin{center}\\includegraphics[width=\\linewidth]{3sum-frontier/frontier.png}\\end{center}',src)
    src=re.sub(r'\[([^\]]+)\]\((?!https?://)([^)]+)\)',r'\1',src)
    src=src.replace('·',' / ').replace('−','-').replace('≤',r'$\le$').replace('≥',r'$\ge$')
    src=re.sub(r'^## (?:\d+\. )?', '## ',src,flags=re.M)
    out=subprocess.check_output([os.environ.get('PANDOC','pandoc'),'-f','markdown+tex_math_dollars+raw_tex-smart','-t','latex','--wrap=none'],input=src,text=True)
    out=re.sub(r'\\label\{([^}]*)\}',lambda m:'\\label{ch%d-'%i+m[1]+'}',out)
    tex+=r'\topic{0%d}{%s}\label{start%d}'%(i,title,i)+'\n'+out+'\n'
Path('finite-IV.tex').write_text(tex+r'\end{document}'+'\n')
