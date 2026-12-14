# Imports the synthesised WAVs into /Game/Titan/Audio and places looping wind + ambient pad in the level.
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from geo import *
DIR=P+'Audio'
def imp():
    for f in sorted((SCRIPTS/'audio').glob('*.wav')):
        t=setp(u.AssetImportTask(),filename=str(f),destination_path=DIR,destination_name=f.stem,automated=True,save=True,replace_existing=True)
        A.import_asset_tasks([t])
        w=u.load_asset(DIR+'/'+f.stem)
        if w and f.stem in ('Wind','Pad'):
            setp(w,looping=True);save(w)
        log('sound',f.stem,bool(w))
def ambience():
    LS.load_level(P+'Junkyard')
    for a in AS.get_all_level_actors():
        if a.get_actor_label().startswith('W Amb'):AS.destroy_actor(a)
    for n,vol in (('Wind',.55),('Pad',.32)):
        a=AS.spawn_actor_from_class(u.AmbientSound,V(0,0,300),u.Rotator(0,0,0))
        a.set_actor_label('W Amb '+n)
        c=a.get_component_by_class(u.AudioComponent)
        setp(c,sound=u.load_asset(DIR+'/'+n),volume_multiplier=vol,auto_activate=True,allow_spatialization=False,is_ui_sound=False)
    log('ambience saved',LS.save_current_level())
def classes():
    # Two volume groups for the pause menu sliders: Music (the pad) and SFX (everything else).
    out={}
    for n in ('Music','SFX'):
        if not EAL.does_asset_exist(DIR+'/'+n):A.create_asset(n,DIR,u.SoundClass,u.SoundClassFactory())
        out[n]=u.load_asset(DIR+'/'+n)
    if not EAL.does_asset_exist(DIR+'/Mix'):A.create_asset('Mix',DIR,u.SoundMix,u.SoundMixFactory())
    for f in sorted((SCRIPTS/'audio').glob('*.wav')):
        w=u.load_asset(DIR+'/'+f.stem)
        if w:setp(w,sound_class_object=out['Music' if f.stem=='Pad' else 'SFX']);save(w)
    for n in out.values():save(n)
    save(u.load_asset(DIR+'/Mix'));log('classes ok')
imp();classes();ambience()
