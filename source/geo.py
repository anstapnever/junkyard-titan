import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from br import *
from land import *
P='/Game/Titan/'
ME=u.MaterialEditingLibrary
EAL=u.EditorAssetLibrary
def lookup(name):return u.load_asset(P+name) if EAL.does_asset_exist(P+name) else None
def asset(name,cls,factory):
    return lookup(name) or A.create_asset(name,P[:-1],cls,factory())
def texture(name,srgb=False,masks=True):
    if not lookup(name):
        t=setp(u.AssetImportTask(),filename=str(SCRIPTS/(name+'.tga')),destination_path=P[:-1],automated=True,save=True,replace_existing=True)
        A.import_asset_tasks([t])
        o=lookup(name)
        setp(o,srgb=srgb)
        if masks:setp(o,compression_settings=u.TextureCompressionSettings.TC_MASKS)
        save(o)
    return lookup(name)
class Graph:
    def __init__(s,name,fresh=True,**props):
        s.name=name
        s.m=asset(name,u.Material,u.MaterialFactoryNew)
        if fresh:ME.delete_all_material_expressions(s.m)
        if props:setp(s.m,**props)
    def node(s,tp,x=0,y=0,**kw):return setp(ME.create_material_expression(s.m,getattr(u,'MaterialExpression'+tp),x,y),**kw)
    def link(s,a,b,pin='',out=''):
        if not ME.connect_material_expressions(a,out,b,pin):raise RuntimeError(s.name+' link '+pin)
    def out(s,a,prop,o=''):
        if not ME.connect_material_property(a,o,getattr(u.MaterialProperty,'MP_'+prop)):raise RuntimeError(s.name+' prop '+prop)
    def code(s,src,fields,kind=3,x=-500,y=0,extra=()):
        t={1:u.CustomMaterialOutputType.CMOT_FLOAT1,2:u.CustomMaterialOutputType.CMOT_FLOAT2,3:u.CustomMaterialOutputType.CMOT_FLOAT3,4:u.CustomMaterialOutputType.CMOT_FLOAT4}[kind]
        h=s.node('Custom',x,y,code=src,output_type=t,inputs=[setp(u.CustomInput(),input_name=n) for n,_ in fields])
        if extra:setp(h,additional_outputs=[setp(u.CustomOutput(),output_name=n,output_type=k) for n,k in extra])
        for n,a in fields:s.link(a,h,n)
        return h
    def const(s,v,x=-200,y=0):
        if isinstance(v,(int,float)):return s.node('Constant',x,y,r=float(v))
        return s.node('Constant3Vector',x,y,constant=L(*v,1.))
    def done(s):
        log('material',s.name)
        return save(s.m)
def bake(name,m,mat,collide=False,nanite=True,uvscale=.001):
    path=P+'SM_'+name
    log('mesh',name,len(m.p),len(m.t))
    b=u.GeometryScriptSimpleMeshBuffers()
    b.vertices=[V(*p) for p in m.p]
    b.vertex_colors=[L(*c,1) for c in m.c]
    b.triangles=[u.IntVector(*t) for t in m.t]
    b.uv0=[u.Vector2D(x*uvscale,y*uvscale) for x,y,z in m.p]
    dm=u.DynamicMesh()
    findmethod('append_buffers_to_mesh')(dm,b)
    if EAL.does_asset_exist(path):EAL.delete_asset(path)
    opt=setp(u.GeometryScriptCreateNewStaticMeshAssetOptions(),enable_nanite=nanite,enable_collision=collide,enable_recompute_normals=True,enable_recompute_tangents=True,collision_mode=u.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
    sm,result=findmethod('create_new_static_mesh_asset_from_mesh')(dm,path,opt)
    if not sm:raise RuntimeError(str(result))
    sm.set_material(0,mat)
    return save(sm)
def place(sm,p=(0,0,0),name='',tags=(),scale=1,rot=(0,0,0),hidden=False,solid=False,movable=False,shadow=True):
    actor=spawn(u.StaticMeshActor,p,rot,label=name or sm.get_name())
    comp=actor.static_mesh_component
    comp.set_mobility(u.ComponentMobility.MOVABLE if movable else u.ComponentMobility.STATIC)
    comp.set_static_mesh(sm)
    if solid:comp.set_collision_profile_name('BlockAll')
    else:comp.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
    if not shadow:comp.set_cast_shadow(False)
    if scale!=1:actor.set_actor_scale3d(V(*((scale,)*3 if not isinstance(scale,tuple) else scale)))
    if hidden:actor.set_actor_hidden_in_game(True)
    if tags:setp(actor,tags=list(tags))
    return actor
