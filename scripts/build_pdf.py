"""Build the bilingual reading editions from their Markdown sources.

Requires reportlab and Pillow. Supply a directory containing DejaVuSans.ttf
and DejaVuSans-Bold.ttf, or use the available Windows Segoe UI fonts.
"""
from pathlib import Path
import argparse
import re
from html import escape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, KeepTogether
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.pagesizes import A4, A3, landscape

ROOT=Path(__file__).resolve().parents[1]
INK=colors.HexColor('#142c38'); ACCENT=colors.HexColor('#b94724'); MUTED=colors.HexColor('#52636b')


def fonts(directory):
    if directory:
        regular=Path(directory)/'DejaVuSans.ttf'; bold=Path(directory)/'DejaVuSans-Bold.ttf'
    elif Path('C:/Windows/Fonts/segoeui.ttf').exists():
        regular=Path('C:/Windows/Fonts/segoeui.ttf'); bold=Path('C:/Windows/Fonts/segoeuib.ttf')
    else:
        regular=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'); bold=regular.with_name('DejaVuSans-Bold.ttf')
    for name,file in [('Body',regular),('BodyBold',bold)]: pdfmetrics.registerFont(TTFont(name,str(file)))
    pdfmetrics.registerFontFamily('Body',normal='Body',bold='BodyBold',italic='Body',boldItalic='BodyBold')


def inline(value):
    value=escape(value)
    def link(m):
        label,url=m.groups()
        if not url.startswith(('https://','http://')):
            url='https://github.com/kda7889/triz/blob/main/'+str((Path('docs')/url).as_posix())
            # normalise parent segments without relying on the local filesystem
            parts=[]
            for part in url.split('/')[3:]:
                if part=='..': parts.pop()
                elif part!='.': parts.append(part)
            url='https://github.com/'+'/'.join(parts)
        return f'<link href="{url}" color="#b94724">{label}</link>'
    value=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,value)
    value=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',value)
    value=re.sub(r'`([^`]+)`',r'<font color="#52636b">\1</font>',value)
    return value


class Guide(SimpleDocTemplate):
    def afterFlowable(self,flowable):
        if isinstance(flowable,Paragraph) and flowable.style.name in ('Chapter','Case'):
            level=0 if flowable.style.name=='Chapter' else 1
            key='section-'+str(self.seq.nextf('outline'))
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(flowable.getPlainText(),key,level,False)
            self.notify('TOCEntry',(level,flowable.getPlainText(),self.page,key))


