# Movement tuning on the character Blueprints: faster walk, crouch allowed, snappier acceleration.
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from geo import *
sds=u.get_engine_subsystem(u.SubobjectDataSubsystem);L_=u.SubobjectDataBlueprintFunctionLibrary
def cmc(bp):
    for h in sds.k2_gather_subobject_data_for_blueprint(bp):
        o=L_.get_object(L_.get_data(h))
        if isinstance(o,u.CharacterMovementComponent):return o
for path,walk,crouch,acc in (('/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter',860.,300.,2600.),(P+'BP_TitanPawn',820.,300.,1400.)):
    bp=u.load_asset(path);c=cmc(bp)
    setp(c,max_walk_speed=walk,max_walk_speed_crouched=crouch,max_acceleration=acc,braking_deceleration_walking=2400.)
    nav=c.get_editor_property('nav_agent_props')
    for k in ('can_crouch','b_can_crouch'):
        try:nav.set_editor_property(k,True);break
        except Exception as ex:log('nav',k,str(ex)[:80])
    c.set_editor_property('nav_agent_props',nav)
    guard(lambda:setp(c,crouched_half_height=62.))
    log('cmc',path,c.get_editor_property('max_walk_speed'),c.get_editor_property('nav_agent_props'))
    B.compile_blueprint(bp);save(bp)
