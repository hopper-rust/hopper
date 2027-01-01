#!/usr/bin/env python3
"""Real original/native converter, generated Rust + pinned Graphics adapter,
Java source-launch and optional official SDK source checks for scoped HUD calls.
Recording doubles log dimensions/font reads as well as drawing order.
"""
import argparse, hashlib, json, pathlib, re, subprocess, tempfile
import hud_scope_wave_proof as h
import hud_scope_wave_jdk as j

METHODS = '''
static class Panel {
 static void stroke(GuiGraphicsExtractor g, Font font, int x, int y, int z) {
   g.horizontalLine(x, y, z, -1); g.text(font,"x",x,y,-1);
 }
 static void draw(GuiGraphicsExtractor g, Font font) {
   stroke(g,font,font.width("left"),g.guiHeight(),font.width("right"));
 }
}
'''
CASES = {
 'adjacent_groups': h.source('graphics.horizontalLine(0,10,5,-1); graphics.verticalLine(5,0,10,-1); int gap=2; graphics.outline(gap,0,10,10,-1); graphics.horizontalLine(0,gap,0,-1);'),
 'unused_local_chain': h.source('int unusedWidth=graphics.guiWidth(); int unusedCopy=unusedWidth; int width=graphics.guiWidth(); graphics.outline(0,0,width,3,-1);'),
 'callback_apart':h.source('Panel.stroke(graphics,MC.font,MC.font.width("first"),graphics.guiWidth(),MC.font.width("third"));',METHODS),
 'class_apart':h.source('Panel.draw(graphics,MC.font);',METHODS),
 'both_callbacks':h.source('graphics.outline(0,0,10,10,-1); graphics.verticalLine(1,2,3,-1);').replace('}); }','}); HudElementRegistry.addLast(Identifier.parse("a:next"), (graphics, delta) -> {graphics.horizontalLine(2,3,4,-1);}); }'),
}
# Keep deliberate incomplete outputs distinct from complete fixture conversion.
EXPECT = {'adjacent_groups':(5,5),'unused_local_chain':(2,4),'callback_apart':(1,1),'class_apart':(1,1),'both_callbacks':(3,3)}
GUARDS={
 'unproved_arg':h.source('Panel.stroke(graphics,MC.font,unknown(),graphics.guiWidth(),3); graphics.outline(0,0,3,3,-1);',METHODS),
 'temp_shadow':h.source('int __hopper_hud_arg_2=1; Panel.stroke(graphics,MC.font,1,graphics.guiWidth(),3);',METHODS),
 'unbalanced':h.source('graphics.enableScissor(0,0,10,10); Panel.stroke(graphics,MC.font,1,graphics.guiWidth(),3);',METHODS),
 'string_before_borrow':h.source('Panel.stroke(graphics,MC.font,"x",graphics.guiWidth());', '''static class Panel { static void stroke(GuiGraphicsExtractor g,Font font,String s,int x){g.text(font,s,x,0,-1);} }'''),
 'failed_direct_group':h.source('graphics.horizontalLine(0,unknown(),3,-1); graphics.fill(0,0,3,3,-1);'),
}

def rows(line):
    return json.loads(line.split(':',1)[1])

def sha(items):
    return hashlib.sha256(json.dumps(items,ensure_ascii=False).encode()).hexdigest()

def sdk_recording():
    # Reads happen through shared references on both target APIs. Use an
    # independent pending log to avoid changing the actual SDK adapter.
    h.COMMON += '''
thread_local!{static READS: std::cell::RefCell<Vec<String>>=const{std::cell::RefCell::new(Vec::new())};}
fn read_event(x:String){READS.with(|r|r.borrow_mut().push(x));}
'''
    h.COMMON=h.COMMON.replace('self.rows.push(format!("{action}', 'self.rows.extend(READS.with(|r|std::mem::take(&mut *r.borrow_mut())));self.rows.push(format!("{action}')
    for key in ('HORIZON','SUNRISE'):
        src=getattr(h,key)
        src=src.replace('fn size(&self)->[f32;2]{[120.,80.]}','fn size(&self)->[f32;2]{read_event("read:size".into());[120.,80.]}')
        src=src.replace('{Ok(t.0.encode_utf16().count() as i32*6)}','{read_event(format!("read:font:{}",t.0));Ok(t.0.encode_utf16().count() as i32*6)}')
        src=src.replace('{t.0.encode_utf16().count() as i32*6}}','{read_event(format!("read:font:{}",t.0));t.0.encode_utf16().count() as i32*6}}')
        setattr(h,key,src)

