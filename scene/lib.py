import bpy, math, sys, random
from mathutils import Vector
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=bpy.context.collection
def srgb(h):
    h=h.lstrip('#'); v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4 for c in v]+[1]
M={}
def mat(h,rough=.6,metal=0,emit=0,coat=0,trans=0):
    k=(h,rough,metal,emit,coat,trans)
    if k in M: return M[k]
    m=bpy.data.materials.new(h); m.use_nodes=True; b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=srgb(h); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=srgb(h); b.inputs['Emission Strength'].default_value=emit
    if coat: b.inputs['Coat Weight'].default_value=coat
    if trans: b.inputs['Transmission Weight'].default_value=trans
    M[k]=m; return m
def fin(o,m,bev=0,seg=3,smooth=True):
    o.data.materials.append(m if not isinstance(m,str) else mat(m))
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'; b.harden_normals=False
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
        o.data.set_sharp_from_angle(angle=math.radians(35))
        o.modifiers.new('wn','WEIGHTED_NORMAL') if bev else None
    return o
def box(x,y,z,w,d,h,m,bev=.015,rot=None):   # x,y,z = min corner
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x+w/2,y+d/2,z+h/2)); o=bpy.context.object; o.scale=(w,d,h)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if rot: o.rotation_euler=rot
    return fin(o,m,min(bev,w/2.1,d/2.1,h/2.1))
def cyl(x,y,z,r,h,m,r2=None,bev=.01,rot=None,v=48):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=(x,y,z+h/2),vertices=v)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=h,location=(x,y,z+h/2),vertices=v)
    o=bpy.context.object
    if rot: o.rotation_euler=rot
    return fin(o,m,bev)
def sph(x,y,z,r,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=40,ring_count=24); o=bpy.context.object; o.scale=sc
    return fin(o,m)
def tube(pts,r,m,cyc=False,poly=False):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.use_fill_caps=True
    s=c.splines.new('POLY' if poly else 'NURBS'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_cyclic_u=cyc
    if not poly: s.use_endpoint_u=True; s.order_u=3
    o=bpy.data.objects.new('t',c); C.objects.link(o); c.materials.append(mat(m) if isinstance(m,str) else m); return o
def text(t,x,y,z,size,m,rot=(math.pi/2,0,0),ext=.004):
    c=bpy.data.curves.new('x','FONT'); c.body=t; c.size=size; c.extrude=ext; c.align_x='CENTER'; c.align_y='CENTER'
    try: c.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',check_existing=True)
    except Exception as e: print(e)
    o=bpy.data.objects.new('x',c); o.location=(x,y,z); o.rotation_euler=rot; C.objects.link(o); c.materials.append(mat(m)); return o
def light(x,y,z,e,col='#ffd9a0',r=.12):
    l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=srgb(col)[:3]; l.shadow_soft_size=r
    o=bpy.data.objects.new('p',l); o.location=(x,y,z); C.objects.link(o)
