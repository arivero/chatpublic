#!/usr/bin/env python3
"""Build standalone lecture pages and A4 notes from the two adjacent Markdown files."""
import json,re,subprocess,sys,os,html,shutil
from pathlib import Path
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
OUT=Path(os.environ.get("WINDING_OUTPUT","public")).resolve()
TMP=ROOT/".build"
IMG=ROOT/"figures"
for x in [OUT,TMP,IMG]: x.mkdir(exist_ok=True,parents=True)
BASE="https://lxbifi11.bifi.unizar.es/online/winding/"
SITE="https://lxbifi11.bifi.unizar.es"
NOTES="https://github.com/arivero/chatpublic/tree/main/discussions/2026-12-14-connes-tensor-geometry"
FOLDER=["04-arithmetic","05-connes"]
TITLES=["Winding and the cost of refinement","Tensor geometry and supersymmetric kinks"]
DECK=["An orbit, a finite clock and a fermion sea give three answers to the question of what it means to divide a motion.","Follow a pair of amplitudes through tensor products, arithmetic reduction and an interacting field theory."]
EDITION="https://github.com/arivero/chatpublic/releases/tag/winding-lectures-2026-12-29"
DEF={
'orbit':'The orbit at radial to azimuthal frequency ratio 4 to 5. The final radial period is orange. Four periods complete five turns.',
'clock':'Six states with a phase of one sixth of a turn per step. The dashed closing edge works because six steps give a whole turn.',
'lattice':'The dark dots represent the intersection for index six. The mode (12,18) sits at its second column and third row above the origin.',
'sea':'Six occupied levels cross the boundary. Their half-integer energies sum to 18 times the level spacing.',
'kink':'At λ = 0.1 both modes are plotted at unit peak. Decreasing λ moves the endpoints apart. The unscaled reciprocal grows at both ends.',
'exchange':'Without an intermediate measurement the first device returns the input and the second switches it. With measurement both give equal odds.',
'parity':'Reordering the levels by parity turns the checkerboard of odd gaps into two disjoint rectangular blocks. Numbers are signed integer gaps before reduction.',
'exterior':'In characteristic two the first positive degrees with nonzero coefficients are four for index 12 and two for index 18.',
'transfer':'Doubling six sheets lifts Fourier label one to label two. Each original phase occurs on two sheets six positions apart.',
'orientations':'At equal weights the ellipse of the uniform sector collapses to a line through zero. The operator on the half-line loses its Fredholm index.'}
def run(cmd,**kw):
 return subprocess.run(cmd,check=True,stdout=subprocess.PIPE,text=True,**kw).stdout
def esc(s):
 return html.escape(s,quote=True)
data=json.loads(run(['node','-e',"process.stdout.write(JSON.stringify(require('./diagrams.js')))"]))
for name in ['diagrams.js','winding.css','present.css','present.js']: shutil.copyfile(ROOT/name,OUT/name)
for name,fig in data.items():
 svg=IMG/(name+'.svg')
 if not svg.exists() or svg.read_text()!=fig['svg']:
  svg.write_text(fig['svg'])
 if '--html-only' in sys.argv: continue
 pdf=TMP/(name+'.pdf')
 if not pdf.exists() or pdf.stat().st_mtime<svg.stat().st_mtime:
  run(['inkscape',str(svg),'--export-filename='+str(pdf),'--export-text-to-path'])
def head(title,description,url,sub=True):
 rel='../' if sub else './'
 return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · Alejandro Rivero</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}"><meta property="og:type" content="article">
<link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="{rel}winding.css">
<script defer src="{rel}diagrams.js"></script>
</head><body>
<a class="skip-link" href="#content">Skip to content</a>
<nav class="up" aria-label="Site navigation"><ul>
<li class="up"><a href="{SITE}/">Alejandro Rivero</a></li>
<li><a href="{SITE}/online/">A life online</a></li>
<li><a href="{SITE}/ai-research/#winding-and-action">Research</a></li>
<li class="here"><a {'href="../index.html"' if sub else 'aria-current="page" href="#content"'}>Winding and arithmetic</a></li></ul></nav>
"""
def foot():
 return f"""<footer><p>AI-assisted lecture notes · 29 December 2026</p>
