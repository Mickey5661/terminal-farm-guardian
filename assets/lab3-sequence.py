from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W,H=1500,850
img=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(img)
font="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; bold="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f=lambda size,b=False: ImageFont.truetype(bold if b else font,size)
def center(x,y,t,size=24,b=False,color="#30294C"):
 d.text((x,y),t,font=f(size,b),fill=color,anchor="mm")
center(W//2,40,"Последовательность обработки в симуляторе",30,True)
xs=[145,445,745,1045,1345]; labels=["Генератор","Монитор","Контроллер","Адаптер","SQLite"]
for x,l in zip(xs,labels):
 d.rounded_rectangle((x-120,90,x+120,148),10,fill="#EAE4F5",outline="#6B4E9A",width=2);center(x,119,l,23,True)
 for y in range(150,797,18):d.line((x,y,x,y+9),fill="#8F8CA1",width=2)
def msg(a,b,y,label):
 x1,x2=xs[a],xs[b];d.line((x1,y,x2,y),fill="#51596A",width=3)
 sign=1 if x2>x1 else -1
 d.polygon([(x2,y),(x2-15*sign,y-7),(x2-15*sign,y+7)],fill="#51596A")
 center((x1+x2)//2,y-19,label,20)
msg(1,2,208,"Метрики / статус")
msg(2,4,270,"Сохранить согласованный снимок")
msg(0,2,332,"Запрос новой сессии")
d.rounded_rectangle((xs[2]-133,357,xs[2]+133,415),9,fill="#DDF3E9",outline="#217766",width=2)
center(xs[2],386,"Проверить допуск",20,True,"#217766")
msg(2,3,466,"Политика / действие")
msg(3,2,528,"Подтверждение / ошибка")
msg(2,4,590,"Записать решение и результат")
msg(2,0,652,"Допуск / отсрочка / отказ")
center(W//2,792,"При ошибке адаптера действие не считается подтверждённым.",21,False,"#5F6471")
img.save(Path(__file__).with_suffix(".png"))
