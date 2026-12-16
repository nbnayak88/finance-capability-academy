import xml.etree.ElementTree as ET,json,subprocess
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parent
js="const fs=require('fs'),vm=require('vm');const html=fs.readFileSync('index.html','utf8');const engine=html.slice(html.indexOf('<script>\\nconst W=')+8,html.lastIndexOf('</script>'));console.log(JSON.stringify(vm.runInNewContext(engine.slice(0,engine.indexOf('const $=id=>'))+';({W,L,roles,flows,replays,modelFiles})')))"
m=json.loads(subprocess.check_output(['node','-e',js],cwd=root,text=True))
NS={'bpmn':'http://www.omg.org/spec/BPMN/20100524/MODEL','bpmndi':'http://www.omg.org/spec/BPMN/20100524/DI','dc':'http://www.omg.org/spec/DD/20100524/DC','di':'http://www.omg.org/spec/DD/20100524/DI'}
for k,v in NS.items():ET.register_namespace(k,v)
def el(parent,prefix,tag,attrs={},text=None):
 node=ET.SubElement(parent,'{'+NS[prefix]+'}'+tag,{k:str(v) for k,v in attrs.items()});node.text=text;return node
def size(n):return (24,24) if n['type']=='gateway' else (15,15) if n['type'] in ('start','end') else (68,29)
def point(n,p):
 w,h=size(n);x,y=n['x'],n['y'];return {'l':(x-w,y),'r':(x+w,y),'t':(x,y-h),'b':(x,y+h)}[p]
def geometry(e,nodes):
 a=point(nodes[e['a']],e['ports'][0]);b=point(nodes[e['b']],e['ports'][1])
 if not e['via'] and a[0]!=b[0] and a[1]!=b[1]:
  x=(a[0]+b[0])/2;return [a,(x,a[1]),(x,b[1]),b]
 return [a]+e['via']+[b]
def shape(plane,bid,x,y,w,h,horizontal=None):
 a={'id':'DI_'+bid,'bpmnElement':bid}
 if horizontal is not None:a['isHorizontal']=str(horizontal).lower()
 o=el(plane,'bpmndi','BPMNShape',a);el(o,'dc','Bounds',dict(x=x,y=y,width=w,height=h));return o
