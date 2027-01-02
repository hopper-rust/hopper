#!/usr/bin/env python3
"""Curated, explicit semantic status over exact read-only ABI observations.

No automatic name matching, inferred equivalence, bytecode inspection or download.
The converter still needs independent whole-source/JVM/SDK certification.
"""
import argparse
import json
from pathlib import Path

FAB = 'net/fabricmc/fabric/api/'
MC = 'net/minecraft/'
CLIENT = MC + 'client/'
INPUT = 'com/mojang/blaze3d/platform/InputConstants'
LIFE = FAB + 'client/event/lifecycle/v1/'
SERVER_LIFE = FAB + 'event/lifecycle/v1/'
RENDER = FAB + 'client/rendering/v1/'
HUD = RENDER + 'hud/'
KEY = FAB + 'client/keymapping/v1/'
NETWORK = FAB + 'client/networking/v1/'
MESSAGE = FAB + 'client/message/v1/'

# Entries are intentionally small policy groups, not a claim to cover all APIs.
# Each source owner must actually occur in the frozen query set; each target ID
# must actually occur in the exact signed-surface query set. Missing remains explicit.
POLICIES = [
    dict(id='guarded-client-tick-literal-chat', status='certified_restricted_profile',
         java=[('fabric-base',FAB+'event/Event'),('fabric-loader','net/fabricmc/api/ClientModInitializer'),
               ('fabric-lifecycle',LIFE+'ClientTickEvents'),('fabric-lifecycle',LIFE+'ClientTickEvents$EndTick'),
               ('minecraft-client',CLIENT+'Minecraft'),('minecraft-client',CLIENT+'player/LocalPlayer'),('minecraft-client',MC+'network/chat/Component')],
         targets=['hook:client_tick_post','method:Hooks::client_tick_post','method:prelude::MenusClientHost::local_player','method:prelude::NetworkClientHost::chat_line','handle:text::Text::literal'],
         fixtures=['cross-tick'], decision='Only the exact guarded literal-chat whole-source and JVM certificate, including independently certified static method reference profile, has separate real target stock build/fit and controlled traces. Do not certify other event callbacks, arbitrary player access or all chat calls.'),
    dict(id='key-registration-and-click',status='certified_restricted_profile_with_documented_adaptation',
         java=[('fabric-key',KEY+'KeyMappingHelper'),('fabric-key',KEY+'KeyBindingHelper'),
               ('fabric-key',FAB+'client/keybinding/v1/KeyBindingHelper'),
               ('minecraft-client',CLIENT+'KeyMapping'),('minecraft-client',CLIENT+'KeyMapping$Category'),
               ('minecraft-client',INPUT),('minecraft-client',INPUT+'$Type')],
         targets=['method:Hooks::register','method:KeyMappingsRegistrar::register_key_mapping','handle:KeyRegistration::new','handle:KeyRegistration::category','handle:KeyRegistration::label',
                  'hook:client_tick_post','method:Hooks::client_tick_post','method:prelude::ClientInputClientHost::consume_click',
                  'method:prelude::ClientInputClientHost::is_down','method:prelude::ClientInputClientHost::mod_key_mapping',
                  'handle:ModKeyMappingRef::consume_click','handle:ModKeyMappingRef::is_down'],
         fixtures=['key','key-multi'],decision='Modern exact helper and constructor required. SDL KEY_O numeric value, target key name mapping and key label/category behavior are not inferred from descriptors; the corrected official-ABI fixture and separate host trace/stock proof provide that evidence. Sunrise uses a fallible ModKeyMappingRef; Horizon uses direct host methods. Native registration has a documented target category adaptation. Only the individually certified key-consume grammar is complete.'),
    dict(id='hud-attachment',status='refuse_complete_port',
         java=[('fabric-rendering',HUD+'HudElementRegistry'),('fabric-rendering',HUD+'HudElement'),
               ('fabric-rendering',HUD+'VanillaHudElements'),('fabric-rendering',RENDER+'HudRenderCallback'),
               ('minecraft-client',CLIENT+'gui/GuiGraphicsExtractor'),('minecraft-client',CLIENT+'gui/GuiGraphics'),
               ('minecraft-client',CLIENT+'gui/Hud'),('minecraft-client',CLIENT+'DeltaTracker'),
               ('minecraft-client',MC+'resources/Identifier'),('minecraft-client',MC+'resources/ResourceLocation')],
         targets=['hook:render_gui_post','hook:gui_render_post','hook:gui_layer_pre','hook:gui_layer_post','hook:gui_layer_draw','hook:register_hud_elements',
                  'hook:register_gui_layers','method:Hooks::register_hud_elements','method:Hooks::register_gui_layers','method:GuiLayerRegistrar::register',
                  'method:DrawContext::fill','method:DrawContext::text','method:DrawContext::size','method:prelude::ClientViewClientHost::hud_mode'],
         fixtures=['hud-horizon','hud-sunrise'],decision='26.3 HudElement SAM is binary and 26.4.1 is unary plus update. The actual ARMOR_BAR anchor profile remains explicitly refused: target grouping/order, cancellation and F1 predicates differ according to independent runtime source audit. No translated draw body, matching field name or stock compilation alone certifies the anchor contract.'),
    dict(id='other-client-lifecycle-and-level-ticks',status='declarations_only_not_certified',
         java=[('fabric-lifecycle',LIFE+n) for n in ['ClientTickEvents','ClientTickEvents$StartTick','ClientTickEvents$StartLevelTick','ClientTickEvents$EndLevelTick','ClientTickEvents$StartWorldTick','ClientTickEvents$EndWorldTick','ClientLifecycleEvents','ClientLifecycleEvents$ClientStarted','ClientLifecycleEvents$ClientStopping']],
         targets=['hook:client_tick_pre','method:Hooks::client_tick_pre','hook:client_tick_post','hook:client_setup','method:Hooks::client_setup','hook:client_stopping','method:Hooks::client_stopping'],
         fixtures=[],decision='Pre/post callback names do not establish level-specific frequency or initialization timing. client_setup differs in version/context. Request target-side behavior and whole-source certificates before allowing a complete profile.'),
    dict(id='server-lifecycle-and-ticks',status='declarations_only_and_queried_server_tick_ids_missing',
         java=[('fabric-lifecycle',SERVER_LIFE+n) for n in ['ServerTickEvents','ServerTickEvents$StartTick','ServerTickEvents$EndTick','ServerTickEvents$StartLevelTick','ServerTickEvents$EndLevelTick','ServerLifecycleEvents','ServerLifecycleEvents$ServerStarted','ServerLifecycleEvents$ServerStopping']],
         targets=['hook:server_tick_pre','hook:server_tick_post','method:Hooks::server_tick_pre','method:Hooks::server_tick_post','hook:server_started','hook:server_stopping'],
         fixtures=[],decision='Do not invent a server tick hook: these exact IDs are absent from both signed surfaces. Alternative exact target mechanism may exist, but has not been established here. Lifecycle contract versions differ.'),
    dict(id='client-connection-events',status='declarations_only_not_certified',
         java=[('fabric-networking',NETWORK+n) for n in ['ClientPlayConnectionEvents','ClientPlayConnectionEvents$Join','ClientPlayConnectionEvents$Disconnect']],
         targets=['hook:client_player_logging_in','hook:client_player_logging_out','method:Hooks::client_player_logging_in','method:Hooks::client_player_logging_out'],
         fixtures=[],decision='Java connection callback includes packet listener/sender/client arguments; target login/logout carries different fields and no proven equal timing. Sunrise logout payload differs from Horizon. Never equate network readiness with player logging in from names alone.'),
    dict(id='incoming-game-message',status='declarations_only_not_certified',
         java=[('fabric-message',MESSAGE+n) for n in ['ClientReceiveMessageEvents','ClientReceiveMessageEvents$Game','ClientReceiveMessageEvents$AllowGame','ClientReceiveMessageEvents$ModifyGame']],
         targets=['hook:client_chat_received','method:Hooks::client_chat_received'],
         fixtures=[],decision='Java listen, boolean veto and replacement events are distinct. Target has one mutable cancellable event with additional fields and Flow. No timing, actionbar, mutation order or cancellation equivalence has been established.'),
    dict(id='identifier-text-and-render-overload-compatibility',status='declarations_only_drift_detected',
         java=[('minecraft-client',MC+'network/chat/Component'),('minecraft-client',MC+'resources/Identifier'),
               ('minecraft-client',MC+'resources/ResourceLocation'),('minecraft-client',CLIENT+'gui/GuiGraphicsExtractor')],
         targets=['handle:text::Text::literal','method:DrawContext::fill','method:DrawContext::text'],
         fixtures=[],decision='Require exact overload. Component.getString(int) disappears from selected 26.4.1 declaration, and graphics pipeline overload type changes; do not translate these calls by method name or ignore parameters. Literal simple text is certified only through the separate restricted profiles.'),
    dict(id='world-frame-render',status='declarations_only_queried_legacy_ids_missing',
         java=[('fabric-rendering',RENDER+n) for n in ['WorldRenderEvents','world/WorldRenderEvents','WorldRenderContext','world/WorldRenderContext']],
         targets=['hook:render_level_post','hook:render_frame_pre','hook:render_frame_post','hook:screen_render_post'],
         fixtures=[],decision='Only queried legacy class names lack entries in these specific Fabric rendering jars. Do not infer global absence or map world render to frame render. Need actual modern source API module/contract and target render-stage equivalence.'),
]

