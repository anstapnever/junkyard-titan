# BP_Director: the whole story of Junkyard Titan in one Blueprint, written as DSL text.
# Stages: push the container -> drive core in the pit -> Bolt wakes and follows -> his eye and arm ->
# canyon, laser blast -> left lever (you), right lever (Bolt), quake, gate sinks -> titan -> pilot -> horizon, the end.
import sys,os,json
sys.path.insert(0,os.path.dirname(__file__))
from dsl import *
from land import *
WBP='/Game/Titan/WBP_Titan'
WPS='/Game/Titan/WBP_Pause'
HB='/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter'
ABP='/Game/Titan/Hero2/ABP_Hero2'
PUSH=json.loads((SCRIPTS/'push.json').read_text())
SPOT=(PUSH['face']-float(os.environ.get('PUSH_GAP','78')),PUSH['cy']+.42*PUSH['ey'])   # where the heroine braces against the container
RX=ROCKFALL_X;RC=path(ROCKFALL_X)
BOLT_YAW=float(os.environ.get('BOLT_YAW','0'))
TITAN_CHEST=float(os.environ.get('TITAN_CHEST','620'))
WALK,SPRINT,TWALK,TSPRINT=860.,1720.,820.,1800.
SLIDE_T=0.8   # seconds of slide: ~2000 cm/s easing down to ~420, about 7-8 m   # base walk x2, sprint = 4x the old 430
NAMES=['FIND','PUSH','CORE','BRING','WAKE','PARTS','CANYON','BLAST','LEVERS','BOLTLEVER','GATE','HALL','ENTER','CLIMB','PILOT','END']
ST={n:i for i,n in enumerate(NAMES)}
def hud(n,*a):return C(WBP+'.'+n,S('Overlay'),*a)
def q(s):return '"'+s+'"'
def obj(head,line):return hud('SetObjective',q(head),q(line))
def title(head,line):return hud('SetTitle',q(head),q(line))+' '+put('TitleT',0.)
def clamp(a,l=0.,h=1.):return C('KismetMathLibrary.FClamp',a,l,h)
def ease(v):return f'(* {v} {v} (- 3.0 (* 2.0 {v})))'
def choose(c,a,b):return C('KismetMathLibrary.SelectFloat',a,b,c)
def pick(c,a,b):return C('KismetMathLibrary.SelectString',a,b,c)
def at(a):return C('Actor.K2_GetActorLocation',a)
def dist(a):return C('KismetMathLibrary.Vector_Distance2D',at(a),loc)
def distp(x,y):return C('KismetMathLibrary.Vector_Distance2D',f'({x:.1f} {y:.1f} 0.0)',C('KismetMathLibrary.MakeVector',f'(.x {loc})',f'(.y {loc})',0.))
def place(a,p):return C('Actor.K2_SetActorLocation',a,p,'false','true')
def turn(a,r):return C('Actor.K2_SetActorRotation',a,r,'true')
def light(a,v):return C('LightComponent.SetIntensity',C('Light.LightComponent','(cast `Light` '+a+' :!pure true)'),v)
def hide(a,v='true'):return C('Actor.SetActorHiddenInGame',a,v)
def stage(n):return '(== (`self.Stage`) '+str(ST[n])+')'
def go(n):return put('Stage',ST[n])+' '+put('T',0.)
def snd(name,pitch=1.,vol=.8):return C('GameplayStatics.PlaySound2D',q('/Game/Titan/Audio/'+name+'.'+name),vol,pitch)
def ground(x,y,dz=100.):return vec((x,y,floorz(x,y)+dz))
def shake(v):return put('ShakeA',C('KismetMathLibrary.FMax',S('ShakeA'),v))
def mk(x,y,z):return C('KismetMathLibrary.MakeVector',x,y,z)
def parts_line(n):return ('JUNKYARD',f"Find Bolt's missing parts  {n} / 2")
ACT=['Bolt','Core','Eye','Arm','Lift','Gate','Titan','BoltLight','TitanLight','BlastLight','CoreLight','EyeLight','ArmLight','LeverA','LeverB','Beam','Charge','Spark']
def members(b):
    a=B.get_object_reference_type(u.Actor)
    for n in ACT+['FlyA']:member(b,n,a)
    member(b,'Overlay',B.get_object_reference_type(u.load_asset(WBP).generated_class()))
    member(b,'Menu',B.get_object_reference_type(u.load_asset(WPS).generated_class()))
    member(b,'Boom',B.get_object_reference_type(u.SpringArmComponent))
    member(b,'Cam',B.get_object_reference_type(u.CameraComponent))
    for n in ['Rocks','Horizon']:member(b,n,B.get_array_type(a))
    for n in ['T','LiftZ','GateZ','TitleT','BoltZ','ShakeA','FlyT','Flash','LiftX','LiftY','SlideT','DirX','DirY','FovA']:member(b,n,'float')
    for n in ['Stage','Carry','Parts']:member(b,n,'int')
    for n in ['Ready','HiddenHUD','PA','PB','Blasted','Test','Sprint','Crouched','Flying','GotEye','GotArm','Sliding','CtrlHeld']:member(b,n,'bool')
    member(b,'PromptS','string')
    B.compile_blueprint(b)
