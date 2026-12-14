# Small helpers that write Blueprint DSL text.
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from geo import *
def C(fn,*a):return '(`'+fn+'` '+' '.join(str(x) for x in a)+')'
def S(n):return '(`self.'+n+'`)'
def put(n,v):return '(set `self.'+n+'` '+str(v)+')'
def vec(p):return '('+' '.join('%.2f'%x for x in p)+')'
def rot(p,y,r=0.):return f'(struct :`Pitch` {p} :`Yaw` {y} :`Roll` {r})'
def delay(t):return f'(`KismetSystemLibrary.Delay` {t:.3f})'
def command(t):return '(`KismetSystemLibrary.ExecuteConsoleCommand` "'+t.replace('"','\\"')+'")'
def say(t):return f'(`KismetSystemLibrary.PrintString` "BRTEST {t}" false true)'
def event(n,lines,params=None):return '(event `'+n+'` '+('(params '+' '.join(params)+') ' if params else '')+'\n  '+'\n  '.join(lines)+')\n'
def shot(n,ui=False):return command('Shot '+('showui ' if ui else '')+'-nosuffix filename="'+(OUT/(n+'.png')).as_posix()+'"')
pc='(`GameplayStatics.GetPlayerController` 0)'
hero='(`GameplayStatics.GetPlayerCharacter` 0)'
loc=f'(`Actor.K2_GetActorLocation` {hero})'
move=f'(`Character.CharacterMovement` {hero})'
dt='(`GameplayStatics.GetWorldDeltaSeconds`)'
def tagged(tag,var):return f'(bind all{var} (`GameplayStatics.GetAllActorsWithTag` "{tag}")) (for one{var} all{var} '+put(var,'one'+var)+')'
def blueprint(name,parent=None):
    b=lookup(name)
    if not b:
        f=setp(u.BlueprintFactory(),parent_class=parent or u.Actor)
        b=A.create_asset(name,P[:-1],u.Blueprint,f)
    return b
def member(b,n,t):
    if hasattr(u.get_default_object(b.generated_class()),n):return
    try:
        tp=B.get_basic_type_by_name(t) if isinstance(t,str) else t
        B.add_member_variable(b,n,tp)
    except Exception as ex:log('var',n,ex)
def apply(b,src,name):
    (SCRIPTS/(name+'.dsl')).write_text(src,encoding='utf-8')
    r=D.call_method('Write',(b.get_path_name(),src,''))
    txt=str(r)
    log('WRITE',name,txt[:1500].replace('\n',' | '))
    B.compile_blueprint(b)
    save(b)
    return r
