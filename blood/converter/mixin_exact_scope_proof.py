#!/usr/bin/env python3
"""Actual emitted native/original snippets, JDK recording logic, pinned SDK.
Minecraft class-file declaration metadata only; no game execution claimed."""
import argparse, hashlib, json, pathlib, re, struct, tempfile, zipfile
import command_typed_dispatch_proof as support

ROOT=pathlib.Path(__file__).resolve().parents[2]
TESTS=(ROOT/'blood/converter/mixin_exact_scope_tests.blood').read_text()
PREFIX=TESTS.split('    "package demo;')[1].split('$head abstract class')[0]
PREFIX='package demo;'+PREFIX
MEMBERS=TESTS.split('priv fn mx_scope_tick()->str{\n    r#"')[1].split('"#\n}')[0]
def source(target,body):return PREFIX+'@Mixin('+target+'.class) abstract class DemoMixin { '+body+' }'
RAW_CASES={'110': '\npackage demo;\nimport net.minecraft.client.Minecraft;\nimport net.minecraft.client.gui.Gui;\nimport net.minecraft.client.gui.Hud;\nimport net.minecraft.client.multiplayer.ClientPacketListener;\n@Mixin(Minecraft.class)\nabstract class DemoMixin {\n    \n    @Shadow @Nullable public LocalPlayer player;\n    @Shadow private int rightClickDelay;\n    @Unique private int ticks;\n    @Inject(method = "tick()V", at = @At("RETURN"))\n    private void demo$tick(CallbackInfo ci) {\n        if (player == null) return;\n        ticks++;\n        if (ticks == 20) this.player.sendSystemMessage(Component.literal("Hi"));\n        rightClickDelay = 0;\n        demo$greet((Minecraft) (Object) this);\n    }\n    @Unique private void demo$greet(Minecraft client) { if (client.player != null) this.player.sendSystemMessage(Component.literal("Hi")); }\n}', '111': '\npackage demo;\nimport net.minecraft.client.Minecraft;\nimport net.minecraft.client.gui.Gui;\nimport net.minecraft.client.gui.Hud;\nimport net.minecraft.client.multiplayer.ClientPacketListener;\n@Mixin(value = Minecraft.class, priority = 900)\nabstract class DemoMixin {\n    \n    @Shadow @Nullable public LocalPlayer player;\n    @Shadow private int rightClickDelay;\n    @Unique private int ticks;\n    @Inject(method = "tick()V", at = @At(value = "HEAD"))\n    private void demo$tick(CallbackInfo ci) {\n        if (player == null) return;\n        ticks++;\n        if (ticks == 20) this.player.sendSystemMessage(Component.literal("Hi"));\n        rightClickDelay = 0;\n        demo$greet((Minecraft) (Object) this);\n    }\n    @Unique private void demo$greet(Minecraft client) { if (client.player != null) this.player.sendSystemMessage(Component.literal("Hi")); }\n}', '112': '\npackage demo;\nimport net.minecraft.client.Minecraft;\nimport net.minecraft.client.gui.Gui;\nimport net.minecraft.client.gui.Hud;\nimport net.minecraft.client.multiplayer.ClientPacketListener;\n@Mixin(Minecraft.class)\nabstract class DemoMixin {\n    \n    @Shadow @Nullable public LocalPlayer player;\n    @Shadow private int rightClickDelay;\n    @Unique private int ticks;\n    @Inject(method = "tick()V", at = @At(value = "INVOKE", target = "Lnet/minecraft/A;b()V"))\n    private void demo$tick(CallbackInfo ci) {\n        if (player == null) return;\n        ticks++;\n        if (ticks == 20) this.player.sendSystemMessage(Component.literal("Hi"));\n        rightClickDelay = 0;\n        demo$greet((Minecraft) (Object) this);\n    }\n    @Unique private void demo$greet(Minecraft client) { if (client.player != null) this.player.sendSystemMessage(Component.literal("Hi")); }\n}'}
TICK=source('Minecraft',MEMBERS)
HEAD_DELAY=source('Minecraft',MEMBERS.replace('at = @At("RETURN")','at = @At(value = "HEAD")')).replace('@Mixin(Minecraft.class)','@Mixin(value = Minecraft.class, priority = 900)')
HEAD=source('Minecraft',MEMBERS.replace('tick()V','Lnet/minecraft/client/Minecraft;tick()V').replace('RETURN','HEAD').replace('rightClickDelay = 0;','').replace('if (client.player != null) this.player.sendSystemMessage(Component.literal("Hi"));','if (client.player == null) return; this.player.sendSystemMessage(Component.literal("Hi"));'))
HUD=source('Hud','''@Inject(method="Lnet/minecraft/client/gui/Hud;extractCrosshair(Lnet/minecraft/client/gui/GuiGraphicsExtractor;Lnet/minecraft/client/DeltaTracker;)V",at=@At("HEAD"),cancellable=true)
 private void demo$hide(GuiGraphicsExtractor graphics, DeltaTracker delta, CallbackInfo ci){
 if(Minecraft.getInstance().isPaused())return;
 ci.cancel();
 }''')
