# Heroine v2: same Tripo model, now with Tripo AI animations (crouch idle, crouch walk, push) blended over
# the retargeted Manny locomotion. The director drives ABP_Hero2 variables Crouch, Push and Speed.
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from rig import *
H=P+'Hero2'
bp=u.load_asset('/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter')
sk=setup(H,'heroine_anims','Hero2',bp)
anims={}
for p in EAL.list_assets(H,True):
    o=EAL.load_asset(p)
    if isinstance(o,u.AnimSequence):anims[o.get_name()]=o
log('anims',list(anims))
def pick(*keys):
    for n,o in anims.items():
        if all(k in n.lower() for k in keys):return o
ci=pick('crouching','idle');cw=pick('sneak') or pick('crouched');ps=pick('push')
log('picked',ci and ci.get_name(),cw and cw.get_name(),ps and ps.get_name())
for a in (ci,cw,ps):
    if a:guard(lambda:setp(a,b_loop=True));save(a)
abp=u.load_asset(H+'/ABP_Hero2')
for n,t in [('Crouch','bool'),('Push','bool'),('Speed','float')]:
    if not hasattr(u.get_default_object(abp.generated_class()),n):B.add_member_variable(abp,n,B.get_basic_type_by_name(t))
B.compile_blueprint(abp)
rtg=u.load_asset(H+'/RTG_MannyToHero2')
src=f'''(animgraph `AnimGraph`
  (bind Copy (`RetargetPoseFromMesh` :`IKRetargeterAsset` "{rtg.get_path_name()}"))
  (bind CI (`SequencePlayer` :`Sequence` "{ci.get_path_name()}"))
  (bind CW (`SequencePlayer` :`Sequence` "{cw.get_path_name()}" :`PlayRate` (`KismetMathLibrary.FClamp` (/ (`self.Speed`) 170.0) 0.6 1.6)))
  (bind CB (`TwoWayBlend` :`A` CI :`B` CW :`Alpha` (`KismetMathLibrary.FClamp` (/ (`self.Speed`) 90.0) 0.0 1.0)))
  (bind PS (`SequencePlayer` :`Sequence` "{ps.get_path_name()}"))
  (bind PB (`BlendListByBool` :`bActiveValue` (`self.Push`) :`BlendPose_0` PS :`BlendPose_1` Copy :`BlendTime` [0.35 0.35]))
  (bind CR (`BlendListByBool` :`bActiveValue` (`self.Crouch`) :`BlendPose_0` CB :`BlendPose_1` PB :`BlendTime` [0.25 0.25]))
  (bind Out (`Root` :`Result` CR)))'''
r=u.get_default_object(u.AnimBlueprintDslToolset).call_method('Write',(abp.get_path_name(),src,''))
log('abp2',str(r)[:800].replace('\n',' | '))
B.compile_blueprint(abp);save(abp)
