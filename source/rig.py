# Shared pipeline: Tripo-rigged FBX -> IK rigs + Manny retargeter -> retarget AnimBP -> body on a Character Blueprint.
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from geo import *
def find(path,cls):
    for p in EAL.list_assets(path,True):
        o=EAL.load_asset(p)
        if isinstance(o,cls):return o
def mesh(H,SRC):
    m=find(H,u.SkeletalMesh)
    if m:return m
    t=setp(u.AssetImportTask(),filename=str(SRC),destination_path=H,automated=True,save=True,replace_existing=True)
    A.import_asset_tasks([t])
    m=find(H,u.SkeletalMesh)
    b=m.get_bounds();log('bounds',H,b.box_extent,b.origin)
    return m
def obtain(H,name,cls,f):
    path=H+'/'+name
    if EAL.does_asset_exist(path):return u.load_asset(path)
    return A.create_asset(name,H,cls,f)
def ikrig(H,name,sk):
    r=obtain(H,name,u.IKRigDefinition,u.IKRigDefinitionFactory())
    c=u.IKRigController.get_controller(r)
    c.set_skeletal_mesh(sk)
    ok=c.apply_auto_generated_retarget_definition()
    guard(lambda:c.apply_auto_fbik())
    log('ikrig',name,ok,[str(x) for x in c.get_retarget_chains()][:20])
    return save(r)
def retargeter(H,rname,src,dst,srcmesh,dstmesh):
    r=obtain(H,rname,u.IKRetargeter,u.IKRetargetFactory())
    c=u.IKRetargeterController.get_controller(r)
    if c.get_num_retarget_ops()==0:guard(lambda:c.add_default_ops())
    c.set_ik_rig(u.RetargetSourceOrTarget.SOURCE,src)
    c.set_ik_rig(u.RetargetSourceOrTarget.TARGET,dst)
    guard(lambda:c.set_preview_mesh(u.RetargetSourceOrTarget.SOURCE,srcmesh))
    guard(lambda:c.set_preview_mesh(u.RetargetSourceOrTarget.TARGET,dstmesh))
    guard(lambda:c.assign_ik_rig_to_all_ops(u.RetargetSourceOrTarget.SOURCE,src))
    guard(lambda:c.assign_ik_rig_to_all_ops(u.RetargetSourceOrTarget.TARGET,dst))
    guard(lambda:c.auto_map_chains(u.AutoMapChainType.FUZZY,True))
    guard(lambda:c.auto_align_all_bones(u.RetargetSourceOrTarget.TARGET))
    return save(r)
def anim(H,aname,sk,rtg):
    f=setp(u.AnimBlueprintFactory(),target_skeleton=sk.skeleton,parent_class=u.AnimInstance)
    guard(lambda:setp(f,preview_skeletal_mesh=sk))
    a=obtain(H,aname,u.AnimBlueprint,f)
    AD=u.get_default_object(u.AnimBlueprintDslToolset)
    src=f'''(animgraph `AnimGraph`
  (bind Copy (`RetargetPoseFromMesh` :`IKRetargeterAsset` "{rtg.get_path_name()}"))
  (bind Out (`Root` :`Result` Copy)))'''
    r=AD.call_method('Write',(a.get_path_name(),src,''))
    log('abp',str(r)[:600].replace('\n',' | '))
    B.compile_blueprint(a)
    return save(a)
def character(bp,sk,abp):
    sds=u.get_engine_subsystem(u.SubobjectDataSubsystem)
    L_=u.SubobjectDataBlueprintFunctionLibrary
    hs=sds.k2_gather_subobject_data_for_blueprint(bp)
    byname={}
    for h in hs:
        o=L_.get_object(L_.get_data(h))
        if o:byname[o.get_name()]=(h,o)
    log('components',list(byname))
    meshh,manny=[v for k,v in byname.items() if isinstance(v[1],u.SkeletalMeshComponent) and not k.startswith('HeroBody')][0]
    hero=[v for k,v in byname.items() if k.startswith('HeroBody')]
    if not hero:
        nh,fail=sds.add_new_subobject(setp(u.AddNewSubobjectParams(),parent_handle=meshh,new_class=u.SkeletalMeshComponent,blueprint_context=bp))
        sds.rename_subobject(nh,'HeroBody')
        comp=L_.get_object(L_.get_data(nh))
    else:comp=hero[0][1]
    comp.set_editor_property('skeletal_mesh_asset',sk) if hasattr(comp,'skeletal_mesh_asset') else comp.set_skeletal_mesh(sk)
    setp(comp,animation_mode=u.AnimationMode.ANIMATION_BLUEPRINT,anim_class=abp.generated_class())
    guard(lambda:setp(comp,cast_shadow=True,visibility_based_anim_tick_option=u.VisibilityBasedAnimTickOption.ALWAYS_TICK_POSE_AND_REFRESH_BONES))
    k=176/(sk.get_bounds().box_extent.z*2)
    comp.set_editor_property('relative_scale3d',V(k,k,k))
    log('hero scale',k)
    setp(manny,visible=False)
    guard(lambda:setp(manny,visibility_based_anim_tick_option=u.VisibilityBasedAnimTickOption.ALWAYS_TICK_POSE_AND_REFRESH_BONES,cast_shadow=False))
    B.compile_blueprint(bp);save(bp)
    log('character ok')
MANNY='/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple'
def setup(H,srcdir,tag,bp):
    SRC=next((SCRIPTS.parents[1]/'models'/srcdir).glob('*.fbx'))
    sk=mesh(H,SRC)
    b=sk.get_bounds();log(tag,'size cm',b.box_extent.z*2)
    mannymesh=u.load_asset(MANNY)
    src=ikrig(H,'IK_Manny',mannymesh);dst=ikrig(H,'IK_'+tag,sk)
    rtg=retargeter(H,'RTG_MannyTo'+tag,src,dst,mannymesh,sk)
    abp=anim(H,'ABP_'+tag,sk,rtg)
    character(bp,sk,abp)
    return sk