<p>Prepared with Codex from the <a href="{NOTES}">Connes and arithmetic tensor geometry discussions</a>. The mathematical arguments have been checked analytically. There has been no independent human review.</p>
<p><a href="{NOTES}/lectures">GitHub edition and sources</a> · <a href="{EDITION}">Dated edition</a> · <a href="{SITE}/online/">A life online</a> · <a href="#content">Back to top ↑</a></p></footer>
</body></html>"""
def pandoc(s,target):
 return run(['pandoc','-f','markdown+tex_math_dollars+raw_tex+smart','-t',target,'--wrap=none','--fail-if-warnings']+(['--mathml','--section-divs'] if target=='html5' else []),input=s)
def ts(s):
 return s.replace('λ',r'$\lambda$').replace('Δ',r'$\Delta$').replace('&',r'\&').replace('%',r'\%')
def make(i):
 folder=OUT/FOLDER[i]
 folder.mkdir(exist_ok=True)
 n=4+i; num=f'0{n}'
 url=BASE+FOLDER[i]+'/'
 md=Path('lecture-'+num+'.md').read_text()
 h1,raw=md.split('\n',1)
 assert h1=='# '+TITLES[i],h1
 order=[]
 def figkey(m):
  name=m[1]
  assert name in data,name
  order.append(name)
  return 'WINDINGFIG'+name+'END'
 raw=re.sub(r'!\[[^]]+\]\(figures/([a-z]+)\.svg\)',figkey,raw)
 assert len(order)==len(set(order))==5,order
 source=pandoc(raw,'html5')
 page=BeautifulSoup(source,'html.parser')
 anchors=[]
 for s in page.select('section.level2'):
  heading=s.find('h2')
  title=heading.get_text(strip=True)
  anchors.append((s['id'],title))
  label=page.new_tag('span',attrs={'class':'number','aria-hidden':'true'})
  label.string=f'{n}.{len(anchors)}'
  heading.insert(0,label)
 for s in page.select('section.level3'):
  if s.h3.get_text().startswith('Check '):
   s['class'].append('exercise')
   for box in s.select('section.level4'):
    if box.h4.get_text(strip=True)!='Solution': continue
    box.name='details'
    box['class']=['solution']
    box.h4.name='summary'
    box.summary.string='Worked solution'
 for math in page.select('math[display="block"]'):
  if math.parent.name=='p': math.parent['class']=['equation']
 toc=''.join(f'<li><a href="#{a}">{esc(t)}</a></li>' for a,t in anchors)
 title=TITLES[i]; other=1-i
 content=str(page)
 for j,name in enumerate(order,1):
  rawtag='<p>WINDINGFIG'+name+'END</p>'
  assert rawtag in content,name
  snippet=data[name]['html'].replace('class="fn"></span>',f'class="fn">Fig. {n}.{j}</span>')
  content=content.replace(rawtag,snippet)
 (folder/'index.html').write_text(head(title,DECK[i],url)+f"""
<main id="content" class="archive lesson">
<header class="lead">
<div class="eyebrow"><span>Lecture {num}</span><span>Mathematical physics</span></div>
<h1>{title}</h1>
<p class="subtitle">{DECK[i]}</p>
<div class="lineup"><a class="pdf" href="lecture.pdf">Notes PDF ↓</a> <a class="pdf" href="slides.html">Present slides →</a> <a class="pdf" href="slides.pdf">Slides PDF ↓</a><span>5 interactive figures</span><span>3 solved problems</span></div>
</header>
<div class="book">
<aside><nav aria-label="In this lecture"><h2>In this lecture</h2><ol>{toc}</ol><p class="sibling"><a href="../{FOLDER[other]}/index.html">Lecture 0{4+other} · {TITLES[other]} →</a></p></nav></aside>
<div class="reading">
{content}
<nav class="next" aria-label="Lecture links"><a href="../index.html">← Both lectures</a><a href="../{FOLDER[other]}/index.html">Lecture 0{4+other} →</a></nav>
</div></div></main>"""+foot())
 from slides import write_deck
 write_deck(i,folder,head,esc,pandoc,data,title,url)
 if '--html-only' in sys.argv:return
 body=pandoc(raw,'latex').replace(r'\subsubsection{',r'\groupsub{').replace(r'\subsection{',r'\section{').replace(r'\paragraph{',r'\subsubsection{').replace(r'\groupsub{',r'\subsection{')
 for j,name in enumerate(order,1):
  body=body.replace('WINDINGFIG'+name+'END','\\plate{'+str(n)+'.'+str(j)+'}{'+ts(data[name]['title'])+'}{'+name+'.pdf}{'+ts(DEF[name])+'}')
 body=re.sub(r'(\\hypertarget\{[^{}]*\}\{%[\s\n]*)?(\\(?:sub)*section\{)',lambda m:r'\Needspace{'+('6' if m[2]==r'\section{' else '4')+r'\baselineskip}'+'\n'+m[0],body)
 letter=Path('layout.tex').read_text()
 for key,val in {'TITLE':title,'NUM':num,'URL':url,'L':str(n),'BODY':body,'NOTES':NOTES}.items(): letter=letter.replace('@@'+key+'@@',val)
 base='lecture-'+num
 (TMP/(base+'.tex')).write_text(letter)
 for k in range(2):
  with (TMP/(base+'-build.txt')).open('w') as f:
   subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-file-line-error',base+'.tex'],cwd=TMP,stdout=f,stderr=subprocess.STDOUT,check=True)
 shutil.copyfile(TMP/(base+'.pdf'),folder/'lecture.pdf')
def cover():
 from math import pi,cos,sin
 def p(x,y,a=1):
  R=2.06+a*cos(y)
  X,Y,Z=R*cos(x),R*sin(x),a*sin(y)
  return (254+77*X,164+77*(.53*Y-.848*Z),.848*Y+.53*Z)
 def pts(l):
  return " ".join(f"{x:.1f},{y:.1f}" for x,y,z in l)
 marks=[]
 for i in range(60):
  for j in range(24):
   corners=[p((i+k)*pi/30,(j+l)*pi/12) for k,l in [(0,0),(1,0),(1,1),(0,1)]]
   co=.848*sin((i+.5)*pi/30)*cos((j+.5)*pi/12)+.53*sin((j+.5)*pi/12)
   tone=max(0,min(1,(co+1)*.5))
   col='rgb('+','.join(str(round(x+(y-x)*tone)) for x,y in [(107,224),(163,238),(162,229)])+')'
   marks.append((sum(c[-1] for c in corners)/4,'<polygon points="'+pts(corners)+'" fill="'+col+'" stroke="#338278" stroke-width=".58"/>'))
 for i in range(410):
  t0=i*2*pi/410; t1=(i+1)*2*pi/410; points=[p(2*t,3*t-.1,1.035) for t in (t0,t1)]
  marks.append((sum(c[-1] for c in points)/2+.14,'<polyline points="'+pts(points)+'" fill="none" stroke="#ab3518" stroke-linecap="round" stroke-width="4.3"/>'))
 code='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 510 330" width="510" height="330" role="img"><title>A curve with two longitudinal and three meridional turns</title>'+''.join(c for _,c in sorted(marks))+'</svg>'
 (OUT/'torus.svg').write_text(code)
def landing():
 cover()
 thead=head("Winding and arithmetic","Two lectures on noncommutative tori, arithmetic tensor geometry, fermion charge and sine-Gordon kinks.",BASE,False)
 intro=f"""
