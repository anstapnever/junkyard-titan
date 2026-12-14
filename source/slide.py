# Slide animation (Tripo AI, "sitting on the floor leaning back, leg forward") on the Hero2 skeleton,
# then ABP_Hero2 gets a Slide branch on top of everything else. The director drives ABP_Hero2.Slide.
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from rig import *
H=P+'Hero2';D=H+'/Slide'
sk=find(H,u.SkeletalMesh)
SRC=next((SCRIPTS.parents[1]/'models'/'heroine_slide').glob('*.fbx'))
sl=find(D,u.AnimSequence) if EAL.does_directory_exist(D) else None
if not sl:
    ui=setp(u.FbxImportUI(),import_mesh=False,import_animations=True,import_materials=False,import_textures=False,
            skeleton=sk.skeleton,mesh_type_to_import=u.FBXImportType.FBXIT_SKELETAL_MESH,automated_import_should_detect_type=False)
    t=setp(u.AssetImportTask(),filename=str(SRC),destination_path=D,automated=True,save=True,replace_existing=True,options=ui)
    A.import_asset_tasks([t])
    sl=find(D,u.AnimSequence)
log('slide',sl and sl.get_path_name(),sl and sl.get_play_length())
guard(lambda:setp(sl,b_loop=True));save(sl)
anims={}
for p in EAL.list_assets(H,False):
    o=EAL.load_asset(p)
    if isinstance(o,u.AnimSequence):anims[o.get_name()]=o
def pick(*keys):
    for n,o in anims.items():
        if all(k in n.lower() for k in keys):return o
ci=pick('crouching','idle');cw=pick('sneak') or pick('crouched');ps=pick('push')
log('picked',ci and ci.get_name(),cw and cw.get_name(),ps and ps.get_name())
abp=u.load_asset(H+'/ABP_Hero2')
if not hasattr(u.get_default_object(abp.generated_class()),'Slide'):B.add_member_variable(abp,'Slide',B.get_basic_type_by_name('bool'))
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
  (bind SL (`SequencePlayer` :`Sequence` "{sl.get_path_name()}" :`StartPosition` 0.6))
  (bind SB (`BlendListByBool` :`bActiveValue` (`self.Slide`) :`BlendPose_0` SL :`BlendPose_1` CR :`BlendTime` [0.12 0.3]))
  (bind Out (`Root` :`Result` SB)))'''
r=u.get_default_object(u.AnimBlueprintDslToolset).call_method('Write',(abp.get_path_name(),src,''))
log('abp slide',str(r)[:800].replace('\n',' | '))
B.compile_blueprint(abp);save(abp)
