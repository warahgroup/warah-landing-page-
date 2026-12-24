import bpy,sys,math,os
from mathutils import Vector
def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S=bpy.context.scene;S.render.engine='CYCLES';c=S.cycles
    c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=6;c.diffuse_bounces=3;c.glossy_bounces=4;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.caustics_reflective=False;c.caustics_refractive=False
    S.render.use_persistent_data=True;S.view_settings.exposure=.35
    S.view_settings.view_transform='AgX'
    try:S.view_settings.look='AgX - Medium High Contrast'
    except Exception as e:print(e)
    def mat(n):
        m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;return m,t,next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED')
    def ramp(t,a,b,p0,p1):
        r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=p0;e[1].position=p1;e[0].color=a;e[1].color=b;return r
    def noise(t,sc,det=4,stretch=None):
        co=t.nodes.new('ShaderNodeTexCoord');n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det
        mp=t.nodes.new('ShaderNodeMapping');t.links.new(co.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],n.inputs['Vector'])
        if stretch:mp.inputs['Scale'].default_value=stretch
        return n
    # honed black granite
    g,t,b=mat('granite');n=noise(t,170,3);r=ramp(t,(.008,.008,.009,1),(.085,.08,.07,1),.55,.78);t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color'])
    n2=noise(t,40,3);r2=ramp(t,(.26,)*3+(1,),(.44,)*3+(1,),.3,.7);t.links.new(n2.outputs[0],r2.inputs[0]);t.links.new(r2.outputs[0],b.inputs['Roughness'])
    # brushed brass
    br,t,b=mat('brass');b.inputs['Metallic'].default_value=1;b.inputs['Base Color'].default_value=(.60,.40,.165,1);n=noise(t,9,5,(1,1,40));r=ramp(t,(.22,)*3+(1,),(.38,)*3+(1,),.3,.7);t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Roughness'])
    # limestone table, plaster wall
    fl,t,b=mat('stone');n=noise(t,2.2,10);r=ramp(t,(.60,.56,.495,1),(.72,.68,.61,1),.3,.72);t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42
    wl,t,b=mat('wall');b.inputs['Base Color'].default_value=(.74,.70,.635,1);b.inputs['Roughness'].default_value=.95;n=noise(t,5,8);bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.10;t.links.new(n.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal'])
    dk,t,b=mat('card');b.inputs['Base Color'].default_value=(.05,.05,.05,1)
    def box(w,d,h,x,y,z,m,bev=.012):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z+h/2));o=bpy.context.object;o.scale=(w,d,h);bpy.ops.object.transform_apply(location=False,scale=True)
        if bev:
            k=o.modifiers.new('b','BEVEL');k.width=bev;k.segments=4;o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));w_=o.modifiers.new('n','WEIGHTED_NORMAL')
        o.data.materials.append(m);return o
    box(40,40,.4,0,0,-.4,fl,0);box(40,.2,14,0,5.2,0,wl,0)
    z=0;W=[2.05,1.80,1.56,1.33,1.11,.90];H=[.40,.36,.335,.31,.285,.26]
    box(2.35,2.35,.09,0,0,0,g,.01);z=.09;tiers=[]
    for w,h in zip(W,H):
        box(w-.10,w-.10,.035,0,0,z,br,.003);z+=.035
        box(w,w,h,0,0,z,g,.014);tiers.append((w,z+h/2))
        # fine vertical recesses with brass pins: pilaster rhythm of the old towers
        n=max(3,round(w/.29));
        for s in range(4):
            for i in range(1,n):
                p=(i/n-.5)*w;a=s*math.pi/2;v=Vector((p,-w/2-.001,0));v.rotate(__import__('mathutils').Euler((0,0,a)))
                o=box(.012,.012,h*.62,v.x,v.y,z+h*.19,br,0)
        z+=h
    box(.72,.72,.05,0,0,z,br,.004);z+=.05
    box(.58,.58,.20,0,0,z,br,.012);z+=.20;tiers.append((.58,z-.1))
    # turned finial
    pr=[(.21,0),(.21,.02),(.14,.04),(.085,.075),(.075,.10),(.13,.15),(.165,.21),(.155,.27),(.10,.325),(.05,.35),(.045,.375),(.075,.40),(.05,.43),(.026,.47),(.014,.56),(0,.64)]
    me=bpy.data.meshes.new('f');vs=[];fs=[];N=96
    for r_,h_ in pr:
        for k in range(N):vs.append((r_*math.cos(k*math.tau/N),r_*math.sin(k*math.tau/N),h_))
    for i in range(len(pr)-1):
        for k in range(N):fs.append((i*N+k,i*N+(k+1)%N,(i+1)*N+(k+1)%N,(i+1)*N+k))
    me.from_pydata(vs,[],fs);o=bpy.data.objects.new('f',me);S.collection.objects.link(o);o.location.z=z;me.materials.append(br);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));k=o.modifiers.new('s','SUBSURF');k.levels=k.render_levels=2
    # light: window sun with mullions, soft sky, warm bounce
    wd=bpy.data.worlds.new('w');S.world=wd;wd.use_nodes=True;bg=wd.node_tree.nodes['Background'];bg.inputs[0].default_value=(.80,.86,1,1);bg.inputs[1].default_value=.62
    def area(loc,to,size,sy,e,col):
        l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=size;l.size_y=sy;l.energy=e;l.color=col;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
    area((-7,-3,4.5),(0,0,1.2),4,5,330,(1,.95,.88));area((5.5,-1.5,3.5),(0,0,1.4),1.2,5,90,(1,.9,.78))
    l=bpy.data.lights.new('sun','SUN');l.angle=.012;l.energy=5.2;l.color=(1,.86,.68);sun=bpy.data.objects.new('sun',l);S.collection.objects.link(sun)
    # window frame parented to the sun
    fr=bpy.data.objects.new('frame',None);S.collection.objects.link(fr)
    def card(x,y,w,h):
        bpy.ops.mesh.primitive_plane_add(size=1);o=bpy.context.object;o.scale=(w,h,1);o.location=(x,y,0);o.parent=fr;o.data.materials.append(dk)
        for a in('visible_camera','visible_glossy','visible_diffuse'):setattr(o,a,False)
    X=[-3.1,-1.04,1.04,3.1]
    for x in X:card(x,0,.16,8)
    card(0,1.3,8,.12);card(0,-1.2,8,.12);card(-13.1,0,20,30);card(13.1,0,20,30);card(0,13.4,30,20);card(0,-13.6,30,20)
    cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_width=36
    return S,sun,fr,co,cam,bg,tiers