def load(p): return json.loads(p.read_text())
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('report_dir',type=Path);ap.add_argument('output',type=Path);a=ap.parse_args()
    src=a.report_dir; idx=load(src/'catalogue-index.json')
    assert idx['summary']['no_bytecode_instruction_analysis'] and not idx['not_inspected']
    java={}; targets={}; repo_map={}
    for r in idx['java_inputs']:
        assert r['oracle_all_exact']; p=r['native_report']; version=r['version']; family=r['family']
        for c in load(src/p)['classes']:
            k=(version,family,c['owner']); assert k not in java; java[k]={'report':p,**c}
    for t in idx['target_inputs']:
        assert t['oracle']['exact']; target=t['target']; p=t['native_report']; repo_map[target]=t['input']
        for r in load(src/p)['observations']:
            k=(target,r['id']); assert k not in targets; targets[k]={'report':p,**r}
    result={'schema':1,'basis':'curated evidence policy; exact observed declarations from the pinned official inputs; not automatic translation rules or behavioral proof',
            'versions':idx['input_versions'],'targets':repo_map,'families':[]}
    for policy in POLICIES:
        row={k:policy[k] for k in ('id','status','decision')}
        row['java_observations']={v:[java[(v,f,owner)] for f,owner in policy['java']] for v in idx['input_versions']}
        row['target_observations']={v:[targets[(v,ident)] for ident in policy['targets']] for v in repo_map}
        row['fixture_declaration_reports']=[f['native_report'] for f in idx['fixture_checks'] if f['name'] in policy['fixtures']]
        result['families'].append(row)
    with a.output.open('x') as f:json.dump(result,f,indent=2,ensure_ascii=False);f.write('\n')
    print(f"{len(result['families'])} curated contract families; exact evidence references resolved")
if __name__=='__main__':main()
