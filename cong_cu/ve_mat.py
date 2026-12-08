import bpy, numpy as np, math, os
from pathlib import Path
P=Path(__file__).parent; S=2; N=1024; W=N*S
D=(39,29,32,255); GREY=(78,72,72,255); WHITE=(255,252,245,255); PINK=(232,133,135,150); BLUE=(100,196,231,255)
EX=['binh_thuong','nghi_ngo','soc','buon','cuoi','so','gian','nham_mat']
PERSONAS={
 'ma': {'age':'old','eyes':'soft','wrinkles':True,'brows':'dark','eye_bags':False},
 'ong_tu': {'age':'old','eyes':'regular','wrinkles':False,'brows':'white','eye_bags':True},
 'khang': {'age':'young','eyes':'narrow','wrinkles':False,'brows':'dark','eye_bags':False,'mouth':'thin'},
 'toi': {'age':'young','eyes':'round','wrinkles':False,'brows':'dark','eye_bags':False},
}
def canvas(): return np.zeros((W,W,4),dtype=np.uint8)
def paint(mask, box, color):
 x0,y0,x1,y1=box; a=im[y0:y1,x0:x1]; m=mask.astype(np.float32)*(color[3]/255); old=a[:,:,3].astype(np.float32)/255; out=m+old*(1-m); nz=out>0
 for c in range(3):
  z=a[:,:,c].astype(np.float32); z[nz]=(color[c]*m[nz]+z[nz]*old[nz]*(1-m[nz]))/out[nz]; a[:,:,c]=z.astype(np.uint8)
 a[:,:,3]=(out*255).astype(np.uint8)
def ellipse(x,y,rx,ry,col):
 x=512+(x-512)*1.3; y=512+(y-512)*1.3; rx*=1.3; ry*=1.3
 x*=S;y*=S;rx*=S;ry*=S; x0=max(0,int(x-rx-2));x1=min(W,int(x+rx+3));y0=max(0,int(y-ry-2));y1=min(W,int(y+ry+3)); yy,xx=np.ogrid[y0:y1,x0:x1]; paint(((xx-x)/rx)**2+((yy-y)/ry)**2<=1,(x0,y0,x1,y1),col)
def line(points,width,col):
 for (x,y),(u,v) in zip(points,points[1:]):
  d=math.hypot(u-x,v-y); steps=max(1,int(d/(width*.3))); 
  for t in np.linspace(0,1,steps+1): ellipse(x+(u-x)*t,y+(v-y)*t,width/2,width/2,col)
def curve(p,width,col):
 a,b,c,d=p; pts=[]
 for t in np.linspace(0,1,35):
  q=1-t; pts.append((q**3*a[0]+3*q*q*t*b[0]+3*q*t*t*c[0]+t**3*d[0],q**3*a[1]+3*q*q*t*b[1]+3*q*t*t*c[1]+t**3*d[1]))
 line(pts,width,col)
def eye(x,y,rx,ry,pupil=23,dx=0,dy=0):
 rx*=1.2; ry*=1.2; pupil*=1.2
 ellipse(x,y,rx+8,ry+8,D);ellipse(x,y,rx,ry,WHITE);ellipse(x+dx,y+dy,pupil,pupil*1.1,D);ellipse(x+dx-6,y+dy-8,max(4,pupil*.3),max(4,pupil*.3),WHITE)
def mouth_open(x,y,rx,ry):
 ellipse(x,y,rx,ry,D);ellipse(x,y+ry*.56,rx*.56,ry*.25,(225,112,121,255))
