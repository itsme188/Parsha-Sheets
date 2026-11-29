"""Build reusable revised editions; preserve original PDFs."""
import json
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[1]
pdfmetrics.registerFont(TTFont('D','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DB','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
pdfmetrics.registerFontFamily('D',normal='D',bold='DB')
for source in sorted((ROOT/'weeks').glob('*/revised/content.json')):
 d=json.loads(source.read_text());dest=source.parent/(d['parsha']+'_Revised.pdf');c=canvas.Canvas(str(dest),pagesize=(612,792));c.setTitle(d['parsha']+' - Revised Family Game')
 def text(s,x,y,w,size=10,leading=12,bold=False,limit=None):
  p=Paragraph(s,ParagraphStyle('p',fontName='DB' if bold else 'D',fontSize=size,leading=leading));_,h=p.wrap(w,900)
  if limit and h>limit:raise ValueError((source,s,h,limit))
  p.drawOn(c,x,y-h);return h
 def head(title,sub):
  text(title,36,756,540,22,26,True);text(d['parsha'].upper()+'  |  REVISED EDITION',36,720,540,10,12,True);text(sub,36,698,540,10,13);c.line(36,664,576,664)
 def foot(label):
  c.setFont('D',8);c.drawString(36,27,label);c.drawRightString(576,27,'Revision: '+d['revision'])
 head('WHO AM I?','PARENTS: Read one clue at a time and pause. Answers are below.<br/>Print both pages SINGLE-SIDED. Hand page 2 to the kids without reading it.')
 for col,label in enumerate(['EASY','MEDIUM','HARD']):
  x=36+184*col;text(label,x,650,172,11,13,True)
  for row in range(5):
   i=col*5+row;title,clues=d['questions'][i];top=627-row*93
   text(str(i+1)+'. '+escape(title),x,top,172,10,12,True)
   body='<br/>'.join(str(j+1)+') '+escape(clue) for j,clue in enumerate(clues))
   text(body,x,top-16,172,9.3,10.8,limit=76)
 c.line(36,157,576,157);text('PARENT ANSWER KEY',36,147,540,9,11,True)
 for col in range(3):
  for row in range(5):
   i=col*5+row;text('<b>'+str(i+1)+'.</b> '+escape(d['answers'][i]),36+184*col,129-row*15,172,8.2,9.5,limit=15)
 text('Source: '+d['source']+'. Answers with equivalent wording count.',36,45,540,8,10);foot('1 / 2  |  PARENT SHEET');c.showPage()
 head('SECRET CHARADES','KIDS ONLY: Keep this page hidden! Pick a scene and act it out without talking.<br/>Your parents guess. A reading partner can quietly help. Use pretend props.')
 for i,(title,prompt) in enumerate(d['charades']):
  col=i%2;row=i//2;x=36+278*col;top=640-row*184
  c.setStrokeGray(.7);c.roundRect(x,top-165,262,165,8)
  text(str(i+1)+'. '+escape(title),x+12,top-14,238,13,16,True,limit=48)
  text(escape(prompt),x+12,top-65,238,12,16,limit=88)
 text('Take turns or work together. Celebrate a good guess, then choose another scene!',36,65,540,10,13);foot('2 / 2  |  KIDS ONLY');c.save()
 assert len(PdfReader(dest).pages)==2
 print(dest)
