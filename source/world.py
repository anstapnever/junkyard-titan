import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from mats import *
MAP=P+'Junkyard'
def level():
    if not EAL.does_asset_exist(MAP):LS.new_level(MAP)
    LS.load_level(MAP)
    for a in AS.get_all_level_actors():
        if a.get_actor_label().startswith('W ') or a.get_class().get_name() in ('PlayerStart','SkyLight','SkyAtmosphere','DirectionalLight','ExponentialHeightFog','PostProcessVolume','VolumetricCloud','WorldDataLayers','StaticMeshActor'):
            if a.get_class().get_name()!='WorldDataLayers':AS.destroy_actor(a)
def lights():
    sun=spawn(u.DirectionalLight,(0,0,20000),(0,-13.5,235),label='W Sun')
    c=sun.get_component_by_class(u.DirectionalLightComponent)
    c.set_mobility(u.ComponentMobility.MOVABLE)
    c.set_intensity(9.0)
    c.set_light_color(L(1.,.93,.84,1))
    guard(lambda:setp(c,atmosphere_sun_light=True,light_source_angle=1.2,volumetric_scattering_intensity=1.6,dynamic_shadow_distance_movable_light=12000.))
    guard(lambda:setp(c,enable_light_shaft_bloom=True,bloom_scale=.12,bloom_threshold=1.6,bloom_max_brightness=12.))
    guard(lambda:setp(c,cast_cloud_shadows=True,cloud_shadow_strength=.4))
    setp(sun,tags=['Sun'])
    spawn(u.SkyAtmosphere,label='W Atmosphere')
    a=[x for x in AS.get_all_level_actors() if isinstance(x,u.SkyAtmosphere)][0].get_component_by_class(u.SkyAtmosphereComponent)
    guard(lambda:setp(a,rayleigh_scattering_scale=.0331*1.15,mie_scattering_scale=.006,mie_anisotropy=.82,multi_scattering_factor=1.1))
    guard(lambda:setp(a,mie_scattering=L(.9,.75,.6,1),mie_absorption=L(.4,.45,.6,1)))
    sky=spawn(u.SkyLight,(0,0,5000),label='W Skylight')
    s=sky.get_component_by_class(u.SkyLightComponent)
    s.set_mobility(u.ComponentMobility.MOVABLE)
    s.set_intensity(3.0)
    guard(lambda:setp(s,real_time_capture=True))
    fog=spawn(u.ExponentialHeightFog,(0,0,-300),label='W Fog')
    f=fog.get_component_by_class(u.ExponentialHeightFogComponent)
    f.set_fog_density(.0045);f.set_fog_height_falloff(.14)
    f.set_volumetric_fog(True)
    guard(lambda:setp(f,start_distance=900.,volumetric_fog_distance=16000.,volumetric_fog_scattering_distribution=.78,volumetric_fog_extinction_scale=.45,volumetric_fog_albedo=u.Color(255,214,170,255)))
    guard(lambda:setp(f,fog_inscattering_luminance=L(.35,.22,.16,1),directional_inscattering_luminance=L(.6,.33,.15,1),directional_inscattering_exponent=10.,directional_inscattering_start_distance=2500.))
    cloud=spawn(u.VolumetricCloud,label='W Clouds')
    c=cloud.get_component_by_class(u.VolumetricCloudComponent)
    c.set_material(u.load_asset('/Engine/EngineSky/VolumetricClouds/m_SimpleVolumetricCloud_Inst'))
    c.set_layer_bottom_altitude(4.2);c.set_layer_height(3.2)
    guard(lambda:c.set_view_sample_count_scale(.45));guard(lambda:c.set_shadow_view_sample_count_scale(.3))
    pp=spawn(u.PostProcessVolume,label='W Grade')
    setp(pp,unbound=True,priority=1.)
    st=get(pp,'settings')
    def opt(n,v):
        try:setp(st,**{'override_'+n:True,n:v})
        except Exception as ex:log('pp',n,str(ex)[:120])
    for k,v in [('bloom_intensity',.55),('bloom_threshold',1.),('vignette_intensity',.32),('lens_flare_intensity',.06),
                ('auto_exposure_bias',.45),('auto_exposure_min_brightness',.06),('auto_exposure_max_brightness',4.),('auto_exposure_speed_up',2.5),('auto_exposure_speed_down',2.),
                ('white_temp',6100.),('color_saturation',u.Vector4(1,1,1,1.1)),('color_contrast',u.Vector4(1,1,1,1.06)),
                ('color_gain_shadows',u.Vector4(.92,.97,1.1,1)),('film_toe',.6),('local_exposure_highlight_contrast_scale',.8),('local_exposure_shadow_contrast_scale',.82),
                ('film_grain_intensity',0.),('motion_blur_amount',0.),('depth_of_field_focal_distance',0.),('depth_of_field_fstop',32.),('scene_fringe_intensity',0.),('chromatic_aberration_start_offset',1.)]:opt(k,v)
    setp(pp,settings=st)
def ground():
    mat=lookup('M_Desert') or desert()
    place(bake('Desert',terrain(),mat,True,True),name='W Desert',solid=True)
    place(bake('Mesas',mesas(),mat,False,True),name='W Mesas')
if __name__=='__main__':
    desert();glow('M_CoreGlow',(.25,.85,1.),40.)
    level();ground();lights()
    spawn(u.PlayerStart,(0,0,floorz(0)+110),(0,0,0),label='W Start')
    log('Saved',LS.save_current_level(),len(AS.get_all_level_actors()))
