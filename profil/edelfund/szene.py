# Blender-Szene (pip install bpy): python szene.py ausgabe.png groesse samples
import bpy, sys, math
from mathutils import Vector
out,res,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; col=sc.collection
def mat(name,c,metal,rough,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough
    for a,v in k.items(): b.inputs[a].default_value=v
    return m
black=mat('Karton',(.006,.006,.007),0,.5,**{'Specular IOR Level':.28})
gold=mat('Gold',(1.0,.56,.17),1,.18)
egold=mat('Gold matt',(1.0,.60,.13),1,.33)
red=mat('Hintergrund',(.20,.003,.012),0,.75,**{'Specular IOR Level':.12})
root=bpy.data.objects.new('Tasche',None); col.objects.link(root)
def add(name,data,m,parent=root):
    o=bpy.data.objects.new(name,data); o.data.materials.append(m); o.parent=parent; col.objects.link(o); return o
def bevel(o,w,s=4):
    b=o.modifiers.new('b','BEVEL'); b.width=w; b.segments=s; b.limit_method='ANGLE'; b.angle_limit=math.radians(25)
# Tasche
W,D,H=1.0,.40,2.15
def ring(z,w,d,ins): return [(-w,-d,z),(w,-d,z),(w-ins,0,z),(w,d,z),(-w,d,z),(-w+ins,0,z)]
v=ring(0,W,D,0)+ring(.55,W,D,.03)+ring(H,W,D*.92,.17)
f=[(5,4,3,2,1,0)]
for r in (0,6):
    for i in range(6): j=(i+1)%6; f.append((r+i,r+j,r+6+j,r+6+i))
me=bpy.data.meshes.new('t'); me.from_pydata(v,[],f); me.update()
bag=add('Korpus',me,black); s=bag.modifiers.new('s','SOLIDIFY'); s.thickness=.035; s.offset=-1; bevel(bag,.014)
# Griffe + Oesen
for y in (-1,1):
    c=bpy.data.curves.new('griff','CURVE'); c.dimensions='3D'; c.bevel_depth=.042; c.bevel_resolution=8; c.resolution_u=32
    sp=c.splines.new('BEZIER'); pts=[(-.42,H-.2),(0,H+.62),(.42,H-.2)]
    sp.bezier_points.add(2)
    for p,(x,z) in zip(sp.bezier_points,pts):
        off=.05 if z<H else (.03 if z<H+.3 else -.03)
        p.co=(x,y*(D*.925+off),z); p.handle_left_type=p.handle_right_type='FREE'; dx,dz=(.27,0) if x==0 else (0,.5 if x<0 else -.5); p.handle_left=(x-dx,p.co.y,z-dz); p.handle_right=(x+dx,p.co.y,z+dz)
    c.use_fill_caps=True
    add('Griff',c,gold)
    for x in (-.42,.42):
        bpy.ops.mesh.primitive_torus_add(major_radius=.066,minor_radius=.02,major_segments=64,minor_segments=20,location=(x,y*(D*.93+.008),H-.2),rotation=(math.pi/2,0,0))
        o=bpy.context.object; o.data.materials.append(gold); o.parent=root
        for q in o.data.polygons:q.use_smooth=True
# E-Zeichen: drei Balken + Stamm, schraeg geschnitten
t=.25; h=1.36; w=1.04; g=(h-3*t)/2; k=.085
P=[(0,0),(w-k,0),(w,t),(t,t),(t,t+g),(w-.25-k,t+g),(w-.25,2*t+g),(t,2*t+g),(t,h-t),(w-k,h-t),(w,h),(0,h)]
c=bpy.data.curves.new('E','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=.03; c.bevel_depth=.014; c.bevel_resolution=4
sp=c.splines.new('POLY'); sp.points.add(len(P)-1); sp.use_cyclic_u=True
for p,(x,y) in zip(sp.points,P): p.co=(x-w/2,y-h/2,0,1)
e=add('E',c,egold); e.location=(0,-D-.012,.90); e.rotation_euler=(math.pi/2,0,0)
root.rotation_euler=(0,0,math.radians(-27))
# Hohlkehle
n=24; R=2.2; prof=[(-9,0),(2.2,0)]+[(2.2+R*math.sin(a),R-R*math.cos(a)) for a in [math.pi/2*i/n for i in range(1,n+1)]]+[(2.2+R,12)]
v=[(x,y,z) for y,z in prof for x in (-14,14)]; f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(prof)-1)]
me=bpy.data.meshes.new('bg'); me.from_pydata(v,[],f); me.update()
for q in me.polygons:q.use_smooth=True
add('Hohlkehle',me,red,None)
# Licht
def area(loc,tgt,size,sy,en,c=(1,1,1)):
    l=bpy.data.lights.new('l','AREA'); l.shape='RECTANGLE'; l.size=size; l.size_y=sy; l.energy=en; l.color=c
    o=bpy.data.objects.new('l',l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); col.objects.link(o)
area((-3.6,-4.2,4.2),(0,0,1.2),2.2,3.2,200,(1,.95,.9))
area((4.2,-1.2,2.4),(0,0,1.2),.7,4,130,(1,.88,.8))
area((-3.8,1.2,2.6),(0,0,1.4),.6,4,200,(1,.8,.75))
area((0,.3,6.5),(0,.3,0),3,2,170)
area((0,1.6,3.6),(0,4.4,1.7),1.6,1.6,150,(1,.62,.55))
area((-5.2,-7,1.3),(0,-.4,1),3.4,3.0,330,(1,.93,.84))
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True
bn=next(n for n in wd.node_tree.nodes if n.type=='BACKGROUND'); bn.inputs[0].default_value=(.35,.28,.28,1); bn.inputs[1].default_value=.22
cam=bpy.data.cameras.new('c'); cam.lens=95; co=bpy.data.objects.new('c',cam); co.location=(0,-10.2,2.6)
co.rotation_euler=(Vector((0,0,1.33))-Vector(co.location)).to_track_quat('-Z','Y').to_euler(); col.objects.link(co); sc.camera=co
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=spp; sc.cycles.use_denoising=True
sc.render.resolution_x=sc.render.resolution_y=res; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.1
sc.render.filepath=out; bpy.ops.render.render(write_still=True)