def setsun(sun,fr,az,el,dist=11,target=(0,0,1.3)):
    d=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)));q=(-d).to_track_quat('-Z','Y');sun.rotation_euler=q.to_euler();fr.location=Vector(target)+d*dist;fr.rotation_euler=q.to_euler()
def setcam(co,cam,az,dist,h,look,lens,sx=0,sy=0,f=0,focus=None):
    co.location=(math.sin(az)*dist,-math.cos(az)*dist,h);co.rotation_euler=(Vector(look)-co.location).to_track_quat('-Z','Y').to_euler();cam.lens=lens;cam.shift_x=sx;cam.shift_y=sy
    cam.dof.use_dof=bool(f)
    if f:cam.dof.aperture_fstop=f;cam.dof.focus_distance=(Vector(focus)-co.location).length
def seq(x,t):
    S,sun,fr,co,cam,bg,_=x;e=t*t*(3-2*t);R=math.radians
    setsun(sun,fr,R(-50+34*t),R(27+9*math.sin(t*math.pi*.8)))
    setcam(co,cam,R(28-34*e),10.8-.6*e,2.7-.55*e,(0,0,1.5),56,-.20,0)
def render(S,p,w,h,spp,q=92):
    S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=spp;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=q;S.render.filepath=p;bpy.ops.render.render(write_still=True)

def stills(x,k):
    S,sun,fr,co,cam,bg,_=x;R=math.radians
    if k=='edge':   # brass seam and granite, close
        setsun(sun,fr,R(-58),R(30));setcam(co,cam,R(24),4.2,1.75,(.1,-.55,1.12),105,0,0,2.0,(.35,-.8,1.15))
    if k=='crown':
        setsun(sun,fr,R(-46),R(26),11,(0,0,2.2));setcam(co,cam,R(-24),5.2,2.95,(0,0,2.72),100,-.24,0,2.4,(0,-.1,2.7))
    if k=='dusk':
        S.view_settings.exposure=-.15;bg.inputs[1].default_value=.14;sun.data.color=(1,.62,.34);setsun(sun,fr,R(-74),R(13));setcam(co,cam,R(-30),11.5,1.7,(0,0,1.75),52,.22,0)
