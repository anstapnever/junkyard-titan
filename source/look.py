# Scenic camera tour for checking the world: runs only with -TitanLook, saves Renders/Look_*.png, then quits.
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from dsl import *
VIEWS=[('Start',(-900,350,floorz(0)+260),(-4,8)),
       ('Basin',(2500,-3800,floorz(2500)+900),(-9,40)),
       ('CanyonIn',(13200,600,floorz(13200)+380),(-2,4)),
       ('Canyon',(18200,path(18200)-300,floorz(18200)+260),(3,2)),
       ('Plaza',(26800,-1500,floorz(26800)+420),(2,12)),
       ('Gate',(28600,200,floorz(28600)+300),(6,0)),
       ('Hall',(33000,-2400,floorz(33000)+500),(0,40)),
       ('Dunes',(41000,-600,floorz(41000)+400),(-3,0))]
def build():
    b=blueprint('BP_Look')
    member(b,'Cam',B.get_object_reference_type(u.Actor))
    B.compile_blueprint(b)
    seq=['(bind args (`KismetSystemLibrary.GetCommandLine`))']
    tour=[delay(4.),tagged('LookCam','Cam'),C('PlayerController.SetViewTargetWithBlend',pc,S('Cam'),0.,'"VTBlend_Linear"',0.,'false'),command('r.ScreenPercentage 100')]
    for n,p,(pi,ya) in VIEWS:
        tour+=[C('Actor.K2_SetActorLocationAndRotation',S('Cam'),vec(p),rot(pi,ya),'false','true'),delay(2.4),shot('Look_'+n)]
    tour+=[delay(.5),command('quit')]
    seq.append('(if (`KismetSystemLibrary.ParseParam` args "TitanLook") '+' '.join(tour)+')')
    apply(b,event('self.ReceiveBeginPlay',seq),'BP_Look')
    LS.load_level(P+'Junkyard')
    for a in AS.get_all_level_actors():
        if a.get_actor_label() in ('W Look','W LookCam'):AS.destroy_actor(a)
    cam=spawn(u.CameraActor,(0,0,500),label='W LookCam')
    setp(cam,tags=['LookCam'])
    c=cam.get_component_by_class(u.CameraComponent)
    guard(lambda:setp(c,field_of_view=75.,constrain_aspect_ratio=False))
    spawn(b.generated_class(),(0,0,0),label='W Look')
    log('look saved',LS.save_current_level())
build()
