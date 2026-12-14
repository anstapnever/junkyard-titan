import unreal as u
import math,random,sys,traceback
from pathlib import Path
ROOT=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).resolve()
SCRIPTS=ROOT.parent/'Scripts'
OUT=ROOT.parents[1]/'Renders'
def log(*args): u.log('BR: '+' '.join(str(a) for a in args))
def get(o,k):return o.get_editor_property(k)
def setp(o,**kw):
    for k,v in kw.items():o.set_editor_property(k,v)
    return o
def save(o):
    if not u.EditorAssetLibrary.save_loaded_asset(o,False):raise Exception('Cannot save '+str(o))
    return o
def findmethod(name):
    for c in dir(u):
        if c.startswith('GeometryScript_') and hasattr(getattr(u,c),name):return getattr(getattr(u,c),name)
    raise ValueError(name)
def guard(f):
    try:return f()
    except Exception:log('FAIL',traceback.format_exc().replace('\n',' | '))
D=u.get_default_object(u.BlueprintDslToolset)
B=u.BlueprintEditorLibrary
V=u.Vector
L=u.LinearColor
A=u.AssetToolsHelpers.get_asset_tools()
AS=u.get_editor_subsystem(u.EditorActorSubsystem)
LS=u.get_editor_subsystem(u.LevelEditorSubsystem)
def bp(name,parent=u.Actor):
    f=setp(u.BlueprintFactory(),parent_class=parent)
    return A.create_asset(name,'/Game/Titan',u.Blueprint,f)
def write(b,src):
    r=D.call_method('Write',(b.get_path_name(),src,''))
    log('WRITE',b.get_name(),str(r)[:320])
    B.compile_blueprint(b)
    return r
def spawn(c,xyz=(0,0,0),rot=(0,0,0),label=''):
    a=AS.spawn_actor_from_class(c,V(*xyz),u.Rotator(*rot))
    if label:a.set_actor_label(label)
    return a
