# Dresses the world with the Tripo models: junkyard basin, canyon rock walls, rockfall, plaza levers, gate.
# Every actor is labelled 'W P ...' so world.py clears them; gameplay actors get tags the director looks up.
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from geo import *
from land import *
SM=u.get_editor_subsystem(u.StaticMeshEditorSubsystem) or u.EditorStaticMeshLibrary
rr=Random(77)
_cache={}
def mesh(name):
    if name in _cache:return _cache[name]
    m=None
    for p in EAL.list_assets(P+'Models/'+name,True):
        o=EAL.load_asset(p)
        if isinstance(o,u.StaticMesh):m=o;break
    if m and not _cache.get('col_'+name):
        if SM.get_simple_collision_count(m)==0:
            SM.add_simple_collisions(m,u.ScriptCollisionShapeType.BOX)
            bs=m.get_editor_property('body_setup')
            if bs:bs.set_editor_property('collision_trace_flag',u.CollisionTraceFlag.CTF_USE_SIMPLE_AS_COMPLEX)
            save(m)
        _cache['col_'+name]=True
    _cache[name]=m
    return m
count={}
def put(name,x,y,yaw=None,scale=1.,sink=.02,tags=(),z=None,pitch=0.,roll=0.,solid=True,shadow=True):
    m=mesh(name)
    if not m:log('missing',name);return None
    if yaw is None:yaw=rr.uniform(0,360)
    b=m.get_bounding_box()
    zz=(floorz(x,y) if z is None else z)-b.min.z*scale-sink*(b.max.z-b.min.z)*scale
    a=AS.spawn_actor_from_class(u.StaticMeshActor,V(x,y,zz),u.Rotator(roll,pitch,yaw))
    count[name]=count.get(name,0)+1
    a.set_actor_label('W P %s %d'%(name,count[name]))
    a.set_actor_scale3d(V(scale,scale,scale))
    c=a.static_mesh_component
    c.set_static_mesh(m)
    setp(c,cast_shadow=shadow)
    if not solid:c.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
    if name in ('crane','ship','windmill','scrap','sedan','container','drums','tires','lever','bolt','core','roboteye','robotarm','lantern','city','island'):guard(lambda:c.set_collision_response_to_channel(u.CollisionChannel.ECC_CAMERA,u.CollisionResponseType.ECR_IGNORE))
    if tags:setp(a,tags=list(tags))
    if tags:c.set_mobility(u.ComponentMobility.MOVABLE)
    return a
def junkyard():
    put('ship',9600,4100,62,26,sink=.12)
    put('crane',5300,-3300,35,17)
    put('windmill',3300,4200,210,14);put('windmill',11300,-4700,40,11.5)
    # The container sits over the hollow: its near face 130 cm before the pit, shifted so the pit is under one side.
    m=mesh('container');b=m.get_bounding_box();k=11.
    ex=(b.max.x-b.min.x)/2*k;ey=(b.max.y-b.min.y)/2*k;ox=(b.max.x+b.min.x)/2*k;oy=(b.max.y+b.min.y)/2*k
    face=PIT[0]-130.;cx=face+ex;cy=PIT[1]+.5*ey
    put('container',cx-ox,cy-oy,0,k,sink=.03,tags=['Lift'])
    import json
    (SCRIPTS/'push.json').write_text(json.dumps(dict(face=face,cx=cx,cy=cy,ex=ex,ey=ey,px=cx-ox,py=cy-oy)))
    log('container',face,cx,cy,ex,ey)
    put('core',PIT[0],PIT[1],0,.55,sink=.05,tags=['Core'])
    put('roboteye',3050,1350,140,.5,sink=.05,tags=['Eye','Part'])
    put('robotarm',9650,-850,60,.95,sink=.04,tags=['Arm','Part'])
    for x,y,yw in [(2600,-1900,35),(4300,2100,-80),(7700,1500,120),(8900,-2900,10),(10900,900,200),(12100,-1600,60),(1200,-3600,150)]:put('sedan',x,y,yw,4.6,sink=.08)
    for x,y in [(2200,-4300),(4200,-4800),(7500,-4300),(3800,5000),(6700,4400),(11700,3700),(9300,-5000),(-300,-3800),(-200,4100)]:put('scrap',x,y,None,rr.uniform(5.5,8.),sink=.06)
    for x,y in [(1900,-900),(5000,1300),(6900,-2300),(8400,600),(10200,-3700),(11500,-700),(2900,2600)]:put('drums',x,y,None,1.9)
    for x,y in [(1100,950),(3600,-1000),(6000,2700),(9300,2300),(12600,-600),(500,-1500)]:put('tires',x,y,None,1.5)
    for x,y,yw in [(3100,-3300,15),(8200,3700,95),(10500,-2000,170)]:put('container',x,y,yw,11)
def canyon():
    i=0
    for x in range(13400,39000,950):
        for side in (-1,1):
            if abs(x-GATE_X)<900:continue
            s=rr.uniform(13,22) if x<30000 else rr.uniform(20,32)
            y=path(x)+side*(halfwidth(x)+30*s+rr.uniform(150,450))
            put('rock',x+rr.uniform(-250,250),y,None,s,sink=.05,shadow=True)
            i+=1
    # loose boulders along the canyon floor edges
    for x in range(14200,26000,1700):
        side=rr.choice((-1,1))
        put('boulders',x,path(x)+side*(halfwidth(x)-250),None,rr.uniform(4,6.5),sink=.1)
    log('canyon rocks',i)
