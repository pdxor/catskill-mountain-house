import requests,json,math,pathlib,concurrent.futures
from PIL import Image
P=pathlib.Path(__file__).resolve().parents[1]; D=P/'data'; A=P/'public/assets'
S=requests.Session(); S.headers['User-Agent']='WindhamDigitalTwin/1.0 geographic research'
bbox=(42.181,-74.058,42.210,-74.014)
q='[out:json][timeout:160];(way[building]({b});way[highway]({b});way[waterway]({b});way["piste:type"]({b});way[aerialway]({b});way[landuse]({b});way[natural]({b});nwr[name~"Higher|Windham Path|Windham Local",i]({b}););out geom;'.format(b=','.join(map(str,bbox)))
def tile(lon,lat,z):return ((lon+180)/360*2**z,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*2**z)
def get(job):
 typ,z,x,y=job;p=D/f'{typ}-{z}-{x}-{y}.png'
 if not p.exists():
  url=f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png' if typ=='dem' else f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}'
  r=S.get(url,timeout=45);r.raise_for_status();p.write_bytes(r.content)
 return job,Image.open(p).convert('RGB')
jobs=[]
for typ,z in [('dem',13),('sat',16)]:
 x0,y0=tile(bbox[1],bbox[2],z);x1,y1=tile(bbox[3],bbox[0],z)
 for y in range(int(y0),int(y1)+1):
  for x in range(int(x0),int(x1)+1):jobs.append((typ,z,x,y))
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex: images=dict(ex.map(get,jobs))
z=16;x0,y0=tile(bbox[1],bbox[2],z);x1,y1=tile(bbox[3],bbox[0],z)
mosaic=Image.new('RGB',((int(x1)-int(x0)+1)*256,(int(y1)-int(y0)+1)*256))
for (typ,zz,x,y),im in images.items():
 if typ=='sat':mosaic.paste(im,((x-int(x0))*256,(y-int(y0))*256))
mosaic=mosaic.crop(((x0%1)*256,(y0%1)*256,(x1-int(x0))*256,(y1-int(y0))*256));mosaic.save(A/'satellite.jpg',quality=91)
def height(lon,lat):
 x,y=tile(lon,lat,13);im=images['dem',13,int(x),int(y)];px=min(255,(x%1)*256);py=min(255,(y%1)*256);ix=int(px);iy=int(py);fx=px-ix;fy=py-iy
 def h(a,b):r,g,bb=im.getpixel((min(255,a),min(255,b)));return r*256+g+bb/256-32768
 return (h(ix,iy)*(1-fx)+h(ix+1,iy)*fx)*(1-fy)+(h(ix,iy+1)*(1-fx)+h(ix+1,iy+1)*fx)*fy
N=257;origin=[-74.03472,42.195];base=height(*origin);hs=[]
for j in range(N):
 lat=bbox[2]+(bbox[0]-bbox[2])*j/(N-1)
 for i in range(N):hs.append(round(height(bbox[1]+(bbox[3]-bbox[1])*i/(N-1),lat)-base,2))
meta=dict(bbox=bbox,origin=origin,baseElevation=base,N=N,heights=hs,imagery='Esri World Imagery',elevation='Mapzen Terrarium / AWS Open Data',date='2026-12-09')
(A/'terrain.json').write_text(json.dumps(meta,separators=(',',':')))
print('terrain',min(hs),max(hs),'image',mosaic.size,flush=True)

