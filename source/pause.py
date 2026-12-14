# ESC menu: resume, music and sound sliders, quit. Pauses the game while open.
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from geo import *
W=u.get_editor_subsystem(u.WidgetBlueprintEditorSubsystem)
V2=u.Vector2D
PATH=P+'WBP_Pause'
AU='/Game/Titan/Audio/'
def build():
    if EAL.does_asset_exist(PATH):EAL.delete_asset(PATH)
    w=W.create_widget_blueprint(P[:-1],'WBP_Pause',u.UserWidget)
    root=W.create_and_add_widget(w,u.CanvasPanel,'Frame').widget
    def add(cls,name,x,y,ww,h,parent=None,var=False):
        i=W.create_and_add_widget(w,cls,name,parent or root);c=i.widget
        if var:W.toggle_widget_as_variable(w,c,True)
        if hasattr(i.slot,'set_position'):i.slot.set_position(V2(x,y));i.slot.set_size(V2(ww,h))
        return c,i.slot
    def img(name,x,y,ww,h,c):
        a,_=add(u.Image,name,x,y,ww,h)
        br=u.SlateBrush();br.draw_as=u.SlateBrushDrawType.IMAGE;a.set_brush(br);a.set_color_and_opacity(L(*c));return a
    def text(name,s,x,y,ww,h,sz,c,parent=None,center=True,spacing=0):
        a,sl=add(u.TextBlock,name,x,y,ww,h,parent)
        f=get(a,'font');f.size=sz;f.typeface_font_name='Bold';f.letter_spacing=spacing;a.set_font(f)
        a.set_text(s);a.set_color_and_opacity(u.SlateColor(specified_color=L(*c)))
        if center:setp(a,justification=u.TextJustify.CENTER)
        return a,sl
    def tint(c):
        br=u.SlateBrush();br.draw_as=u.SlateBrushDrawType.BOX;br.tint_color=u.SlateColor(specified_color=L(*c));return br
    def button(name,label,y):
        b,_=add(u.Button,name,760,y,400,64,var=True)
        st=get(b,'widget_style')
        st.normal=tint((.32,.17,.08,.95));st.hovered=tint((.78,.42,.16,1.));st.pressed=tint((.95,.6,.25,1.))
        guard(lambda:b.set_style(st)) if hasattr(b,"set_style") else setp(b,widget_style=st)
        t,sl=text(name+'Text',label,0,0,400,64,24,(1.,.92,.8,1.),parent=b,spacing=180)
        guard(lambda:sl.set_horizontal_alignment(u.HorizontalAlignment.H_ALIGN_CENTER))
        guard(lambda:sl.set_vertical_alignment(u.VerticalAlignment.V_ALIGN_CENTER))
        return b
    def slider(name,label,y):
        text(name+'Label',label,760,y,400,30,15,(1.,.68,.36,.95),spacing=240)
        s,_=add(u.Slider,name,760,y+34,400,36,var=True)
        s.set_value(1.0)
        st=get(s,'widget_style')
        guard(lambda:setp(st,bar_thickness=6.))
        guard(lambda:setp(s,widget_style=st))
        guard(lambda:setp(s,slider_bar_color=L(.35,.2,.1,1),slider_handle_color=L(1.,.72,.38,1)))
        return s
    img('Dim',0,0,1920,1080,(.02,.01,0,.62))
    img('Panel',700,250,520,580,(.09,.05,.025,.94))
    img('Line',760,345,400,3,(1.,.6,.25,.9))
    text('Head','PAUSED',700,280,520,60,40,(1.,.8,.5,1.),spacing=300)
    button('ResumeBtn','RESUME',380)
    slider('MusicSlider','MUSIC',480)
    slider('SfxSlider','SOUNDS',570)
    button('QuitBtn','QUIT GAME',700)
    B.compile_blueprint(w);save(w)
    pc='(`GameplayStatics.GetPlayerController` 0)'
    def vol(cls):return f'(`GameplayStatics.SetSoundMixClassOverride` "{AU}Mix.Mix" "{AU}{cls}.{cls}" Value 1.0 0.1 true) (`GameplayStatics.PushSoundMixModifier` "{AU}Mix.Mix")'
    src=('(event `Open`\n'
         '  (`Widget.SetVisibility` self "Visible") (`GameplayStatics.SetGamePaused` true)\n'
         f'  (set `PlayerController.bShowMouseCursor` {pc} true)\n'
         f'  (`WidgetBlueprintLibrary.SetInputMode_GameAndUIEx` {pc} self "DoNotLock" false false))\n'
         '(event `Close`\n'
         '  (`Widget.SetVisibility` self "Collapsed") (`GameplayStatics.SetGamePaused` false)\n'
         f'  (set `PlayerController.bShowMouseCursor` {pc} false)\n'
         f'  (`WidgetBlueprintLibrary.SetInputMode_GameOnly` {pc} false))\n'
         '(event `self.ResumeBtn.OnClicked` (`self.Close`))\n'
         f'(event `self.QuitBtn.OnClicked` (`KismetSystemLibrary.QuitGame` {pc} "Quit" false))\n'
         '(event `self.MusicSlider.OnValueChanged` (params (Value)) '+vol('Music')+')\n'
         '(event `self.SfxSlider.OnValueChanged` (params (Value)) '+vol('SFX')+')\n')
    (SCRIPTS/'WBP_Pause.dsl').write_text(src,encoding='utf-8')
    r=D.call_method('Write',(w.get_path_name(),src,''))
    log('pause graph',str(r)[:900].replace('\n',' | '))
    B.compile_blueprint(w);save(w)
    log('pause ok')
build()