REPLACEMENT=source('Hud','''@Inject(method="extractRenderState",at=@At("HEAD"),cancellable=true)
 private void demo$hud(GuiGraphicsExtractor graphics,DeltaTracker delta,CallbackInfo ci){graphics.fill(0,0,10,10,-1);ci.cancel();}''')
GUARDS={
 'missing_import':TICK.replace('import org.spongepowered.asm.mixin.injection.Inject;',''),
 'wrong_owner':TICK.replace('tick()V','Lother/Minecraft;tick()V'),
 'wrong_descriptor':TICK.replace('tick()V','tick(I)V'),
 'wildcard':TICK.replace('tick()V','tick*'),
 'ordinal':TICK.replace('@At("RETURN")','@At(value="RETURN",ordinal=0)'),
 'require':TICK.replace('at = @At("RETURN")','at = @At("RETURN"), require=2'),
 'extra_param':TICK.replace('CallbackInfo ci','int x, CallbackInfo ci'),
 'replacement_hud':REPLACEMENT,
 'whole_hud_draw':REPLACEMENT.replace(',cancellable=true','').replace('ci.cancel();',''),
 'wrong_draw_signature':HUD.replace('GuiGraphicsExtractor graphics, DeltaTracker delta','DeltaTracker delta, GuiGraphicsExtractor graphics'),
}
def lines(r,hook,target):
    h=support.lines(r,hook)
    s=support.lines(r,hook,'sunrise')
    return s or h if target=='sunrise' else h
def vm_declarations(path,cls):
    with zipfile.ZipFile(path) as z:buf=z.read(cls+'.class')
    off=0
    def get(fmt):
        nonlocal off
        ans=struct.unpack_from('>'+fmt,buf,off);off+=struct.calcsize('>'+fmt)
        return ans[0] if len(ans)==1 else ans
    assert get('I')==0xcafebabe
    get('HH');count=get('H');cp={};i=1
    while i<count:
        tag=get('B')
        if tag==1:
            n=get('H');cp[i]=buf[off:off+n].decode('utf-8','replace');off+=n
        elif tag in (3,4,9,10,11,12,17,18):off+=4
        elif tag in (5,6):off+=8;i+=1
        elif tag in (7,8,16,19,20):off+=2
        elif tag==15:off+=3
        else:raise AssertionError(tag)
        i+=1
    get('HHH');n=get('H');off+=2*n
    def read_table():
        nonlocal off
        out=[]
        for _ in range(get('H')):
            access,name,desc,n=get('HHHH');out.append((cp[name],cp[desc],access))
            for _ in range(n):get('H');size=get('I');off+=size
        return out
    return read_table(),read_table()