def draw(char,e,traits=None):
 global im
 traits=traits or {}
 talking=e if char=='ba_lan' and e in ('noi1','noi2') else None
 if talking: e='buon'
 im=canvas(); old=char=='ba_lan' or traits.get('age')=='old'; glasses=char=='ba_lan'; brow=WHITE if traits.get('brows')=='white' else (GREY if old else D); bw=30 if old else 60
 # Cheeks and subtle age/tired accents are under the eyes.
 if old and char=='ba_lan':
  ellipse(294,592,55,24,PINK);ellipse(730,592,55,24,PINK)
 else:
  curve([(300,553),(340,570),(390,570),(418,556)],9,(131,91,91,110));curve([(606,556),(635,570),(686,570),(724,553)],9,(131,91,91,110))
 # brows expressed as outer-to-inner on left and inner-to-outer on right
 if e=='soc': brows=[[(294,335),(335,300),(380,300),(426,328)],[(598,328),(644,300),(689,300),(730,335)]]
 elif e=='gian': brows=[[(292,350),(340,360),(390,385),(428,400)],[(596,400),(634,385),(684,360),(732,350)]]
 elif e=='buon': brows=[[(295,372),(335,356),(390,334),(425,328)],[(599,328),(634,334),(689,356),(729,372)]]
 elif e=='nghi_ngo': brows=[[(292,335),(333,300),(385,310),(425,330)],[(600,370),(640,357),(690,358),(730,365)]]
 else: brows=[[(295,358),(337,339),(389,339),(425,355)],[(599,355),(635,339),(687,339),(729,358)]]
 for b in brows: curve(b,bw,brow)
 if e in ('cuoi','nham_mat'):
  if e=='cuoi':
   for x in (360,664): curve([(x-55,490),(x-30,445),(x+30,445),(x+55,490)],18,D)
  else:
   for x in (360,664): curve([(x-54,475),(x-27,506),(x+27,506),(x+54,475)],17,D)
 else:
  eye_style=traits.get('eyes','regular')
  rx=66 if e=='soc' else (34 if eye_style=='narrow' else (58 if eye_style=='round' else (45 if old else 52)))
  ry=91 if e=='soc' else (37 if eye_style=='narrow' else (65 if eye_style=='round' else (48 if old else 58)))
  if eye_style=='soft': ry*=1.08
  for x in (360,664): eye(x,474,rx,ry,12 if e in ('soc','so') else 21, 18 if e=='nghi_ngo' else 0,4)
  if e=='nghi_ngo':
   for x in (360,664):
    line([(x-rx-3,455),(x+rx+3,455)],18,D)
 if glasses:
  for x in (360,664):
   # outline glasses, transparent center
   r=128 if e=='soc' else 88
   pts=[(x+r*math.cos(t),478+r*math.sin(t)) for t in np.linspace(0,2*math.pi,85)];line(pts,12,D)
  curve([(448,477),(470,461),(554,461),(576,477)],12,D)
  for x,sgn in [(258,-1),(766,1)]:
   curve([(x,480),(x+sgn*17,485),(x+sgn*24,494),(x+sgn*28,502)],7,GREY)
   curve([(x+sgn*2,520),(x+sgn*19,526),(x+sgn*23,532),(x+sgn*27,539)],6,GREY)
  for x,s in [(414,-1),(610,1)]: curve([(x,650),(x+s*15,661),(x+s*17,677),(x+s*13,687)],6,GREY)
 if traits.get('wrinkles'):
  for x in (278,746):
   curve([(x,536),(x+18,543),(x+34,543),(x+48,536)],5,GREY)
   curve([(x+4,555),(x+20,560),(x+34,560),(x+46,555)],4,GREY)
 if traits.get('eye_bags'):
  for x in (293,731): curve([(x,537),(x+18,550),(x+42,551),(x+61,537)],9,GREY)
 if e=='soc': mouth_open(512,658,66,91)
 elif e=='cuoi': mouth_open(512,655,128,72);curve([(403,632),(456,651),(568,651),(621,632)],9,WHITE)
 elif e=='gian':
  ellipse(512,660,118,43,D);ellipse(512,655,102,27,WHITE);line([(410,655),(614,655)],8,D)
  for x in (464,512,560): line([(x,631),(x,679)],6,D)
 elif e=='buon':
  if talking:
   ellipse(512,670,49 if talking=='noi1' else 67,18 if talking=='noi1' else 32,D)
   ellipse(512,678 if talking=='noi1' else 685,27 if talking=='noi1' else 43,5 if talking=='noi1' else 9,(225,112,121,255))
   curve([(463,670),(481,651),(543,651),(561,670)],12,D)
  else: curve([(430,685),(467,643),(557,643),(594,685)],36,D)
  ellipse(427,570,27,40,BLUE);ellipse(422,559,7,10,WHITE)
 elif e=='so':
  curve([(425,664),(448,640),(466,690),(489,665)],32,D);curve([(489,665),(513,640),(532,690),(555,665)],32,D);curve([(555,665),(570,650),(584,660),(600,665)],32,D)
  ellipse(738,371,30,48,BLUE);ellipse(733,359,7,11,WHITE)
 elif e=='nghi_ngo': curve([(430,665),(468,651),(545,671),(593,655)],22 if traits.get('mouth')=='thin' else 32,D)
 elif e=='nham_mat': curve([(453,656),(481,675),(543,675),(571,656)],32,D)
 else:
  if e=='binh_thuong': curve([(442,658),(475,658),(549,658),(582,658)],18 if traits.get('mouth')=='thin' else 24,D)
  else: curve([(442,648),(475,673),(549,673),(582,648)],32,D)
 # premultiplied supersampling to avoid dark halos
 a=im[:,:,3].astype(np.float32)/255; rgb=im[:,:,:3].astype(np.float32)*a[:,:,None]; a=a.reshape(N,S,N,S).mean(axis=(1,3)); rgb=rgb.reshape(N,S,N,S,3).mean(axis=(1,3)); out=np.zeros((N,N,4),dtype=np.uint8); mask=a>0; out[:,:,:3][mask]=np.clip(rgb[mask]/a[mask,None],0,255).astype(np.uint8);out[:,:,3]=(a*255).astype(np.uint8)
 ys,xs=np.where(out[:,:,3]>0); assert xs.min()>0 and xs.max()<N-1 and ys.min()>0 and ys.max()<N-1
 return out
