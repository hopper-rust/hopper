#!/usr/bin/env python3
"""State ownership, constants and control-flow parity against the actual Rust CLI."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('--rust',required=True,type=pathlib.Path);p.add_argument('--blood',required=True,type=pathlib.Path);p.add_argument('--upstream',required=True,type=pathlib.Path);a=p.parse_args()
a.rust=a.rust.resolve();a.blood=a.blood.resolve();a.upstream=a.upstream.resolve()
def source(members,code):
 return 'package demo;\nimport java.util.List;\nimport java.util.ArrayList;\nimport net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;\nclass Main {\nstatic final KeyMapping KEY = new KeyMapping("key.a.go", GLFW.GLFW_KEY_N, "a");\n'+members+'\nvoid init(){ClientTickEvents.END_CLIENT_TICK.register(client -> {\n'+code+'\n});}\n}'
fixtures={
 'atomic_toggle_count_and_guard':source('private static boolean enabled = true; static int ticks;', 'while (KEY.consumeClick()) { enabled = !enabled; } if (enabled) { ticks++; } if (ticks % 20 == 0) { ticks = 0; }'),
 'atomic_assign_and_long_widen':source('static int ticks; private static long last;', 'ticks++; last = ticks; if (last > ticks) ticks = 0;'),
 'atomic_compound':source('static int ticks = 1;', 'ticks += 3; ticks--; if (ticks > 3) ticks = 0;'),
 'atomic_constant_fold':source('static final int LIMIT = 20 * 60; static int ticks;', 'ticks++; if (ticks > LIMIT) ticks = 0;'),
 'atomic_constant_wrap':source('static final int WRAP = 100000 * 100000; static int got;', 'got = WRAP;'),
 'constant_string_and_int':source('static final String NAME = "a"; static final int LIMIT = 20 * 60;', 'client.player.sendSystemMessage(Component.literal(NAME + LIMIT));'),
 'another_method_writes_field':source('static int n; static void reset(){n=0;}', 'n++;'),
 'unknown_nested_write':source('static int n;', 'n++; other.run(() -> {n=5;});'),
 'unknown_guard_write':source('static int n;', 'if (unknown()) { n=2; } n++;'),
 'never_mutable_field':source('static boolean on = true;', 'if (on) {client.player.sendSystemMessage(Component.literal("a"));}'),
 'reflection_field_access':source('static int n; Object type = Main.class;', 'n++;'),
 'nonliteral_initializer':source('static int n = load();', 'n++;'),
 'instance_field_ambiguous':source('int n;', 'n++;'),
 'local_shadow':source('static int n;', 'int n=2; n++;'),
 'strict_local_decrement_loop':source('', 'int n = 2; while (n > 0) { n--; }'),
 'strict_local_increment_loop':source('', 'int n = 0; while (n < 5) { n++; }'),
 'unknown_loop_remains_java':source('', 'int n = 2; while (n > 0) { n = unknown(); }'),
 'local_numeric_comparison':source('', 'int n = 2; if (n > 1) return;'),
 'array_and_list_local_mutations':source('', 'int[] items = new int[5]; List<String> all = new ArrayList<>(); items[0] = 1; all.add("a");'),
 'array_read_and_write':source('', 'int[] items = new int[3]; items[1] = 1; if (items[1] > 0) return;'),
 'array_length':source('', 'int[] items = new int[3]; if (items.length > 2) return;'),
 'list_add_and_empty':source('', 'List<String> all = new ArrayList<>(); all.add("a"); if (!all.isEmpty()) return;'),
 'list_add_and_size':source('', 'List<String> all = new ArrayList<>(); all.add("a"); if (all.size() > 0) return;'),
 'array_alias_escape':source('', 'int[] items = new int[3]; consume(items); items[1] = 1;'),
 'array_dynamic_index':source('', 'int n = 1; int[] items = new int[3]; items[n] = 1;'),
 'array_out_of_bounds':source('', 'int[] items = new int[3]; items[4] = 1;'),
 'list_escape':source('', 'List<String> all = new ArrayList<>(); consume(all); all.add("a");'),
 'list_return_in_lambda':source('', 'List<String> all = new ArrayList<>(); other.run(() -> all.add("a"));'),
 'list_unknown_implementation':source('', 'List<String> all = new LinkedList<>(); all.add("a");'),

}
def proj(o,blood):
 return {k:(o[k]['files'] if k=='classes' and blood else o[k]) for k in ('hooks','key_defaults','statements','converted','kept','classes')}
results={}
for name,text in fixtures.items():
 with tempfile.TemporaryDirectory(prefix='converter-state-diff-') as d:
  (pathlib.Path(d)/'Main.java').write_text(text)
  r=subprocess.run([str(a.rust),'convert',d,'--library',str(a.upstream/'library'),'--json'],cwd=a.upstream,text=True,capture_output=True,check=True,timeout=20)
  b=subprocess.run([str(a.blood)],input=json.dumps([{'path':'Main.java','text':text}]),text=True,capture_output=True,check=True,timeout=20)
  full=json.loads(b.stdout);rj=proj(json.loads(r.stdout),False);bj=proj(full,True)
  diff={k:{'rust':rj[k],'blood':bj[k]} for k in rj if rj[k]!=bj[k]}
  results[name]={'match':not diff,'differences':diff,'rust':rj,'blood':bj,'blood_variables':full['variables']}
print(json.dumps({'exact':sum(x['match'] for x in results.values()),'total':len(results),'cases':results},ensure_ascii=False,indent=2))