def metadata(p):
    mc='net/minecraft/client/Minecraft';hud='net/minecraft/client/gui/Hud';con='net/minecraft/client/multiplayer/ClientPacketListener'
    fs,ms=vm_declarations(p,mc);_,hs=vm_declarations(p,hud);_,cs=vm_declarations(p,con)
    fields={n:d for n,d,_ in fs if n in ('player','rightClickDelay')};assert fields=={'player':'Lnet/minecraft/client/player/LocalPlayer;','rightClickDelay':'I'}
    tick=next(d for n,d,_ in ms if n=='tick');assert tick=='()V'
    login=next(d for n,d,_ in cs if n=='handleLogin');assert login=='(Lnet/minecraft/network/protocol/game/ClientboundLoginPacket;)V'
    huds={n:d for n,d,_ in hs if n in ('extractRenderState','extractCrosshair','extractItemHotbar','extractEffects','extractBossOverlay','extractSleepOverlay','extractOverlayMessage','extractTitle','extractChat','extractScoreboardSidebar','extractSelectedItemName','extractVehicleHealth')}
    assert len(huds)==12
    assert all(d in ('(Lnet/minecraft/client/gui/GuiGraphicsExtractor;Lnet/minecraft/client/DeltaTracker;)V','(Lnet/minecraft/client/gui/GuiGraphicsExtractor;)V') for d in huds.values())
    return {'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'fields':fields,'tick':tick,'login':login,'hud':huds}
def java_tick(root,java,src,tag):
    # Woven receiver surrogate; remove annotations/imports only, preserving
    # original private method body and exact this-cast identity.
    body=src.split('abstract class DemoMixin {',1)[1].rsplit('}',1)[0]
    body=re.sub(r'@Inject\([^\n]*\)','',body)
    body=re.sub(r'@(Shadow|Nullable|Unique)\s*','',body)
    code='''import java.util.*;class Main {
 public static void main(String[] args) throws Exception{
 var m=new Minecraft();var method=Minecraft.class.getDeclaredMethod("demo$tick",CallbackInfo.class);method.setAccessible(true);
 var counter=Minecraft.class.getDeclaredField("ticks");counter.setAccessible(true);
 for(int start:new int[]{0,18,19,20,Integer.MAX_VALUE,Integer.MIN_VALUE})for(boolean present:new boolean[]{false,true}){
 counter.setInt(m,start);m.delay(4);m.player=present?new LocalPlayer():null;
 method.invoke(m,new CallbackInfo());System.out.println(start+" "+present+" "+counter.getInt(m)+" "+m.delay()+" "+(present?String.join(",",m.player.rows):""));
 }}
}
class LocalPlayer{List<String> rows=new ArrayList<>();void sendSystemMessage(Component c){rows.add(c.value());}}
record Component(String value){static Component literal(String s){return new Component(s);}}
class CallbackInfo{}
class Minecraft {void delay(int n){rightClickDelay=n;}int delay(){return rightClickDelay;}
'''+body+'}'
    p=root/f'{tag}.java';p.write_text(code);return support.run([java,'-XX:-UsePerfData',p]).splitlines()
def java_hud(root,java):
    body=HUD.split('private void demo$hide',1)[1].rsplit('}',1)[0]
    code='''class Main {public static void main(String[]args){
 for(boolean p:new boolean[]{false,true}){Minecraft.paused=p;var ci=new CallbackInfo();new Hud().demo$hide(new GuiGraphicsExtractor(),new DeltaTracker(),ci);System.out.println(p+" "+ci.cancelled);}}}
class Minecraft{static boolean paused;static Minecraft getInstance(){return new Minecraft();}boolean isPaused(){return paused;}}
class GuiGraphicsExtractor{}class DeltaTracker{}class CallbackInfo{boolean cancelled;void cancel(){cancelled=true;}}
class Hud{void demo$hide'''+body+'}'
    p=root/'HudMain.java';p.write_text(code);return support.run([java,'-XX:-UsePerfData',p]).splitlines()
MOCK=r'''
#![allow(unused,dead_code,non_upper_case_globals)]
use std::sync::atomic::{AtomicI32,AtomicI64,AtomicBool,Ordering::Relaxed};
#[derive(Clone)]pub struct Text(String);impl Text{pub fn literal(s:&str)->Self{Self(s.into())}}
#[derive(Default)]struct Host{present:bool,delay:u32,paused:bool,rows:Vec<String>}
impl Host{fn local_player(&self)->Option<()>{self.present.then_some(())}fn chat_line(&mut self,t:Text)->bool{self.rows.push(t.0);true}fn set_right_click_delay(&mut self,n:u32)->bool{self.delay=n;true}fn is_paused(&self)->bool{self.paused}}
#[derive(PartialEq,Debug)]enum Flow{Continue,Cancel}struct Event<'a>{layer:&'a str}
'''
def declarations(r):
    return '\n'.join(v for _,v in r['variables'])
def tick_module(tag,r,target,hook,actual=False):
    dec=declarations(r);text=lines(r,hook,target);atom=r['variables'][0][0]
    if actual:return f'mod {tag}{{use mod_api::{{ClientHost,Text}};use std::sync::atomic::{{AtomicI32,AtomicI64,AtomicBool,Ordering::Relaxed}};{dec}\npub fn run(host:&mut dyn ClientHost){{{text}\n}}}}'
    return f'''mod {tag}{{use super::*;{dec}
fn run(host:&mut Host){{{text}
 host.rows.push("following".into());
}}
pub fn probe(){{for start in [0i32,18,19,20,i32::MAX,i32::MIN]{{for present in [false,true]{{{atom}.store(start,Relaxed);let mut h=Host{{present,delay:4,..Default::default()}};run(&mut h);println!("{{}} {{}} {{}} {{}} {{}}",start,present,{atom}.load(Relaxed),h.delay,h.rows.join(","));}}}}}}
}}'''
def hud_module(tag,r,target,actual=False):
    text=lines(r,'gui_layer_pre',target)
    if actual:return f"mod {tag}{{use mod_api::{{ClientHost,Flow,GuiLayerPreEvent}};pub fn run(host:&dyn ClientHost,event:&mut GuiLayerPreEvent<'_>)->Flow{{{text}\nFlow::Continue}}}}"
    return f'''mod {tag}{{use super::*;
fn run(host:&Host,event:&Event,following:&mut bool)->Flow{{{text}
*following=true;Flow::Continue}}
pub fn probe(){{for paused in [false,true]{{for layer in ["minecraft:crosshair","other:custom_crosshair"]{{let mut following=false;let result=run(&Host{{paused,..Default::default()}},&Event{{layer}},&mut following);println!("{{}} {{}} {{}} {{}}",paused,layer,result==Flow::Cancel,following);}}}}}}}}'''
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('blood','prior','rust-hopper','rustc','java','cargo','sdk-horizon','sdk-sunrise','game-horizon','game-sunrise'):
        p.add_argument('--'+arg,required=True,type=pathlib.Path)
    a=p.parse_args()
    meta={target:metadata(getattr(a,'game_'+target)) for target in ('horizon','sunrise')}
    with tempfile.TemporaryDirectory(prefix='mixin-exact-proof-') as folder:
        d=pathlib.Path(folder);records={};modules=[];calls=[];actual={};expected=[]
        for tag,src,hook in [('tick',TICK,'client_tick_post'),('head_delay',HEAD_DELAY,'client_tick_pre'),('head',HEAD,'client_tick_pre')]:
            n=support.native(a.blood,src);prior=support.native(a.prior,src);old=support.original(a.rust_hopper,src,d/f'old-{tag}')
            assert len(n['variables'])==1 and n['converted']>0 and prior['converted']==0,(tag,n,prior)
            j=java_tick(d,a.java,src,tag);actual[tag]=(n,hook)
            records[tag]={'native':[n['converted'],n['statements']],'prior':[prior['converted'],prior['statements']],'original':[old['converted'],old['statements']],'jvm':j,'rust':{}}
            for target in ('horizon','sunrise'):
                key=f'{target}_{tag}';modules.append(tick_module(key,n,target,hook));calls.append(f'{key}::probe();')
                matches=[]
                for row in j:
                    parts=row.split(' ',4)
                    if tag in ('tick','head_delay') and target=='horizon':parts[3]='4'
                    parts[4]=','.join(x for x in (parts[4],'following') if x);matches.append(' '.join(parts))
                expected.extend(matches);records[tag]['rust'][target]=matches
            if tag=='tick':
                # Original returns from the generated hook; only its known
                # original scope is compared, not newly scoped following callback.
                assert 'TICKS.fetch_add(1, Relaxed);' in lines(old,hook,'horizon')
                # The original JSON projection omits its private state declaration.
                # This isolated recording harness supplies the same default int state.
                old['variables']=[['TICKS','static TICKS: AtomicI32 = AtomicI32::new(0);']]
                key='original_tick';mod=tick_module(key,old,'horizon',hook).replace('host.rows.push("following".into());','')
                modules.append(mod);calls.append(key+'::probe();')
                for row in j:
                    parts=row.split(' ',4);parts[3]='4';expected.append(' '.join(parts))
                records[tag]['original_known_projection_queries']=len(j)
                records[tag]['original_harness_state_declaration']='static TICKS: AtomicI32 = AtomicI32::new(0); (original JSON omits declarations)'
        hud=support.native(a.blood,HUD);old_hud=support.original(a.rust_hopper,HUD,d/'old-hud');prior_hud=support.native(a.prior,HUD)
        assert hud['statements']==hud['converted']>0 and prior_hud['converted']==0
        j=java_hud(d,a.java);records['hud']={'native':[hud['converted'],hud['statements']],'prior':[prior_hud['converted'],prior_hud['statements']],'original':[old_hud['converted'],old_hud['statements']],'jvm':j}
        for target in ('horizon','sunrise'):
            key=f'{target}_hud';modules.append(hud_module(key,hud,target));calls.append(key+'::probe();')
            for row in j:
                paused,cancelled=row.split();expected.extend([f'{paused} minecraft:crosshair {cancelled} '+str(cancelled=='false').lower(),f'{paused} other:custom_crosshair false true'])
        guards={}
        for tag,src in GUARDS.items():
            r=support.native(a.blood,src)
            assert r['converted']==0 and not r['variables'],(tag,r)
            guards[tag]='retained inert; no state/cancel/draw'
        capture={}
        for index,source in RAW_CASES.items():
            n=support.native(a.blood,source);prev=support.native(a.prior,source);orig=support.original(a.rust_hopper,source,d/f'raw-{index}')
            assert n['converted']==0 and prev['converted']==0
            capture[index]={'native':[n['converted'],n['statements']],'prior':[prev['converted'],prev['statements']],'original':[orig['converted'],orig['statements']],'source_sha256':hashlib.sha256(source.encode()).hexdigest()}
        rs=d/'proof.rs';bin=d/'proof';rs.write_text(MOCK+'\n'+'\n'.join(modules)+'\nfn main(){'+''.join(calls)+'}')
        support.run([a.rustc,'--edition=2024','-C','overflow-checks=yes',rs,'-o',bin])
        rows=support.run([bin]).splitlines();assert rows==expected,[(x,y) for x,y in zip(rows,expected) if x!=y]
        sdk={}
        for target in ('horizon','sunrise'):
            source=getattr(a,'sdk_'+target).resolve();crate=d/f'sdk-{target}';(crate/'src').mkdir(parents=True);pkg=source/'crates'/f'{target}-mod-api'
            (crate/'Cargo.toml').write_text(f'[package]\nname="hopper-mixin-exact-check"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\nmod_api={{package="{target}-mod-api",path="{pkg}"}}\n')
            code=[tick_module(tag,r,target,hook,True) for tag,(r,hook) in actual.items()]+[hud_module('hud',hud,target,True)]
            (crate/'src/lib.rs').write_text('#![allow(unused,dead_code,non_upper_case_globals)]\n'+'\n'.join(code))
            support.run([a.cargo,'check','--offline','--manifest-path',crate/'Cargo.toml'],cwd=crate,timeout=450)
            sdk[target]={'source_typecheck':'passed','functions':len(code)}
        print(json.dumps({'base':'c4da298','official_declaration_metadata':meta,'fixtures':records,'raw_original_captures':capture,'guards':guards,'native_runtime_rows':len(rows),'sdk':sdk,'scope':'Pinned official Minecraft declaration metadata only; Java method bodies execute in JDK with recording woven-receiver surrogate, not Minecraft or actual mixin transformation. Original/native emitted Rust executed with recording SDK doubles and both actual pinned SDK source checks. Horizon delay remains TODO, Sunrise setter checked. Following callback executes after local return; custom crosshair suffix never cancels.'},indent=2))
if __name__=='__main__':main()
