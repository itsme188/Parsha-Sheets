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
for source in [(ROOT/'weeks/2026-12-05-vayeishev/content.json')]:
 d=json.loads(source.read_text());dest=source.parent/(d['parsha']+'_Who_Am_I.pdf');c=canvas.Canvas(str(dest),pagesize=(612,792));c.setTitle(d['parsha']+' - Revised Family Game')
 def text(s,x,y,w,size=10,leading=12,bold=False,limit=None):
  p=Paragraph(s,ParagraphStyle('p',fontName='DB' if bold else 'D',fontSize=size,leading=leading));_,h=p.wrap(w,900)
  if limit and h>limit:raise ValueError((source,s,h,limit))
  p.drawOn(c,x,y-h);return h
 def head(title,sub):
  text(title,36,756,540,22,26,True);text(d['parsha'].upper()+'  |  SHABBOS DECEMBER 5, 2026',36,720,540,10,12,True);text(sub,36,698,540,10,13);c.line(36,664,576,664)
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
 head('SECRET ACTING PAGE','KIDS ONLY: Keep this page hidden. Practice together; your parents guess!<br/>Quick charades are silent. The big scene can use words. Do not say the names.')
 text('3 QUICK CHARADES  |  About 20 seconds each',36,650,540,11,14,True)
 for i,(title,prompt) in enumerate(d['charades']):
  x=36+184*i
  c.setStrokeGray(.7);c.roundRect(x,526,172,99,7)
  text(str(i+1)+'. '+escape(title),x+9,617,154,10.5,13,True,limit=26)
  text(escape(prompt),x+9,584,154,10.5,13,limit=52)
 scene=d['main_scene']
 text('THE BIG SCENE  |  About 2 minutes',36,508,540,11,14,True)
 text(escape(scene['title']),36,485,540,18,22,True)
 y=452
 for label,key in [('Parts','roles'),('Costumes & props','costumes')]:
  h=text('<b>'+label+':</b> '+escape(scene[key]),36,y,540,11,14)
  y-=h+8
 h=text('Say the short lines, use your own words, or mime the whole scene. A reading partner can whisper cues. No need to memorize!',36,y,540,10.5,13)
 y-=h+14
 for i,(title,prompt) in enumerate(scene['beats']):
  h=text('<b>'+str(i+1)+'. '+escape(title)+'.</b> '+escape(prompt),36,y,540,11.5,15)
  y-=h+10
 if y<86:raise ValueError((source,'Scene runs too low',y))
 text('Parents guess the scene and the characters. Then reveal your secret!',36,75,540,10,13,True)
 text('Adapted dialogue, not exact Torah quotations. Scene: '+scene['source']+'.',36,53,540,8,10)
 foot('2 / 2  |  KIDS ONLY');c.save()
 assert len(PdfReader(dest).pages)==2
 print(dest)