def begin():
    s=[C('self.EnableInput',pc),put('Stage',0),put('T',0.),put('TitleT',99.)]
    for n in ACT:s.append(tagged(n,n))
    s+=['(bind rocks (`GameplayStatics.GetAllActorsWithTag` "Rockfall"))',put('Rocks','rocks'),
        '(bind hz (`GameplayStatics.GetAllActorsWithTag` "Horizon"))',put('Horizon','hz'),
        put('LiftZ',f'(.z {at(S("Lift"))})'),put('LiftX',f'(.x {at(S("Lift"))})'),put('LiftY',f'(.y {at(S("Lift"))})'),
        put('GateZ',f'(.z {at(S("Gate"))})'),put('BoltZ',f'(.z {at(S("Bolt"))})'),
        f'(bind h (`|CreateWidget` "{WBP}.WBP_Titan_C" {pc}))',put('Overlay','h'),'(`UserWidget.AddToViewport` h 0)',
        f'(bind m (`|CreateWidget` "{WPS}.WBP_Pause_C" {pc}))',put('Menu','m'),'(`UserWidget.AddToViewport` m 10)','(`Widget.SetVisibility` m "Collapsed")',
        '(`GameplayStatics.PushSoundMixModifier` "/Game/Titan/Audio/Mix.Mix")',
        obj('JUNKYARD','Find a part for the little robot'),hud('SetTitle','"JUNKYARD TITAN"','"wake the robot  ·  open the gate  ·  find the titan"'),put('TitleT',0.),
        f'(bind boom (`Actor.GetComponentByClass` {hero} "/Script/Engine.SpringArmComponent"))',
        '(bind boomc (cast `SpringArmComponent` boom :!pure true))',put('Boom','boomc'),
        f'(bind camc (cast `CameraComponent` (`Actor.GetComponentByClass` {hero} "/Script/Engine.CameraComponent") :!pure true))',put('Cam','camc'),put('FovA',90.),
        '(set `SpringArmComponent.TargetArmLength` boomc 560.0)','(set `SpringArmComponent.SocketOffset` boomc (0 70 95))',
        '(set `SpringArmComponent.bEnableCameraRotationLag` boomc true)','(set `SpringArmComponent.CameraRotationLagSpeed` boomc 12.8)',
        '(set `CharacterMovementComponent.MaxWalkSpeed` '+move+f' {WALK})',
        light(S('BoltLight'),0.),light(S('TitanLight'),0.),light(S('BlastLight'),0.),light(S('CoreLight'),0.),
        hide(S('Beam')),hide(S('Charge')),hide(S('Spark')),
        put('Ready','true'),'(bind line (`KismetSystemLibrary.GetCommandLine`))',
        '(if (`KismetSystemLibrary.ParseParam` line "TitanClean") '+put('HiddenHUD','true')+' (`Widget.SetVisibility` (`self.Overlay`) "Collapsed"))',
        '(if (`KismetSystemLibrary.ParseParam` line "TitanPlay") '+put('Test','true')+' '+C('self.Autoplay')+')',
        '(if (`KismetSystemLibrary.ParseParam` line "TitanMenu") '+delay(4.)+' (`Widget.SetVisibility` (`self.Menu`) "Visible") '+delay(.6)+' '+__import__('dsl').shot('Menu_Test',True)+' '+delay(.6)+' '+command('quit')+')',
        ]
    return event('self.ReceiveBeginPlay',s)
def carry(a,scale=None):
    return (f"(`Actor.SetActorEnableCollision` {a} false) "+(f"(`Actor.SetActorScale3D` {a} ({scale} {scale} {scale})) " if scale else '')+
            f"(`Actor.K2_AttachToComponent` {a} (`Character.Mesh` {hero}) \"hand_r\" \"SnapToTarget\" \"KeepRelative\" \"KeepWorld\" true) "
            f"(`Actor.K2_AddActorLocalOffset` {a} (6.0 4.0 -2.0) false false) {snd('Pickup')}")
def give(a):
    return f"(`Actor.K2_DetachFromActor` {a} \"KeepWorld\" \"KeepWorld\" \"KeepWorld\") {put('FlyA',a)} {put('FlyT',0.)} {put('Flying','true')} {put('Carry',0)} {snd('Charge',1.6,.5)}"
