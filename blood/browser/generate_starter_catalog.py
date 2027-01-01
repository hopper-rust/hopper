#!/usr/bin/env python3
"""Generate audited stable hook and build policies from original pinned source."""
import datetime,json,pathlib,re,sys,tomllib
root=pathlib.Path(sys.argv[1]);out=pathlib.Path(__file__).with_name("starter_catalog.blood")
HOOKS=[
 "client_tick_post","client_tick_pre","server_tick","render_gui_post",
 "client_chat_received","screen_char_typed_pre","screen_key_released_pre","screen_render_pre",
 "screen_key_pressed_pre","screen_mouse_dragged_pre","screen_mouse_scrolled_pre","living_incoming_damage",
 "screen_mouse_button_pressed_pre","screen_mouse_button_released_pre",
]
rows=[];hook_rows=[]
for target,dir_name in (("horizon","core/data"),("sunrise","core/data/sunrise")):
    directory=root/dir_name
    builds=tomllib.loads((directory/"builds.toml").read_text())["build"]
    hook_table={}
    for line in (directory/"hooks.txt").read_text().splitlines():
        if line.startswith("#"):continue
        parts=line.split("\t")
        if len(parts)>=2:hook_table[parts[0]]=parts[1:]
    client_hooks=set((directory/"client_hooks.txt").read_text().splitlines())
    register="fn register(&self, r: &mut dyn Registrar, cx: &RegistrationContext)"
    if hook_table.get("register")!=[register]:raise SystemExit("Pinned register ABI changed")
    for hook in HOOKS:
        signatures=hook_table.get(hook,[])
        if len(signatures)!=1:raise SystemExit(f"Unknown or part-specific hook: {target}/{hook}")
        sig=signatures[0]
        # All chosen signatures are simple, stable and have only named params.
        # Match exactly what upstream's no-converted-block branch does.
        if not sig.startswith(f"fn {hook}(&self, "):raise SystemExit(f"Review unsupported hook signature: {sig}")
        gives=sig.rsplit(" -> ",1)
        if len(gives)==2 and gives[1]!="Flow":raise SystemExit(f"Review unsupported hook return: {sig}")
        inert="Flow::Continue" if len(gives)==2 else ""
        args=sig[sig.index("(")+1:sig.rindex(")")]
        if any(part.count(": ")!=1 for part in args.split(", ")[1:]):raise SystemExit(f"Review nested signature: {sig}")
        safe_sig=re.sub(r"(?<=\s)([a-zA-Z_][a-zA-Z0-9_]*): ",lambda m:"_"+m[1]+": ",sig)
        types=sorted(set(w for w in re.split(r"[^a-zA-Z0-9_]+",sig) if w and w[0].isupper() and w not in {"Self","Option","Vec","Result","String","Box"}))
        is_client="ClientHost" in sig or hook in client_hooks
        hook_rows.append('    StarterHook{target:'+json.dumps(target)+',name:'+json.dumps(hook)+',signature:'+json.dumps(safe_sig)+',types:'+json.dumps(types,separators=(',',':'))+',inert:'+json.dumps(inert)+',client:'+str(is_client).lower()+'},')
        for b in builds:
            if hook in b.get("lacks",[]) or b.get("was",{}).get(hook,sig)!=sig:
                raise SystemExit(f"Pinned {target}/{hook} ABI differs; review scaffold generator")
    for b in builds:
        if "register" in b.get("lacks",[]) or b.get("was",{}).get("register",register)!=register:raise SystemExit("Pinned register ABI changed")
        date=datetime.date.fromisoformat(b["date"]);label=f"{date.strftime('%b')} {date.day} ({b[target][:7]})"
        fields={"target":target,"commit":b[target],"game":b["game"],"mixins":b["mixins"],"label":label}
        rows.append("    StarterBuild{"+",".join(f"{k}:{json.dumps(v)}" for k,v in fields.items())+"},")
out.write_text("namespace hopper.browser\n\n// Generated from the pinned original core/data build catalogs and hook signatures.\nstruct StarterBuild {target:str,commit:str,game:str,mixins:str,label:str}\nfn starter_builds()->Vec<StarterBuild>{[\n"+"\n".join(rows)+"\n]}\n\nstruct StarterHook {target:str,name:str,signature:str,types:Vec<str>,inert:str,client:bool}\nfn starter_hooks()->Vec<StarterHook>{[\n"+"\n".join(hook_rows)+"\n]}\n")