def label(parent,x,y,w,h): o=el(parent,'bpmndi','BPMNLabel');el(o,'dc','Bounds',dict(x=x,y=y,width=w,height=h))
for k,f in enumerate(m['flows']):
 W=m['W'];H=f['bounds'][-1];names={n['id']:'Node_'+n['id'] for n in f['nodes']};nodes={n['id']:n for n in f['nodes']}
 d=ET.Element('{'+NS['bpmn']+'}definitions',{'id':'Definitions_GL_'+str(k+1),'targetNamespace':'https://successlabsacademy.com/bpmn/fi01/general-ledger','exporter':'SuccessLabs Academy','exporterVersion':'2.0'})
 proc=el(d,'bpmn','process',{'id':'Process_GL','name':f['title'],'isExecutable':'false'})
 el(proc,'bpmn','documentation',text=f['scenario']+' Illustrative learning model; not executable or SAP configuration guidance.')
 lane_set=el(proc,'bpmn','laneSet',{'id':'LaneSet_GL'})
 for role in range(len(f['bounds'])-1):
  lane=el(lane_set,'bpmn','lane',{'id':'Lane_'+str(role),'name':m['roles'][role]})
  for n in f['nodes']:
   if n['role']==role:el(lane,'bpmn','flowNodeRef',text=names[n['id']])
 for n in f['nodes']:
  typ={'start':'startEvent','end':'endEvent','gateway':'exclusiveGateway','task':'serviceTask' if n['kind']=='service' else 'userTask','exception':'userTask'}[n['type']]
  attrs={'id':names[n['id']],'name':n['title'].replace('|',' ')}
  ins=[i for i,e in enumerate(f['edges']) if e['b']==n['id']]
  outs=[i for i,e in enumerate(f['edges']) if e['a']==n['id']]
  if typ=='exclusiveGateway':attrs['gatewayDirection']='Diverging' if len(outs)>1 else 'Converging' if len(ins)>1 else 'Unspecified'
  o=el(proc,'bpmn',typ,attrs)
  el(o,'bpmn','documentation',text=n['detail'])
  for i in ins:el(o,'bpmn','incoming',text='Flow_'+str(i))
  for i in outs:el(o,'bpmn','outgoing',text='Flow_'+str(i))
 for i,e in enumerate(f['edges']):
  o=el(proc,'bpmn','sequenceFlow',{'id':'Flow_'+str(i),'sourceRef':names[e['a']],'targetRef':names[e['b']],**({'name':e['label']} if e['label'] else {})})
  if e['exception']:el(o,'bpmn','documentation',text='Illustrative exception or rework path.')
 collab=el(d,'bpmn','collaboration',{'id':'Collaboration_GL'})
 el(collab,'bpmn','participant',{'id':'Pool_GL','name':'OmniVerse Energy · General Ledger','processRef':'Process_GL'})
 diagram=el(d,'bpmndi','BPMNDiagram',{'id':'Diagram_GL','name':f['title']})
 plane=el(diagram,'bpmndi','BPMNPlane',{'id':'Plane_GL','bpmnElement':'Collaboration_GL'})
 shape(plane,'Pool_GL',0,0,W,H,True)
 for role in range(len(f['bounds'])-1):shape(plane,'Lane_'+str(role),30,f['bounds'][role],W-30,f['bounds'][role+1]-f['bounds'][role],True)
 for n in f['nodes']:
  w,h=size(n);o=shape(plane,names[n['id']],n['x']-w,n['y']-h,w*2,h*2)
  if n['type'] in ('start','end','gateway'):label(o,max(32,min(W-124,n['x']-62)),(n['y']-44 if n['title']=='Merge' else n['y']+h+3),124,25)
 for i,e in enumerate(f['edges']):
  o=el(plane,'bpmndi','BPMNEdge',{'id':'DI_Flow_'+str(i),'bpmnElement':'Flow_'+str(i)})
  pts=geometry(e,nodes)
  for x,y in pts:el(o,'di','waypoint',dict(x=x,y=y))
  if e['label'] and e['at']:label(o,e['at'][0]-48,e['at'][1]-10,96,20)
 ET.indent(d)
 path=root/m['modelFiles'][k];ET.ElementTree(d).write(path,encoding='utf-8',xml_declaration=True)
 # Parse generated XML and validate ID uniqueness, link and lane consistency, DI correspondence.
 t=ET.parse(path);r=t.getroot();ids=[x.attrib['id'] for x in r.iter() if 'id' in x.attrib];assert len(ids)==len(set(ids))
 for x in r.iter():
  for a in ('sourceRef','targetRef','processRef','bpmnElement'):
   if a in x.attrib:assert x.attrib[a] in ids,(path,a,x.attrib[a])
  if x.tag.rsplit('}',1)[-1] in ('incoming','outgoing','flowNodeRef'):assert x.text in ids
 assert len(r.findall('.//bpmn:sequenceFlow',NS))==len(f['edges'])
 assert len(r.findall('.//bpmndi:BPMNEdge',NS))==len(f['edges'])
 assert len(r.findall('.//bpmn:flowNodeRef',NS))==len(f['nodes'])
 for n in f['nodes']:
  w,h=size(n);assert f['bounds'][n['role']]<=n['y']-h and n['y']+h<=f['bounds'][n['role']+1]
 for e in f['edges']:
  pts=geometry(e,nodes)
  assert all(0<=x<=W and 0<=y<=H for x,y in pts)
  assert all(a[0]==b[0] or a[1]==b[1] for a,b in zip(pts,pts[1:]))
  for n in f['nodes']:
   if n['id'] in (e['a'],e['b']):continue
   w,h=size(n);x,y=n['x'],n['y'];xl,xr,yt,yb=x-w,x+w,y-h,y+h
   for p,q in zip(pts,pts[1:]):
    if p[0]==q[0] and xl<p[0]<xr and max(min(p[1],q[1]),yt)<min(max(p[1],q[1]),yb) or p[1]==q[1] and yt<p[1]<yb and max(min(p[0],q[0]),xl)<min(max(p[0],q[0]),xr):raise AssertionError((f['title'],e,n))
 print('PASS',path.name,len(f['nodes']),'nodes',len(f['edges']),'flows, XML references / DI and orthogonal routes')