def interact():
    rock=f'(< (`KismetMathLibrary.Abs` (- (.x {loc}) {RX})) 1600.0)'
    face=C('KismetMathLibrary.MakeRotator',0.,0.,0.)
    br=[(f"(and {stage('FIND')} (< {distp(*SPOT)} 300.0))",
         f"{go('PUSH')} (`Actor.DisableInput` {hero} {pc}) {place(hero,mk(SPOT[0],SPOT[1],f'(.z {loc})'))} {turn(hero,face)} "
         f"(`Controller.SetControlRotation` {pc} (`KismetMathLibrary.MakeRotator` 0.0 -14.0 -24.0)) {obj('JUNKYARD','Push!')} {snd('Scrape',1.,.9)}"),
        (f"(and {stage('CORE')} (< {dist(S('Core'))} 300.0))",f"{carry(S('Core'))} {go('BRING')} {obj('JUNKYARD','Bring the drive core to the robot')}"),
        (f"(and {stage('BRING')} (not (`self.Flying`)) (< {dist(S('Bolt'))} 380.0))",give(S('Core'))),
        (f"(and {stage('PARTS')} (== (`self.Carry`) 0) (not (`self.GotEye`)) (< {dist(S('Eye'))} 280.0))",f"{carry(S('Eye'),.36)} {put('Carry',1)} {put('GotEye','true')} {obj('JUNKYARD','Give the optic eye to Bolt')}"),
        (f"(and {stage('PARTS')} (== (`self.Carry`) 0) (not (`self.GotArm`)) (< {dist(S('Arm'))} 300.0))",f"{carry(S('Arm'),.55)} {put('Carry',2)} {put('GotArm','true')} {obj('JUNKYARD','Give the servo arm to Bolt')}"),
        (f"(and {stage('PARTS')} (== (`self.Carry`) 1) (not (`self.Flying`)) (< {dist(S('Bolt'))} 420.0))",give(S('Eye'))),
        (f"(and {stage('PARTS')} (== (`self.Carry`) 2) (not (`self.Flying`)) (< {dist(S('Bolt'))} 420.0))",give(S('Arm'))),
        (f"(and {stage('CANYON')} {rock})",f"{go('BLAST')} {obj('THE CANYON','Bolt is charging his arm cannon...')}"),
        (f"(and {stage('LEVERS')} (< {dist(S('LeverA'))} 330.0))",
         f"{put('PA','true')} (`Actor.K2_AddActorLocalRotation` (`self.LeverA`) (`KismetMathLibrary.MakeRotator` 0.0 -28.0 0.0) false false) {snd('Clunk')} {go('BOLTLEVER')} {obj('THE GATE','Bolt takes the right lever')}"),
        (f"(and {stage('HALL')} (< {dist(S('Titan'))} 1700.0))",f"{go('ENTER')} {snd('Charge',.7)}"),
        (stage('CLIMB'),C('self.Pilot'))]
    chain=''
    for i,(c,body) in reversed(list(enumerate(br))):
        chain=('(if ' if i==0 else '(elif ')+c+' '+body+(' '+chain if chain else '')+')'
    s='(if (`self.Ready`) '+chain+')'
    horizon='(for hz1 (`self.Horizon`) (`Actor.SetActorHiddenInGame` hz1 false))'
    pilot=f'''(bind tp (cast `Pawn` (`self.Titan`) :!pure true))
    (if (`KismetSystemLibrary.IsValid` tp)
      (`Character.UnCrouch` {hero}) {put('Crouched','false')} {put('Sliding','false')}
      (bind tcam (cast `CameraComponent` (`Actor.GetComponentByClass` tp "/Script/Engine.CameraComponent") :!pure true)) {put('Cam','tcam')}
      {hide(hero)} (`Actor.SetActorEnableCollision` {hero} false)
      (`Controller.Possess` {pc} tp)
      (bind tboom (`Actor.GetComponentByClass` tp "/Script/Engine.SpringArmComponent"))
      (set `SpringArmComponent.TargetArmLength` tboom 1900.0)
      (set `SpringArmComponent.SocketOffset` tboom (0 0 420))
      (set `SpringArmComponent.bEnableCameraLag` tboom true)
      (set `SpringArmComponent.CameraLagSpeed` tboom 5.0)
      (set `CharacterMovementComponent.MaxWalkSpeed` (`Character.CharacterMovement` (cast `Character` tp :!pure true)) {TWALK})
      {horizon}
      {put('TitleT',5.2)}
      {put('Stage',ST['PILOT'])} {obj('THE DESERT','Walk the titan out into the dunes')} {snd('Stomp',.8,.9)})'''
    keys=('(event `Key|E` :consume false (:`Pressed` (`self.Interact`)))\n'
          '(event `Key|F1` :consume false (:`Pressed` '+put('HiddenHUD','(not (`self.HiddenHUD`))')+' (if (`self.HiddenHUD`) (`Widget.SetVisibility` (`self.Overlay`) "Collapsed") (else (`Widget.SetVisibility` (`self.Overlay`) "HitTestInvisible")))))\n'
          '(event `Key|R` :consume false (:`Pressed` (`GameplayStatics.OpenLevel` "Junkyard")))\n'
          '(event `Key|LeftShift` :consume false (:`Pressed` '+put('Sprint','true')+') (:`Released` '+put('Sprint','false')+'))\n'
          '(event `Key|LeftControl` :consume false (:`Pressed` (`self.CtrlDown`)) (:`Released` (`self.CtrlUp`)))\n'
          '(event `Key|Escape` :consume false :paused true (:`Pressed` (if (`Widget.IsVisible` (`self.Menu`)) (`'+WPS+'.Close` (`self.Menu`)) (else (`'+WPS+'.Open` (`self.Menu`))))))\n')
    ok=f"(and (< (`self.Stage`) {ST['PILOT']}) (not {stage('PUSH')}))"
    vel=C('Actor.GetVelocity',hero)
    down=f'''{put('CtrlHeld','true')}
    (if (and {ok} (not (`self.Sliding`)))
      (if (and (`self.Sprint`) (> (`KismetMathLibrary.VSize` {vel}) 1150.0) (`CharacterMovementComponent.IsMovingOnGround` {move}))
        (bind vn (`KismetMathLibrary.Normal` {mk(f'(.x {vel})',f'(.y {vel})',0.)} 0.0001))
        {put('DirX','(.x vn)')} {put('DirY','(.y vn)')} {put('SlideT',0.)} {put('Sliding','true')}
        {snd('Scrape',1.55,.55)} {shake(2.5)}
        (else {put('Crouched','true')} (`Character.Crouch` {hero}))))'''
    up=f'''{put('CtrlHeld','false')}
    (if (and (`self.Crouched`) (not (`self.Sliding`))) {put('Crouched','false')} (`Character.UnCrouch` {hero}))'''
    return event('Interact',[s])+event('Pilot',[pilot])+event('CtrlDown',[down])+event('CtrlUp',[up])+keys
