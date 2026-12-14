# Titan: a copy of the player character with the Tripo-rigged mech as its body; placed sleeping in the hall.
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from rig import *
from land import TITAN,floorz
SCALE=float(os.environ.get('TITAN_SCALE','5.2'))
dst=P+'BP_TitanPawn'
if not EAL.does_asset_exist(dst):EAL.duplicate_asset('/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter',dst)
bp=u.load_asset(dst)
setup(P+'TitanBody','titan_src','Titan',bp)
LS.load_level(P+'Junkyard')
for a in AS.get_all_level_actors():
    if a.get_actor_label()=='W Titan':AS.destroy_actor(a)
x,y,_=TITAN
t=AS.spawn_actor_from_class(bp.generated_class(),V(x,y,floorz(x,y)+96*SCALE+20),u.Rotator(0,0,180))
t.set_actor_label('W Titan');t.set_actor_scale3d(V(SCALE,SCALE,SCALE));setp(t,tags=['Titan'])
guard(lambda:setp(t,auto_possess_player=u.AutoReceiveInput.DISABLED,auto_possess_ai=u.AutoPossessAI.DISABLED))
log('titan saved',LS.save_current_level())
