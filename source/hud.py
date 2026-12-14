# Quiet rust/brass HUD: objective top-left, key prompt bottom-centre, big title for story beats.
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from geo import *
W=u.get_editor_subsystem(u.WidgetBlueprintEditorSubsystem)
V2=u.Vector2D
PATH=P+'WBP_Titan'
UI=P+'UI'
def slate(c):return u.SlateColor(specified_color=L(*c))
def textures():
    out={}
    for f in sorted((SCRIPTS/'ui').glob('*.png')):
        t=setp(u.AssetImportTask(),filename=str(f),destination_path=UI,destination_name=f.stem,automated=True,save=True,replace_existing=True)
        A.import_asset_tasks([t])
        x=u.load_asset(UI+'/'+f.stem)
        guard(lambda:setp(x,compression_settings=u.TextureCompressionSettings.TC_EDITOR_ICON,mip_gen_settings=u.TextureMipGenSettings.TMGS_NO_MIPMAPS,lod_group=u.TextureGroup.TEXTUREGROUP_UI,never_stream=True,srgb=True))
        save(x);out[f.stem]=x
    log('ui textures',list(out))
    return out
MAPK=60.  # cm per minimap pixel; the map texture is 25 cm per texel
MW,MH=400.,240.  # rectangular minimap, bottom-left
def mapev():
    F='"Float (double-precision)"'
    def v2(a,b):return f'(`KismetMathLibrary.MakeVector2D` {a} {b})'
    def tr(n,a,b):return f'(`Widget.SetRenderTranslation` (`self.{n}`) {v2(a,b)})'
    def cl(dx,dy,n,pad=18.):
        # square clamp to the map edge so off-map targets sit on the rim
        rx,ry=MW/2-pad,MH/2-pad
        return (f'(bind {n}m (`KismetMathLibrary.FMax` (/ (`KismetMathLibrary.Abs` {dx}) {rx}) (/ (`KismetMathLibrary.Abs` {dy}) {ry})))'
                f' (bind {n}s (`KismetMathLibrary.FMin` 1.0 (/ 1.0 (`KismetMathLibrary.FMax` {n}m 0.001))))'
                + ' ' + tr(n.capitalize() if n!='bolt' else 'BoltDot',f'(* {dx} {n}s)',f'(* {dy} {n}s)'))
    return ('(event `MapUpdate` (params (PX :type '+F+') (PY :type '+F+') (Yaw :type '+F+') (TX :type '+F+') (TY :type '+F+') (HasT :type "Boolean") (BX :type '+F+') (BY :type '+F+') (HasB :type "Boolean"))\n'
            f'  {tr("MapImg",f"(- {MW/2} (/ (+ PY 14000.0) {MAPK}))",f"(- {MH/2} (/ (- 60000.0 PX) {MAPK}))")}\n'
            '  (`Widget.SetRenderTransformAngle` (`self.Arrow`) Yaw)\n'
            f'  {cl(f"(/ (- TY PY) {MAPK})",f"(/ (- PX TX) {MAPK})","marker")}\n'
            '  (`Widget.SetRenderOpacity` (`self.Marker`) (`KismetMathLibrary.SelectFloat` 1.0 0.0 HasT))\n'
            f'  {cl(f"(/ (- BY PY) {MAPK})",f"(/ (- PX BX) {MAPK})","bolt",12.)}\n'
            '  (`Widget.SetRenderOpacity` (`self.BoltDot`) (`KismetMathLibrary.SelectFloat` 1.0 0.0 HasB)))\n')