def java_rows(work,java):
    prefix=j.prefix.replace('int getGuiScaledWidth(){return 120;} int getGuiScaledHeight(){return 80;}',
      'int getGuiScaledWidth(){HudElementRegistry.actual.rows.add("read:size");return 120;} int getGuiScaledHeight(){HudElementRegistry.actual.rows.add("read:size");return 80;}')
    prefix=prefix.replace('int width(String s){return s.length()*6;}','int width(String s){HudElementRegistry.actual.rows.add("read:font:"+s);return s.length()*6;}')
    prefix=prefix.replace('int guiWidth(){return 120;}int guiHeight(){return 80;}','int guiWidth(){rows.add("read:size");return 120;}int guiHeight(){rows.add("read:size");return 80;}')
    parts=[]
    for i,src in enumerate(CASES.values()):
        parts.append(re.sub(r'^import .*?;\s*','',src,flags=re.M).replace('class Test implements','class Test'+str(i)+' implements'))
    main='class Main{public static void main(String[] args){'+''.join('HudElementRegistry.actual=new GuiGraphicsExtractor();new Test'+str(i)+'().onInitializeClient();if(!HudElementRegistry.actual.clips.isEmpty()||!HudElementRegistry.actual.poseDepth.isEmpty())throw new AssertionError();System.out.println("CASE '+str(i)+'");for(String row:HudElementRegistry.actual.rows)System.out.println(row);' for i in range(len(CASES)))+'}}'
    imports,rest=prefix.split('interface ClientModInitializer',1)
    f=work/'Main.java';f.write_text(imports+main+'\ninterface ClientModInitializer'+rest+'\n'+'\n'.join(parts))
    observed=[]
    for line in h.run([java,f]).splitlines():
        if line.startswith('CASE '):observed.append([])
        else:observed[-1].append(line)
    assert len(observed)==len(CASES)
    return dict(zip(CASES,observed))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--blood',required=True,type=pathlib.Path);ap.add_argument('--rust-hopper',required=True,type=pathlib.Path)
    ap.add_argument('--baseline-blood',type=pathlib.Path);ap.add_argument('--rustc',default='rustc');ap.add_argument('--java',default='java')
    ap.add_argument('--cargo',default='cargo');ap.add_argument('--sdk-horizon',type=pathlib.Path);ap.add_argument('--sdk-sunrise',type=pathlib.Path)
    z=ap.parse_args(); sdk_recording()
    reports={};results={};negative={};runtime={}
    with tempfile.TemporaryDirectory(prefix='hud-group-wave-') as temp:
        work=pathlib.Path(temp);src=work/'input';src.mkdir()
        java=java_rows(work,z.java)
        for name,source in CASES.items():
            (src/'Test.java').write_text(source)
            r=h.convert(z.blood.resolve(),source)
            assert (r['converted'],r['statements'])==EXPECT[name],(name,r)
            b={t:json.loads(h.run([z.rust_hopper.resolve(),'convert',src,'--json','--target',t],cwd=h.ROOT)) for t in ('horizon','sunrise')}
            reports[name]={'blood':r,**b}
            result={'blood':list(EXPECT[name]),'original_hopper':[b['horizon']['converted'],b['horizon']['statements']],
                'blocks':len(r['hooks']['render_gui_post']),
                'graphics_wrappers':sum(l.count('classes::Graphics::new(') for l in h.flatten(r,'horizon')),
                'exact_horizon_hook':r['hooks']==b['horizon']['hooks']}
            if z.baseline_blood:
                prior=h.convert(z.baseline_blood.resolve(),source)
                result['previous_blood']=[prior['converted'],prior['statements']]
            results[name]=result
        for name,source in GUARDS.items():
            r=h.convert(z.blood.resolve(),source)
            assert r['converted']==0 and not any('Graphics::new' in l for l in h.flatten(r,'horizon')),(name,r)
            negative[name]='inert TODO'
        for target in ('horizon','sunrise'):
            entries=[]
            for v in reports.values():
                for k in ('blood',target):
                    r=v[k]
                    entries.append((r,h.flatten(r,target)))
            traces=h.compile_run(work,z.rustc,target,entries)
            out={}
            for i,name in enumerate(CASES):
                new,old=rows(traces[i*2]),rows(traces[i*2+1])
                assert new==old,(target,name,new,old)
                jvm=java[name]
                if name=='unused_local_chain':
                    # The retained unused declarations intentionally run only
                    # in original Java; both original Hopper and Blood omit
                    # their unused reads from emitted Rust, not their drawing.
                    assert sum(r=='read:size' for r in jvm)==2
                    assert sum(r=='read:size' for r in new)==1
                    assert [r for r in jvm if not r.startswith('read:')]==[r for r in new if not r.startswith('read:')]
                else:
                    assert jvm==new,(target,name,jvm,new)
                out[name]={'trace_sha256':sha(new),'original_hopper_rust_equal':True,
                           'java_trace_equal':jvm==new,'java_drawing_equal':True,
                           'drawing_records':sum(not r.startswith('read:') for r in new),
                           'read_order':[r for r in new if r.startswith('read:')]}
            runtime[target]=out
            sdk=getattr(z,'sdk_'+target)
            if sdk:
                runtime[target]['actual_sdk_typecheck']=h.sdk_check(work,z.cargo,sdk,target,[x['blood'] for x in reports.values()])
    print(json.dumps({'cases':results,'guards':negative,'runtime':runtime,
      'scope':'Pinned original/native converter; actual emitted Rust against the unchanged SDK adapters and recording doubles. Java source-launch with independent recording host fixture. Optional actual SDK source typechecks, no gameplay or package admission.'},indent=2))
if __name__=='__main__':main()
