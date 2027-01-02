import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import './style.css';
const $=s=>document.querySelector(s),mobile=innerWidth<760,reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const renderer=new THREE.WebGLRenderer({antialias:true,powerPreference:'high-performance'});renderer.setPixelRatio(Math.min(devicePixelRatio,1.6));renderer.setSize(innerWidth,innerHeight);renderer.outputColorSpace=THREE.SRGBColorSpace;renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=.9;renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;$('#world').append(renderer.domElement);
const scene=new THREE.Scene();scene.background=new THREE.Color('#dce5dd');scene.fog=new THREE.FogExp2('#dce5dd',.00048);
const camera=new THREE.PerspectiveCamera(43,innerWidth/innerHeight,.1,16000);const controls=new OrbitControls(camera,renderer.domElement);controls.enableDamping=true;controls.minDistance=2;controls.maxDistance=4200;controls.maxPolarAngle=Math.PI*.49;
scene.add(new THREE.HemisphereLight('#fff5df','#657b61',1.3));const sun=new THREE.DirectionalLight('#ffedcb',2.3);sun.position.set(90,140,85);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-90,right:90,top:90,bottom:-90,near:1,far:400});sun.shadow.bias=-.001;sun.shadow.normalBias=.1;scene.add(sun);
const forest=new THREE.Group();scene.add(forest);let hotel,terrain,T,transition,active='arrival';
window.twin={ready:false,view:active,trees:0,errors:[]};
const views={arrival:{pos:[120,65,140],target:[-15,8,0],title:'A place above<br>the clouds.',desc:'Return to the great white hotel at the edge of the escarpment. A lost landmark, rebuilt among the forests and folds of the real Catskills.'},piazza:{pos:[54,20,60],target:[8,9,0],title:'The edge of<br>another world.',desc:'Thirteen columns frame a long view over the Hudson Valley. The elevated piazza was the hotel’s great gathering place.'},dining:{pos:[1,4.3,39],target:[0,3.9,16],title:'A table in<br>the mountains.',desc:'An interpretive dining room, positioned from the historic plan. Furniture, colors and lighting are inferred; this is not a photographic interior scan.'},landscape:{pos:[1600,1350,1800],target:[-200,-60,-120],title:'Where the<br>mountains fall.',desc:'Trace the escarpment above the Hudson Valley. Real elevation and contemporary satellite imagery reveal the land that made the hotel extraordinary.'}};
views.promenade={pos:[8,7.8,18],target:[8,7.6,-16],title:'Between the<br>columns.',desc:'Step onto the elevated timber piazza. Floorboards now run across the piazza, following the 1897 photograph. Board width, finish and column details remain partly inferred.'};
views.capitals={pos:[8.1,11.2,13],target:[10,13.5,8],title:'Look a<br>little closer.',desc:'Inspect curved acanthus leaves, paired scrolls and molded capital collars, informed by the historic piazza photograph. The exact carving and dimensions remain interpretive.'};
views.chandelier={pos:[1.6,4.0,34.7],target:[0,4.85,32],title:'Details above<br>the table.',desc:'Connected brass arms, sockets and ceiling mounts complete these illustrative fixtures. Their design and placement are inferred, not verified from an interior photograph.'};
views.shutters={pos:[9.5,8.3,12],target:[6.1,8.15,12],title:'Light through<br>the shutters.',desc:'Framed louvers give the piazza shutters depth, guided by archival exterior photographs. Slat count, profile, color and dimensions remain inferred.'};
views.window={pos:[2.4,4.15,30],target:[5.95,4.05,30],title:'Beside the<br>dining windows.',desc:'Inspect the dining-room glazing from inside. The room follows the published plan; sash divisions, trim, finishes and dimensions remain inferred.'};
views.upper={pos:[9.7,12.4,30],target:[6.1,12.25,30],title:'Along the<br>upper facade.',desc:'Inspect the upper window openings and their surrounding walls. The exterior photographs guide the arrangement; sash details, shutter profiles and dimensions remain inferred.'};
views.lawn={pos:[29,4.8,70],target:[7,7,17],title:'Across the<br>east lawn.',desc:'Look past the dining wing toward the columns and steps. The camera angle approximates the archival photograph. The grass follows the photograph approximately. The ledge boundary is inferred.'};
views.pole={pos:[34,9,-49],target:[14,9,-30],title:'The lawn<br>flagpole.',desc:'The published plan marks a flagpole near this end of the lawn. Its position is approximate. Height, taper and finish are inferred.'};
function focus(name,instant=false){if(!views[name])return;active=name;window.twin.view=name;const v=views[name];document.body.classList.toggle('inside',['dining','chandelier','window','promenade','capitals','shutters','upper','lawn','pole'].includes(name));document.body.classList.toggle('dining-detail',['dining','chandelier','window'].includes(name));document.body.classList.toggle('piazza-detail',['piazza','promenade','capitals','shutters','upper','lawn','pole'].includes(name));$('h1').innerHTML=v.title;$('#description').textContent=v.desc;document.querySelectorAll('[data-view]').forEach(b=>b.classList.toggle('active',b.dataset.view===name));controls.maxPolarAngle=['dining','chandelier','window','promenade','capitals','shutters','upper','lawn','pole'].includes(name)?Math.PI:Math.PI*.49;frameCamera();const to=new THREE.Vector3(...v.pos),target=new THREE.Vector3(...v.target);if(innerWidth<760&&!['dining','chandelier','window','promenade','capitals','shutters','upper','lawn','pole'].includes(name)){to.sub(target).multiplyScalar(1.15).add(target)}if(innerWidth<760&&name==='chandelier'){to.sub(target).multiplyScalar(1.65).add(target)}if(innerWidth<760&&['shutters','upper'].includes(name)){to.sub(target).multiplyScalar(2.25).add(target)}if(innerWidth<760&&name==='window'){to.sub(target).multiplyScalar(1.65).add(target)}if(name==='pole' && innerWidth<760)to.set(37,9,-54);if(name==='lawn' && innerWidth<760)to.set(33,5.5,89);$('#compare').hidden=name!=='lawn';if(instant||reduce){camera.position.copy(to);controls.target.copy(target);transition=null}else transition={start:performance.now(),from:camera.position.clone(),oldTarget:controls.target.clone(),to,target};$('#status').textContent=['dining','chandelier','window'].includes(name)?'INTERPRETIVE INTERIOR · room plan informed, furnishings inferred':'HISTORICAL RECONSTRUCTION · real elevation / modern imagery';}
function height(x,z){const [s,w,n,e]=T.bbox,mx=111320*Math.cos(T.origin[1]*Math.PI/180),x0=(w-T.origin[0])*mx,x1=(e-T.origin[0])*mx,z0=-(n-T.origin[1])*111320,z1=-(s-T.origin[1])*111320,N=T.N,u=THREE.MathUtils.clamp((x-x0)/(x1-x0)*(N-1),0,N-1.001),v=THREE.MathUtils.clamp((z-z0)/(z1-z0)*(N-1),0,N-1.001),i=Math.floor(u),j=Math.floor(v),a=u-i,b=v-j;return (T.heights[j*N+i]*(1-a)+T.heights[j*N+i+1]*a)*(1-b)+(T.heights[(j+1)*N+i]*(1-a)+T.heights[(j+1)*N+i+1]*a)*b}
function plant(trees){const geo=new THREE.IcosahedronGeometry(1,0),mat=new THREE.MeshStandardMaterial({color:'#546748',roughness:1,flatShading:false}),leaves=new THREE.InstancedMesh(geo,mat,trees.length*3),trunks=new THREE.InstancedMesh(new THREE.CylinderGeometry(.15,.25,1,5),new THREE.MeshStandardMaterial({color:'#5c5140'}),trees.length),o=new THREE.Object3D(),c=new THREE.Color();let k=0;trees.forEach(([x,z,h,r],i)=>{const y=height(x,z);o.position.set(x,y+h*.32,z);o.scale.set(1,h*.64,1);o.rotation.set(0,r*6.28,0);o.updateMatrix();trunks.setMatrixAt(i,o.matrix);for(let j=0;j<3;j++){o.position.set(x+Math.sin(j*2.1+r)*h*.14,y+h*(.51+j*.14),z+Math.cos(j*2.1+r)*h*.14);o.scale.set(h*(.28-j*.035),h*.27,h*(.27-j*.025));o.updateMatrix();leaves.setMatrixAt(k,o.matrix);c.setHSL(.22+r*.08,.18+r*.12,.20+r*.13);leaves.setColorAt(k++,c)}});forest.add(trunks,leaves);window.twin.trees=trees.length;}
async function start(){try{const loader=new GLTFLoader();T=await fetch('/assets/terrain.json').then(r=>{if(!r.ok)throw Error('Elevation data unavailable');return r.json()});$('#loading i').style.width='30%';const [land,house,lawn,trees]=await Promise.all([loader.loadAsync('/assets/terrain.glb'),loader.loadAsync('/assets/hotel.glb?v=20261231-pole'),loader.loadAsync('/assets/lawn.glb'),fetch('/assets/forest.json').then(r=>r.json())]);terrain=land.scene;hotel=house.scene;scene.add(terrain,hotel,lawn.scene);
lawn.scene.traverse(o=>{
  if(!o.isMesh)return;
  o.receiveShadow=true;
  o.material.transparent=true;
  o.material.depthWrite=false;
  o.material.side=THREE.FrontSide;
  o.material.map.anisotropy=Math.min(4,renderer.capabilities.getMaxAnisotropy());
  window.twin.lawnVertices=o.geometry.attributes.color.count;
});
terrain.traverse(o=>{if(o.isMesh)o.receiveShadow=true});hotel.traverse(o=>{if(o.isMesh){o.material.side=THREE.DoubleSide;for(const texture of [o.material.map,o.material.normalMap]){if(texture){texture.anisotropy=Math.min(8,renderer.capabilities.getMaxAnisotropy());texture.needsUpdate=true}}o.castShadow=true;o.receiveShadow=true}});$('#loading i').style.width='80%';plant(trees);const localLight=new THREE.PointLight('#ffe6b4',35,50,1.1);localLight.position.set(0,5,26);scene.add(localLight);const img=new Image();img.onload=()=>{const cv=$('#map'),ctx=cv.getContext('2d');ctx.drawImage(img,0,0,cv.width,cv.height);const [s,w,n,e]=T.bbox,x=(T.origin[0]-w)/(e-w)*cv.width,y=(n-T.origin[1])/(n-s)*cv.height;ctx.fillStyle='#faf4d4';ctx.beginPath();ctx.arc(x,y,5,0,Math.PI*2);ctx.fill();ctx.strokeStyle='#c59352';ctx.lineWidth=2;ctx.stroke()};img.src='/assets/satellite.jpg';focus('arrival',true);window.twin.ready=true;window.twin.terrainVertices=T.N*T.N;$('#loading i').style.width='100%';$('#loading').classList.add('hidden');}catch(e){window.twin.errors.push(String(e));$('#load-text').textContent='The scene could not load. Please reload to try again.';console.error(e)}}
document.querySelectorAll('[data-view]').forEach(b=>b.onclick=()=>focus(b.dataset.view));$('#explore').onclick=()=>focus('piazza');$('#landscape').onclick=()=>focus('landscape');$('#trees').onclick=()=>{forest.visible=!forest.visible;$('#trees').textContent=forest.visible?'Trees on':'Trees off';$('#trees').setAttribute('aria-pressed',forest.visible)};
for(const name of ['archive','sources']){$('#'+name).onclick=()=>$('#'+name+'-dialog').showModal();$('#'+name+'-dialog .close').onclick=()=>$('#'+name+'-dialog').close()}
controls.addEventListener('start',()=>transition=null);
function frameCamera(){camera.clearViewOffset();if(!['dining','chandelier','window','promenade','capitals','shutters','upper','lawn','pole'].includes(active)){if(innerWidth>=760)camera.setViewOffset(innerWidth,innerHeight,-innerWidth*.13,0,innerWidth,innerHeight);else camera.setViewOffset(innerWidth,innerHeight,0,-innerHeight*.16,innerWidth,innerHeight)}}
addEventListener('resize',()=>{frameCamera();camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();renderer.setSize(innerWidth,innerHeight)});
function animate(now){requestAnimationFrame(animate);if(transition){const t=Math.min((now-transition.start)/1800,1),s=t*t*(3-2*t);camera.position.lerpVectors(transition.from,transition.to,s);controls.target.lerpVectors(transition.oldTarget,transition.target,s);if(t===1)transition=null}controls.update();renderer.render(scene,camera);window.twin.drawCalls=renderer.info.render.calls;window.twin.triangles=renderer.info.render.triangles}focus('arrival',true);animate(0);start();

