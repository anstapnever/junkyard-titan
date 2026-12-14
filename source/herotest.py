# -TitanHero: walks the player forward and photographs the heroine from behind and from the front.
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from dsl import *
def build():
    b=blueprint('BP_HeroTest')
    member(b,'Cam',B.get_object_reference_type(u.Actor))
    member(b,'Walking','bool')
    B.compile_blueprint(b)
    def front(k):return (f'(bind hl{k} '+loc+f') (bind cl{k} (+ hl{k} (350.00 -60.00 40.00))) '+
           C('Actor.K2_SetActorLocationAndRotation',S('Cam'),f'cl{k}',f'(`KismetMathLibrary.FindLookAtRotation` cl{k} (+ hl{k} (0.00 0.00 20.00)))','false','true'))
    seq=['(bind args (`KismetSystemLibrary.GetCommandLine`))']
    t=[delay(3.),tagged('LookCam','Cam'),shot('Hero_Back'),put('Walking','true'),delay(1.5),shot('Hero_BackWalk'),
       front(1),C('PlayerController.SetViewTargetWithBlend',pc,S('Cam'),0.,'"VTBlend_Linear"',0.,'false'),delay(.05),shot('Hero_FrontWalk'),
       put('Walking','false'),delay(1.2),front(2),delay(.1),shot('Hero_FrontIdle'),delay(.5),command('quit')]
    seq.append('(if (`KismetSystemLibrary.ParseParam` args "TitanHero") '+' '.join(t)+')')
    src=event('self.ReceiveBeginPlay',seq)+event('self.ReceiveTick',['(if (`self.Walking`) (`Pawn.AddMovementInput` '+hero+' (1.00 0.00 0.00) 1.0 false))'])
    apply(b,src,'BP_HeroTest')
    LS.load_level(P+'Junkyard')
    for a in AS.get_all_level_actors():
        if a.get_actor_label()=='W HeroTest':AS.destroy_actor(a)
    spawn(b.generated_class(),(0,0,0),label='W HeroTest')
    log('herotest saved',LS.save_current_level())
build()