<main id="content" class="archive portico">
<header class="banner">
<div>
<div class="eyebrow"><span>Mathematical physics</span><span>Lectures 04–05</span></div>
<h1>Winding and arithmetic</h1>
<p class="subtitle">A curve winds twelve times around a torus in one direction and eighteen times in the other. What can measure the six repetitions of its primitive circuit?</p>
</div>
<figure class="cover"><img src="torus.svg" alt="The (2,3) curve on a torus, shown once in red."><figcaption>The primitive circuit winds twice around the ring and three times around the tube. Six traversals trace the same curve.</figcaption></figure>
</header>
<section class="chapter"><div class="tag">Lecture 04</div>
<div><h2><a href="04-arithmetic/index.html">{TITLES[0]}</a></h2>
<p>Start with a precessing orbit and a six-state clock. Pass to the rotation algebra, count levels in a filled sea and find the phase that makes a forbidden root as accurate as possible at a given cost.</p>
<p><a href="04-arithmetic/index.html">Read Lecture 4 →</a> &nbsp; · &nbsp; <a href="04-arithmetic/slides.html">Present 13 slides →</a></p></div>
<div class="downloads"><a class="pdf" href="04-arithmetic/lecture.pdf">Notes PDF ↓</a><a class="pdf" href="04-arithmetic/slides.pdf">Slides PDF ↓</a></div></section>
<section class="chapter"><div class="tag">Lecture 05</div>
<div><h2><a href="05-connes/index.html">{TITLES[1]}</a></h2>
<p>Run the same two-channel experiment twice. A single sign will lead us to tensor geometry, arithmetic at one prime and a change of basis that turns a normalized kink operator into a shift.</p>
<p><a href="05-connes/index.html">Read Lecture 5 →</a> &nbsp; · &nbsp; <a href="05-connes/slides.html">Present 16 slides →</a></p></div>
<div class="downloads"><a class="pdf" href="05-connes/lecture.pdf">Notes PDF ↓</a><a class="pdf" href="05-connes/slides.pdf">Slides PDF ↓</a></div></section>
<section class="guide"><h2>Reading the pair</h2>
<p>These lectures form a self-contained pair for readers familiar with linear algebra, Fourier series and undergraduate mechanics. Each includes five interactive figures and three problems with worked solutions. The printable editions include the diagrams and all solutions.</p>
<p>For a presentation, use the left and right arrow keys or the slide menu. The sliders and selectors work inside the slides. Home and End take you to the first and last slides.</p>
<p>For the derivations behind the lectures, see <a href="{SITE}/ai-research/#winding-and-action">Winding and action</a> and <a href="{SITE}/ai-research/#winding-and-kinks">When does winding count kinks?</a></p></section>
</main>"""
 (OUT/'index.html').write_text(thead+intro+foot())
landing()
for idx in range(2):
 if '--only-4' in sys.argv and idx!=0 or '--only-5' in sys.argv and idx!=1:continue
 make(idx)
print('Lecture pages built in',OUT)