def build():
    if EAL.does_asset_exist(PATH):EAL.delete_asset(PATH)
    global hud,root
    hud=W.create_widget_blueprint(P[:-1],'WBP_Titan',u.UserWidget)
    root=W.create_and_add_widget(hud,u.CanvasPanel,'Frame').widget
    def widget(cls,name,x,y,w,h,parent=None,var=True):
        i=W.create_and_add_widget(hud,cls,name,parent or root)
        c=i.widget
        if var:W.toggle_widget_as_variable(hud,c,True)
        i.slot.set_position(V2(x,y));i.slot.set_size(V2(w,h))
        return c
    def text(name,s,x,y,w,h,sz,c,center=False,face='Bold',spacing=0,parent=None):
        a=widget(u.TextBlock,name,x,y,w,h,parent)
        f=get(a,'font');f.size=sz;f.typeface_font_name=face;f.letter_spacing=spacing
        ot=f.outline_settings;ot.outline_size=1;ot.outline_color=L(.02,.008,.002,.35);f.outline_settings=ot
        a.set_font(f);a.set_text(s);a.set_color_and_opacity(slate(c))
        a.set_shadow_color_and_opacity(L(.01,.004,0,.85));a.set_shadow_offset(V2(1.5,1.5))
        if center:setp(a,justification=u.TextJustify.CENTER)
        return a
    def bar(name,x,y,w,h,c):
        a=widget(u.Image,name,x,y,w,h,var=False)
        br=u.SlateBrush();br.draw_as=u.SlateBrushDrawType.IMAGE;a.set_brush(br)
        a.set_color_and_opacity(L(*c));return a
    def pic(name,tex,x,y,w,h,parent=None,tint=(1,1,1,1)):
        a=widget(u.Image,name,x,y,w,h,parent)
        br=u.SlateBrush();br.draw_as=u.SlateBrushDrawType.IMAGE
        if tex:br.resource_object=tex
        br.image_size=V2(w,h);a.set_brush(br);a.set_color_and_opacity(L(*tint))
        return a
    tx=textures()
    # Minimap, top right: north-up relief map that slides under a fixed player arrow.
    mx,my=56,1080-52-MH
    clip=widget(u.CanvasPanel,'MapClip',mx,my,MW,MH)
    guard(lambda:setp(clip,clipping=u.WidgetClipping.CLIP_TO_BOUNDS))
    pic('MapBack',None,0,0,MW,MH,clip,(.16,.09,.05,.92))
    tw,th=tx['T_Map'].blueprint_get_size_x(),tx['T_Map'].blueprint_get_size_y()
    pic('MapImg',tx['T_Map'],0,0,tw*25./MAPK,th*25./MAPK,clip,(1,1,1,.97))
    pic('BoltDot',tx['T_Dot'],MW/2-7,MH/2-7,14,14,clip,(.45,.9,1.,1.))
    pic('Marker',tx['T_Marker'],MW/2-17,MH/2-17,34,34,clip)
    pic('Arrow',tx['T_Arrow'],MW/2-14,MH/2-14,28,28,clip)
    pic('MapFrame',tx['T_MapFrame'],mx-10,my-10,MW+20,MH+20)
    brass=(1.,.72,.38,1.);bone=(.97,.93,.86,1.)
    bar('ObjTick',56,58,4,46,(.95,.55,.2,.95))
    text('ObjHead','JUNKYARD',74,52,600,24,13,(1.,.62,.3,.9),spacing=220)
    text('Objective','Wake the little robot',74,74,900,40,22,bone,face='Bold')
    text('Prompt','',460,930,1000,44,22,brass,center=True)
    text('Title','',160,420,1600,110,76,(1.,.8,.5,1.),center=True,spacing=260)
    text('Sub','',160,530,1600,50,24,bone,center=True,face='Regular',spacing=80)
    B.compile_blueprint(hud);save(hud)
    def label(n,v):return f'(`TextBlock.SetText` (`self.{n}`) (`KismetTextLibrary.Conv_StringToText` {v}))'
    def op(n,v):return f'(`Widget.SetRenderOpacity` (`self.{n}`) {v})'
    src=('(event `SetObjective` (params (Head :type "String") (Line :type "String")) '+label('ObjHead','Head')+' '+label('Objective','Line')+')\n'
         '(event `SetPrompt` (params (Line :type "String")) '+label('Prompt','Line')+')\n'
         '(event `SetTitle` (params (Head :type "String") (Line :type "String")) '+label('Title','Head')+' '+label('Sub','Line')+')\n'
         '(event `TitleFade` (params (Alpha :type "Float (double-precision)")) '+op('Title','Alpha')+' '+op('Sub','Alpha')+')\n'+mapev())
    (SCRIPTS/'WBP_Titan.dsl').write_text(src,encoding='utf-8')
    r=D.call_method('Write',(hud.get_path_name(),src,''))
    log('hud graph',str(r)[:300].replace('\n',' | '))
    B.compile_blueprint(hud);save(hud)
    log('hud ok')
build()
