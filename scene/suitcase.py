import os,sys; _d=os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/lib.py').read())
a=sys.argv; mode,px,spp,out=a[1],int(a[2]),int(a[3]),a[4]
COB='#2447f0'; LIN='#ffc2d4'; LIN2='#ff9dba'; YEL='#ffd93b'; WHITE='#ffffff'; INK='#2a0f2b'; TEAL='#16b8a6'; RED='#ff4d3d'; SKY='#a9dcff'; CREAM='#fff3e2'
STEEL=mat('#e3e9ec',.16,.95); BRASS=mat('#f0b93a',.25,.85); GL=lambda c,r=.3,k=.5:mat(c,r,0,0,k)
def shell(w,d,h,t,m,floor=.1):
    o=box(-w/2,-d/2,0,w,d,h,m,0); 
    def rnd(o,r):
        b=o.modifiers.new('v','BEVEL'); b.width=r; b.segments=10; b.limit_method='WEIGHT'; at=o.data.attributes.new('bevel_weight_edge','FLOAT','EDGE')
        for e in o.data.edges:
            p,q=(o.data.vertices[i].co for i in e.vertices)
            if abs(p.z-q.z)>.01: at.data[e.index].value=1
    rnd(o,.42); c=box(-w/2+t,-d/2+t,floor,w-2*t,d-2*t,h+1,m,0); rnd(c,.32); c.hide_render=True; c.display_type='WIRE'
    x=o.modifiers.new('x','BOOLEAN'); x.object=c; x.operation='DIFFERENCE'; x.solver='EXACT'
    e=o.modifiers.new('e','BEVEL'); e.width=.035; e.segments=4; e.limit_method='ANGLE'; e.angle_limit=.7
    return o
def group(fn,loc=(0,0,0),rot=(0,0,0),pivot=(0,0,0)):
    before=set(bpy.data.objects); fn(); new=[o for o in bpy.data.objects if o not in before]
    e=bpy.data.objects.new('e',None); C.objects.link(e); e.location=pivot; bpy.context.view_layer.update()
    for o in new:
        if o.parent is None: o.parent=e; o.matrix_parent_inverse=e.matrix_world.inverted()
    e.location=(pivot[0]+loc[0],pivot[1]+loc[1],pivot[2]+loc[2]); e.rotation_euler=rot; return new
W,D,H=5.0,3.5,.66
def liner(d2,z,m): 
    o=shell(W-.12,D-.12,z,.09,m,.115); return o
def base():
    shell(W,D,H,.1,GL(COB,.35,.4)); o=liner(0,H-.1,mat(LIN,.8)); o.location.z+=.06
    for i in range(3): box(-W/2+.45,-D/2-.03,.1+i*.18,W-.9,.08,.075,GL(COB,.35,.4),.035)
    for i in range(3): box(W/2-.05,-D/2+.45,.1+i*.18,.08,D-.9,.075,GL(COB,.35,.4),.035)
    for x in(-1.45,1.45): box(x-.17,-D/2-.09,.36,.34,.12,.34,BRASS,.04)
    tube([(-.55,-D/2-.02,.42),(-.55,-D/2-.26,.42),(.55,-D/2-.26,.42),(.55,-D/2-.02,.42)],.065,INK); 
def lid():
    def f():
        shell(W,D,.5,.1,GL(COB,.35,.4)); o=liner(0,.42,mat(LIN,.8)); o.location.z+=.05
    # lid is modelled lying open side up behind the hinge, then tipped up
    n=group(f,rot=(math.radians(-78),0,0)); e=n[0].parent; e.location=(0,D/2+.36+.02,H-.02+1.68); e.rotation_euler=(math.radians(78),0,0)
    return n
def inlid(fn): # local: x right, y up the lid, z toward viewer out of the lid
    n=group(fn); e=n[0].parent; e.location=(0,D/2+.38,H-.02+1.68); e.rotation_euler=(math.radians(78),0,0); return n
def pocket():
    box(-W/2+.17,-D/2+.17,.13,W-.34,1.35,.2,mat(LIN2,.8),.06)
    box(-W/2+.17,-D/2+1.4,.12,W-.34,.14,.235,mat(RED,.6),.05)
