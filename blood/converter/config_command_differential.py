#!/usr/bin/env python3
"""Native Blood vs actual Rust CLI and direct Rust core (settings/Sunrise not in CLI)."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser()
for n in ('rust','blood','oracle','upstream'):p.add_argument('--'+n,required=True,type=pathlib.Path)
a=p.parse_args()
for n in ('rust','blood','oracle','upstream'):setattr(a,n,getattr(a,n).resolve())
def file(path,text):return {'path':path,'text':text}
def tick(code, members=''):
 return file('Main.java','package demo; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; class Main {'+members+'void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{'+code+'});}}')
def cfg(source,name='ModConfig'):return file(name+'.java','package demo; '+source)
def command(tree,extra='',body=False):
 statement=tree if body else 'd.register('+tree+');'
 return file('Test.java','import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback; import net.fabricmc.fabric.api.client.command.v2.ClientCommands; '+extra+' class Main { void init(){ClientCommandRegistrationCallback.EVENT.register((d,a)->{'+statement+'});}}')
base='public class ModConfig implements ConfigData { public boolean hideCrosshair=true; @ConfigEntry.BoundedDiscrete(min=1,max=20) public int size=5; public int unbounded=3; public Mode mode=Mode.RIGHT; @ConfigEntry.Gui.Excluded public boolean secret; public transient boolean now; public static boolean shared; enum Mode { LEFT, RIGHT, IN_THE_MIDDLE; } public static ModConfig get(){return AutoConfig.getConfigHolder(ModConfig.class).getConfig();}}'
fixtures={
 'cloth_range_choice_and_toggle':[tick('if(ModConfig.get().hideCrosshair && ModConfig.get().size > 4 && ModConfig.get().mode == ModConfig.Mode.RIGHT) return;'),cfg(base)],
 'cloth_reversed_enum':[tick('if(ModConfig.Mode.RIGHT != ModConfig.get().mode) return;'),cfg(base)],
 'midnight_float_and_bool':[tick('if(ModConfig.enabled && ModConfig.speed < 1) return;'),cfg('class ModConfig extends MidnightConfig { @Comment public static Comment title; @Entry(category="main") public static boolean enabled=true; @Entry(min=0,max=1,isSlider=true) public static float speed=0.5f; public static boolean loaded; }')],
 'invalid_range_defaults':[tick(''),cfg('class ModConfig implements ConfigData { @ConfigEntry.BoundedDiscrete(min=10,max=1) public int bad=5; @ConfigEntry.BoundedDiscrete(min=1,max=3) public int beyond=4; @ConfigEntry.BoundedDiscrete(max=0) public int zero; public int unbounded=7; }')],
 'metadata_without_getter':[tick(''),cfg('class ModConfig implements ConfigData { boolean enabled; Boolean boxed=true; Boolean unknown; private boolean hidden=false; }')],
 'obsolete_config':[tick(''),cfg('class ModConfig implements ConfigData { boolean enabled=true; }'),cfg('class ModConfigV1 implements ConfigData { boolean enabled=false; }','ModConfigV1')],
 'duplicate_config_keys':[tick(''),cfg('class ModConfig implements ConfigData { boolean enabled=true; }'),cfg('class ExtraConfig implements ConfigData { boolean enabled=false; }','ExtraConfig')],
 'bounded_integer':[command('ClientCommands.literal("bounded").then(ClientCommands.argument("value",IntegerArgumentType.integer(-2,9)).executes(c->{int value=IntegerArgumentType.getInteger(c,"value"); c.getSource().sendFeedback(Component.literal("n="+value));return 1;}))')],
 'bounded_unused_integer':[command('ClientCommands.literal("bounded").then(ClientCommands.argument("value",IntegerArgumentType.integer(1,9)).executes(c->{return 1;}))')],
 'unbounded_integer':[command('ClientCommands.literal("int").then(ClientCommands.argument("value",IntegerArgumentType.integer()).executes(c->{return 1;}))')],
 'mismatched_getter':[command('ClientCommands.literal("invalid").then(ClientCommands.argument("value",IntegerArgumentType.integer()).executes(c->{long value=LongArgumentType.getLong(c,"value"); c.getSource().sendFeedback(Component.literal("n="+value));return 1;}))')],
 'boolean_value':[command('ClientCommands.literal("bool").then(ClientCommands.argument("enabled",BoolArgumentType.bool()).executes(c->{boolean enabled=BoolArgumentType.getBool(c,"enabled"); c.getSource().sendFeedback(Component.literal("v="+enabled));return 1;}))')],
 'finite_double_unused':[command('ClientCommands.literal("num").then(ClientCommands.argument("value",DoubleArgumentType.doubleArg()).executes(c->{return 1;}))')],
 'word_validation':[command('ClientCommands.literal("word").then(ClientCommands.argument("word",StringArgumentType.word()).executes(c->{return 1;}))')],
 'greedy_nonempty':[command('ClientCommands.literal("say").then(ClientCommands.argument("message",StringArgumentType.greedyString()).executes(c->{return 1;}))')],
 'long_full_domain':[command('ClientCommands.literal("long").then(ClientCommands.argument("value",LongArgumentType.longArg()).executes(c->{return 1;}))')],
 'long_bounded_i32_domain':[command('ClientCommands.literal("long").then(ClientCommands.argument("value",LongArgumentType.longArg(0L,9L)).executes(c->{return 1;}))')],
 'permissions_retained':[command('ClientCommands.literal("admin").requires(c->allowed()).executes(c->{return 1;})')],
 'disjoint_static_import_branches':[command('literal("home").then(literal("list").executes(c->{return 1;})).then(literal("next").executes(c->{return 1;}))','import static net.fabricmc.fabric.api.client.command.v2.ClientCommands.literal;')],
 'reserved_argument_binding':[command('ClientCommands.literal("x").then(ClientCommands.argument("true",StringArgumentType.word()).executes(c->{c.getSource().sendFeedback(Component.literal(StringArgumentType.getString(c,"true"))); return 1;}))')],
 'qualified_key_read':[tick('if(Main.KEY.isDown()) return; if(this.KEY.consumeClick()) return;','static final KeyMapping KEY=new KeyMapping("key.demo.key",GLFW.GLFW_KEY_K,"demo");')],
 'cross_file_qualified_key':[tick('if(Keys.KEY.wasPressed()) return;'),file('Keys.java','package demo; class Keys {public static final KeyMapping KEY=new KeyMapping("key.demo.key",InputConstants.KEY_R,"demo");}')],
 'terminal_clock_execute':[tick('c.execute(()->{long now=System.currentTimeMillis(); if(Objects.equals(now,0)) return;});')],
 'nonterminal_clock_execute':[tick('c.execute(()->{long now=System.currentTimeMillis(); if(Objects.equals(now,0)) return;}); c.setScreen(null);')],
}
def run(cmd,**kwargs):
 return json.loads(subprocess.run(cmd,capture_output=True,text=True,check=True,timeout=30,**kwargs).stdout)
shared=('hooks','key_defaults','statements','converted','kept','classes')
keys=shared+('settings','sunrise')
results={}
for n,files in fixtures.items():
 encoded=json.dumps(files)
 with tempfile.TemporaryDirectory(prefix='config-command-oracle-') as d:
  for f in files:(pathlib.Path(d)/f['path']).write_text(f['text'])
  cli=run([str(a.rust),'convert',d,'--json'],cwd=a.upstream)
  rust=run([str(a.oracle)],input=encoded)
  blood=run([str(a.blood)],input=encoded)
  blood['classes']=blood['classes']['files']
  diffs=[k for k in keys if blood[k]!=rust[k]]
  cli_diffs=[k for k in shared if blood[k]!=cli[k]]
  oracle_cli=[k for k in shared if rust[k]!=cli[k]]
  results[n]={'exact':not diffs,'cli_exact':not cli_diffs,'diffs':diffs,'cli_diffs':cli_diffs,'oracle_cli_diffs':oracle_cli,'rust':{k:rust[k] for k in keys},'blood':{k:blood[k] for k in keys}}
print(json.dumps({'exact':sum(x['exact'] for x in results.values()),'cli_exact':sum(x['cli_exact'] for x in results.values()),'total':len(results),'cases':results},indent=2,ensure_ascii=False))
