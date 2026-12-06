from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF
from reportlab.lib.utils import ImageReader
from reportlab.lib.colors import HexColor, white
URL="https://g.page/r/CTb4yj4dONqLEBM/review"
INK=HexColor("#16181d"); RED=HexColor("#c8102e"); MUTED=HexColor("#555b66")
logo=ImageReader("logo-hero.png")
def qr(c,x,y,size):
    w=QrCodeWidget(URL); w.barLevel='M'; b=w.getBounds(); bw=b[2]-b[0]; bh=b[3]-b[1]
    d=Drawing(size,size,transform=[size/bw,0,0,size/bh,0,0]); d.add(w); renderPDF.draw(d,c,x,y)
def card(c,x,y,W=3.5*inch,H=2*inch):
    c.drawImage(logo,x+0.12*inch,y+H-0.68*inch,width=2.0*inch,height=2.0*inch*427/1400,mask='auto')
    q=1.2*inch; qr(c,x+W-q-0.1*inch,y+(H-q)/2,q)
    tx=x+0.18*inch
    c.setFillColor(INK); c.setFont("Helvetica-Bold",11.5); c.drawString(tx,y+1.0*inch,"Thanks for the deal!")
    c.setFont("Helvetica",8.5); c.setFillColor(MUTED)
    c.drawString(tx,y+0.82*inch,"A quick Google review helps")
    c.drawString(tx,y+0.69*inch,"my small business a lot.")
    c.setFillColor(RED); c.setFont("Helvetica-Bold",8.5); c.drawString(tx,y+0.48*inch,"Scan the code, or visit")
    c.setFillColor(INK); c.setFont("Helvetica-Bold",8.2); c.drawString(tx,y+0.34*inch,"fourhorsemencomics.net/review")
    c.setFont("Helvetica",7.5); c.setFillColor(MUTED); c.drawString(tx,y+0.15*inch,"Matthew  ·  (520) 272-3253")
# sheet of 10 (2 x 5), Avery 8371 / standard business-card layout
c=canvas.Canvas("Four Horsemen review cards - letter sheet.pdf",pagesize=(8.5*inch,11*inch))
c.setTitle("Four Horsemen Comics review cards")
for r in range(5):
    for col in range(2):
        x=0.75*inch+col*3.5*inch; y=0.5*inch+r*2*inch; card(c,x,y)
c.setStrokeColor(HexColor("#cccccc")); c.setLineWidth(0.4); c.setDash(2,2)
for i in range(3): c.line(0.75*inch+i*3.5*inch,0.5*inch,0.75*inch+i*3.5*inch,10.5*inch)
for i in range(6): c.line(0.75*inch,0.5*inch+i*2*inch,7.75*inch,0.5*inch+i*2*inch)
c.save()
# QR code alone for texting / showing on phone
d=canvas.Canvas("qr.pdf",pagesize=(3*inch,3*inch)); d.setFillColor(white); d.rect(0,0,3*inch,3*inch,fill=1,stroke=0); qr(d,0.15*inch,0.15*inch,2.7*inch); d.save()
