# Applies light/exposure tuning to the saved level without rebuilding the world.
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from geo import *
LS.load_level(P+'Junkyard')
for a in AS.get_all_level_actors():
    if isinstance(a,u.PostProcessVolume):
        st=get(a,'settings')
        setp(st,override_auto_exposure_min_brightness=True,auto_exposure_min_brightness=.12,override_auto_exposure_bias=True,auto_exposure_bias=.45)
        setp(a,settings=st);log('pp tuned')
    if isinstance(a,u.SkyLight):
        c=a.get_component_by_class(u.SkyLightComponent);c.set_intensity(3.0);log('sky tuned')
log('saved',LS.save_current_level())