F=.17
def rb(x,y,w,d,h,m,bev=.03,z=0): return box(x-w/2,y-d/2,z,w,d,h,m,bev)
def ask():
    def bub(col,q):
        def f():
            box(-.6,-.11,.22,1.2,.22,.86,GL(col),.2); o=cyl(-.25,0,0,.17,.3,GL(col),r2=.02,bev=0,v=32); o.rotation_euler=(math.pi,0,0); o.location=(-.28,0,.13); o.scale=(1,.62,1)
            if q: text('?',0,-.125,.63,.78,INK)
            else: [sph(-.27+i*.27,-.12,.65,.075,INK,(1,.4,1)) for i in range(3)]
        return f
    group(bub(WHITE,False),(.12,1.02,F+.5),(math.radians(-14),0,math.radians(-6))); group(bub(YEL,True),(-.42,.5,F+.1),(math.radians(-20),0,math.radians(5)))
def show():
    def f():
        rb(0,-.02,1.35,.92,.07,STEEL,.03); rb(0,.12,1.12,.42,.012,mat('#39424a',.5),.003,.07); rb(0,-.3,.4,.24,.01,mat('#b9c2c7',.4),.003,.07)
        def s():
            box(-.675,0,0,1.35,.06,.92,mat('#39424a',.4),.04); box(-.61,-.012,.07,1.22,.02,.78,mat('#1b2f9e',.4,0,.5),.01)
            for i,h in enumerate((.18,.3,.44,.58)): box(-.48+i*.25,-.03,.14,.16,.03,h,mat((SKY,SKY,SKY,YEL)[i],.4,0,.9),.01)
            
        g=group(s); e=g[0].parent; e.location=(0,.43,.07); e.rotation_euler=(math.radians(-17),0,0)
    n=group(f,(1.5,.36,F),(0,0,math.radians(-9))); [setattr(o,'scale',(.93,.93,.93)) for o in bpy.data.objects if o.type=='EMPTY' and o.parent is None and o.location.x==1.5]
def value():
    def f():
        rb(0,0,.95,1.32,.17,GL(TEAL),.07); rb(0,.42,.75,.28,.03,mat('#d8f7c9',.3,0,.25),.02,.165); 
        text('$42K',.0,.42,.2,.17,INK,rot=(0,0,0))
        for r in range(4):
            for c in range(3): rb(-.25+c*.25,.12-r*.2,.18,.14,.07,GL(YEL if (c==2 and r<3) else RED if (r==3 and c==2) else WHITE),.03,.15)
    group(f,(.2,-.62,F+.34),(math.radians(24),0,math.radians(7)))
def nxt():
    def f():
        rb(0,0,1.05,1.0,.16,GL(WHITE),.05); rb(0,.36,1.05,.28,.165,GL(RED),.05); 
        for x in(-.3,.3): cyl(x,.4,.1,.04,.16,STEEL)
        for r in range(3):
            for c in range(4): rb(-.33+c*.22,.1-r*.21,.14,.12,.02,mat('#e3dce6' if (r,c)!=(1,2) else YEL,.6),.015,.155)
        tube([(.02,-.11,.24),(.1,-.2,.24),(.3,.07,.24)],.035,INK,poly=True)
    group(f,(1.55,-.72,F+.3),(math.radians(24),0,math.radians(-8)))
def proof():
    def f():
        for r,x,c in((.07,-1.2,CREAM),(-.05,-1.12,WHITE)):
            o=box(-.62,-.85,0,1.24,1.75,.035,c,.02); o.location=(x,.1,.17 if c==WHITE else .13); o.rotation_euler=(0,0,r)
        def pg():
            cyl(.0,.52,.0,.24,.05,GL(YEL),bev=.015); 
            p=[(.17 if i%2==0 else .075) for i in range(10)]; me=bpy.data.meshes.new('s'); vs=[(p[i]*math.sin(i*math.pi/5),.52+p[i]*math.cos(i*math.pi/5),z) for z in(.045,.075) for i in range(10)]
            me.from_pydata(vs,[],[list(range(9,-1,-1)),list(range(10,20))]+[[i,(i+1)%10,10+(i+1)%10,10+i] for i in range(10)]); o=bpy.data.objects.new('s',me); C.objects.link(o); me.materials.append(GL(RED))
            for i,w in enumerate((.8,.62)): box(-.4,.13-i*.15,.0,w,.07,.02,'#d9ccd9',.005)
        g=group(pg); e=g[0].parent; e.location=(-1.12,.1,.21); e.rotation_euler=(0,0,-.05)
    return inlid(f)
