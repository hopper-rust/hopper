#!/usr/bin/env python3
"""Actual Rust CLI/core vs native Blood event-flow shapes and counts."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser()
for name in ('rust','blood','oracle','upstream'):p.add_argument('--'+name,required=True,type=pathlib.Path)
a=p.parse_args()
for name in ('rust','blood','oracle','upstream'):setattr(a,name,getattr(a,name).resolve())
def tick(code):
 return {'path':'Main.java','text':'import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; class Main {static final KeyMapping KEY=new KeyMapping("key.a.go",GLFW.GLFW_KEY_N,"a");void init(){ClientTickEvents.END_CLIENT_TICK.register(client->{'+code+'});}}'}
def allow(listener):
 return {'path':'Main.java','text':'import net.fabricmc.fabric.api.client.message.v1.ClientReceiveMessageEvents; class Main {void init(){ClientReceiveMessageEvents.ALLOW_GAME.register('+listener+');}}'}
codes={
 'for_pure':'int n=0;for(int i=0;i<3;i++){n++;}client.player.sendSystemMessage(Component.literal("x"+n));',
 'for_desc':'int n=0;for(int i=3;i>0;i--){n++;}',
 'for_inclusive':'int n=0;for(int i=0;i<=3;i++){n++;}',
 'for_local_bound':'int limit=3;int n=0;for(int i=0;i<limit;i++){n++;}',
 'for_break_continue':'int n=0;for(int i=0;i<5;i++){if(i==1)continue;if(i>3)break;n++;}client.player.sendSystemMessage(Component.literal("x"+n));',
 'for_host_effect':'for(int i=0;i<3;i++){client.player.sendSystemMessage(Component.literal("x"+i));}',
 'for_return':'for(int i=0;i<3;i++){if(i==1)return;}client.setScreen(null);',
 'for_counter_mutation':'int n=0;for(int i=0;i<3;i++){i++;n++;}',
 'for_mutable_bound':'int limit=3;int n=0;for(int i=0;i<limit;i++){limit--;n++;}',
 'for_inclusive_wrap':'int n=0;for(int i=0;i<=2147483647;i++){n++;}',
 'for_budget':'int n=0;for(int i=0;i<1000001;i++){n++;}',
 'for_outer_overflow':'int n=2147483647;for(int i=0;i<3;i++){n++;}',
 'for_bitwise_index':'for(int i=0;i<3;i++){i|=1;}',
 'for_bitwise_then_incr':'int n=0;for(int i=0;i<3;i++){n|=2147483647;n++;}',
 'for_unknown_effect':'for(int i=0;i<3;i++){unknown();client.setScreen(null);}',
 'while_progress':'int n=3;while(n>0){client.player.sendSystemMessage(Component.literal("x"+n));n--;}',
 'while_progress_continue':'int n=2;while(n>0){if(n==1)continue;n--;}',
 'while_true_break':'int n=0;while(true){n++;break;}',
 'while_true_unknown_exit':'while(true){if(KEY.consumeClick())break;}',
 'while_key_break':'while(KEY.consumeClick()){break;}',
 'while_key_partial_break':'while(KEY.consumeClick()){unknown();break;}',
 'while_key_partial_return':'while(KEY.consumeClick()){unknown();return;}',
 'while_key_alternative':'while(KEY.consumeClick()||client.player!=null){client.setScreen(new MyScreen());}',
 'do_counted':'int n=0;do{n++;}while(n<3);',
 'do_false':'int n=0;do{n++;}while(false);client.setScreen(null);',
 'do_continue':'int n=0;do{n++;continue;}while(n<3);',
 'do_overflow':'int n=2147483647;do{n++;}while(n<3);',
 'enhanced_pure':'int[] items=new int[3];items[1]=2;int n=0;for(int i:items){if(i>0)n++;}',
 'enhanced_host':'int[] items=new int[3];items[1]=2;for(int i:items){client.player.sendSystemMessage(Component.literal("x"+i));}',
 'enhanced_array_write':'int[] items=new int[3];for(int i:items){items[0]=i;}',
 'integer_switch_arrow':'int n=2;int count=0;switch(n){case 1,2->count++;default->count--;}',
 'integer_switch_colon':'int n=2;int count=0;switch(n){case 1:case 2:count++;break;default:count--;}',
 'integer_switch_host':'int n=2;switch(n){case 1,2->client.player.sendSystemMessage(Component.literal("a"));default->client.player.sendSystemMessage(Component.literal("b"));}',
 'switch_fallthrough':'int n=2;switch(n){case 1:client.setScreen(null);case 2:client.setScreen(null);break;}',
 'switch_duplicate_label':'int n=2;switch(n){case 1->client.setScreen(null);case 1->client.setScreen(null);}',
 'switch_nested_break':'int n=2;switch(n){case 1:if(n>0)break;break;default:break;}',
 'flattened_else_if':'int n=2;if(n>3)client.setScreen(null);else if(n>1)client.setScreen(null);else return;',
 'scope_blocks':'{int n=1;client.player.sendSystemMessage(Component.literal("x"+n));}{int n=2;client.player.sendSystemMessage(Component.literal("x"+n));}',
 'scope_unknown_mutation':'{int n=1;n=unknown();client.player.sendSystemMessage(Component.literal("x"+n));}',
 'scope_overflow':'{int n=2147483647;n++;}',
 'unsupported_try':'try{client.setScreen(null);}catch(Exception e){client.setScreen(null);}client.setScreen(null);',
 'throw_then_effect':'throw new RuntimeException("x");client.setScreen(null);',
 'literal_assert':'assert true;client.setScreen(null);',
}
fixtures={k:tick(v) for k,v in codes.items()}
fixtures.update({
 'allow_expression':allow('(message,overlay)->!overlay'),
 'allow_return':allow('(message,overlay)->{return !overlay;}'),
 'allow_unknown_return':allow('(message,overlay)->{if(overlay)return unknown(message);return false;}')
})
keys=('hooks','key_defaults','classes','statements','converted','kept','settings','sunrise','variables')
shared=keys[:6]
def run(cmd,**kw):return json.loads(subprocess.run(cmd,text=True,capture_output=True,check=True,timeout=30,**kw).stdout)
results={}
for n,src in fixtures.items():
 with tempfile.TemporaryDirectory(prefix='flow-diff-') as d:
  root=pathlib.Path(d);inp=root/'input';inp.mkdir();lib=root/'library';lib.mkdir();(inp/src['path']).write_text(src['text'])
  rust=run([str(a.oracle),str(lib)],input=json.dumps([src]))
  cli=run([str(a.rust),'convert',str(inp),'--json','--library',str(lib)],cwd=a.upstream)
  blood=run([str(a.blood)],input=json.dumps([src]));blood['classes']=blood['classes']['files']
  diff=[k for k in keys if rust[k]!=blood[k]];cd=[k for k in shared if cli[k]!=blood[k]]
  results[n]={'exact':not diff,'cli_exact':not cd,'diffs':diff,'cli_diffs':cd,'oracle_cli_diffs':[k for k in shared if cli[k]!=rust[k]],'rust':{k:rust[k] for k in keys},'blood':{k:blood[k] for k in keys}}
print(json.dumps({'exact':sum(v['exact'] for v in results.values()),'cli_exact':sum(v['cli_exact'] for v in results.values()),'total':len(results),'cases':results},indent=2,ensure_ascii=False))