def build(lang):
    ru=lang=='ru'; title='ТРИЗ' if ru else 'TRIZ'
    subtitle='От задачи к\nпроверяемому решению' if ru else 'From a problem\nto a testable solution'
    body=ParagraphStyle('Body',fontName='Body',fontSize=10.2,leading=14.5,textColor=INK,spaceAfter=8,allowWidows=0,allowOrphans=0)
    chapter=ParagraphStyle('Chapter',parent=body,fontName='BodyBold',fontSize=21,leading=27,spaceBefore=20,spaceAfter=17,keepWithNext=True)
    case=ParagraphStyle('Case',parent=body,fontName='BodyBold',fontSize=15,leading=21,spaceBefore=10,spaceAfter=15,keepWithNext=True)
    bullet=ParagraphStyle('Bullet',parent=body,leftIndent=12,firstLineIndent=-10,spaceAfter=6)
    quote=ParagraphStyle('Quote',parent=body,leftIndent=18,rightIndent=12,borderColor=ACCENT,borderWidth=1,borderPadding=12,spaceBefore=12,spaceAfter=18)
    story=[]
    logo=Image(str(ROOT/'assets/logo.png'),width=145,height=145,kind='proportional'); logo.hAlign='LEFT'
    story += [logo,Spacer(1,38),Paragraph(title,ParagraphStyle('Title',parent=body,fontName='BodyBold',fontSize=57,leading=65)),Spacer(1,15),Paragraph(subtitle.replace('\n','<br/>'),ParagraphStyle('Subtitle',parent=body,fontSize=27,leading=35)),Spacer(1,50),Paragraph('Danila Kolesnikov',ParagraphStyle('Author',parent=body,fontName='BodyBold',fontSize=14,leading=22)),Paragraph('Инженер и предприниматель' if ru else 'Engineer and entrepreneur',body),Spacer(1,24),Paragraph('Практическое руководство · 2026' if ru else 'A practical guide · 2026',body),PageBreak()]
    story.append(Paragraph('Содержание' if ru else 'Contents',ParagraphStyle('TocTitle',parent=chapter)))
    toc=TableOfContents();toc.levelStyles=[ParagraphStyle('Toc0',parent=body,fontSize=11,leading=17,spaceBefore=9),ParagraphStyle('Toc1',parent=body,fontSize=10,leftIndent=18,leading=15,spaceBefore=3)]
    story.extend([toc,PageBreak()])
    source=(ROOT/'docs'/f'guide.{lang}.md').read_text(encoding='utf8').splitlines()
    started=False; paragraph=[]
    def flush():
        if paragraph:
            story.append(Paragraph(inline(' '.join(paragraph)),body));paragraph.clear()
    for line in source:
        if line.startswith('## '):
            flush()
            if started: story.append(PageBreak())
            started=True; story.append(Paragraph(inline(line[3:]),chapter))
        elif not started: continue
        elif line.startswith('### '):
            flush()
            if any(isinstance(x,Paragraph) and x.style.name=='Case' for x in story): story.append(PageBreak())
            story.append(Paragraph(inline(line[4:]),case))
        elif line.startswith('!['):
            flush();match=re.match(r'!\[([^]]*)\]\(([^)]+)\)',line)
            label,location=match.groups()
            if '/models/' in location:
                url='https://github.com/kda7889/triz/blob/main/models/problem-solving.'+lang+'.pdf'
                story.append(Paragraph(f'<link href="{url}" color="#b94724">'+('Открыть полную схему BPMN (PDF)' if ru else 'Open the full BPMN diagram (PDF)')+'</link>',body))
            else:
                image_path=(ROOT/'docs'/location).resolve().with_suffix('.png')
                from PIL import Image as PILImage
                with PILImage.open(image_path) as img: w,h=img.size
                im=Image(str(image_path),width=440,height=440*h/w);story.extend([Spacer(1,6),im,Spacer(1,10)])
        elif line.startswith('> '): flush();story.append(Paragraph(inline(line[2:]),quote))
        elif line.startswith('- ') or re.match(r'^\d+\. ',line):
            flush();story.append(Paragraph(inline('• '+line[2:] if line.startswith('- ') else line),bullet))
        elif not line.strip(): flush()
        else: paragraph.append(line)
    flush()
    def page(canvas,doc):
        canvas.setTitle(f'{title}: '+subtitle.replace('\n',' '));canvas.setAuthor('Danila Kolesnikov');canvas.setSubject('Practical TRIZ guide')
        if doc.page==1:
            canvas.setFillColor(ACCENT);canvas.rect(48,56,42,4,fill=1,stroke=0)
        else:
            canvas.setFont('Body',8);canvas.setFillColor(MUTED)
            canvas.drawString(48,A4[1]-33,'TRIZ / DANILA KOLESNIKOV')
            canvas.setStrokeColor(colors.HexColor('#d7dcd9'));canvas.line(48,44,A4[0]-48,44)
            canvas.drawString(48,29,'github.com/kda7889/triz');canvas.drawRightString(A4[0]-48,29,str(doc.page))
    doc=Guide(str(ROOT/'docs'/f'guide.{lang}.pdf'),pagesize=A4,rightMargin=48,leftMargin=48,topMargin=62,bottomMargin=60)
    doc.multiBuild(story,onFirstPage=page,onLaterPages=page)
    # A landscape print edition keeps model labels readable.
    from reportlab.pdfgen import canvas
    target=ROOT/'models'/f'problem-solving.{lang}.pdf'; c=canvas.Canvas(str(target),pagesize=landscape(A3))
    c.setTitle('TRIZ problem-solving process');c.setAuthor('Danila Kolesnikov')
    c.drawImage(str(ROOT/'models'/f'problem-solving.{lang}.png'),24,100,width=landscape(A3)[0]-48,height=landscape(A3)[1]-150,preserveAspectRatio=True,anchor='c',mask='auto');c.save()
    print('Built',lang,'guide and process PDF.')


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--font-dir');args=parser.parse_args();fonts(args.font_dir)
    for lang in ['ru','en']: build(lang)
