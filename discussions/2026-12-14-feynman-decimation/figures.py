"""Redraw the embedded geometry in Feynman_decimation.tex with ReportLab.
All labels are native TeX. Run from the source directory with Python 3.
"""
import io, re, pathlib
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
teal,ink,muted,light,rust,pale=[HexColor('#'+c) for c in ('006C68','183348','4F6574','BCD4D6','A74324','F0F6F5')]
def new():
    c=Canvas(io.BytesIO(),pagesize=(458,100))
    c.setLineCap(1)
    c.setLineJoin(1)
    return c
def pen(c,color,n=1):
    c.setStrokeColor(color)
    c.setLineWidth(n)
def dot(c,x,y,color,r=3):
    c.setFillColor(color)
    c.circle(x,y,r,stroke=0,fill=1)
def line(c,p,q):
    c.line(*p,*q)
def arrow(c,x,y,w,color):
    pen(c,color,1.25)
    c.line(x,y,x+w,y)
    dx=4 if w>0 else -4
    for dy in [-2.4,2.4]:c.line(x+w,y,x+w-dx,y+dy)
def decimation():
    c=new()
    for x0,jump in [(10,1),(268,2)]:
        pts=[(x0+45*j,v) for j,v in enumerate([20,62,40,16,56])]
        pen(c,light,.6)
        c.line(x0,7,x0+182,7)
        for x,y in pts[::jump]:c.line(x,7,x,y)
        pen(c,teal,1.6)
        for j in range(0,4,jump):line(c,pts[j],pts[j+jump])
        for j in range(0,5,jump):dot(c,*pts[j],rust if j%2 else ink,3)
    arrow(c,206,35,46,muted)
    return c
def staircase():
    c=new()
    intervals=[(0.,1.)]
    pen(c,light,.6)
    for n in range(6):
        x0=24; y=83-14*n
        c.line(x0,y,x0+171,y)
        pen(c,teal,3.8)
        c.setLineCap(0)
        for a,b in intervals:c.line(x0+171*a,y,x0+171*b,y)
        length=2**(-n-1)/(n+2)
        intervals=[q for a,b in intervals for q in [(a,a+length),(b-length,b)]]
        pen(c,light,.6)
    x0=247; w=204; y0=12; h=71
    for frac in [0,.5,1.]:c.line(x0,y0+h*frac,x0+w,y0+h*frac)
    c.line(x0,y0,x0,y0+h)
    pen(c,teal,1.5)
    p=c.beginPath()
    p.moveTo(x0,y0)
    for j,(a,b) in enumerate(intervals):
        p.lineTo(x0+w*a,y0+h*j/len(intervals))
        p.lineTo(x0+w*b,y0+h*(j+1)/len(intervals))
    c.drawPath(p)
    pen(c,rust,2)
    c.line(x0+w/4,y0+h/2,x0+3*w/4,y0+h/2)
    return c
def wells():
    c=new()
    pen(c,light,.8)
    c.line(10,15,448,15)
    for j in range(4):
        x=10+j*146
        c.line(x,15,x,75)
    for xc in (83,229,375):
        l=73; h=57
        pen(c,teal,1.75)
        c.bezier(xc-l,15+h,xc-l/3,15-h/3,xc+l/3,15-h/3,xc+l,15+h)
        p=.65 if xc!=83 else .8
        sign=-1 if xc==229 else 1
        dx=sign*l*p
        y=15+p*p*h
        arrow(c,xc+dx-5*sign,y,-2*dx+10*sign,muted)
        dot(c,xc+dx,y,ink)
        dot(c,xc-dx,y,rust)
    return c
def geometry():
    for key,func in [('decimation',decimation),('staircase',staircase),('wells',wells)]:
        s=func().getCurrentPageContent()
        assert 'BT' not in s and 'Tf' not in s
        yield key,'% Begin graphic '+key+'\n'+r'\put(0,0){\pdfliteral{q'+'\n'+s+'\nQ}}\n% End graphic '+key
if __name__=='__main__':
    file=pathlib.Path('Feynman_decimation.tex')
    tex=file.read_text()
    for name,value in geometry():
        tex,count=re.subn('% Begin graphic '+name+'.*?% End graphic '+name,lambda m:value,tex,flags=re.S)
        assert count==1
    file.write_text(tex)