function setClearView(enabled){document.body.classList.toggle('clear-view',enabled);window.twin.clearView=enabled;$('#clear-view').setAttribute('aria-pressed',String(enabled));$('#clear-view').textContent=enabled?'Show controls':'Clear view';$('#clear-view').title=enabled?'Restore labels and controls (H or Escape)':'Hide panels to inspect the model (H)'}
$('#clear-view').onclick=()=>setClearView(!document.body.classList.contains('clear-view'));
addEventListener('keydown',e=>{if(e.repeat||e.ctrlKey||e.altKey||e.metaKey||document.querySelector('dialog[open]')||e.target.matches('input,textarea,select,[contenteditable]'))return;if(e.key.toLowerCase()==='h'){e.preventDefault();setClearView(!document.body.classList.contains('clear-view'))}else if(e.key==='Escape'&&document.body.classList.contains('clear-view'))setClearView(false)});

// Render a fixed reference angle once, independently of the visitor's orbit.
$('#compare').onclick=()=>{
  const panel=$('#east-render');
  const ref=new THREE.PerspectiveCamera(43,1024/823,.1,16000);
  ref.position.set(34,5,79);
  ref.lookAt(12,6,17);
  const viewport=renderer.getViewport(new THREE.Vector4());
  const width=Math.min(1024,viewport.z,viewport.w*ref.aspect);
  const height=width/ref.aspect;
  panel.width=Math.round(width*renderer.getPixelRatio());
  panel.height=Math.round(height*renderer.getPixelRatio());
  try{
    renderer.setViewport(0,0,width,height);
    renderer.render(scene,ref);
    const canvas=renderer.domElement;
    panel.getContext('2d').drawImage(canvas,0,canvas.height-panel.height,panel.width,panel.height,0,0,panel.width,panel.height);
  }finally{
    renderer.setViewport(viewport);
    renderer.render(scene,camera);
  }
  $('#photo').showModal();
};
$('#photo .close').onclick=()=>$('#photo').close();
