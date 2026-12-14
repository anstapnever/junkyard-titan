# Imports Tripo GLB files from ../../models into /Game/Titan/Models/<name>, Nanite on.
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from geo import *
MODELS=SCRIPTS.parents[1]/'models'
DEST=P+'Models'
def import_one(f):
    name=f.stem
    dest=DEST+'/'+name
    if EAL.does_directory_exist(dest):
        if any(isinstance(EAL.load_asset(p),u.StaticMesh) for p in EAL.list_assets(dest,True)):
            log('skip',name);return
        EAL.delete_directory(dest)
    t=setp(u.AssetImportTask(),filename=str(f),destination_path=dest,destination_name='SM_'+name,automated=True,save=True,replace_existing=True)
    A.import_asset_tasks([t])
    got=list(t.get_editor_property('imported_object_paths') or [])
    log('imported',name,len(got))
    for p in EAL.list_assets(dest,True):
        o=EAL.load_asset(p)
        if isinstance(o,u.StaticMesh):
            ns=o.get_editor_property('nanite_settings')
            ns.set_editor_property('enabled',True)
            guard(lambda:ns.set_editor_property('keep_percent_triangles',1.))
            o.set_editor_property('nanite_settings',ns)
            b=o.get_bounding_box()
            log('mesh',name,o.get_name(),'min',b.min,'max',b.max)
            save(o)
names=os.environ.get('TITAN_ONLY','').split(',') if os.environ.get('TITAN_ONLY') else (sys.argv[1:] or None)
for f in sorted(MODELS.glob('*.glb')):
    if names and f.stem not in names:continue
    guard(lambda:import_one(f))
