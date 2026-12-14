import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from geo import *
DESERT_COLOR="""
float up=saturate(nrm.z);
float4 big=Texture2DSample(Tn,TnSampler,wp.xy*0.000061);
float4 mid=Texture2DSample(Tn,TnSampler,wp.xy*0.00047+big.ar*.3);
float4 fine=Texture2DSample(Tn,TnSampler,wp.xy*0.0031);
float tone=saturate(big.a*1.5-.25+mid.a*.55-.27);
float3 sand=lerp(float3(.50,.26,.13),float3(.80,.52,.30),tone);
sand=lerp(sand,float3(.93,.70,.47),smoothstep(.55,.9,vc.b)*.35*up);
sand*=.86+.28*fine.a;
sand=lerp(sand,sand*float3(.70,.60,.55),vc.r*.55*(.6+.4*mid.a));
float2 tg=normalize(float2(-nrm.y,nrm.x)+float2(.0007,.0003));
float2 sv=float2(dot(wp.xy,tg),wp.z);
float warp=Texture2DSample(Tn,TnSampler,sv*float2(.00021,.00055)).r-.5;
float band=wp.z*.0047+warp*7.+big.a*1.6;
float3 rock=lerp(float3(.30,.085,.045),float3(.62,.24,.11),smoothstep(.15,.6,frac(band*.5)));
rock=lerp(rock,float3(.80,.58,.40),smoothstep(.86,.97,frac(band*.21+.13))*.9);
rock=lerp(rock,float3(.17,.07,.05),smoothstep(.9,.99,frac(band*.37+.4))*.6);
float streak=Texture2DSample(Tn,TnSampler,float2(sv.x*.0011,sv.y*.00012)).a;
rock*=.62+.55*streak*(.75+.5*fine.a);
float rk=smoothstep(.86,.62,up+.12*(mid.a-.5));
rough=lerp(.86,.74,rk);
return lerp(sand,rock,rk);
"""
DESERT_NORMAL="""
float up=saturate(nrm.z);
float2 w=float2(wp.x*.92+wp.y*.39,-wp.x*.39+wp.y*.92);
float4 big=Texture2DSample(Tn,TnSampler,wp.xy*0.00047);
float2 rip=(Texture2DSample(Tr,TrSampler,w*.00165+big.ar*.6).rg-.5)*2.;
float2 rip2=(Texture2DSample(Tr,TrSampler,w*.0006+.37).rg-.5)*2.;
float2 g=(Texture2DSample(Tn,TnSampler,wp.xy*0.0031).gb-.5)*2.;
float flat_=smoothstep(.8,.95,up)*(1.-vc.r*.7);
float2 s=(rip*.55+rip2*.35)*flat_*smoothstep(.25,.6,big.a+.15)+g*.35;
float2 tg=normalize(float2(-nrm.y,nrm.x)+float2(.0007,.0003));
float2 sv=float2(dot(wp.xy,tg),wp.z);
float2 rg=(Texture2DSample(Tn,TnSampler,sv*.0019).gb-.5)*2.;
s=lerp(s,rg*.9+float2(0,sin(wp.z*.0296+rg.x*2.)*.35),smoothstep(.86,.62,up));
return normalize(float3(s,1.));
"""
def desert():
    g=Graph('M_Desert')
    noise=g.node('TextureObject',-1300,-300,texture=texture('T_DesertNoise'),sampler_type=u.MaterialSamplerType.SAMPLERTYPE_MASKS)
    rip=g.node('TextureObject',-1300,-100,texture=texture('T_Ripple'),sampler_type=u.MaterialSamplerType.SAMPLERTYPE_MASKS)
    v=g.node('VertexColor',-1300,100);p=g.node('WorldPosition',-1300,250);n=g.node('VertexNormalWS',-1300,400)
    c=g.code(DESERT_COLOR,[('Tn',noise),('vc',v),('wp',p),('nrm',n)],3,-600,0,extra=[('rough',u.CustomMaterialOutputType.CMOT_FLOAT1)])
    g.out(c,'BASE_COLOR');g.out(c,'ROUGHNESS','rough')
    nm=g.code(DESERT_NORMAL,[('Tn',noise),('Tr',rip),('vc',v),('wp',p),('nrm',n)],3,-600,400)
    g.out(nm,'NORMAL')
    return g.done()
def glow(name,color,power):
    g=Graph(name)
    g.out(g.const(color,-400,0),'BASE_COLOR')
    e=g.node('Multiply',-200,100,const_b=power);g.link(g.const(color,-400,100),e,'A');g.out(e,'EMISSIVE_COLOR')
    return g.done()
if __name__=='__main__':
    desert()
    glow('M_CoreGlow',(.25,.85,1.),40.)