def prompt():
    c=[(f'(and {stage("FIND")} (< {distp(*SPOT)} 300.0))','[E]   Push the container'),
       (f'(and {stage("CORE")} (< {dist(S("Core"))} 300.0))','[E]   Pick up the drive core'),
       (f'(and {stage("BRING")} (< {dist(S("Bolt"))} 380.0))','[E]   Give the core to the robot'),
       (f'(and {stage("PARTS")} (== (`self.Carry`) 0) (not (`self.GotEye`)) (< {dist(S("Eye"))} 280.0))','[E]   Pick up the optic eye'),
       (f'(and {stage("PARTS")} (== (`self.Carry`) 0) (not (`self.GotArm`)) (< {dist(S("Arm"))} 300.0))','[E]   Pick up the servo arm'),
       (f'(and {stage("PARTS")} (> (`self.Carry`) 0) (< {dist(S("Bolt"))} 420.0))','[E]   Give it to Bolt'),
       (f'(and {stage("CANYON")} (< (`KismetMathLibrary.Abs` (- (.x {loc}) {RX})) 1600.0))','[E]   Bolt, blast the rocks!'),
       (f'(and {stage("LEVERS")} (< {dist(S("LeverA"))} 330.0))','[E]   Pull the lever'),
       (f'(and {stage("HALL")} (< {dist(S("Titan"))} 1700.0))','[E]   Send Bolt into the titan'),
       (stage('CLIMB'),'[E]   Climb into the titan')]
    want='""'
    for cond,t in reversed(c):want=pick(cond,q(t),want)
    return f'''(bind want {want})
    (if (`KismetStringLibrary.NotEqual_StrStr` want (`self.PromptS`)) {put('PromptS','want')} {hud('SetPrompt','want')})'''
def follow(speed=3.0):
    fwd=C('KismetMathLibrary.GetForwardVector',C('Actor.K2_GetActorRotation',hero))
    rgt=C('KismetMathLibrary.GetRightVector',C('Actor.K2_GetActorRotation',hero))
    return f'''(bind bl {at(S('Bolt'))})
    (bind goal (+ {loc} (* {fwd} -210.0) (* {rgt} 150.0) (0.0 0.0 -94.0)))
    (bind nb (`KismetMathLibrary.VInterpTo` bl goal {dt} {speed}))
    {place(S('Bolt'),'nb')}
    (bind face (`KismetMathLibrary.FindLookAtRotation` bl {loc}))
    {turn(S('Bolt'),C('KismetMathLibrary.RInterpTo',C('Actor.K2_GetActorRotation',S('Bolt')),C('KismetMathLibrary.MakeRotator',0.,0.,f'(+ (.yaw face) {BOLT_YAW})'),dt,5.))}'''
def target():
    # Minimap objective per stage.
    def A(n):return (f'(.x {at(S(n))})',f'(.y {at(S(n))})')
    rows=[('FIND',(f'{SPOT[0]:.1f}',f'{SPOT[1]:.1f}')),('CORE',A('Core')),('BRING',A('Bolt')),('CANYON',(f'{RX:.1f}',f'{RC:.1f}')),
          ('LEVERS',A('LeverA')),('HALL',A('Titan')),('CLIMB',A('Titan')),('PILOT',(f'{HALL_END+2600:.1f}','0.0'))]
    pe=A('Eye');pa=A('Arm');pb=A('Bolt')
    px=choose('(> (`self.Carry`) 0)',pb[0],choose('(not (`self.GotEye`))',pe[0],pa[0]))
    py=choose('(> (`self.Carry`) 0)',pb[1],choose('(not (`self.GotEye`))',pe[1],pa[1]))
    rows.append(('PARTS',(px,py)))
    tx=ty='0.0';has='false'
    for n,(x,y) in rows:
        tx=choose(stage(n),x,tx);ty=choose(stage(n),y,ty);has=f'(or {stage(n)} {has})'
    return tx,ty,has
