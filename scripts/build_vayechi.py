"""Build the two separate Vayechi game pages from this week's editable content."""
import json
from pathlib import Path
from xml.sax.saxutils import escape

from pypdf import PdfReader
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

week = Path(__file__).resolve().parents[1] / 'weeks/2026-12-26-vayechi'
data = json.loads((week / 'content.json').read_text())
out = week / 'Vayechi_Who_Am_I.pdf'
for face, file in [('Body','DejaVuSans'), ('Bold','DejaVuSans-Bold'), ('Title','DejaVuSerif-Bold')]:
    pdfmetrics.registerFont(TTFont(face, f'/usr/share/fonts/truetype/dejavu/{file}.ttf'))
pdfmetrics.registerFontFamily('Body', normal='Body', bold='Bold')
c = Canvas(str(out), pagesize=(612,792), invariant=1)
c.setTitle('Vayechi | Who Am I?')
c.setAuthor('Parsha Sheets')
ink, teal, rust, rule, mist = map(HexColor, ['#18293D','#04665D','#963E22','#BCCACB','#EFF5F3'])

def label(x, y, s, size=10, font='Bold', color=ink, right=False):
    c.setFillColor(color)
    c.setFont(font, size)
    (c.drawRightString if right else c.drawString)(x, 792-y, s)

def line(x, x2, y, col=rule, weight=.6):
    c.setStrokeColor(col)
    c.setLineWidth(weight)
    c.line(x,792-y,x2,792-y)

def block(x,y,width,s,size=10,lead=12,limit=100,color=ink):
    p = Paragraph(s, ParagraphStyle('game',fontName='Body',fontSize=size,leading=lead,textColor=color))
    _, h = p.wrap(width, 800)
    if h > limit:
        raise ValueError((s,h,limit))
    p.drawOn(c,x,792-y-h)
    return y+h

def band(x,y,w,h):
    c.setFillColor(mist)
    c.roundRect(x,792-y-h,w,h,5,fill=1,stroke=0)

def header(title, tag):
    label(30,35,data['parsha'].upper()+'    /    '+data['shabbos'].upper(),9,'Bold',teal)
    label(582,35,tag,9,'Bold',rust,True)
    line(30,582,44,teal,1.3)
    label(30,76,title,26,'Title')
    # An open book for the end of Bereishis.
    c.saveState()
    c.translate(557, 792-78)
    c.setStrokeColor(teal)
    c.setFillColor(mist)
    c.setLineWidth(1.25)
    for side in (-1, 1):
        c.saveState()
        c.scale(side, 1)
        page = c.beginPath()
        page.moveTo(0, 0)
        page.curveTo(5, 4, 13, 5, 21, 4)
        page.lineTo(21, 24)
        page.curveTo(12, 25, 5, 24, 0, 20)
        page.close()
        c.drawPath(page, fill=1)
        for dy in (6, 11, 16):
            c.bezier(4, dy, 8, dy+2, 13, dy+3, 17, dy+2)
        c.restoreState()
    c.restoreState()

def footer(left, page):
    line(30,582,752)
    label(30,766,left,8,'Body')
    label(582,766,f'VAYECHI    /    {page} OF 2',8,'Bold',teal,True)
    c.showPage()

header('Who Am I?', 'PARENTS   /   READ ALOUD')
block(30,87,552,'Take turns. Pause after each clue and let that player guess first. Score <b>3, 2 or 1</b> points by clue.<br/>Print single-sided. Give the kids page 2 face down so you can play along.',10,13,26)
assert len(data['riddles']) == 15
for col, name in enumerate(data['rounds']):
    x = 30+188*col
    label(x,136,name,14,'Title',teal)
    line(x,x+176,143,teal,1.1)
    for row in range(5):
        idx = col*5+row
        title, answer, ref, *clues = data['riddles'][idx]
        assert len(clues) == 3 and len(ref)>0
        y = 149+row*91
        label(x,y+10,f'{idx+1:02}',9.5,'Bold',rust)
        label(x+21,y+10,title,10.3)
        pos=y+16
        for k, clue in enumerate(clues):
            label(x,pos+8,str(k+1),8,'Bold',teal)
            pos=block(x+11,pos,165,escape(clue),9.45,10.65)+.8
        if pos>y+90:
            raise ValueError((idx+1,pos-y))
        if row<4:
            line(x,x+176,y+87)
band(30,606,552,43)
label(40,623,'SILLY ROUND',9,'Bold',teal)
block(132,614,438,escape(data['silly']),10.1,13,26)
label(30,668,'ANSWER KEY',9,'Bold',teal)
label(582,668,'Give credit for the right idea in other words.',8.5,'Body',ink,True)
for idx, row in enumerate(data['riddles']):
    x=30+(idx//5)*188
    y=685+13.8*(idx%5)
    label(x,y,f'{idx+1:02}',8.5,'Bold',rust)
    assert pdfmetrics.stringWidth(row[1],'Body',9.4)<156
    label(x+21,y,row[1],9.4,'Body')
footer(data['portion']+'     /     Finish Bereishis together!     Chazak, chazak, venischazek!',1)

header('The secret show', 'KIDS ONLY   /   NO PEEKING!')
block(30,87,552,'Keep this page hidden. Take turns acting out the three warm-ups <b>without talking.</b><br/>Let the grown-ups guess after each one. Then put on the big show together!',11,14,28)
for i,(title,prompt,ref) in enumerate(data['charades']):
    x=30+i*188
    band(x,129,176,104)
    label(x+9,147,f'{i+1}   {title}',10.4,'Bold',teal)
    block(x+9,156,158,escape(prompt),10.5,13.2,68)
label(30,259,'THE BIG SCENE     /     2 PLAYERS',9,'Bold',rust)
label(30,286,data['scene']['title'],21,'Title')
label(582,284,'About 2 minutes',10,'Bold',teal,True)
for i,(letter,role,desc) in enumerate(data['scene']['parts']):
    x=30+i*282
    line(x,x+270,298,teal,1.1)
    label(x,316,letter+'    '+role,12,'Bold',teal)
    block(x,323,266,escape(desc),10.7,13.3,40)
block(30,370,552,'<b>Get ready.</b> '+escape(data['scene']['props']),10.8,14,29)
block(30,408,552,'Whisper hints to each other. Say the lines or mime it all. Keep the names secret!',10.5,13,26,teal)
for i,(title,role,words,action) in enumerate(data['scene']['beats']):
    y=442+i*52
    line(30,582,y)
    label(30,y+17,f'{i+1}   {title}',10.6,'Bold',rust)
    assert pdfmetrics.stringWidth(role+'    “'+words+'”','Bold',11.5) <= 416
    label(166,y+17,role+'    “'+words+'”',11.5)
    block(166,y+21,416,escape(action),10.45,12.7,26)
band(30,708,552,31)
block(40,716,532,'<b>Take a bow!</b> '+escape(data['scene']['finish']),10.3,13,14)
footer('A play based on '+data['scene']['source']+' with imagined dialogue.',2)
c.save()
pdf=PdfReader(out)
assert len(pdf.pages)==2 and data['scene']['title'] not in pdf.pages[0].extract_text()
print(out)