def save(arr,path):
 h,w=arr.shape[:2]; image=bpy.data.images.new('out',width=w,height=h,alpha=True); image.alpha_mode='STRAIGHT'; image.pixels.foreach_set(np.flipud(arr).astype(np.float32).ravel()/255); image.filepath_raw=str(path); image.file_format='PNG'; image.save(); bpy.data.images.remove(image)
# Simple deterministic bitmap lettering for the contact sheet.
FONT={'a':['01110','10001','10001','11111','10001','10001','10001'],'b':['11110','10001','10001','11110','10001','10001','11110'],'c':['01111','10000','10000','10000','10000','10000','01111'],'e':['11111','10000','10000','11110','10000','10000','11111'],'g':['01111','10000','10000','10111','10001','10001','01111'],'h':['10001','10001','10001','11111','10001','10001','10001'],'i':['11111','00100','00100','00100','00100','00100','11111'],'k':['10001','10010','10100','11000','10100','10010','10001'],'l':['10000','10000','10000','10000','10000','10000','11111'],'m':['10001','11011','10101','10101','10001','10001','10001'],'n':['10001','11001','10101','10011','10001','10001','10001'],'o':['01110','10001','10001','10001','10001','10001','01110'],'p':['11110','10001','10001','11110','10000','10000','10000'],'r':['11110','10001','10001','11110','10100','10010','10001'],'s':['01111','10000','10000','01110','00001','00001','11110'],'t':['11111','00100','00100','00100','00100','00100','00100'],'u':['10001','10001','10001','10001','10001','10001','01110'],'v':['10001','10001','10001','10001','10001','01010','00100'],'_':['00000','00000','00000','00000','00000','00000','11111']}
def label(sheet,text,x,y):
 for ch in text:
  for j,row in enumerate(FONT.get(ch,FONT['_'])):
   for i,v in enumerate(row):
    if v=='1': sheet[y+j*2:y+j*2+2,x+i*2:x+i*2+2,:3]=(45,32,34)
  x+=12
def tile(arr):
 a=arr[:,:,3].astype(np.float32)/255; prem=arr[:,:,:3].astype(np.float32)*a[:,:,None]
 h,w=a.shape; step=h//128
 a=a[:128*step,:128*step].reshape(128,step,128,step).mean((1,3))
 prem=prem[:128*step,:128*step].reshape(128,step,128,step,3).mean((1,3))
 return np.clip(prem+np.array([240,196,160])*(1-a[:,:,None]),0,255).astype(np.uint8)
def make_lech02():
 sheet=np.empty((5*245,8*190,4),dtype=np.uint8); sheet[:]=(240,196,160,255)
 ref=bpy.data.images.load(str(P/'hung_binh_thuong.png'),check_existing=True)
 ref_arr=np.array(ref.pixels[:],dtype=np.float32).reshape(ref.size[1],ref.size[0],4)
 ref_arr=np.flipud(np.clip(ref_arr*255,0,255).astype(np.uint8))
 sheet[30:158,31:159,:3]=tile(ref_arr)
 label(sheet,'hung',10,177);label(sheet,'binh thuong',10,199)
 for row,(char,traits) in enumerate(PERSONAS.items(),start=1):
  for col,e in enumerate(EX):
   arr=draw(char,e,traits); save(arr,P/f'{char}_{e}.png')
   x=col*190+31;y=row*245+30;sheet[y:y+128,x:x+128,:3]=tile(arr)
   label(sheet,char,col*190+10,row*245+177);label(sheet,e,col*190+10,row*245+199)
 save(sheet,P/'tong_hop_lech02.png')
 print('DONE 32 lech02 decals + quality reference sheet')
if __name__ == '__main__' and '--talking' in __import__('sys').argv:
 for e in ('noi1','noi2'): save(draw('ba_lan',e),P/f'ba_lan_{e}.png')
 print('DONE 2 talking decals')
 raise SystemExit
if __name__ == '__main__' and '--lech02' in __import__('sys').argv:
 make_lech02()
 raise SystemExit
sheet=np.empty((2*245,8*190,4),dtype=np.uint8); sheet[:]=(240,196,160,255)
for row,char in enumerate(['hung','ba_lan']):
 for col,e in enumerate(EX):
  arr=draw(char,e); save(arr,P/f'{char}_{e}.png')
  # Average down to 128x128, on the requested skin-colored backing.
  a=arr[:,:,3].astype(np.float32)/255; prem=arr[:,:,:3].astype(np.float32)*a[:,:,None]; a=a.reshape(128,8,128,8).mean((1,3)); prem=prem.reshape(128,8,128,8,3).mean((1,3)); bg=np.array([240,196,160]); tile=np.clip(prem+bg*(1-a[:,:,None]),0,255).astype(np.uint8)
  x=col*190+31;y=row*245+30;sheet[y:y+128,x:x+128,:3]=tile;label(sheet,char, col*190+10,row*245+177);label(sheet,e,col*190+10,row*245+199)
save(sheet,P/'tong_hop.png')
print('DONE 16 decals + sheet')