def health():
    def f():
        k=INK
        tube([(-.42,.95,.07),(-.5,.55,.07),(-.36,.2,.07),(-.05,.1,.08),(.26,.2,.07),(.4,.55,.07),(.32,.95,.07)],.05,RED)
        for x,s in((-.42,1),(.32,-1)): tube([(x,.93,.07),(x+.02*s,1.1,.08),(x+.12*s,1.22,.12)],.03,STEEL); sph(x+.13*s,1.24,.13,.06,INK)
        tube([(-.05,.1,.08),(-.08,-.25,.07),(-.35,-.6,.07),(-.2,-.98,.07),(.2,-.95,.08),(.32,-.62,.1)],.05,RED)
        cyl(.36,-.4,.0,.27,.13,STEEL,bev=.04); cyl(.36,-.4,.12,.2,.04,GL(WHITE),bev=.015); cyl(.36,-.4,.15,.1,.03,GL(RED),bev=.01)
    group(f,(-1.5,-.12,F),(0,0,math.radians(8)))
def advice():
    def f():
        rb(.0,.0,1.0,1.35,.2,GL('#7a3cf0'),.05); rb(.03,-.02,.94,1.28,.13,WHITE,.02,.035); rb(0,0,1.0,1.35,.04,GL('#7a3cf0'),.02,.17); rb(0,.35,.6,.16,.015,YEL,.005,.205)
        bpy.ops.mesh.primitive_torus_add(major_radius=.4,minor_radius=.065,location=(.1,-.12,.42),major_segments=96,minor_segments=24); fin(bpy.context.object,GL(INK))
        cyl(.1,-.12,.4,.38,.03,mat('#cfeaff',.03,0,0,1,.92),bev=.01); o=cyl(0,0,0,.085,.75,GL(YEL),bev=.03); o.location=(-.36,-.68,.34); o.rotation_euler=(math.radians(82),0,math.radians(-40))
    group(f,(-1.45,-.2,F),(0,0,math.radians(9)))
def software():
    def f():
        for i in range(3):
            z=i*.36; rb(0,0,1.3,1.0,.32,GL((INK,'#45204a',INK)[i]),.06,z)
            for j in range(3): o=cyl(0,0,0,.045,.03,mat((TEAL,YEL,RED)[j] if i!=1 else TEAL,.3,0,2.2),bev=.005); o.location=(-.46+j*.15,-.5,z+.16); o.rotation_euler=(math.pi/2,0,0)
            for j in range(4): box(.12+j*.1,-.512,z+.08,.045,.03,.16,mat('#8d6a92',.5),.01)
    group(f,(-1.45,-.35,F),(0,0,math.radians(9)))
def food():
    def f():
        cyl(0,0,0,.82,.07,GL(WHITE),bev=.03,v=128); cyl(0,0,.06,.66,.03,STEEL,bev=.012,v=128)
        o=sph(0,0,.1,.6,STEEL,(1,1,.92)); 
        import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); [bm.verts.remove(v) for v in list(bm.verts) if v.co.z<-.001]; bm.to_mesh(o.data)
        cyl(0,0,.64,.06,.07,STEEL,bev=.01); sph(0,0,.77,.1,GL(RED))
    group(f,(-1.42,-.25,F))
LIFT=a[6] if len(a)>6 else ''
ITEMS=dict(ask=ask,show=show,value=value,next=nxt,proof=proof,health=health,advice=advice,software=software,food=food)
def catcher():
    bpy.ops.mesh.primitive_plane_add(size=80); g=bpy.context.object; g.is_shadow_catcher=True; g.data.materials.append(mat('#ffffff',.9))
def slab(w,d,h,z,c=COB):
    o=box(-w/2,-d/2,z,w,d,h,GL(c,.35,.4),0); b=o.modifiers.new('v','BEVEL'); b.width=.42; b.segments=10; b.limit_method='WEIGHT'; at=o.data.attributes.new('bevel_weight_edge','FLOAT','EDGE')
    for e in o.data.edges:
        p,q=(o.data.vertices[i].co for i in e.vertices)
        if abs(p.z-q.z)>.01: at.data[e.index].value=1
    e=o.modifiers.new('e','BEVEL'); e.width=.09; e.segments=5; e.limit_method='ANGLE'; e.angle_limit=.7; return o
def closed():
    def f():
        shell(W,D,H,.1,GL(COB,.35,.4)); o=shell(W,D,.6,.1,GL(COB,.35,.4)); o.rotation_euler=(math.pi,0,0); o.location=(0,0,H+.64)
        rb(0,0,W-.06,D-.06,.12,INK,.03,H-.04)
        for i in range(7): box(-W/2+.5,-D/2+.42+i*.42,H+.6,W-1.0,.16,.09,GL(COB,.35,.4),.045)
    n=group(f,rot=(math.radians(90),math.radians(90),0)); e=n[0].parent; e.location=(0,0,2.85)
    # after turning, long side stands up; front face looks at -y