def tick():
    off=f"(+ (* 290.0 {ease(clamp('(/ (- (`self.T`) 0.5) 2.7)'))}) (* 2.5 (`KismetMathLibrary.Sin` (* 31.0 (`self.T`))) {choose('(< (`self.T`) 3.2)','1.0','0.0')}))"
    push=f'''(if {stage('PUSH')}
      (bind off {off})
      {place(S('Lift'),mk("(+ (`self.LiftX`) off)",'(`self.LiftY`)','(`self.LiftZ`)'))}
      {turn(S('Lift'),C("KismetMathLibrary.MakeRotator",0.,0.,"(* 0.7 (`KismetMathLibrary.Sin` (* 5.0 (`self.T`))))"))}
      {place(hero,mk(f"(+ {SPOT[0]:.1f} (* off 0.93))",f'{SPOT[1]:.1f}',f'(.z {loc})'))}
      {turn(hero,C('KismetMathLibrary.MakeRotator',0.,0.,0.))}
      (if (and (> (`self.T`) 0.5) (< (`self.T`) 3.2)) {shake('2.2')})
      (if (> (`self.T`) 3.5) {go('CORE')} (`Actor.EnableInput` {hero} {pc}) {light(S('CoreLight'),1600.)} {obj('JUNKYARD','Grab the drive core in the pit')} {title('THERE IT IS','a drive core, right under the container')}))'''
    fly=f'''(if (`self.Flying`)
      {put('FlyT','(+ (`self.FlyT`) '+dt+')')}
      {place(S('FlyA'),C('KismetMathLibrary.VInterpTo',at(S('FlyA')),f"(+ {at(S('Bolt'))} (0.0 0.0 70.0))",dt,9.))}
      (if (> (`self.FlyT`) 0.55)
        {hide(S('FlyA'))} (`Actor.SetActorEnableCollision` (`self.FlyA`) false) {put('Flying','false')} {put('Flash',1.)} {snd('Fuse',1.,.9)}
        {light(S('CoreLight'),0.)} {light(S('EyeLight'),0.)} {light(S('ArmLight'),0.)}
        (if {stage('BRING')} {go('WAKE')} {snd('PowerUp')}
         (else {put('Parts','(+ (`self.Parts`) 1)')}
          (if (>= (`self.Parts`) 2) {go('CANYON')} {obj('THE CANYON','Follow the canyon with Bolt')} {title('BOLT IS REPAIRED','eye online  ·  arm cannon ready')}
           (else {obj(*parts_line(1))}))))))'''
    wake=f'''(if {stage('WAKE')}
      {light(S('BoltLight'),f"(* 2400.0 {clamp('(/ (`self.T`) 1.6)')} (+ 0.8 (* 0.2 (`KismetMathLibrary.Sin` (* 30.0 (`self.T`))))))")}
      {turn(S('Bolt'),C("KismetMathLibrary.MakeRotator",f"(* 24.0 (- 1.0 {ease(clamp('(/ (`self.T`) 1.8)'))}))",0.,BOLT_YAW+200.))}
      (if (> (`self.T`) 1.0) {place(S('Bolt'),f"(+ {at(S('Bolt'))} (`KismetMathLibrary.MakeVector` 0.0 0.0 (* {dt} 22.0 (- 1.0 {clamp('(/ (- (`self.T`) 1.0) 1.0)')}))))")})
      (if (> (`self.T`) 2.6) {go('PARTS')} {obj(*parts_line(0))} {title('BOLT CAN WALK','now find his eye and his arm')}))'''
    A0=f"(+ {at(S('Bolt'))} (0.0 0.0 75.0))";B0=mk(f'{RX:.1f}',f'{RC:.2f}',f'{floorz(RX,RC)+260.:.2f}')
    blast=f'''(if {stage('BLAST')}
      (if (< (`self.T`) 1.4) {place(S('Bolt'),C('KismetMathLibrary.VInterpTo',at(S('Bolt')),ground(RX-1050,RC,6.),dt,2.2))})
      {turn(S('Bolt'),C('KismetMathLibrary.RInterpTo',C('Actor.K2_GetActorRotation',S('Bolt')),C('KismetMathLibrary.MakeRotator',0.,0.,BOLT_YAW),dt,6.))}
      (if (and (> (`self.T`) 0.74) (< (`self.T`) 0.8)) {snd('Laser',1.,1.)})
      (bind a0 {A0}) (bind b0 {B0})
      (bind dir (- b0 a0))
      (if (and (> (`self.T`) 0.4) (< (`self.T`) 1.95))
        {hide(S('Charge'),'false')}
        {place(S('Charge'),'(+ a0 (* (`KismetMathLibrary.Normal` dir 0.0001) 45.0))')}
        (bind cs (* 0.42 {clamp('(/ (- (`self.T`) 0.4) 1.0)')} (+ 0.85 (* 0.15 (`KismetMathLibrary.Sin` (* 60.0 (`self.T`)))))))
        (`Actor.SetActorScale3D` (`self.Charge`) (`KismetMathLibrary.MakeVector` cs cs cs))
        {light(S('BoltLight'),'(* 2400.0 (+ 1.0 (* 2.0 (`self.T`))))')}
       (else {hide(S('Charge'))}))
      (if (and (> (`self.T`) 1.4) (< (`self.T`) 2.05))
        {hide(S('Beam'),'false')}
        (bind w (* (+ 0.32 (* 0.1 (`KismetMathLibrary.Sin` (* 90.0 (`self.T`))))) {clamp('(/ (- (`self.T`) 1.4) 0.08)')}))
        {place(S('Beam'),'(+ a0 (* dir 0.5))')}
        {turn(S('Beam'),C('KismetMathLibrary.MakeRotFromZ','dir'))}
        (`Actor.SetActorScale3D` (`self.Beam`) (`KismetMathLibrary.MakeVector` w w (/ (`KismetMathLibrary.VSize` dir) 100.0)))
       (else {hide(S('Beam'))}))
      (if (> (`self.T`) 1.9)
        (if (not (`self.Blasted`)) {put('Blasted','true')} {snd('Blast',1.,1.)} {light(S('BlastLight'),400000.)} {light(S('BoltLight'),2400.)} {place(S('Spark'),'b0')} {hide(S('Spark'),'false')})
        {shake(f"(* 16.0 {clamp('(- 1.0 (/ (- (`self.T`) 1.9) 1.4))')})")}
        (bind ss (* 7.0 {clamp('(/ (- (`self.T`) 1.9) 0.18)')} {clamp('(/ (- 2.55 (`self.T`)) 0.45)')}))
        (`Actor.SetActorScale3D` (`self.Spark`) (`KismetMathLibrary.MakeVector` ss ss ss))
        (if (> (`self.T`) 2.56) {hide(S('Spark'))})
        {light(S('BlastLight'),f"(* 400000.0 {clamp('(- 1.0 (* 1.6 (- (`self.T`) 1.9)))')})")}
        (for r (`self.Rocks`)
          (bind rl {at('r')})
          (bind sy (`KismetMathLibrary.SignOfFloat` (- (.y rl) {RC})))
          {place('r',f"(+ rl (* {dt} (+ (* sy (0.0 1700.0 0.0)) (1400.0 0.0 0.0) (* (- 1300.0 (* 2400.0 (- (`self.T`) 1.9))) (0.0 0.0 1.0)))))")}
          (`Actor.K2_AddActorWorldRotation` r (`KismetMathLibrary.MakeRotator` (* {dt} 55.0) (* {dt} 70.0) (* {dt} 40.0)) false false))
        (if (> (`self.T`) 4.1)
          (for r2 (`self.Rocks`) {hide('r2')} (`Actor.SetActorEnableCollision` r2 false))
          {go('LEVERS')} {obj('THE GATE','Pull the left lever')} {title('THE WAY IS CLEAR','')})))'''
    LB=(29250.,1750.-260.)
    bl=f'''(if {stage('BOLTLEVER')}
      (bind goalb {mk(f'{LB[0]:.1f}',f'{LB[1]:.1f}',f'{floorz(*LB)+6.:.2f}')})
      {place(S('Bolt'),C('KismetMathLibrary.VInterpTo_Constant',at(S('Bolt')),'goalb',dt,1300.))}
      (bind fb (`KismetMathLibrary.FindLookAtRotation` {at(S('Bolt'))} {at(S('LeverB'))}))
      {turn(S('Bolt'),C('KismetMathLibrary.RInterpTo',C('Actor.K2_GetActorRotation',S('Bolt')),C('KismetMathLibrary.MakeRotator',0.,0.,f'(+ (.yaw fb) {BOLT_YAW})'),dt,6.))}
      (if (and (not (`self.PB`)) (< (`KismetMathLibrary.Vector_Distance2D` {at(S('Bolt'))} goalb) 40.0))
        {put('PB','true')} {put('T',0.)} (`Actor.K2_AddActorLocalRotation` (`self.LeverB`) (`KismetMathLibrary.MakeRotator` 0.0 28.0 0.0) false false) {snd('Clunk')})
      (if (and (`self.PB`) (> (`self.T`) 0.7)) {go('GATE')} {obj('THE GATE','The gate is opening...')} {snd('Rumble',1.,1.)} {snd('Quake',1.,1.)}))'''
    gate=f'''(if {stage('GATE')}
      (if (< (`self.T`) 3.0) {shake(f"(* 9.0 {clamp('(/ (- 3.0 (`self.T`)) 0.8)')} {clamp('(/ (`self.T`) 0.3)')})")})
      {place(S('Gate'),C('KismetMathLibrary.MakeVector',f"(.x {at(S('Gate'))})",f"(.y {at(S('Gate'))})",f"(- (`self.GateZ`) (* 2600.0 {ease(clamp('(/ (`self.T`) 5.0)'))}) (* 6.0 (`KismetMathLibrary.Sin` (* 47.0 (`self.T`)))))"))}
      (if (> (`self.T`) 5.2) {hide(S('Gate'))} (`Actor.SetActorEnableCollision` (`self.Gate`) false) {put('Stage',ST['HALL'])} {obj('THE HALL','Wake the titan')}))'''
    enter=f'''(if {stage('ENTER')}
      (bind chest (+ {at(S('Titan'))} (0.0 0.0 {TITAN_CHEST:.1f})))
      {place(S('Bolt'),C('KismetMathLibrary.VInterpTo',at(S('Bolt')),'chest',dt,1.6))}
      {light(S('TitanLight'),f"(* 9000.0 {clamp('(/ (- (`self.T`) 1.5) 2.0)')})")}
      (if (> (`self.T`) 2.4) {hide(S('Bolt'))} {light(S('BoltLight'),0.)} {hide(S('Core'))} {hide(S('Eye'))} {hide(S('Arm'))})
      (if (> (`self.T`) 3.4) {put('Stage',ST['CLIMB'])} {obj('THE HALL','Climb into the titan')} {snd('Awaken',1.,1.)} {title('TITAN AWAKENED','press E to climb in')}))'''
    finale=f'''(if (and {stage('PILOT')} (> (.x {loc}) {HALL_END+2600}))
      {put('Stage',ST['END'])} {obj('THE END','Thanks for playing')} {title('THANKS FOR PLAYING','to be continued...')})'''
    fade=f'''(if (< (`self.TitleT`) 9.0)
      {put('TitleT','(+ (`self.TitleT`) '+dt+')')}
      {hud('TitleFade',f"(* {clamp('(/ (`self.TitleT`) 0.7)')} {clamp('(/ (- 6.0 (`self.TitleT`)) 0.9)')})")})'''
    # movement: speeds, sprint, crouch, heroine anim variables, run-cycle rate so the feet keep up with the faster pace
    pil=f"(>= (`self.Stage`) {ST['PILOT']})"
    speed=C('KismetMathLibrary.VSize',C('Actor.GetVelocity',hero))
    sk=clamp(f"(/ (`self.SlideT`) {SLIDE_T})")
    slidev=f"(+ 420.0 (* 1650.0 (- 1.0 {sk}) (- 1.0 {sk})))"
    slide=f'''(if (`self.Sliding`)
      {put('SlideT','(+ (`self.SlideT`) '+dt+')')}
      (`Pawn.AddMovementInput` {hero} {mk(S('DirX'),S('DirY'),0.)} 1.0 true)
      (if (or (> (`self.SlideT`) {SLIDE_T}) (>= (`self.Stage`) {ST['PILOT']}) {stage('PUSH')})
        {put('Sliding','false')}
        (if (and (`self.CtrlHeld`) (< (`self.Stage`) {ST['PILOT']})) {put('Crouched','true')} (`Character.Crouch` {hero}))))'''
    moveb=f'''{slide}
    (set `CharacterMovementComponent.MaxWalkSpeed` {move} {choose(pil,choose(S('Sprint'),TSPRINT,TWALK),choose(S('Sliding'),slidev,choose(S('Sprint'),SPRINT,WALK)))})
    (bind spd {speed})
    (set `SkeletalMeshComponent.GlobalAnimRateScale` (`Character.Mesh` {hero}) {choose(pil,clamp('(/ spd 950.0)',1.,1.9),choose('(or (`self.Crouched`) (`self.Sliding`))','1.0',clamp('(/ spd 720.0)',1.,2.1)))})
    (if (not {pil})
      (bind hc (cast `{HB}` {hero} :!pure true))
      (bind ai (cast `{ABP}` (`SkeletalMeshComponent.GetAnimInstance` (`{HB}.HeroBody` hc)) :!pure true))
      (if (`KismetSystemLibrary.IsValid` ai)
        (set `{ABP}.Crouch` ai (`self.Crouched`))
        (set `{ABP}.Slide` ai (`self.Sliding`))
        (set `{ABP}.Push` ai {stage('PUSH')})
        (set `{ABP}.Speed` ai spd)))'''
    cam=f'''{put('ShakeA',C('KismetMathLibrary.FInterpTo',S('ShakeA'),0.,dt,3.))}
    (if (and (not {pil}) (`KismetSystemLibrary.IsValid` (`self.Boom`)))
      (bind sa (`self.ShakeA`))
      (set `SpringArmComponent.SocketOffset` (`self.Boom`) (`KismetMathLibrary.MakeVector` (* sa (`KismetMathLibrary.Sin` (* 61.0 (`self.T`)))) (+ 70.0 (* sa (`KismetMathLibrary.Sin` (* 53.0 (`self.T`))))) (+ 95.0 (* sa (`KismetMathLibrary.Sin` (* 71.0 (`self.T`))))))))
    (bind fk (`KismetMathLibrary.FClamp` (/ (- spd {WALK}) {SPRINT-WALK}) 0.0 1.2))
    (bind tk (`KismetMathLibrary.FClamp` (/ (- spd {TWALK}) {TSPRINT-TWALK}) 0.0 1.0))
    (bind fovt {choose(pil,'(+ 90.0 (* 8.0 tk))',choose(S('Sliding'),'108.0','(+ 90.0 (* 11.0 fk))'))})
    {put('FovA',C('KismetMathLibrary.FInterpTo',S('FovA'),'fovt',dt,choose(S('Sliding'),'9.0','4.0')))}
    (if (`KismetSystemLibrary.IsValid` (`self.Cam`)) (set `CameraComponent.FieldOfView` (`self.Cam`) (`self.FovA`)))
    {put('Flash',C('KismetMathLibrary.FInterpTo',S('Flash'),0.,dt,4.))}
    (if (> (`self.Flash`) 0.02) {light(S('BoltLight'),'(+ 2400.0 (* 30000.0 (`self.Flash`)))')})'''
    tx,ty,has=target()
    mp=f'''(bind ctl (`Controller.GetControlRotation` {pc}))
    {hud('MapUpdate',f'(.x {loc})',f'(.y {loc})','(.yaw ctl)',tx,ty,has,f"(.x {at(S('Bolt'))})",f"(.y {at(S('Bolt'))})",f"(and (>= (`self.Stage`) {ST['WAKE']}) (< (`self.Stage`) {ST['ENTER']}))")}'''
    fol=f"(or (and (>= (`self.Stage`) {ST['PARTS']}) (<= (`self.Stage`) {ST['LEVERS']}) (not {stage('BLAST')})) {stage('GATE')} {stage('HALL')})"
    s=f'''(if (`self.Ready`)
    {put('T','(+ (`self.T`) '+dt+')')}
    {push} {fly} {wake} {blast} {bl} {gate} {enter} {finale} {fade}
    (if {fol} {follow()})
    {moveb}
    (if (`self.Walking`) (`Pawn.AddMovementInput` {hero} (1.0 0.0 0.0) 1.0 false))
    {cam}
    {mp}
    {prompt()})'''
    return event('self.ReceiveTick',[s])