def rockfall():
    x=ROCKFALL_X;c=path(x);w=halfwidth(x)
    for k,dy in enumerate((-.68,0.,.68)):
        put('boulders',x+(k%2)*260,c+dy*w,rr.uniform(0,360),rr.uniform(15,18),sink=.08,tags=['Rockfall'])
def plaza():
    put('lever',29250,-1750,90,1.5,tags=['GateLever','LeverA'])
    put('lever',29250,1750,270,1.5,tags=['GateLever','LeverB'])
    put('gate',GATE_X-180,0,90,23,sink=0,tags=['Gate'])
    for x,y in [(27200,-2400),(27600,2300),(28700,-2900),(28500,3000)]:put('boulders',x,y,None,rr.uniform(3.5,5),sink=.1)
def lanterns():
    # Warm lantern posts along the canyon and the plaza: the light that makes the walk pleasant.
    side=1;n=0
    for x in range(13900,30000,1150):
        y=path(x)+side*(halfwidth(x)-130)
        a=put('lantern',x,y,90 if side>0 else 270,3.4,sink=.02,tags=['Lantern'])
        if a:
            b=a.get_actor_bounds(False)
            lp=(b[0].x,b[0].y-side*60,b[0].z+b[1].z*.55)
            lamp('Lantern',lp,(255,150,70,255),2600,14000.)
            n+=1
        side=-side
    log('lanterns',n)
def beam():
    # Bolt's laser: a glowing cylinder the director stretches from Bolt to the rockfall.
    a=AS.spawn_actor_from_class(u.StaticMeshActor,V(ROCKFALL_X-900,path(ROCKFALL_X),floorz(ROCKFALL_X)+200),u.Rotator(0,0,0))
    a.set_actor_label('W P beam');setp(a,tags=['Beam'])
    c=a.static_mesh_component;c.set_static_mesh(u.load_asset('/Engine/BasicShapes/Cylinder'))
    c.set_material(0,lookup('M_CoreGlow'));setp(c,cast_shadow=False);c.set_mobility(u.ComponentMobility.MOVABLE)
    c.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
    a.set_actor_hidden_in_game(True)
    for tag in ('Charge','Spark'):
        s_=AS.spawn_actor_from_class(u.StaticMeshActor,V(0,0,-5000),u.Rotator(0,0,0))
        s_.set_actor_label('W P '+tag.lower());setp(s_,tags=[tag])
        c=s_.static_mesh_component;c.set_static_mesh(u.load_asset('/Engine/BasicShapes/Sphere'))
        c.set_material(0,lookup('M_CoreGlow'));setp(c,cast_shadow=False);c.set_mobility(u.ComponentMobility.MOVABLE)
        c.set_collision_enabled(u.CollisionEnabled.NO_COLLISION);s_.set_actor_hidden_in_game(True)
def horizon():
    # Far beyond the dunes: a colossal city and floating islands, shown when the titan walks out.
    g=floorz(42000)
    for name,x,y,yaw,sc,z,sink in [('city',182000,-7000,200,1050,None,.12),
                              ('island',128000,30000,10,110,g+22000,0),('island',150000,-42000,120,170,g+32000,0),
                              ('island',118000,-12000,250,70,g+15000,0),('island',172000,38000,80,230,g+42000,0)]:
        a=put(name,x,y,yaw,sc,sink=sink,z=z,tags=['Horizon'],solid=False,shadow=False)
        if a:a.set_actor_hidden_in_game(True)
def lamp(tag,p,color,radius,intens=0.,attach=None):
    a=AS.spawn_actor_from_class(u.PointLight,V(*p),u.Rotator(0,0,0))
    a.set_actor_label('W P light '+tag);setp(a,tags=[tag])
    c=a.get_component_by_class(u.PointLightComponent)
    setp(c,light_color=u.Color(r=color[0],g=color[1],b=color[2],a=color[3]),attenuation_radius=radius,intensity=intens,cast_shadows=False,mobility=u.ComponentMobility.MOVABLE)
    guard(lambda:setp(c,intensity_units=u.LightUnits.UNITLESS))
    if attach:a.attach_to_actor(attach,'',u.AttachmentRule.KEEP_WORLD,u.AttachmentRule.KEEP_WORLD,u.AttachmentRule.KEEP_WORLD,False)
    return a
def story():
    bx,by=1750,480
    bolt=put('bolt',bx,by,200.,1.25,sink=.01,roll=24.,tags=['Bolt'])
    if bolt:
        bb=bolt.get_actor_bounds(False)
        lamp('BoltLight',(bb[0].x,bb[0].y,bb[0].z+bb[1].z*.55),(255,196,110,255),520,0.,bolt)
    for tag,lt,inten in (('Core','CoreLight',0.),('Eye','EyeLight',1400.),('Arm','ArmLight',1400.)):
        part=[a for a in AS.get_all_level_actors() if a.actor_has_tag(tag)]
        if part:
            cb=part[0].get_actor_bounds(False)
            lamp(lt,(cb[0].x,cb[0].y,cb[0].z+cb[1].z+40),(90,220,255,255),420,inten,part[0])
    lamp('BlastLight',(ROCKFALL_X-300,path(ROCKFALL_X),floorz(ROCKFALL_X)+500),(255,190,120,255),6000,0.)
    tx,ty,_=TITAN
    lamp('TitanLight',(tx-500,ty,floorz(tx)+650),(120,230,255,255),2600,0.)
def build():
    LS.load_level(P+'Junkyard')
    for a in AS.get_all_level_actors():
        if a.get_actor_label().startswith('W P '):AS.destroy_actor(a)
    junkyard();canyon();rockfall();plaza();story();lanterns();beam();horizon()
    log('props',count)
    log('saved',LS.save_current_level())
build()