tz=1.0
if mode=='closed':
    # upright suitcase built directly: x width 3.3, z height 4.4, y depth 1.3
    def body():
        slab(3.4,4.5,.7,0); slab(3.4,4.5,.7,.74); slab(3.3,4.4,.1,.67,INK)
        for i in range(6): box(-1.28+i*.46,-1.85,1.4,.2,3.7,.1,GL(COB,.35,.4),.05)
        for y in(-1.2,1.2): box(1.64,y-.2,.56,.13,.4,.34,BRASS,.04)
    n=group(body); e=n[0].parent; e.rotation_euler=(math.radians(90),0,0); e.location=(0,.72,2.55)
    for x in(-1.25,1.25):
        for y in(-.35,.35): cyl(0,0,0,.001,.001,INK,bev=0); o=cyl(0,0,0,.17,.16,GL(INK),bev=.04); o.rotation_euler=(0,math.pi/2,0); o.location=(x,y,.17); box(x-.13,y-.1,.2,.26,.2,.16,STEEL,.03)
    for x in(-.6,.6): cyl(x,.15,4.7,.05,1.35,STEEL,bev=.01)
    o=box(-.78,.02,5.95,1.56,.28,.24,GL(INK),.1)
    tube([(-.5,-.1,4.8),(-.45,-.1,5.0),(.45,-.1,5.0),(.5,-.1,4.8)],.075,INK)
    # tag
    def tag():
        o=box(-.4,-.04,-1.35,.8,.07,1.15,GL(YEL),.1); fdisc=cyl(0,0,0,.075,.09,GL(RED),bev=.01,rot=(math.pi/2,0,0)); fdisc.location=(0,-.03,-.36)
        text('5',0,-.05,-.85,.62,INK); tube([(0,-.05,-.36),(.06,-.1,-.12),(0,0,.1)],.02,WHITE)
    group(tag,(.5,-.86,4.98),(0,math.radians(-9),math.radians(4)))
    # stickers
    def st(x,z,r,c): o=cyl(0,0,0,r,.03,GL(c),bev=.01,rot=(math.pi/2,0,0),v=96); o.location=(x,-.815,z)
    catcher(); tz=2.9
else:
    cs=[]; b0=set(bpy.data.objects); base(); lid(); pk=inlid(pocket); caseobjs=[o for o in bpy.data.objects if o not in b0]
    if mode in ITEMS:
        ITEMS[mode]()
        for o in caseobjs: 
            if mode=='proof' and o in pk: o.is_holdout=True
            else: o.is_shadow_catcher=True
    if mode=='all':
        for k in('ask','show','value','next','proof',a[5]):
            b1=set(bpy.data.objects); ITEMS[k]()
            if k==LIFT:
                for e in [o for o in bpy.data.objects if o not in b1 and o.type=='EMPTY' and o.parent is None]:
                    if k=='proof': e.location=e.location+Vector((0,-.25,.62))
                    else: e.location=e.location+Vector((0,-.05,.62)); e.scale=(1.1,1.1,1.1)
    if mode not in ITEMS: catcher()
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); C.objects.link(co); S.camera=co; cam.lens=85
if mode=='closed': az,el,d,tgt=math.radians(24),math.radians(12),21,Vector((.1,0,3.05)); S.render.resolution_x=round(px*.72); S.render.resolution_y=px
else: az,el,d,tgt=math.radians(-11),math.radians(41),20.2,Vector((.08,.55,1.5)); S.render.resolution_x=px; S.render.resolution_y=round(px*.9)
def area(loc,to,e,sz,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=sz; l.color=col; o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); C.objects.link(o)
area((-7,-6,10),(0,0,1),1900,3,(1,.95,.88)); area((7,-7,6),(0,0,1.4),480,6,(.85,.92,1))
co.location=tgt+Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*d; co.rotation_euler=(tgt-co.location).to_track_quat('-Z','Y').to_euler()
wd=bpy.data.worlds.new('w'); S.world=wd; wd.use_nodes=True; bg=wd.node_tree.nodes.get('Background') or wd.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(.93,.95,1,1); bg.inputs[1].default_value=.8
S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=spp; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.03; S.cycles.use_denoising=True; S.cycles.max_bounces=6; S.cycles.sample_clamp_indirect=4; S.cycles.caustics_reflective=False; S.cycles.caustics_refractive=False
S.render.film_transparent=True; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.view_settings.view_transform='Khronos PBR Neutral'
if len(a)>7: x0,y0,x1,y1=map(float,a[7].split(',')); S.render.use_border=True; S.render.border_min_x=x0; S.render.border_max_x=x1; S.render.border_min_y=1-y1; S.render.border_max_y=1-y0
S.render.filepath=out; import time; t=time.time(); bpy.ops.render.render(write_still=True); print('TIME',round(time.time()-t))