def autoplay():
    def tp(x,y,yaw,pitch=-12.):
        return (C('Actor.K2_SetActorLocation',hero,ground(x,y,110.),'false','true')+' '+
                C('Controller.SetControlRotation',pc,f'(struct :`Pitch` {pitch} :`Yaw` {yaw} :`Roll` 0.0)'))
    def tpa(a,dx,dy,yaw,pitch=-12.):
        return (C('Actor.K2_SetActorLocation',hero,f"(+ {at(S(a))} ({dx:.1f} {dy:.1f} 110.0))",'false','true')+' '+
                C('Controller.SetControlRotation',pc,f'(struct :`Pitch` {pitch} :`Yaw` {yaw} :`Roll` 0.0)'))
    ii=C('self.Interact')
    import dsl
    def shot(n):return dsl.shot(n,True)+' '+delay(.15)
    s=[delay(4.),shot('Play_00_Start'),
       tp(SPOT[0]-250,SPOT[1]+60,0.),delay(1.),shot('Play_01_Container'),ii,delay(1.6),shot('Play_02_Push'),delay(2.4),shot('Play_03_Pit'),
       tpa('Core',-120,40,0.,-30.),delay(.6),ii,delay(1.),shot('Play_04_Carry'),
       tpa('Bolt',-250,0,0.),delay(.6),ii,delay(2.),shot('Play_05_Wake'),delay(1.5),
       tpa('Eye',-150,0,0.,-20.),delay(1.2),shot('Play_06_Eye'),ii,delay(.6),tpa('Bolt',-200,60,0.),delay(.3),ii,delay(1.),
       tpa('Arm',-150,0,0.,-20.),delay(1.),ii,delay(.6),tpa('Bolt',-200,60,0.),delay(.3),ii,delay(.25),shot('Play_07_Give'),delay(1.5),
       C('self.SprintTest'),
       tp(16500,path(16500),0.,-8.),delay(2.),shot('Play_08_Canyon'),
       tp(RX-1500,RC,0.,-6.),delay(3.),shot('Play_09_Rockfall'),ii,delay(1.05),shot('Play_10_Charge'),delay(.6),shot('Play_11_Laser'),delay(.35),shot('Play_12_Blast'),delay(2.4),
       tp(29000,-1700,-90),delay(.6),ii,delay(.4),tp(28300,0,60,-10.),delay(3.4),shot('Play_13_BoltLever'),delay(1.2),shot('Play_14_Quake'),delay(4.),
       tp(33650,0,0,-8.),delay(2.),shot('Play_15_Hall'),ii,delay(3.8),shot('Play_16_Titan'),ii,delay(1.5),shot('Play_17_Pilot'),
       C('Actor.K2_SetActorLocation',hero,ground(HALL_END+800,0,96*5.2+30),'false','true'),
       C('Controller.SetControlRotation',pc,'(struct :`Pitch` -2.0 :`Yaw` 0.0 :`Roll` 0.0)'),delay(3.),shot('Play_18_Horizon'),
       C('Actor.K2_SetActorLocation',hero,ground(HALL_END+3000,0,96*5.2+30),'false','true'),delay(1.5),shot('Play_19_End'),
       command('quit')]
    # sprint + crouch check on open ground: run forward for a moment each way and photograph the pose
    st=[put('Sprint','true'),delay(.05),put('Walking','true'),delay(1.),shot('Play_07b_Sprint'),
        C('self.CtrlDown'),delay(.25),shot('Play_07d_Slide'),delay(.2),C('self.CtrlUp'),delay(.6),put('Sprint','false'),
        C('self.CtrlDown'),delay(1.),shot('Play_07c_Crouch'),C('self.CtrlUp'),delay(.5),put('Walking','false')]
    return event('Autoplay',s)+event('SprintTest',st)
def build():
    b=blueprint('BP_Director')
    member(b,'Walking','bool')
    members(b)
    src=begin()+interact()+tick()+autoplay()
    apply(b,src,'BP_Director')
    LS.load_level(P+'Junkyard')
    for a in AS.get_all_level_actors():
        if a.get_actor_label()=='W Director':AS.destroy_actor(a)
    spawn(b.generated_class(),(0,0,0),label='W Director')
    log('director saved',LS.save_current_level())
build()
