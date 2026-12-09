"""Canopy-guided authored trees, adapted from the Windham twin pipeline."""
import json,random,math,pathlib
from PIL import Image,ImageDraw
P=pathlib.Path(__file__).resolve().parents[1];A=P/'public/assets';t=json.loads((A/'terrain.json').read_text());s,w,n,e=t['bbox'];lon,lat=t['origin'];mx=111320*math.cos(math.radians(lat));my=111320
im=Image.open(A/'satellite.jpg').convert('RGB');rng=random.Random(1824);trees=[]
mask=Image.new('L',im.size);draw=ImageDraw.Draw(mask)
# Shorelines traced conservatively from the downloaded satellite reference.
for poly in [[(345,840),(460,795),(570,770),(650,715),(676,653),(720,650),(755,687),(763,760),(790,790),(755,839),(748,877),(693,891),(660,925),(565,940),(477,913),(395,908)],[(775,668),(837,606),(891,588),(895,542),(978,529),(1024,552),(1037,590),(1077,594),(1086,644),(1052,725),(1027,792),(1002,817),(946,797),(893,768),(842,734),(831,700)]]:draw.polygon(poly,fill=255)
for x in range(int((w-lon)*mx)+30,int((e-lon)*mx)-30,22):
 for y in range(int((s-lat)*my)+30,int((n-lat)*my)-30,22):
  xx=x+rng.uniform(-8,8);yy=y+rng.uniform(-8,8)
  if -68<xx<44 and abs(yy)<78:continue
  px=int(((xx/mx+lon)-w)/(e-w)*(im.width-1));py=int((n-(yy/my+lat))/(n-s)*(im.height-1));r,g,b=im.getpixel((px,py))
  if mask.getpixel((px,py)):continue
  if g<r*.92 or b>g*.95 or g>145 or g<32:continue
  trees.append([round(xx,2),round(-yy,2),round(rng.uniform(9,19),2),rng.random()])
(A/'forest.json').write_text(json.dumps(trees,separators=(',',':')));print(len(trees),'canopy-guided trees')
