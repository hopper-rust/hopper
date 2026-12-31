use super::*;

fn key_id(lang: &str) -> String {
    crate::generate::key_id(lang)
}

fn run(java: &str) -> Converted {
    let files = [JavaFile { path: "Test.java".into(), text: java.into() }];
    convert(&Library::default(), &files, &key_id)
}

#[test]
fn key_loop_in_a_tick() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.KeyMapping;
import org.lwjgl.glfw.GLFW;

public class Keys {
    public static final KeyMapping OPEN_CONFIG = new KeyMapping("key.showfps.open_config", InputConstants.Type.KEYSYM, GLFW.GLFW_KEY_N, KeyMapping.Category.MISC);

    public static void register() {
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            while (OPEN_CONFIG.consumeClick()) {
                client.gui.setScreen(new ConfigScreen(null));
            }
        });
    }
}"#);
    assert_eq!(c.key_defaults["key.showfps.open_config"], "key.keyboard.n");
    assert!(c.keys.contains("key.showfps.open_config"));
    let lines = &c.hooks["client_tick_post"][0].lines;
    assert_eq!(lines[0], "while host.consume_click(ID, \"open_config\") {");
    assert_eq!(lines[1], "    // TODO (Java): client.gui.setScreen(new ConfigScreen(null));");
    assert_eq!(lines[2], "}");
    assert_eq!((c.statements, c.converted), (2, 1));
}

#[test]
fn audit_h11_colliding_source_keys_get_distinct_ids() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.KeyMapping;
import org.lwjgl.glfw.GLFW;
public class Keys {
    public static final KeyMapping FIRST = new KeyMapping("key.keys.open.screen", InputConstants.Type.KEYSYM, GLFW.GLFW_KEY_N, KeyMapping.Category.MISC);
    public static final KeyMapping SECOND = new KeyMapping("key.keys.open_screen", InputConstants.Type.KEYSYM, GLFW.GLFW_KEY_K, KeyMapping.Category.MISC);
    public static void register() {
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            while (FIRST.consumeClick()) { }
            while (SECOND.consumeClick()) { }
        });
    }
}"#);
    let lines: Vec<_> =
        c.hooks["client_tick_post"].iter().flat_map(|b| &b.lines).filter(|l| l.contains("host.consume_click")).collect();
    assert_eq!(lines.len(), 2, "{lines:?}");
    assert_ne!(lines[0], lines[1]);

    // The ids chosen by the converter must still be the ones registered after adding
    // lang-file-only keys that would otherwise claim the same id.
    use std::io::Write;
    let mut z = zip::ZipWriter::new(std::io::Cursor::new(Vec::new()));
    let options = zip::write::SimpleFileOptions::default();
    z.start_file("fabric.mod.json", options).unwrap();
    z.write_all(br#"{"id":"keys","name":"Keys","environment":"client"}"#).unwrap();
    z.start_file("assets/keys/lang/en_us.json", options).unwrap();
    z.write_all(br#"{"key.keys.open_screen_2":"Third"}"#).unwrap();
    let jar = z.finish().unwrap().into_inner();
    let id = |line: &str| line.split('"').nth(1).unwrap().to_string();
    let ids = [id(lines[0]), id(lines[1])];
    for target in Target::ALL {
        let source = crate::generate::Source {
            title: "Keys",
            url: "",
            license: "MIT",
            converted: Some((&c, "Made-up fixture")),
            unconverted: None,
            source_code: None,
            build: crate::builds::newest(target),
            sha512: None,
            private: false,
        };
        let project = crate::generate::generate(&Library::default(), &source, &jar).unwrap();
        let lib = String::from_utf8_lossy(&project.files.iter().find(|(path, _)| path == "src/lib.rs").unwrap().1);
        assert!(
            lib.contains(&format!("KeyRegistration::new(\"{}\", \"key.keyboard.n\").label(\"key.keys.open.screen\")", ids[0])),
            "{lib}"
        );
        assert!(
            lib.contains(&format!("KeyRegistration::new(\"{}\", \"key.keyboard.k\").label(\"key.keys.open_screen\")", ids[1])),
            "{lib}"
        );
        let ids: BTreeSet<_> = lib.lines().filter_map(|l| l.split_once("KeyRegistration::new(\"")?.1.split('"').next()).collect();
        assert_eq!(ids.len(), 3, "{lib}");
    }
}

#[test]
fn chat_and_null_checks() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class A {
    void init() {
        ClientTickEvents.END_CLIENT_TICK.register(this::tick);
    }
    private void tick(MinecraftClient client) {
        if (client.player == null) return;
        int count = 0;
        count++;
        client.player.sendMessage(Text.literal("Count: " + count), false);
        client.player.networkHandler.sendChatCommand("spawn");
    }
}"#);
    let lines = &c.hooks["client_tick_post"][0].lines;
    assert_eq!(
        lines,
        &[
            "if host.local_player().is_none() {",
            "    return;",
            "}",
            "let mut count = 0;",
            "count += 1;",
            "let _ = host.chat_line(Text::literal(format!(\"{}{}\", \"Count: \", count)));",
            "let _ = host.send_chat(&format!(\"/{}\", \"spawn\"));",
        ]
    );
    assert_eq!(c.statements, c.converted);
}

#[test]
fn compound_assignments_keep_the_local_mutable() {
    let c = run(&in_block(
        r#"int modulo = 11; modulo %= 3;
        int masked = 11; masked &= 3;
        int flags = 11; flags |= 1;
        int toggled = 11; toggled ^= 2;
        int fixed = 4;
        client.player.sendMessage(Text.literal("" + modulo + masked + flags + toggled + fixed), false);"#,
    ));
    assert_eq!(
        lines(&c)[..9],
        [
            "let mut modulo = 11;",
            "modulo %= 3;",
            "let mut masked = 11;",
            "masked &= 3;",
            "let mut flags = 11;",
            "flags |= 1;",
            "let mut toggled = 11;",
            "toggled ^= 2;",
            "let fixed = 4;",
        ]
    );
    assert_eq!(c.statements, c.converted);
}

#[test]
fn hud_drawing_and_messages() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;
import net.fabricmc.fabric.api.client.message.v1.ClientReceiveMessageEvents;
class B {
    void init() {
        HudRenderCallback.EVENT.register((context, tickCounter) -> {
            context.fill(2, 2, 50, 12, 0x80000000);
            context.drawString(font, "Hello", 4, 4, 0xFFFFFFFF, true);
        });
        ClientReceiveMessageEvents.ALLOW_GAME.register((message, overlay) -> {
            if (overlay) return false;
            return true;
        });
    }
}"#);
    let hud = &c.hooks["render_gui_post"][0].lines;
    assert_eq!(
        hud[0],
        "event.draw.fill([(2) as f32, (2) as f32, (50) as f32 - (2) as f32, (12) as f32 - (2) as f32], 0x80000000);"
    );
    assert_eq!(hud[1], "event.draw.text(\"Hello\", [(4) as f32, (4) as f32], 0xFFFFFFFF, true);");
    let chat = &c.hooks["client_chat_received"][0].lines;
    let only_game = [
        "if event.system {",
        "    if event.overlay {",
        "        return Flow::Cancel;",
        "    }",
        "    return Flow::Continue;",
        "}",
    ];
    assert_eq!(chat, &only_game);
}

#[test]
fn glfw_names() {
    assert_eq!(glfw_key_name("GLFW.GLFW_KEY_LEFT_SHIFT").as_deref(), Some("key.keyboard.left.shift"));
    assert_eq!(glfw_key_name("GLFW_KEY_KP_1").as_deref(), Some("key.keyboard.keypad.1"));
    assert_eq!(glfw_key_name("GLFW_KEY_F3").as_deref(), Some("key.keyboard.f3"));
    assert_eq!(glfw_key_name("x"), None);
    // Minecraft's own names, all that 26.3 and later have.
    let named = |name: &str| glfw_key_name(&format!("InputConstants.KEY_{name}"));
    assert_eq!(named("GRAVE").as_deref(), Some("key.keyboard.grave.accent"));
    assert_eq!(named("R").as_deref(), Some("key.keyboard.r"));
    assert_eq!(named("F12").as_deref(), Some("key.keyboard.f12"));
    assert_eq!(named("NUMPAD4").as_deref(), Some("key.keyboard.keypad.4"));
    assert_eq!((named("SOMETHING"), named("FN"), glfw_key_name("Mine.KEY_R")), (None, None, None));
}

#[test]
fn hud_elements_by_layer() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.hud.VanillaHudElements;
class C {
    void init() {
        HudElementRegistry.attachElementBefore(VanillaHudElements.CHAT, Identifier.fromNamespaceAndPath("x", "y"), this::draw);
        HudElementRegistry.addLast(Identifier.fromNamespaceAndPath("x", "z"), (graphics, delta) -> graphics.fill(0, 0, 4, 4, 0xFF000000));
    }
    private void draw(GuiGraphicsExtractor graphics, DeltaTracker deltaTracker) {
        if (!enabled) return;
        graphics.fill(1, 1, 2, 2, 0xFFFFFFFF);
    }
}"#);
    let pre = &c.hooks["gui_layer_pre"][0].lines;
    assert_eq!(pre[0], "if event.layer.ends_with(\"chat\") {");
    assert_eq!(pre[1], "    // TODO (Java): if (!enabled) return;");
    assert_eq!(pre[2], "    // TODO: the code below must only run when the Java above doesn't leave first.");
    assert!(pre[3].starts_with("    event.draw.fill("));
    assert_eq!(pre[4], "}");
    assert!(c.hooks["render_gui_post"][0].lines[0].starts_with("event.draw.fill("));
}

#[test]
fn unused_variables_stay_java() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class D {
    void init() {
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            int color = 0xFFFFFFFF;
            if (client.options.foo) color = 0xFF00FF00;
            int small = 0x10;
            client.player.sendMessage(Text.literal("x" + small), false);
        });
    }
}"#);
    let lines = &c.hooks["client_tick_post"][0].lines;
    assert_eq!(lines[0], "// TODO (Java): int color = 0xFFFFFFFF;");
    assert_eq!(lines[1], "// TODO (Java): if (client.options.foo) color = 0xFF00FF00;");
    assert_eq!(lines[2], "let small = 0x10;");
    assert_eq!(c.converted, 2);
}

#[test]
fn client_commands() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback;
import net.fabricmc.fabric.api.client.command.v2.ClientCommands;
class E {
    void init() {
        ClientCommandRegistrationCallback.EVENT.register((dispatcher, registryAccess) -> {
            dispatcher.register(ClientCommands.literal("hello")
                .executes(context -> {
                    context.getSource().sendFeedback(Component.literal("Hi!"));
                    return 1;
                })
                .then(ClientCommands.literal("times")
                    .then(ClientCommands.argument("count", IntegerArgumentType.integer())
                        .executes(context -> {
                            int count = IntegerArgumentType.getInteger(context, "count");
                            context.getSource().sendFeedback(Component.literal("x" + count));
                            return 1;
                        }))));
            dispatcher.register(ClientCommands.literal("say").then(ClientCommands.argument("message", StringArgumentType.greedyString())
                .executes(ctx -> { ctx.getSource().sendFeedback(Component.literal(StringArgumentType.getString(ctx, "message"))); return 1; })));
        });
    }
}"#);
    assert_eq!(
        c.hooks["register_client_commands"][0].lines,
        &[
            "event.commands.push(Command::new(\"hello\"));",
            "event.commands.push(Command::new(\"hello times <count:integer>\"));",
            "event.commands.push(Command::new(\"say <message:text>\"));",
        ]
    );
    let run = c.hooks["command"][0].lines.join("\n");
    assert!(run.contains("if let [\"hello\"] = event.command.split_whitespace().collect::<Vec<_>>()[..] {\n    let _ = host.chat_line(Text::literal(\"Hi!\"));\n    return Flow::Cancel;\n}"), "{run}");
    assert!(run.contains("if let [\"hello\", \"times\", count] = "), "{run}");
    assert!(run.contains("    if let Ok(count) = count.parse::<i64>() {\n        let _ = host.chat_line("), "{run}");
    assert!(
        run.contains(
            "if let Some(message) = event.command.strip_prefix(\"say \") {\n    let _ = host.chat_line(Text::literal(message));"
        ),
        "{run}"
    );
    assert_eq!(c.statements, c.converted);

    // Sunrise: no `command` hook; each command carries its code, its arguments read from the invocation.
    assert!(c.sunrise["command"].is_empty());
    let sunrise = c.sunrise["register_client_commands"][0].lines.join("\n");
    assert!(
        sunrise.starts_with(
            "event.commands.push(Command::new(\"hello\").executes_client(|host, _invocation| {\n    let _ = host.chat_line(Text::literal(\"Hi!\"));\n    Some(1)\n}));"
        ),
        "{sunrise}"
    );
    assert!(
        sunrise.contains(
            "event.commands.push(Command::new(\"hello times <count:integer>\").executes_client(|host, invocation| {\n    let Some(CommandArgumentValue::Integer(count)) = invocation.argument(\"count\") else { return None };\n    let count = i64::from(*count);\n"
        ),
        "{sunrise}"
    );
    assert!(
        sunrise.contains("let Some(CommandArgumentValue::String(message)) = invocation.argument(\"message\") else { return None };\n    let message = message.as_str();\n    let _ = host.chat_line(Text::literal(message));"),
        "{sunrise}"
    );
    assert!(!sunrise.contains("Flow::") && !sunrise.contains("event.command."), "{sunrise}");
}

#[test]
fn a_quoted_command_argument_is_not_a_word() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback;
import net.fabricmc.fabric.api.client.command.v2.ClientCommands;
import com.mojang.brigadier.arguments.StringArgumentType;
class E {
    void init() {
        ClientCommandRegistrationCallback.EVENT.register((dispatcher, registryAccess) -> {
            dispatcher.register(ClientCommands.literal("say").then(ClientCommands.argument("message", StringArgumentType.string())
                .executes(ctx -> { ctx.getSource().sendFeedback(Component.literal(StringArgumentType.getString(ctx, "message"))); return 1; })));
            dispatcher.register(ClientCommands.literal("word").then(ClientCommands.argument("message", StringArgumentType.word())
                .executes(ctx -> { ctx.getSource().sendFeedback(Component.literal(StringArgumentType.getString(ctx, "message"))); return 1; })));
        });
    }
}"#);
    let registration = &c.hooks["register_client_commands"][0].lines;
    assert!(registration.iter().any(|l| l.starts_with("// TODO (Java):") && l.contains("StringArgumentType.string()")));
    assert!(registration.iter().all(|l| l.starts_with("//") || !l.contains("say")));
    assert!(registration.iter().any(|l| l == "event.commands.push(Command::new(\"word <message:word>\"));"));
    let run = c.hooks["command"][0].lines.join("\n");
    assert!(!run.contains("say") && run.contains(r#"if let ["word", message]"#), "{run}");
    let sunrise = &c.sunrise["register_client_commands"][0].lines;
    assert!(sunrise.iter().all(|l| l.starts_with("//") || !l.contains("say")));
    assert!(sunrise.iter().any(|l| l.contains("Command::new(\"word <message:word>\")")));
    assert!(c.statements > c.converted);
}

#[test]
fn removing_quoted_command_arguments_does_not_expose_siblings() {
    let java = r#"
import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback;
import net.fabricmc.fabric.api.client.command.v2.ClientCommands;
import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.arguments.IntegerArgumentType;
class E {
    void init() {
        ClientCommandRegistrationCallback.EVENT.register((dispatcher, registryAccess) -> {
            dispatcher.register(ClientCommands.literal("pick")
                .then(ClientCommands.argument("message", StringArgumentType.string())
                    .executes(ctx -> { ctx.getSource().sendFeedback(Component.literal("quoted")); return 1; }))
                .then(ClientCommands.argument("number", IntegerArgumentType.integer())
                    .executes(ctx -> { ctx.getSource().sendFeedback(Component.literal("integer")); return 1; }))
                .then(ClientCommands.literal("help")
                    .executes(ctx -> { ctx.getSource().sendFeedback(Component.literal("help")); return 1; })));
            dispatcher.register(ClientCommands.literal("pick").then(ClientCommands.argument("other", StringArgumentType.word())
                .executes(ctx -> { ctx.getSource().sendFeedback(Component.literal("other")); return 1; })));
            dispatcher.register(ClientCommands.literal("word").then(ClientCommands.argument("message", StringArgumentType.word())
                .executes(ctx -> { ctx.getSource().sendFeedback(Component.literal("word")); return 1; })));
            dispatcher.register(ClientCommands.literal("group")
                .then(ClientCommands.literal("left").then(ClientCommands.argument("message", StringArgumentType.string())
                    .executes(ctx -> { ctx.getSource().sendFeedback(Component.literal("left")); return 1; })))
                .then(ClientCommands.literal("right").then(ClientCommands.argument("message", StringArgumentType.word())
                    .executes(ctx -> { ctx.getSource().sendFeedback(Component.literal("right")); return 1; }))));
            dispatcher.register(ClientCommands.literal("group").then(ClientCommands.argument("fallback", StringArgumentType.word())
                .executes(ctx -> { ctx.getSource().sendFeedback(Component.literal("fallback")); return 1; })));
            dispatcher.register(ClientCommands.literal("tree")
                .then(ClientCommands.argument("first", StringArgumentType.word())
                    .then(ClientCommands.argument("label", StringArgumentType.word())
                        .then(ClientCommands.argument("value", StringArgumentType.word())
                            .executes(ctx -> { ctx.getSource().sendFeedback(Component.literal("first")); return 1; }))))
                .then(ClientCommands.argument("second", StringArgumentType.word())
                    .then(ClientCommands.literal("quoted").then(ClientCommands.argument("value", StringArgumentType.string())
                        .executes(ctx -> { ctx.getSource().sendFeedback(Component.literal("quoted")); return 1; })))
                    .then(ClientCommands.literal("normal").then(ClientCommands.argument("value", StringArgumentType.word())
                        .executes(ctx -> { ctx.getSource().sendFeedback(Component.literal("normal")); return 1; })))));
        });
    }
}"#;
    assert!(!parser().parse(java, None).unwrap().root_node().has_error());
    let c = run(java);
    let registration = &c.hooks["register_client_commands"][0].lines;
    let active: Vec<_> = registration.iter().filter(|l| !l.starts_with("//")).collect();
    assert_eq!(
        active,
        [
            "event.commands.push(Command::new(\"pick help\"));",
            "event.commands.push(Command::new(\"word <message:word>\"));",
            "event.commands.push(Command::new(\"group right <message:word>\"));",
        ]
    );
    let todos =
        registration.iter().filter(|l| l.starts_with("// TODO (Java):")).map(String::as_str).collect::<Vec<_>>().join("\n");
    for skipped in [
        "IntegerArgumentType.integer()",
        "Component.literal(\"left\")",
        "Component.literal(\"other\")",
        "Component.literal(\"fallback\")",
        "Component.literal(\"normal\")",
    ] {
        assert!(todos.contains(skipped), "{todos}");
    }
    let run = c.hooks["command"][0].lines.join("\n");
    assert!(
        !run.contains("<number:integer>")
            && !run.contains("other:word")
            && !run.contains("fallback:word")
            && !run.contains("/tree"),
        "{run}"
    );
    assert!(run.contains("/pick help") && run.contains("/group right"), "{run}");
    let sunrise = &c.sunrise["register_client_commands"][0].lines;
    let sunrise_commands: Vec<_> = sunrise.iter().filter(|l| l.starts_with("event.commands.push(")).collect();
    assert_eq!(sunrise_commands.len(), 3, "{sunrise:?}");
    assert!(
        sunrise_commands
            .iter()
            .all(|l| l.contains("pick help") || l.contains("word <message:word>") || l.contains("group right")),
        "{sunrise:?}"
    );
    assert!(c.statements > c.converted);
}

#[test]
fn join_and_leave() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayConnectionEvents;
class F {
    void init() {
        ClientPlayConnectionEvents.JOIN.register((handler, sender, client) -> client.player.sendMessage(Text.literal("Welcome"), false));
        ClientPlayConnectionEvents.DISCONNECT.register((handler, client) -> { return; });
    }
}"#);
    assert_eq!(c.hooks["client_player_logging_in"][0].lines, &["let _ = host.chat_line(Text::literal(\"Welcome\"));"]);
    assert_eq!(c.hooks["client_player_logging_out"][0].lines, &["return;"]);
}

#[test]
fn more_client_rules() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.KeyMapping;
class G {
    static KeyMapping MENU = new KeyMapping("key.g.menu", InputConstants.Type.KEYSYM, GLFW.GLFW_KEY_M, KeyMapping.Category.MISC);
    void init() {
        ClientTickEvents.END_CLIENT_TICK.register(c -> {
            Minecraft mc = Minecraft.getInstance();
            while (MENU != null && MENU.consumeClick()) {
                if (mc.gui.screen() == null) {
                    mc.player.sendSystemMessage(Component.literal("Menu").withStyle(ChatFormatting.GOLD));
                }
            }
            mc.execute(() -> {
                long now = System.currentTimeMillis();
                if (Objects.equals(now, 0)) return;
            });
        });
    }
}"#);
    let lines = c.hooks["client_tick_post"][0].lines.join("\n");
    assert!(lines.starts_with("while host.consume_click(ID, \"menu\") {\n    if host.playing() {"), "{lines}");
    assert!(
        lines.contains("host.chat_line({ let mut t = Text::literal(\"Menu\"); t.style.color = Some(\"gold\".into()); t })"),
        "{lines}"
    );
    assert!(lines.contains("{\n    let now = std::time::SystemTime::now()"), "{lines}");
    assert!(lines.contains("    if now == 0 {\n        return;"), "{lines}");
    assert_eq!(c.statements, c.converted, "{lines}");
}

#[test]
fn what_the_client_has_or_not() {
    let c = run(&in_block(
        "if (client == null || client.level == null) return;
         if (client != null && client.getConnection() != null && !client.isPaused()) client.player.sendSystemMessage(Component.literal(\"a\"));
         if (null == client.world || client.player == null || client.isPaused()) return;
         if (client == null) return;",
    ));
    assert_eq!(
        lines(&c),
        &[
            "if host.local_player().is_none() {",
            "    return;",
            "}",
            "if host.local_player().is_some() && !host.is_paused() {",
            "    let _ = host.chat_line(Text::literal(\"a\"));",
            "}",
            // They come and go together.
            "if host.local_player().is_none() || host.is_paused() {",
            "    return;",
            "}",
        ]
    );
    assert_eq!(c.statements, c.converted);
}

#[test]
fn the_player_and_the_level_in_variables() {
    let c = run(&in_block(
        "LocalPlayer player = client.player;
         ClientLevel level = client.level, last = level;
         LocalPlayer other = client.player;
         if (player == null || level == null) return;
         player.sendSystemMessage(Component.literal(\"a\"));
         player.connection.sendCommand(\"spawn\");
         level.disconnect();
         other = null;",
    ));
    assert_eq!(
        lines(&c),
        &[
            "// TODO (Java): LocalPlayer other = client.player;",
            "if host.local_player().is_none() {",
            "    return;",
            "}",
            "let _ = host.chat_line(Text::literal(\"a\"));",
            "let _ = host.send_chat(&format!(\"/{}\", \"spawn\"));",
            "// TODO (Java): level.disconnect();",
            "// TODO (Java): other = null;",
        ]
    );
}

#[test]
fn the_client_in_a_field() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class F {
    private static final Minecraft mc = Minecraft.getInstance();
    private Connection other;
    void init() {
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            if (mc.player == null || this.mc.level == null) return;
            if (other.player == null) return;
            greet(F.mc.player, new Connection());
        });
    }
    void greet(LocalPlayer player, Connection mc) {
        player.sendSystemMessage(Component.literal("a"));
        if (mc.player == null) return;
    }
}"#);
    assert_eq!(
        lines(&c),
        &[
            "if host.local_player().is_none() {",
            "    return;",
            "}",
            "// TODO (Java): if (other.player == null) return;",
            "// TODO: the code below must only run when the Java above doesn't leave first.",
            "// greet(F.mc.player, new Connection()):",
            "{",
            "    let _ = host.chat_line(Text::literal(\"a\"));",
            "    // TODO (Java): if (mc.player == null) return;",
            "}",
        ]
    );
}

/// Entries for made-up events: each one's class, member and hook.
fn library(events: &[(&str, &str, &str)]) -> Library {
    let entry = |(class, member, hook): &(&str, &str, &str)| {
        let member = if member.is_empty() { String::new() } else { format!("member = \"{member}\"\n") };
        let from = format!("[from]\nloader = \"fabric\"\nclass = \"{class}\"\n{member}");
        let info = "[info]\nstatus = \"direct\"\nnotes = \"x\"\nsince_api = \"0.2\"\n";
        toml::from_str(&format!("{from}\n[to]\nhook = \"{hook}\"\n\n{info}")).unwrap()
    };
    Library::new(events.iter().map(entry).collect())
}

#[test]
fn a_listener_only_the_library_knows_is_kept_in_its_hook() {
    let library = library(&[
        ("net.fabricmc.demo.WorldEvents", "STARTED", "server_started"),
        ("net.fabricmc.demo.WorldEvents", "SAVED", "server_started_twice"),
        ("net.fabricmc.demo.WorldEvents", "MADE", "register"),
        ("net.fabricmc.demo.OtherEvents", "", "server_stopped"),
        ("net.neoforged.neoforge.event.demo.HitEvent$Post", "", "attack_entity"),
    ]);
    let java = r#"
import net.fabricmc.demo.OtherEvents;
import net.fabricmc.demo.WorldEvents;
import net.neoforged.neoforge.event.demo.HitEvent;
class W {
    void init() {
        WorldEvents.STARTED.register(PHASE, server -> {
            // Everything of it.
            int players = 0;
            if (server.isDedicated()) {
                load(server);
            }
        });
        WorldEvents.STARTED.register(this::started);
        WorldEvents.STARTED.register(server -> W.load(server));
        WorldEvents.SAVED.register(server -> load(server));
        WorldEvents.MADE.register(server -> load(server));
        OtherEvents.SAVED.register(server -> load(server));
    }
    private void started(MinecraftServer server) {
        int started = 1;
    }
    @SubscribeEvent
    void hit(HitEvent.Post event) {
        event.setCanceled(true);
    }
}"#;
    let files = [JavaFile { path: "W.java".into(), text: java.into() }];
    let c = convert(&library, &files, &key_id);
    let kept: Vec<(&str, Vec<&[String]>)> =
        c.hooks.iter().map(|(hook, blocks)| (hook.as_str(), blocks.iter().map(|b| b.lines.as_slice()).collect())).collect();
    let todo = |lines: &[&str]| lines.iter().map(|l| format!("// TODO (Java): {l}")).collect::<Vec<_>>();
    assert_eq!(
        kept,
        [
            ("attack_entity", vec![todo(&["event.setCanceled(true);"]).as_slice()]),
            (
                "server_started",
                vec![
                    todo(&["int players = 0;", "if (server.isDedicated()) {", "load(server);", "}"]).as_slice(),
                    todo(&["int started = 1;"]).as_slice(),
                    todo(&["W.load(server)"]).as_slice(),
                ]
            ),
        ]
    );
    assert_eq!((c.statements, c.converted, c.kept), (0, 0, 5));
}

#[test]
fn guarded_library_only_listeners_are_counted_as_kept() {
    let library = library(&[
        ("net.fabricmc.demo.WorldEvents", "STARTED", "server_started"),
        ("net.fabricmc.demo.WorldEvents", "TICKED", "client_tick_post"),
    ]);
    let java = r#"
import net.fabricmc.demo.WorldEvents;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class W {
    void init(boolean enabled, boolean other) {
        if (enabled) WorldEvents.STARTED.register(server -> load(server));
        if (other) {
            WorldEvents.TICKED.register(server -> load(server));
            ClientTickEvents.END_CLIENT_TICK.register(client -> client.player.sendMessage(Text.literal("tick"), false));
        }
    }
}"#;
    let files = [JavaFile { path: "W.java".into(), text: java.into() }];
    let c = convert(&library, &files, &key_id);
    assert_eq!(
        c.hooks["server_started"][0].lines,
        ["// TODO (Java): if (enabled) WorldEvents.STARTED.register(server -> load(server));"]
    );
    let tick = &c.hooks["client_tick_post"];
    assert_eq!(tick.len(), 1);
    assert!(tick[0].lines.iter().all(|l| l.starts_with("// TODO (Java):")));
    // The second guard is shared by a library-only event and an event with a rule.
    assert_eq!((c.statements, c.converted, c.kept), (1, 0, 1));
}

#[test]
fn drawing_only_reads_the_game() {
    // `render_gui_post` has a host that changes nothing: no clicks taken, no chat lines.
    let c = run(r#"
import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;
class H {
    static KeyMapping KEY = new KeyMapping("key.h.key", GLFW.GLFW_KEY_M, "h");
    void init() {
        HudRenderCallback.EVENT.register((graphics, tick) -> {
            Minecraft mc = Minecraft.getInstance();
            if (mc.player == null) return;
            if (KEY.isDown()) graphics.fill(0, 0, 1, 1, 0);
            if (KEY.consumeClick()) return;
            mc.player.sendSystemMessage(Component.literal("Hi"));
            mc.getConnection().sendCommand("spawn");
        });
    }
}"#);
    let lines = &c.hooks["render_gui_post"][0].lines;
    assert_eq!(lines[3], "if host.is_down(ID, \"key\") {");
    assert_eq!(
        lines[6..],
        [
            "// TODO (Java): if (KEY.consumeClick()) return;",
            "// TODO (Java): mc.player.sendSystemMessage(Component.literal(\"Hi\"));",
            "// TODO (Java): mc.getConnection().sendCommand(\"spawn\");",
        ]
    );
}

#[test]
fn a_return_in_execute_leaves_only_it() {
    let c = run(&in_block("client.execute(() -> { if (true) return; client.stop(); }); client.close();"));
    assert_eq!(
        lines(&c),
        &[
            "'execute: {",
            "    if true {",
            "        break 'execute;",
            "    }",
            "    // TODO (Java): client.stop();",
            "}",
            "// TODO (Java): client.close();",
        ]
    );
}

#[test]
fn a_command_that_returns_a_call_makes_it() {
    let command = |code: &str| {
        run(&format!(
            r#"
import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback;
class Calls {{
    void init() {{
        ClientCommandRegistrationCallback.EVENT.register((dispatcher, access) -> {{
            dispatcher.register(ClientCommands.literal("a").executes({code}));
        }});
    }}
    int hello(CommandContext context) {{
        context.getSource().sendFeedback(Text.literal("Hi"));
        return 1;
    }}
}}"#
        ))
        .hooks["command"][0]
            .lines
            .iter()
            .map(|l| l.trim_start().to_string())
            .collect::<Vec<_>>()
    };
    let hello = ["// hello(context):", "{", "let _ = host.chat_line(Text::literal(\"Hi\"));", "}", "return Flow::Cancel;"];
    assert_eq!(command("context -> hello(context)")[2..7], hello);
    assert_eq!(command("context -> { return hello(context); }")[2..7], hello);
    assert_eq!(
        command("context -> { return open(context); }")[2..4],
        ["// TODO (Java): return open(context);", "return Flow::Cancel;"]
    );
    assert_eq!(command("context -> { return Command.SINGLE_SUCCESS; }")[2..3], ["return Flow::Cancel;"]);
}

#[test]
fn a_commands_condition_stays_java() {
    let commands = |tree: &str| {
        run(&format!(
            r#"
import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback;
class Asks {{
    void init() {{
        ClientCommandRegistrationCallback.EVENT.register((dispatcher, access) -> {{ dispatcher.register({tree}); }});
    }}
}}"#
        ))
    };
    let run = "executes(context -> { return 1; })";
    for (tree, conditions) in [
        (format!("literal(\"a\").requires(source -> allowed).{run}"), &["source -> allowed"][..]),
        (format!("literal(\"a\").{run}.requires(this::may)"), &["this::may"]),
        (
            format!("literal(\"a\").requires(s -> one).then(literal(\"b\").requires(s -> two).{run}).requires(s -> three)"),
            &["s -> two", "s -> one", "s -> three"],
        ),
    ] {
        let c = commands(&tree);
        let asked: Vec<String> = conditions.iter().map(|c| format!("// TODO (Java): only if .requires({c})")).collect();
        let run: Vec<&str> = c.hooks["command"][0].lines.iter().map(|l| l.trim_start()).collect();
        assert_eq!(run[2..run.len() - 2], asked, "{tree}: {run:?}");
        let sunrise = &c.sunrise["register_client_commands"][0].lines;
        assert!(asked.iter().all(|a| sunrise.iter().any(|l| l.trim_start() == a)), "{sunrise:?}");
        assert_eq!((c.statements, c.converted), (2 + conditions.len(), 2));
    }
}

#[test]
fn a_command_argument_named_like_rusts_own_words() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback;
class Words {
    void init() {
        ClientCommandRegistrationCallback.EVENT.register((dispatcher, access) -> {
            dispatcher.register(ClientCommands.literal("a").then(ClientCommands.argument("type", StringArgumentType.word())
                .then(ClientCommands.argument("in", IntegerArgumentType.integer()).executes(context -> {
                    String type = StringArgumentType.getString(context, "type");
                    int in = IntegerArgumentType.getInteger(context, "in");
                    context.getSource().sendFeedback(Text.literal(type + ": " + in));
                    return 1;
                }))));
        });
    }
}"#);
    let run = &c.hooks["command"][0].lines;
    assert_eq!(run[1], "if let [\"a\", type_, in_] = event.command.split_whitespace().collect::<Vec<_>>()[..] {", "{run:?}");
    assert_eq!(run[2], "    if let Ok(in_) = in_.parse::<i64>() {");
    let sunrise = &c.sunrise["register_client_commands"][0].lines;
    assert_eq!(
        sunrise[0],
        "event.commands.push(Command::new(\"a <type:word> <in:integer>\").executes_client(|host, invocation| {"
    );
    assert_eq!(
        sunrise[1],
        "    let Some(CommandArgumentValue::String(type_)) = invocation.argument(\"type\") else { return None };"
    );
}

#[test]
fn different_java_locals_must_not_share_a_rust_name() {
    let c = run(&in_block(
        r#"int maxFPS = 10; int max_f_p_s = 20;
        client.player.sendMessage(Text.literal("sum=" + (maxFPS + max_f_p_s)), false);
        int safe = 3; client.player.sendMessage(Text.literal("" + safe), false);"#,
    ));
    assert_eq!(
        lines(&c),
        [
            "// TODO (Java): int maxFPS = 10;",
            "// TODO (Java): int max_f_p_s = 20;",
            "// TODO (Java): client.player.sendMessage(Text.literal(\"sum=\" + (maxFPS + max_f_p_s)), false);",
            "let safe = 3;",
            "let _ = host.chat_line(Text::literal(format!(\"{}{}\", \"\", safe)));",
        ]
    );
    assert_eq!((c.statements, c.converted), (5, 2));
}

#[test]
fn variables_named_like_rusts_own_words() {
    let c = run(&in_block(
        "int type = 1; int host = 2; type += host; client.player.sendSystemMessage(Component.literal(\"\" + type));",
    ));
    assert_eq!(lines(&c)[..3], ["let mut type_ = 1;", "let host_ = 2;", "type_ += host_;"]);
}

// NeoForge listeners: `@SubscribeEvent` methods and `addListener(...)`.

#[test]
fn an_event_registration_under_a_condition_stays_java() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.client.event.ClientTickEvent;
class A {
    void init(boolean enabled) {
        if (enabled) {
            ClientTickEvents.END_CLIENT_TICK.register(client -> client.player.sendMessage(Text.literal("enabled"), false));
        }
        if (enabled) {
            NeoForge.EVENT_BUS.addListener(ClientTickEvent.Post.class, e -> Minecraft.getInstance().player.sendSystemMessage(Component.literal("also enabled")));
        }
        ClientTickEvents.END_CLIENT_TICK.register(client -> client.player.sendMessage(Text.literal("always"), false));
    }
}"#);
    let blocks = &c.hooks["client_tick_post"];
    assert_eq!(blocks.len(), 3);
    let lines: Vec<_> = blocks.iter().flat_map(|b| &b.lines).collect();
    assert_eq!(lines.iter().filter(|l| l.starts_with("// TODO (Java): if (enabled)")).count(), 2);
    let rust: Vec<_> = lines.into_iter().filter(|l| !l.starts_with("//")).collect();
    assert_eq!(rust, ["let _ = host.chat_line(Text::literal(\"always\"));"]);
    assert_eq!((c.statements, c.converted), (3, 1));
}

#[test]
fn a_command_registration_callback_under_a_condition_stays_java() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback;
import net.fabricmc.fabric.api.client.command.v2.ClientCommands;
class A {
    void init(boolean enabled) {
        if (enabled) {
            ClientCommandRegistrationCallback.EVENT.register((dispatcher, registryAccess) ->
                dispatcher.register(ClientCommands.literal("say").executes(ctx -> 1)));
        }
    }
}"#);
    assert!(!c.hooks.contains_key("command"));
    let lines = &c.hooks["register_client_commands"][0].lines;
    assert!(lines.iter().all(|l| l.starts_with("// TODO (Java):")));
    assert_eq!(lines, &c.sunrise["register_client_commands"][0].lines);
    assert_eq!((c.statements, c.converted), (1, 0));
}

#[test]
fn a_registration_keeps_its_outer_conditions() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class A {
    void init(boolean outer, boolean inner, boolean fallback) {
        if (outer) {
            if (inner) {
                load();
            } else if (fallback) {
                ClientTickEvents.END_CLIENT_TICK.register(client -> client.player.sendMessage(Text.literal("fallback"), false));
            }
        }
    }
}"#);
    let lines = lines(&c);
    assert_eq!(lines[0], "// TODO (Java): if (outer) {");
    assert!(lines.iter().any(|l| l == "// TODO (Java): if (inner) {"));
    assert!(lines.iter().any(|l| l == "// TODO (Java): } else if (fallback) {"));
    assert!(lines.iter().all(|l| l.starts_with("// TODO (Java):")));
    assert_eq!((c.statements, c.converted), (1, 0));
}

#[test]
fn a_registration_in_a_catch_keeps_the_try() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class A {
    void init() {
        try {
            load();
        } catch (IllegalStateException e) {
            ClientTickEvents.END_CLIENT_TICK.register(client -> client.player.sendMessage(Text.literal("catch"), false));
        }
        try (AutoCloseable resource = open()) {
            load(resource);
        } catch (Exception e) {
            ClientTickEvents.END_CLIENT_TICK.register(client -> client.player.sendMessage(Text.literal("resource catch"), false));
        }
    }
}"#);
    let blocks = &c.hooks["client_tick_post"];
    assert_eq!(blocks.len(), 2);
    assert_eq!(blocks[0].lines[0], "// TODO (Java): try {");
    assert_eq!(blocks[1].lines[0], "// TODO (Java): try (AutoCloseable resource = open()) {");
    assert!(blocks.iter().all(|b| b.lines.iter().all(|l| l.starts_with("// TODO (Java):"))));
    assert!(blocks[0].lines.iter().any(|l| l.contains("catch (IllegalStateException e)")));
    assert!(blocks[1].lines.iter().any(|l| l.contains("catch (Exception e)")));
    assert_eq!((c.statements, c.converted), (2, 0));
}

#[test]
fn a_shared_registration_guard_is_written_once_per_hook() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback;
import net.fabricmc.fabric.api.client.command.v2.ClientCommands;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class A {
    void init(boolean enabled) {
        if (enabled) {
            ClientTickEvents.END_CLIENT_TICK.register(client -> client.player.sendMessage(Text.literal("one"), false));
            ClientTickEvents.END_CLIENT_TICK.register(client -> client.player.sendMessage(Text.literal("two"), false));
            ClientTickEvents.START_CLIENT_TICK.register(client -> client.player.sendMessage(Text.literal("start"), false));
            ClientCommandRegistrationCallback.EVENT.register((dispatcher, registryAccess) ->
                dispatcher.register(ClientCommands.literal("one").executes(ctx -> 1)));
            ClientCommandRegistrationCallback.EVENT.register((dispatcher, registryAccess) ->
                dispatcher.register(ClientCommands.literal("two").executes(ctx -> 1)));
        }
    }
}"#);
    for hook in ["client_tick_post", "client_tick_pre", "register_client_commands"] {
        let blocks = &c.hooks[hook];
        assert_eq!(blocks.len(), 1, "{hook}");
        assert_eq!(blocks[0].lines[0], "// TODO (Java): if (enabled) {");
        assert!(blocks[0].lines.iter().all(|l| l.starts_with("// TODO (Java):")));
        assert_eq!(blocks[0].lines.iter().filter(|l| l.contains("END_CLIENT_TICK.register")).count(), 2);
        assert_eq!(blocks[0].lines.iter().filter(|l| l.contains("ClientCommandRegistrationCallback.EVENT.register")).count(), 2);
    }
    assert_eq!(c.sunrise["register_client_commands"].len(), 1);
    assert_eq!(c.sunrise["register_client_commands"][0].lines, c.hooks["register_client_commands"][0].lines);
    assert!(!c.hooks.contains_key("command"));
    assert_eq!((c.statements, c.converted), (3, 0));
}

#[test]
fn neoforge_subscribed_tick() {
    let c = run(r#"
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.neoforge.client.event.ClientTickEvent;
import net.minecraft.client.KeyMapping;
public class Events {
    public static final KeyMapping OPEN = new KeyMapping("key.nf.open", InputConstants.Type.KEYSYM, GLFW.GLFW_KEY_O, KeyMapping.Category.MISC);
    @SubscribeEvent
    public static void onTick(ClientTickEvent.Post event) {
        Minecraft mc = Minecraft.getInstance();
        if (mc.player == null) return;
        while (OPEN.consumeClick()) {
            mc.player.sendSystemMessage(Component.literal("Open"));
        }
    }
    public static void notAListener(ClientTickEvent.Post event) {
        int x = 1;
    }
}"#);
    let lines = &c.hooks["client_tick_post"];
    assert_eq!(lines.len(), 1, "only the @SubscribeEvent method");
    assert_eq!(
        lines[0].lines,
        &[
            "if host.local_player().is_none() {",
            "    return;",
            "}",
            "while host.consume_click(ID, \"open\") {",
            "    let _ = host.chat_line(Text::literal(\"Open\"));",
            "}",
        ]
    );
    assert_eq!(c.statements, c.converted);
}

#[test]
fn neoforge_add_listener_draws() {
    let c = run(r#"
import net.neoforged.neoforge.common.NeoForge;
import net.neoforged.neoforge.client.event.RenderGuiEvent;
import net.neoforged.neoforge.client.event.ClientTickEvent;
class Hud {
    Hud() {
        NeoForge.EVENT_BUS.addListener((RenderGuiEvent.Post e) -> {
            e.getGuiGraphics().fill(0, 0, 10, 10, 0xFF000000);
            GuiGraphicsExtractor g = e.getGuiGraphics();
            g.text(font, "Hi", 2, 2, 0xFFFFFFFF, false);
        });
        NeoForge.EVENT_BUS.addListener(this::tick);
        NeoForge.EVENT_BUS.addListener(ClientTickEvent.Post.class, e -> count++);
    }
    @SubscribeEvent
    void tick(ClientTickEvent.Pre event) {
        return;
    }
}"#);
    let hud = &c.hooks["render_gui_post"][0].lines;
    assert_eq!(
        hud[0],
        "event.draw.fill([(0) as f32, (0) as f32, (10) as f32 - (0) as f32, (10) as f32 - (0) as f32], 0xFF000000);"
    );
    assert_eq!(hud[1], "event.draw.text(\"Hi\", [(2) as f32, (2) as f32], 0xFFFFFFFF, false);");
    // Subscribed and given to addListener: converted once.
    assert_eq!(c.hooks["client_tick_pre"].len(), 1);
    assert!(c.hooks.contains_key("client_tick_post"));
}

#[test]
fn neoforge_chat_cancel_and_guard() {
    let c = run(r#"
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.neoforge.client.event.ClientChatReceivedEvent;
class Chat {
    @SubscribeEvent
    void onSystem(ClientChatReceivedEvent.System event) {
        if (event.isOverlay()) {
            event.setCanceled(true);
        }
    }
    @SubscribeEvent
    void onAny(ClientChatReceivedEvent event) {
        boolean hide = true;
        if (hide) {
            event.setCanceled(true);
            return;
        }
        event.setCanceled(true);
        System.out.println("still runs in Java");
    }
}"#);
    let blocks = &c.hooks["client_chat_received"];
    assert_eq!(blocks[0].lines, &["if event.system {", "    if event.overlay {", "        return Flow::Cancel;", "    }", "}"]);
    let any = blocks[1].lines.join("\n");
    // `setCanceled(true); return;` is one cancel; one with code after it stays Java.
    assert!(any.contains("    return Flow::Cancel;\n}"), "{any}");
    assert!(any.contains("// TODO (Java): event.setCanceled(true);"), "{any}");
}

#[test]
fn neoforge_hud_layers() {
    let c = run(r#"
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.neoforge.client.event.RenderGuiLayerEvent;
import net.neoforged.neoforge.client.gui.VanillaGuiLayers;
class Layers {
    @SubscribeEvent
    void hide(RenderGuiLayerEvent.Pre event) {
        if (event.getName().equals(VanillaGuiLayers.CHAT)) event.setCanceled(true);
    }
    @SubscribeEvent
    void armor(RenderGuiLayerEvent.Pre event) {
        if (VanillaGuiLayers.ARMOR_LEVEL.equals(event.getName())) event.setCanceled(true);
    }
}"#);
    let blocks = &c.hooks["gui_layer_pre"];
    assert_eq!(blocks[0].lines, &["if event.layer.ends_with(\"chat\") {", "    return Flow::Cancel;", "}"]);
    // Armour is part of Horizon's one player_health layer: hiding it would hide the hearts too.
    assert!(blocks[1].lines[0].starts_with("// TODO (Java): if (VanillaGuiLayers.ARMOR_LEVEL"), "{:?}", blocks[1].lines);
    // Sunrise draws armour apart, as NeoForge does: there it converts, with the chat block kept as is.
    let sunrise = &c.sunrise["gui_layer_pre"];
    assert_eq!(sunrise[0].lines, blocks[0].lines);
    assert_eq!(sunrise[1].lines, &["if event.layer.ends_with(\"armor_level\") {", "    return Flow::Cancel;", "}"]);
}

#[test]
fn hud_layers_only_sunrise_has_apart() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.hud.VanillaHudElements;
class Armor {
    void init() {
        HudElementRegistry.attachElementAfter(VanillaHudElements.ARMOR_BAR, Identifier.fromNamespaceAndPath("x", "a"), (g, d) -> g.fill(0, 0, 4, 4, 0xFF000000));
        HudElementRegistry.attachElementBefore(VanillaHudElements.CHAT, Identifier.fromNamespaceAndPath("x", "c"), (g, d) -> g.fill(0, 0, 4, 4, 0xFF000000));
    }
}"#);
    // Horizon: armour is part of player_health; Sunrise: its own armor_level.
    assert_eq!(c.hooks["gui_layer_post"][0].lines[0], "if event.layer.ends_with(\"player_health\") {");
    assert_eq!(c.sunrise["gui_layer_post"][0].lines[0], "if event.layer.ends_with(\"armor_level\") {");
    // A layer both draw the same needs nothing for Sunrise.
    assert!(!c.sunrise.contains_key("gui_layer_pre"), "{:?}", c.sunrise.keys().collect::<Vec<_>>());
}

#[test]
fn neoforge_unknown_events_and_widgets_are_left_alone() {
    let c = run(r#"
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.neoforge.client.event.ScreenEvent;
class Screens {
    @SubscribeEvent
    void init(ScreenEvent.Init.Post event) {
        event.addListener(button);
    }
}"#);
    assert!(c.hooks.is_empty(), "{:?}", c.hooks.keys().collect::<Vec<_>>());
}
#[test]
fn neoforge_lazy_key_mapping() {
    let c = run(r#"
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.neoforge.client.event.ClientTickEvent;
public class Keys {
    public static final Lazy<KeyMapping> OPEN = Lazy.of(() -> new KeyMapping("key.lazy.open", InputConstants.Type.KEYSYM, GLFW.GLFW_KEY_K, KeyMapping.Category.MISC));
    @SubscribeEvent
    public static void onTick(ClientTickEvent.Post event) {
        while (OPEN.get().consumeClick()) {
            return;
        }
    }
}"#);
    assert_eq!(c.key_defaults["key.lazy.open"], "key.keyboard.k");
    assert_eq!(c.hooks["client_tick_post"][0].lines[0], "while host.consume_click(ID, \"open\") {");
}

/// One way to nest Java `n` deep, as a statement the converter has rules for at every level.
type Shape = (&'static str, fn(usize) -> String);

const SHAPES: &[Shape] = &[
    ("blocks", |n| format!("{}return;{}", "{".repeat(n), "}".repeat(n))),
    ("ifs", |n| format!("{}return;", "if (true) ".repeat(n))),
    ("ifs with blocks", |n| format!("{}return;{}", "if (true) {".repeat(n), "}".repeat(n))),
    ("elses", |n| format!("{}return;", "if (true) return; else { ".repeat(n)) + &"}".repeat(n)),
    ("else ifs", |n| format!("if (true) return;{}", " else if (true) return;".repeat(n))),
    ("whiles", |n| format!("{}return;{}", "while (client.player == null) {".repeat(n), "}".repeat(n))),
    ("parentheses", |n| format!("if ({}true{}) return;", "(".repeat(n), ")".repeat(n))),
    ("unary", |n| format!("if ({}true) return;", "!".repeat(n))),
    ("plus", |n| format!("if (1{} > 0) return;", "+1".repeat(n))),
    ("text plus", |n| chat(&format!("Text.literal(\"a\"{})", "+\"a\"".repeat(n)))),
    ("method chain", |n| chat(&styled(n))),
    ("calls in calls", |n| chat(&format!("{}\"a\"{}", "Text.literal(".repeat(n), ")".repeat(n)))),
    ("equals", |n| format!("if ({}1{}) return;", "Objects.equals(".repeat(n), ", 1)".repeat(n))),
    ("key getters", |n| format!("while (KEY{}.consumeClick()) return;", ".get()".repeat(n))),
    ("lambdas", |n| format!("{}return;{}", "client.execute(() -> {".repeat(n), "});".repeat(n))),
    ("drawing", |n| format!("{}1{};", "context.drawString(font, \"a\", 0, 0, ".repeat(n), ")".repeat(n))),
];

fn chat(text: &str) -> String {
    format!("client.player.sendMessage({text}, false);")
}

fn styled(n: usize) -> String {
    format!("Text.literal(\"a\"){}", ".formatted(Formatting.RED)".repeat(n))
}

/// A file with `listener` on the tick, or on the HUD when it draws.
fn listening(listener: &str) -> String {
    let event = if listener.contains("context") { "HudRenderCallback.EVENT" } else { "ClientTickEvents.END_CLIENT_TICK" };
    format!(
        r#"
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;
class Deep {{
    static final KeyMapping KEY = new KeyMapping("key.deep.key", GLFW.GLFW_KEY_K, "deep");
    void init() {{ {event}.register({listener}); }}
}}"#
    )
}

fn in_block(statement: &str) -> String {
    listening(&format!("{} -> {{ {statement} }}", if statement.contains("context") { "(context, counter)" } else { "client" }))
}

/// `run` on a thread with the smallest stack Hopper gets (a Windows program's own: 1 MB).
fn run_small(java: String) -> Converted {
    std::thread::Builder::new().stack_size(1 << 20).spawn(move || run(&java)).unwrap().join().unwrap()
}

/// How high the first statement of the file's listener is, as the converter counts it.
fn statement_height(java: &str) -> usize {
    let tree = parser().parse(java, None).unwrap();
    assert!(!tree.root_node().has_error(), "{java}");
    let mut nodes = Vec::new();
    walk(tree.root_node(), &mut nodes);
    let body = nodes.iter().find(|n| n.kind() == "lambda_expression").unwrap().child_by_field_name("body").unwrap();
    java::height(if body.kind() == "block" { body.named_child(0).unwrap() } else { body }, usize::MAX)
}

/// Every shape at the limit exactly: some go up two or five levels at a time, so `if`s around it make up the rest.
fn at_limit(nest: fn(usize) -> String) -> String {
    let height = |n| statement_height(&in_block(&nest(n)));
    let n = (1..).take_while(|n| height(*n) <= java::MAX_HEIGHT).last().unwrap();
    "if (true) ".repeat(java::MAX_HEIGHT - height(n)) + &nest(n)
}

fn lines(c: &Converted) -> &[String] {
    assert_eq!(c.hooks.len(), 1);
    &c.hooks.values().next().unwrap()[0].lines
}

#[test]
fn deep_java_converts_up_to_the_limit() {
    for (name, nest) in SHAPES {
        let deepest = at_limit(*nest);
        assert_eq!(statement_height(&in_block(&deepest)), java::MAX_HEIGHT, "{name}");
        let c = run_small(in_block(&deepest));
        assert_eq!(c.statements, c.converted, "{name}");
        assert!(!lines(&c).iter().any(|l| l.contains("TODO")), "{name}: {:?}", lines(&c));

        // One level more, and it stays Java; the statement before it still converts.
        let c = run_small(in_block(&format!("client.player.sendMessage(Text.literal(\"a\"), false); if (true) {deepest}")));
        assert!(lines(&c).last().unwrap().starts_with("// TODO (Java): if (true) "), "{name}");
        assert_eq!((c.statements, lines(&c).len()), (2, 2), "{name}");
    }
}

#[test]
fn far_too_deep_java_stays_java() {
    for (name, nest) in SHAPES {
        let c = run_small(in_block(&nest(5_000)));
        assert_eq!((c.statements, c.converted), (1, 0), "{name}");
        assert!(matches!(lines(&c), [l] if l.starts_with("// TODO (Java): ")), "{name}");
    }
}

#[test]
fn deep_java_in_a_lambda_without_a_block() {
    let listener = |n: usize| listening(&format!("client -> {}", chat(&styled(n)).trim_end_matches(';')));
    let n = (1..).take_while(|n| statement_height(&listener(*n)) <= java::MAX_HEIGHT).last().unwrap();
    let c = run_small(listener(n));
    assert_eq!((c.statements, c.converted), (1, 1));
    for n in [n + 1, 5_000] {
        let c = run_small(listener(n));
        assert_eq!((c.statements, c.converted), (1, 0));
        assert!(matches!(lines(&c), [l] if l.starts_with("// TODO (Java): client.player.sendMessage(")));
    }
}

#[test]
fn walk_goes_through_the_file_in_order() {
    fn recursive<'t>(node: Node<'t>, out: &mut Vec<Node<'t>>) {
        out.push(node);
        let mut c = node.walk();
        for child in node.children(&mut c) {
            recursive(child, out);
        }
    }
    let java = SHAPES.iter().map(|(_, nest)| in_block(&nest(3))).collect::<String>();
    let tree = parser().parse(&java, None).unwrap();
    let (mut expected, mut found) = (Vec::new(), Vec::new());
    recursive(tree.root_node(), &mut expected);
    walk(tree.root_node(), &mut found);
    assert!(found.len() > 1000);
    assert_eq!(found, expected);
}

#[test]
fn else_if_without_a_rule_keeps_its_block() {
    let c = run(&in_block(
        "if (true) { if (true) return; else if (foo) { bar(); } else { return; } } else if (false) return; else if (foo) bar();",
    ));
    assert_eq!(
        lines(&c),
        &[
            "if true {",
            "    if true {",
            "        return;",
            "    } else {",
            "        // TODO (Java): if (foo) { bar(); } else { return; }",
            "    }",
            "} else if false {",
            "    return;",
            "} else {",
            "    // TODO (Java): if (foo) bar();",
            "}",
        ]
    );
}

#[test]
fn an_else_if_that_never_holds_closes_the_if() {
    let c = run(&in_block(
        "if (client.player == null) { return; } else if (client == null) { stop(); } client.player.sendSystemMessage(Component.literal(\"a\"));",
    ));
    assert_eq!(
        lines(&c),
        &["if host.local_player().is_none() {", "    return;", "}", "let _ = host.chat_line(Text::literal(\"a\"));",]
    );
    assert_eq!(c.statements, c.converted);
}

#[test]
fn a_small_long_literal_stays_long() {
    let c = run(&in_block(
        r#"long n = 2147483647L; long hex = 0x7fffffffl; int ordinary = 3;
        if (n + 1 > 0 && hex + 1 > ordinary) client.player.sendMessage(Text.literal("ok"), false);"#,
    ));
    assert_eq!(lines(&c)[..3], ["let n = 2147483647i64;", "let hex = 0x7fffffffi64;", "let ordinary = 3;"]);
    assert!(lines(&c)[3].contains("n + 1 > 0 && hex + 1 > (ordinary as i64)"), "{:?}", lines(&c));
    assert_eq!(c.statements, c.converted);
}

#[test]
fn whole_numbers_as_fractions() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class A {
    void init() { ClientTickEvents.END_CLIENT_TICK.register(client -> tick(7, 3)); }
    private void tick(float width, int count) {
        double x = 5;
        float half = -count / 2;
        x += 1;
        x++;
        x += 0.5;
        long big = 5000000000L;
        while (width / 2 > x - 1 && count / 2 < half && big > 10L) return;
    }
}"#);
    assert_eq!(
        lines(&c),
        &[
            "// tick(7, 3):",
            "'in_tick: {",
            "    let mut x = 5.0;",
            // Java divides these as whole numbers first.
            "    let half = (-3 / 2) as f64;",
            "    x += 1.0;",
            "    x += 1.0;",
            "    x += 0.5;",
            "    let big = 5000000000i64;",
            "    while 7.0 / 2.0 > x - 1.0 && ((3 / 2) as f64) < half && big > 10i64 {",
            "        break 'in_tick;",
            "    }",
            "}",
        ]
    );
}

#[test]
fn text_joined_from_the_left() {
    let c = run(&in_block(
        r#"int x = 1; String s = "At "; String all = s + x + ", " + client.isPaused(); client.player.sendMessage(Text.literal(all + (x + 1) + x), false); client.player.sendMessage(Text.literal("Half: " + 0.5), false);"#,
    ));
    assert_eq!(
        lines(&c),
        &[
            "let x = 1;",
            "let s = \"At \";",
            "let all = format!(\"{}{}{}{}\", s, x, \", \", host.is_paused());",
            "let _ = host.chat_line(Text::literal(format!(\"{}{}{}\", all, x + 1, x)));",
            // Java writes a fraction its own way.
            "// TODO (Java): client.player.sendMessage(Text.literal(\"Half: \" + 0.5), false);",
        ]
    );
}

#[test]
fn text_that_changes_or_is_used_again() {
    let c = run(&in_block(
        r#"Text hi = Text.literal("Hi"); String name = "a" + 1; String line = "b"; line = "c"; line += 1;
        while (KEY.consumeClick()) client.player.sendMessage(hi, false);
        client.player.sendMessage(Text.literal(name), false);
        client.player.sendMessage(Text.literal(name), false);
        client.player.sendMessage(Text.literal(line), false);"#,
    ));
    assert_eq!(
        lines(&c),
        &[
            "let hi = Text::literal(\"Hi\");",
            "let name = format!(\"{}{}\", \"a\", 1);",
            "let mut line = \"b\".to_string();",
            "line = \"c\".to_string();",
            "line = format!(\"{}{}\", line, 1);",
            "while host.consume_click(ID, \"key\") {",
            "    let _ = host.chat_line(hi.clone());",
            "}",
            "let _ = host.chat_line(Text::literal(name.clone()));",
            "let _ = host.chat_line(Text::literal(name.clone()));",
            "let _ = host.chat_line(Text::literal(line));",
        ]
    );
}

#[test]
fn a_name_declared_again_means_the_new_one() {
    let c = run(&in_block(
        r#"{ int n = 1; client.player.sendMessage(Text.literal("" + n), false); }
        { int n = count(); client.player.sendMessage(Text.literal("" + n), false); }
        { LocalPlayer p = client.player; p.sendSystemMessage(Text.literal("a")); }
        { Player p = nearest(); p.sendSystemMessage(Text.literal("b")); }"#,
    ));
    assert_eq!(
        lines(&c),
        &[
            "{",
            "    let n = 1;",
            "    let _ = host.chat_line(Text::literal(format!(\"{}{}\", \"\", n)));",
            "}",
            "{",
            "    // TODO (Java): int n = count();",
            "    // TODO (Java): client.player.sendMessage(Text.literal(\"\" + n), false);",
            "}",
            "{",
            "    let _ = host.chat_line(Text::literal(\"a\"));",
            "}",
            "{",
            "    // TODO (Java): Player p = nearest();",
            "    // TODO (Java): p.sendSystemMessage(Text.literal(\"b\"));",
            "}",
        ]
    );
}

#[test]
fn a_received_message_said_again() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.message.v1.ClientReceiveMessageEvents;
class A {
    void init() {
        ClientReceiveMessageEvents.GAME.register((message, overlay) -> Minecraft.getInstance().player.sendSystemMessage(message));
    }
}"#);
    // The hook hears players' messages too.
    assert_eq!(lines(&c), &["if event.system {", "    let _ = host.chat_line(event.message.clone());", "}"]);
}

#[test]
fn text_that_rust_reads_otherwise_stays_java() {
    let said = |text: &str| lines(&run(&in_block(&chat(&format!("Text.literal({text})")))))[0].clone();
    for same in [r#""a\tb\n""#, r#""\"a\" \\ \'b\'""#, r#""§a✔ {}""#] {
        assert_eq!(said(same), format!("let _ = host.chat_line(Text::literal({same}));"));
    }
    for other in [r#""a\bb""#, r#""\033[0m""#, r#""\0""#, r#""\s""#, r#""\u00a7a""#, "\"\"\"\n    a\"\"\""] {
        assert!(said(other).starts_with("// TODO (Java): "), "{other}");
    }
}

#[test]
fn drawing_in_drawing_does_not_double() {
    // Its first two arguments are written twice each: 20 deep, that is a million times.
    let nested = |first: &str, n: usize| format!("{}1{};", first.repeat(n), ", 0, 0, 0, 0)".repeat(n));
    for first in ["context.fill(", "context.fill(0 + "] {
        let c = run(&in_block(&nested(first, 20)));
        assert_eq!((c.statements, c.converted), (1, 0));
        assert!(matches!(lines(&c), [l] if l.starts_with("// TODO (Java): context.fill(")));
    }
}

fn size(blocks: &BTreeMap<String, Vec<Block>>) -> usize {
    blocks.values().flatten().flat_map(|b| &b.lines).map(String::len).sum()
}

#[test]
fn listeners_in_listeners_end_at_the_limit() {
    let n = 700;
    let statement = format!("{}return;{}", "ClientTickEvents.END_CLIENT_TICK.register(client -> { ".repeat(n), " });".repeat(n));
    let c = run(&in_block(&statement));
    assert!(size(&c.hooks) < MAX_CODE + n * 200, "{}", size(&c.hooks));
    // Every listener is there, with its code or a line that says it was left out.
    let blocks = &c.hooks["client_tick_post"];
    assert_eq!(blocks.len(), n + 1);
    let left_out = blocks.iter().filter(|b| b.lines == [LEFT_OUT]).count();
    assert!(left_out > 0 && left_out < n, "{left_out}");
    assert_eq!((c.statements, c.converted), (n + 1, 0));
}

#[test]
fn commands_running_one_method_end_at_the_limit() {
    let n = 80;
    let java = format!(
        r#"
import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback;
class Many {{
    void init() {{
        ClientCommandRegistrationCallback.EVENT.register((dispatcher, access) -> {{ {} }});
    }}
    int run(CommandContext context) {{ {} return 1; }}
}}"#,
        r#"dispatcher.register(ClientCommands.literal("a").executes(this::run));"#.repeat(n),
        "foo();\n".repeat(3000)
    );
    let c = run(&java);
    assert!(size(&c.hooks) + size(&c.sunrise) < 2 * MAX_CODE + n * 400, "{}", size(&c.hooks) + size(&c.sunrise));
    for lines in [&c.hooks["command"][0].lines, &c.sunrise["register_client_commands"][0].lines] {
        assert_eq!(lines.last().unwrap(), LEFT_OUT);
    }
}

#[test]
fn a_command_of_too_many_words_is_left_out() {
    let command = |words: usize| {
        let tree = "ClientCommands.literal(\"a\").then(".repeat(words - 1);
        let java = format!(
            r#"
import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback;
class Long {{
    void init() {{
        ClientCommandRegistrationCallback.EVENT.register((dispatcher, access) -> {{
            dispatcher.register({tree}ClientCommands.literal("a").executes(context -> {{ return 1; }}){});
        }});
    }}
}}"#,
            ")".repeat(words - 1)
        );
        run(&java).hooks["command"][0].lines.clone()
    };
    assert!(!command(64).iter().any(|l| l == LEFT_OUT));
    assert_eq!(command(65), &[LEFT_OUT]);
}

#[test]
fn a_variable_that_java_changes_stays_java() {
    let c = run(&in_block(
        r#"int n = 0; int m = 1; if (n > 3) { client.player.sendMessage(Text.literal("a"), false); } n = count(); m += 2;
        for (String s : names) { m++; } String sure = "b"; client.player.sendMessage(Text.literal(sure + 1), false);"#,
    ));
    assert_eq!(
        lines(&c),
        &[
            "// TODO (Java): int n = 0;",
            "// TODO (Java): int m = 1;",
            "// TODO (Java): if (n > 3) { client.player.sendMessage(Text.literal(\"a\"), false); }",
            "// TODO (Java): n = count();",
            "// TODO (Java): m += 2;",
            "// TODO (Java): for (String s : names) { m++; }",
            "let sure = \"b\";",
            "let _ = host.chat_line(Text::literal(format!(\"{}{}\", sure, 1)));",
        ]
    );
    assert_eq!((c.statements, c.converted), (8, 2));
}

#[test]
fn a_parameter_that_java_changes_stays_java() {
    let java = listening("client -> { say(2); }").replacen(
        "void init()",
        "void say(int n) { if (n > 1) { Minecraft.getInstance().player.sendSystemMessage(Component.literal(\"a\")); } n = count();
            Minecraft.getInstance().player.sendSystemMessage(Component.literal(\"b\")); }
         void init()",
        1,
    );
    let c = run(&java);
    let said: Vec<&String> = lines(&c).iter().filter(|l| l.contains("chat_line")).collect();
    assert_eq!(said, ["    let _ = host.chat_line(Text::literal(\"b\"));"], "{:?}", lines(&c));
    // A listener's own.
    let c = run(r#"
import net.fabricmc.fabric.api.client.message.v1.ClientReceiveMessageEvents;
class A {
    void init() {
        ClientReceiveMessageEvents.ALLOW_GAME.register((message, overlay) -> { overlay = shown(); return !overlay; });
    }
}"#);
    assert!(lines(&c).iter().all(|l| !l.contains("event.overlay")), "{:?}", lines(&c));
}

#[test]
fn a_variable_means_nothing_after_its_block() {
    let c = run(&in_block("{ int n = 1; n++; } n++; if (true) { int k = 2; k++; } k = 3;"));
    let after: Vec<&String> = lines(&c).iter().filter(|l| l.starts_with("//")).collect();
    assert_eq!(after, ["// TODO (Java): n++;", "// TODO (Java): k = 3;"], "{:?}", lines(&c));
}

#[test]
fn a_loop_that_only_its_body_ends_stays_java() {
    let c = run(&in_block("while (true) { if (KEY.consumeClick()) { break; } }"));
    assert!(lines(&c).iter().all(|l| l.starts_with("// TODO")), "{:?}", lines(&c));
}

#[test]
fn an_incomplete_while_loop_stays_java() {
    let c = run(&in_block("while (client.player != null) { ThirdParty.update(); break; }"));
    assert_eq!(lines(&c), ["// TODO (Java): while (client.player != null) { ThirdParty.update(); break; }"]);
    assert_eq!(c.converted, 0);

    let c = run(&in_block("int n = 2; while (n > 0) { n = unknown(); }"));
    assert!(lines(&c).iter().all(|l| l.starts_with("// TODO")), "{:?}", lines(&c));

    let c = run(&in_block("int n = 2; while (n > 0) { n--; }"));
    assert_eq!(lines(&c), ["let mut n = 2;", "while n > 0 {", "    n -= 1;", "}"]);
    assert_eq!(c.statements, c.converted);
}

#[test]
fn a_key_click_loop_can_have_an_unconverted_body() {
    for method in ["consumeClick", "wasPressed"] {
        let java = in_block(&format!("while (KEY.{method}()) {{ client.setScreen(new MyScreen()); }}"));
        let java = if method == "wasPressed" { java.replace("KeyMapping", "KeyBinding") } else { java };
        let c = run(&java);
        assert_eq!(
            lines(&c),
            ["while host.consume_click(ID, \"key\") {", "    // TODO (Java): client.setScreen(new MyScreen());", "}"]
        );
        assert_eq!((c.statements, c.converted), (2, 1));
    }

    // A translated exit is still an exit, even if another line in the body stays Java.
    let c = run(&in_block("while (KEY.consumeClick()) { client.setScreen(new MyScreen()); return; }"));
    assert_eq!(
        lines(&c),
        ["while host.consume_click(ID, \"key\") {", "    // TODO (Java): client.setScreen(new MyScreen());", "    return;", "}"]
    );
    assert_eq!((c.statements, c.converted), (3, 2));
}

#[test]
fn a_key_loop_with_an_unconverted_exit_stays_java() {
    for method in ["consumeClick", "wasPressed"] {
        for body in ["client.setScreen(new MyScreen()); break;", "if (unknown()) return;", "if (unknown()) { break; }"] {
            let statement = format!("while (KEY.{method}()) {{ {body} }}");
            let java = in_block(&statement);
            let java = if method == "wasPressed" { java.replace("KeyMapping", "KeyBinding") } else { java };
            let c = run(&java);
            assert_eq!(lines(&c), [format!("// TODO (Java): {statement}")], "{statement}");
            assert_eq!(c.converted, 0);
        }
    }

    // A held key or an alternative condition need not end when queued clicks run out.
    for cond in ["KEY.isDown()", "KEY.consumeClick() || client.player != null"] {
        let statement = format!("while ({cond}) {{ client.setScreen(new MyScreen()); }}");
        let c = run(&in_block(&statement));
        assert_eq!(lines(&c), [format!("// TODO (Java): {statement}")]);
        assert_eq!(c.converted, 0);
    }
}

#[test]
fn java_that_can_leave_says_so_when_code_follows() {
    let note = "// TODO: the code below must only run when the Java above doesn't leave first.";
    let say = r#"client.player.sendMessage(Text.literal("a"), false);"#;
    let noted = |java: &str| lines(&run(&in_block(java))).iter().filter(|l| l.trim() == note).count();
    assert_eq!(noted(&format!("if (!on) return; {say}")), 1);
    assert_eq!(noted(&format!("if (true) {{ if (!on) return; }} {say}")), 1);
    // Nothing runs after it, or it doesn't leave.
    assert_eq!(noted(&format!("{say} if (!on) return;")), 0);
    assert_eq!(noted("if (true) { if (!on) return; } else { client.player.sendMessage(Text.literal(\"a\"), false); }"), 0);
    assert_eq!(noted(&format!("later(() -> {{ return; }}); {say}")), 0);
    assert_eq!(noted(&format!("for (int i : all) {{ if (i > 1) break; }} {say}")), 0);
    assert_eq!(noted(&format!("for (int i : all) {{ if (i > 1) return; }} {say}")), 1);
}

#[test]
fn an_answer_of_a_listener_that_allows() {
    let answers = |listener: &str| {
        let java = "import net.fabricmc.fabric.api.client.message.v1.ClientReceiveMessageEvents;
class A { void init() { ClientReceiveMessageEvents.ALLOW_GAME.register(LISTENER); } }";
        let c = run(&java.replace("LISTENER", listener));
        lines(&c).iter().map(|l| l.trim().to_string()).filter(|l| l != "if event.system {" && l != "}").collect::<Vec<_>>()
    };
    let not_overlay = "return if !event.overlay { Flow::Continue } else { Flow::Cancel };";
    assert_eq!(answers("(message, overlay) -> !overlay"), [not_overlay]);
    assert_eq!(answers("(message, overlay) -> { return !overlay; }"), [not_overlay]);
    // What it gives is unknown, but it ends there.
    assert_eq!(
        answers("(message, overlay) -> { if (overlay) { return shown(message); } return false; }"),
        ["if event.overlay {", "// TODO (Java): return shown(message);", "return Flow::Continue;", "return Flow::Cancel;"]
    );
}

#[test]
fn string_reference_equality_stays_java() {
    let c = run(&in_block(
        r#"String a = "HELLO".toLowerCase();
        if (a == "hello") client.player.sendMessage(Text.literal("same object"), false);
        if (a != "hello") client.player.sendMessage(Text.literal("different object"), false);
        if (a.equals("hello")) client.player.sendMessage(Text.literal("same contents"), false);"#,
    ));
    assert_eq!(
        lines(&c),
        [
            "let a = \"HELLO\".to_lowercase();",
            "// TODO (Java): if (a == \"hello\") client.player.sendMessage(Text.literal(\"same object\"), false);",
            "// TODO (Java): if (a != \"hello\") client.player.sendMessage(Text.literal(\"different object\"), false);",
            "if (a == \"hello\") {",
            "    let _ = host.chat_line(Text::literal(\"same contents\"));",
            "}",
        ]
    );
    assert_eq!((c.statements, c.converted), (5, 3));
}

#[test]
fn comparisons_in_other_expressions() {
    let c = run(&in_block("int n = 1; boolean same = !Objects.equals(n, 2); if (same == Objects.equals(n, 3)) { return; }"));
    assert_eq!(lines(&c)[1..3], ["let same = !(n == 2);", "if same == (n == 3) {"]);
}

#[test]
fn styles_add_up() {
    let c = run(&in_block(&chat("Text.literal(\"a\").formatted(Formatting.RED).formatted(Formatting.BOLD)")));
    assert_eq!(
        lines(&c),
        &[
            "let _ = host.chat_line({ let mut t = Text::literal(\"a\"); t.style.color = Some(\"red\".into()); t.style.bold = Some(true); t });"
        ]
    );
}

#[test]
fn fractions_without_a_digit_before_or_after_the_point() {
    let c = run(&in_block("float a = .5f; double b = 2.; if (a < b) { return; }"));
    assert_eq!(lines(&c)[..2], ["let a = 0.5;", "let b = 2.0;"]);
}

#[test]
fn the_command_that_brigadier_would_run_comes_first() {
    let c = run(r#"
import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback;
class A {
    void init() {
        ClientCommandRegistrationCallback.EVENT.register((dispatcher, access) -> dispatcher.register(literal("home")
            .then(argument("name", StringArgumentType.word()).executes(context -> { return 1; }))
            .then(argument("n", IntegerArgumentType.integer(1, 9)).executes(context -> { return 1; }))
            .then(literal("list").executes(context -> { return 1; }))));
    }
}"#);
    let run = &c.hooks["command"][0].lines;
    let usages: Vec<&str> = run.iter().filter_map(|l| l.strip_prefix("// /")).collect();
    assert_eq!(usages, ["home list", "home <name:word>", "home <n:integer>"]);
    assert!(run.iter().any(|l| l.trim() == "// TODO (Java): only for a n that is IntegerArgumentType.integer(1, 9)"), "{run:?}");
}

/// What the code of a mod's class becomes, with its variables' names. `inside` is its members, `tick` what its
/// tick listener does.
fn with_members(inside: &str, tick: &str) -> (Vec<String>, Vec<String>) {
    let c = run(&format!(
        r#"
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import org.slf4j.Logger;
class Main implements ClientModInitializer {{
    static final KeyMapping KEY = new KeyMapping("key.a.go", GLFW.GLFW_KEY_N, "a");
    {inside}
    public void onInitializeClient() {{
        ClientTickEvents.END_CLIENT_TICK.register(client -> {{
            {tick}
        }});
    }}
}}"#
    ));
    let lines = c.hooks["client_tick_post"][0].lines.clone();
    let used = c.variables.into_iter().map(|(name, _)| name).filter(|n| lines.iter().any(|l| java::has_word(l, n)));
    (used.collect(), lines)
}

#[test]
fn own_variables() {
    let toggle = "while (KEY.consumeClick()) { enabled = !enabled; } if (enabled) { ticks++; } if (ticks % 20 == 0) { this.last = ticks; }";
    let (names, lines) =
        with_members("private static boolean enabled = true; static int ticks; private long last = -1L;", toggle);
    assert_eq!(names, ["ENABLED", "LAST", "TICKS"]);
    assert_eq!(
        lines,
        [
            "while host.consume_click(ID, \"go\") {",
            "    ENABLED.store(!ENABLED.load(Relaxed), Relaxed);",
            "}",
            "if ENABLED.load(Relaxed) {",
            "    TICKS.fetch_add(1, Relaxed);",
            "}",
            "if TICKS.load(Relaxed) % 20 == 0 {",
            "    LAST.store((TICKS.load(Relaxed)) as i64, Relaxed);",
            "}",
        ]
    );
    let counts = "if (++ticks < 5) return; if (wait-- > 0) return; ticks = 0; wait += 3; wait = wait == 1 ? 2 : 4;";
    let (_, lines) = with_members("static int ticks = 0, wait = 2;", counts);
    assert_eq!(lines[0], "if (TICKS.fetch_add(1, Relaxed) + 1) < 5 {");
    assert_eq!(lines[3], "if WAIT.fetch_sub(1, Relaxed) > 0 {");
    assert_eq!(
        lines[6..],
        [
            "TICKS.store(0, Relaxed);",
            "WAIT.fetch_add(3, Relaxed);",
            "WAIT.store(if WAIT.load(Relaxed) == 1 { 2 } else { 4 }, Relaxed);"
        ]
    );
}

#[test]
fn own_variables_that_other_code_changes_stay_java() {
    let stays = |inside: &str, tick: &str| {
        let (names, lines) = with_members(inside, tick);
        assert_eq!((names.len(), lines.iter().filter(|l| !l.trim_start().starts_with("//")).count()), (0, 0), "{lines:?}");
    };
    // Also changed by a method that nothing converted calls, or that something else calls too.
    stays("static int n; static void reset() { n = 0; }", "n++;");
    stays("static int n; void more() { step(); } static void step() { n++; }", "step();");
    stays("static int n; @Override public void tick() { n++; }", "tick();");
    // In code that stays Java.
    stays("static int n;", "n++; other.run(() -> { n = 5; });");
    stays("static int n;", "if (unknown()) { n = 2; } n++;");
    // Never changed by code that shows, set from what no rule knows, or read by its name.
    stays("static boolean on = true;", "if (on) { client.player.sendSystemMessage(Component.literal(\"a\")); }");
    stays("static int n = load();", "n++;");
    stays("static int n; Object o = Main.class;", "n++;");
    stays("@Entry public static int n;", "n++;");
    // Written once, but the port would do it twice or never.
    stays("static int n;", "int a = n++; foo(a);");
    // One of these goes with the other.
    stays("static int n, m; void more() { m = 1; }", "n = m;");
    // A class with more than one object.
    let c = run(r#"
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class Timer {
    int n;
    void start() { ClientTickEvents.END_CLIENT_TICK.register(client -> { n++; }); }
    static void all() { new Timer().start(); new Timer().start(); }
}"#);
    assert_eq!(c.hooks["client_tick_post"][0].lines, ["// TODO (Java): n++;"]);
    // A variable of the method has the same name.
    let (names, lines) = with_members("static int n;", "int n = 2; n++;");
    assert_eq!((names.len(), lines[1].as_str()), (0, "n += 1;"));
    // Its logger doesn't look into it.
    let (names, _) = with_members("static int n; static final Logger LOG = LoggerFactory.getLogger(Main.class);", "n++;");
    assert_eq!(names, ["N"]);
}

#[test]
fn own_variables_in_own_methods() {
    let (names, lines) = with_members("static int n; private void step() { n++; }", "step();");
    assert_eq!((names, lines[2].as_str()), (vec!["N".to_string()], "    N.fetch_add(1, Relaxed);"));
}

#[test]
fn constants() {
    let members = "static final int LIMIT = 20 * 60; static final float SIZE = 2; static final String NAME = \"a\"; static final int[] X = {}; final int own = 3; static final String Y = load();";
    let (_, lines) = with_members(
        members,
        "client.player.sendSystemMessage(Component.literal(NAME + LIMIT)); float half = 1 / SIZE; if (half > Main.LIMIT) return; foo(own + Y);",
    );
    assert_eq!(
        lines,
        [
            "let _ = host.chat_line(Text::literal(format!(\"{}{}\", \"a\", (20 * 60))));",
            "let half = 1.0 / 2.0;",
            "if half > (((20 * 60)) as f64) {",
            "    return;",
            "}",
            "// TODO (Java): foo(own + Y);",
        ]
    );
}

#[test]
fn action_bar_choices_and_player_state() {
    let (_, lines) = with_members(
        "",
        r#"client.player.displayClientMessage(Component.literal(client.isPaused() ? "a" : "b"), true);
        client.player.sendOverlayMessage(Component.literal("a").append(Component.literal("b")).append("c"));
        client.gui.hud.setOverlayMessage(Component.empty(), false);
        client.gui.hud.setOverlayMessage(Component.empty(), true);
        if (client.player.isFallFlying() && !client.player.onGround()) return;
        assert client.player != null;"#,
    );
    assert_eq!(
        lines,
        [
            "let _ = host.show_action_bar(Text::literal(if host.is_paused() { \"a\" } else { \"b\" }));",
            "let _ = host.show_action_bar(Text::literal(\"a\").append(Text::literal(\"b\")).append(Text::literal(\"c\")));",
            "let _ = host.show_action_bar(Text::literal(\"\"));",
            "// TODO (Java): client.gui.hud.setOverlayMessage(Component.empty(), true);",
            "if host.local_is_fall_flying() && !host.local_is_on_ground() {",
            "    return;",
            "}",
        ]
    );
}

#[test]
fn a_text_that_changes_stays_java_where_it_is_used_again() {
    let (_, lines) = with_members(
        "",
        r#"MutableComponent a = Component.literal("a"); a.append("b"); client.player.sendSystemMessage(a);
        MutableComponent b = Component.literal("b"); client.player.sendSystemMessage(b.withStyle(ChatFormatting.RED)); client.player.sendSystemMessage(b);"#,
    );
    assert!(lines.contains(&"// TODO (Java): a.append(\"b\");".to_string()), "{lines:?}");
    assert!(lines.contains(&"// TODO (Java): client.player.sendSystemMessage(b.withStyle(ChatFormatting.RED));".to_string()));
}

#[test]
fn log_lines() {
    let logger = "static final Logger LOG = LoggerFactory.getLogger(\"a\"); static final Other OTHER = null;";
    let (_, lines) = with_members(
        logger,
        r#"LOG.info("Count {}", 3); LOG.warn("a" + 1); LOG.error("{} {}", 1); LOG.info("{a}"); LOG.info("half {}", 0.5); OTHER.info("a");"#,
    );
    assert_eq!(lines[..2], ["log::info!(\"Count {}\", 3);", "log::warn!(\"{}\", format!(\"{}{}\", \"a\", 1));"]);
    assert!(lines[2..].iter().all(|l| l.starts_with("// TODO (Java)")) && lines.len() == 6, "{lines:?}");
}

#[test]
fn arguments_are_tried_as_registered() {
    let usages = |registered: &[&str]| {
        let c = run(&format!(
            r#"
import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback;
class A {{
    void init() {{
        ClientCommandRegistrationCallback.EVENT.register((dispatcher, access) -> {{ {} }});
    }}
}}"#,
            registered.iter().map(|tree| format!("dispatcher.register({tree});")).collect::<String>()
        ));
        let run = &c.hooks["command"][0].lines;
        run.iter().filter_map(|l| l.strip_prefix("// /").map(str::to_string)).collect::<Vec<_>>()
    };
    let n = "argument(\"n\", IntegerArgumentType.integer())";
    let name = "argument(\"name\", StringArgumentType.word())";
    let rest = "argument(\"rest\", StringArgumentType.greedyString())";
    let run = "executes(context -> { return 1; })";

    // A text before a number, and a word before both.
    let tree = format!("literal(\"a\").then({rest}.{run}).then({n}.{run}).then(literal(\"b\").{run})");
    assert_eq!(usages(&[&tree]), ["a b", "a <rest:text>", "a <n:integer>"]);

    // `/a 5 b` runs `<n> <name>`: `<n>` is tried first, and the word `b` is only after `<name>`.
    let tree = format!("literal(\"a\").then({n}.then({name}.{run})).then({name}.then(literal(\"b\").{run}))");
    assert_eq!(usages(&[&tree]), ["a <n:integer> <name:word>", "a <name:word> b"]);

    // The same start registered again: what is new goes to the first `<n>`, which is still before `<name>`.
    let trees = [
        format!("literal(\"a\").then({n}.then(literal(\"b\").{run}))"),
        format!("literal(\"a\").then({name}.then({n}.{run}))"),
        format!("literal(\"a\").then({n}.then({name}.{run}))"),
    ];
    let trees: Vec<&str> = trees.iter().map(String::as_str).collect();
    let got = usages(&trees);
    assert_eq!(got, ["a <n:integer> b", "a <n:integer> <name:word>", "a <name:word> <n:integer>"]);
}

#[test]
fn small_questions_about_texts_numbers_and_the_screen() {
    let converted = |code: &str| lines(&run(&in_block(code))).to_vec();
    let hud = "String name = Component.translatable(\"key.jump\").getString(); int x = Math.min(client.getWindow().getGuiScaledWidth() / 2, 90); if (name.toLowerCase().contains(\"a\") || name.isEmpty() || !name.equals(\"b\")) { context.fill(x, 0, x + 1, 2, 0xFFFFFFFF); }";
    let got = converted(&format!("Minecraft client = Minecraft.getInstance(); {hud}"));
    for line in &got {
        println!("{line}");
    }
    assert!(got.iter().all(|l| !l.contains("TODO")), "{got:#?}");
    assert_eq!(converted("client.setScreen(null);"), ["host.close_screen();"]);
    let shift = "if (InputConstants.isKeyDown(client.getWindow(), GLFW.GLFW_KEY_LEFT_SHIFT)) { client.setScreen(null); }";
    assert_eq!(converted(shift)[0], "if host.is_key_down(\"key.keyboard.left.shift\") {");
    // What isn't known to be a text, and a listener's own screen.
    for code in [
        "if (list.isEmpty()) { client.setScreen(null); }",
        "client.setScreen(new OtherScreen());",
        "client.setScreen(new ConfigScreen(null));",
    ] {
        assert!(converted(code)[0].contains("TODO (Java)"), "{code}");
    }
}

#[test]
fn calls_of_the_mods_own_classes() {
    let names = "static class Names {
        static List<String> all = new ArrayList<>();
        static void add(String name) { all.add(name); }
        static String last() { return all.get(all.size() - 1); }
    }";
    let hook = |tick: &str| with_members(names, tick).1;
    assert_eq!(
        hook("Names.add(\"a\"); String last = Names.last(); client.player.sendSystemMessage(Component.literal(last));"),
        [
            "classes::test::Names::add(\"a\");",
            "let last = classes::test::Names::last();",
            "let _ = host.chat_line(Text::literal(last.clone()));",
        ]
    );
    assert_eq!(
        hook("Names.add(\"a\"); if (Names.last().isEmpty() && client.isPaused()) return;")[1..],
        ["if classes::test::Names::last().is_empty() && host.is_paused() {", "    return;", "}"]
    );
    // What is in the list depends on code that stays Java, or that nothing calls: so does what `last` gives.
    let stays = |lines: Vec<String>| assert!(lines.iter().all(|l| l.starts_with("// TODO (Java)")), "{lines:?}");
    stays(hook("String last = Names.last(); other.run(() -> Names.add(last));"));
    let more = format!("{names} void more() {{ Names.add(\"b\"); }}");
    stays(with_members(&more, "Names.add(Names.last());").1);

    let point = "static class Point { final int x; Point(int x) { this.x = x; } int twice() { return x * 2; } }";
    let tick = "Point p = new Point(4); int n = p.twice(); if (n > p.x && client.isPaused()) { p = new Point(n); }";
    assert_eq!(
        with_members(point, tick).1,
        [
            "let mut p = classes::test::Point::new(4);",
            "let n = p.twice();",
            "if n > p.x && host.is_paused() {",
            "    p = classes::test::Point::new(n);",
            "}",
        ]
    );
}

#[test]
fn drawing_with_the_mods_own_classes() {
    let hook = |tick: &str| {
        let c = run(&format!(
            r#"
import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.network.chat.Component;
class Main implements ClientModInitializer {{
    static final Minecraft MC = Minecraft.getInstance();
    static class Panel {{
        static void draw(GuiGraphicsExtractor g, Font font, int x) {{ g.fill(x, 0, x + 5, 9, -1); g.text(font, "a", x, 0, -1); }}
        static int size(Font font, String text) {{ return text.length() * 6; }}
    }}
    public void onInitializeClient() {{
        HudElementRegistry.addLast(Identifier.parse("a:b"), (graphics, delta) -> {{
            {tick}
        }});
    }}
}}"#
        ));
        c.hooks.values().next().map(|b| b[0].lines.clone()).unwrap_or_default()
    };
    let made = "    let graphics = &mut classes::Graphics::new(event.draw, host);";
    // One after another, they share it.
    assert_eq!(
        hook("Panel.draw(graphics, MC.font, 3); graphics.text(MC.font, Component.literal(\"x\"), 1, 2, -1);"),
        [
            "{",
            made,
            "    classes::test::Panel::draw(graphics, classes::Font, 3);",
            "    graphics.text(mod_api::Text::literal(\"x\"), 1, 2, -1, true);",
            "}"
        ]
    );
    // A variable that only Java uses goes back to Java, with all its lines.
    assert_eq!(
        hook("int width = graphics.guiWidth(); int left = width / 2 - this.unknown(); Panel.draw(graphics, MC.font, 3);"),
        [
            "// TODO (Java): int width = graphics.guiWidth();",
            "// TODO (Java): int left = width / 2 - this.unknown();",
            "{",
            made,
            "    classes::test::Panel::draw(graphics, classes::Font, 3);",
            "}"
        ]
    );
    let scaled = |then: &str| {
        hook(&format!("graphics.pose().pushMatrix(); graphics.pose().scale(2, 2); {then} graphics.pose().popMatrix();"))
    };
    assert_eq!(
        scaled("int x = 5; graphics.centeredText(MC.font, \"a\", x, 2, -1);"),
        [
            "{",
            made,
            "    graphics.push();",
            "    graphics.scale(2.0, 2.0);",
            "    let x = 5;",
            "    graphics.centered_text(mod_api::Text::literal(\"a\"), x, 2, -1);",
            "    graphics.pop();",
            "}",
        ]
    );
    // Not one without the other.
    let lines = scaled("other.run();");
    assert!(lines.len() == 4 && lines.iter().all(|l| l.starts_with("// TODO (Java)")), "{lines:?}");
    assert_eq!(
        hook("int w = MC.font.width(\"abc\"); if (w > 5) { Panel.draw(graphics, MC.font, w); }")[..5],
        ["let w = {", made, "    graphics.width(&mod_api::Text::literal(\"abc\"))", "};", "if w > 5 {"]
    );
}

/// The converted lines of the client tick of a mod whose main class has `members`, on Horizon and on Sunrise.
fn tick_of(imports: &str, members: &str, code: &str, others: &[(&str, &str)]) -> (Converted, String, String) {
    let java = format!(
        "package demo;\nimport net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;\n{imports}\
         public class Main {{\n{members}\n    public void onInitializeClient() {{\n        \
         ClientTickEvents.END_CLIENT_TICK.register(client -> {{\n{code}\n        }});\n    }}\n}}\n"
    );
    let mut files = vec![JavaFile { path: "demo/Main.java".into(), text: java }];
    files.extend(others.iter().map(|(path, text)| JavaFile { path: (*path).into(), text: (*text).into() }));
    let c = convert(&Library::default(), &files, &key_id);
    let joined = |blocks: Option<&Vec<Block>>| {
        blocks.into_iter().flatten().flat_map(|b| &b.lines).map(|l| format!("{l}\n")).collect::<String>()
    };
    let horizon = joined(c.hooks.get("client_tick_post"));
    let sunrise = joined(c.sunrise.get("client_tick_post").or_else(|| c.hooks.get("client_tick_post")));
    (c, horizon, sunrise)
}

#[test]
fn a_colour_in_an_int_wraps_as_javas_does() {
    let (_, lines, _) = tick_of("", "    static int color;", "color = 0xFF00FF00;\nif (color == 0xFFFFFFFF) color = 0;", &[]);
    assert!(lines.contains("COLOR.store(0xFF00FF00u32 as i32, Relaxed);"), "{lines}");
    assert!(lines.contains("COLOR.load(Relaxed) == (0xFFFFFFFFu32 as i32)"), "{lines}");
}

#[test]
fn an_int_beside_a_long_is_made_one() {
    let members = "    static int ticks;\n    static long last;\n    static final long FAR = 3000000000L;";
    let code = "ticks++;\nlast = ticks;\nif (last > ticks) ticks = 0;\nif (ticks > 3000000000L) ticks = 0;\n\
                if (ticks > FAR) ticks = 0;\nlong seen = ticks;\nif (seen > last) last = seen;";
    let (_, lines, _) = tick_of("", members, code, &[]);
    for line in [
        "LAST.store((TICKS.load(Relaxed)) as i64, Relaxed);",
        "if LAST.load(Relaxed) > (TICKS.load(Relaxed) as i64) {",
        "if (TICKS.load(Relaxed) as i64) > 3000000000i64 {",
        "let seen = TICKS.load(Relaxed) as i64;",
        "if seen > LAST.load(Relaxed) {",
    ] {
        assert!(lines.contains(line), "no {line} in\n{lines}");
    }
    assert_eq!(lines.matches("> 3000000000i64").count(), 2, "{lines}");
}

#[test]
fn a_constant_past_an_int_is_worked_out() {
    let members = "    static final int WRAP = 100000 * 100000;\n    static final long WIDE = 100000L * 100000;\n\
                       static int got;\n    static long big;";
    let code = "got = WRAP;\nbig = WIDE;\ngot = 100000 * 100000;";
    let (_, lines, _) = tick_of("", members, code, &[]);
    assert!(lines.contains("GOT.store(1410065408, Relaxed);"), "{lines}");
    assert!(lines.contains("10000000000i64"), "{lines}");
    // Written out in the code, it wraps as Java does.
    assert!(lines.contains("GOT.store((100000_i32).wrapping_mul(100000), Relaxed);"), "{lines}");
}

#[test]
fn the_smallest_int_is_written_as_one_number() {
    let members = "    static final int LOW = -2147483648;\n    static int color;\n    static long big;";
    let code = "color = LOW;\ncolor = -2147483648;\nbig = -2147483648;\nif (color == -LOW) color = 0;";
    let (_, lines, _) = tick_of("", members, code, &[]);
    assert_eq!(lines.matches("COLOR.store(-2147483648, Relaxed);").count(), 2, "{lines}");
    assert!(lines.contains("BIG.store(-2147483648, Relaxed);"), "{lines}");
    assert!(lines.contains("if COLOR.load(Relaxed) == -2147483648 {"), "{lines}");
}

#[test]
fn only_the_long_literal_widens_an_int_compared_with_the_smallest_int() {
    let (_, lines, _) =
        tick_of("", "    static int ticks;", "if (ticks == -2147483648L) ticks = 0;\nif (ticks == -2147483648) ticks = 0;", &[]);
    assert!(lines.contains("if (TICKS.load(Relaxed) as i64) == -2147483648i64 {"), "{lines}");
    assert!(lines.contains("if TICKS.load(Relaxed) == -2147483648 {"), "{lines}");
}

#[test]
fn a_hex_that_is_the_smallest_int_is_worked_out() {
    let members = "    static final int LOW = -0x80000000;\n    static int color;";
    let code = "color = -0x80000000;\ncolor = LOW;\ncolor = -(-0x80000000);";
    let (_, lines, _) = tick_of("", members, code, &[]);
    assert_eq!(lines.matches("COLOR.store(-2147483648, Relaxed);").count(), 3, "{lines}");
}

#[test]
fn settings_and_texts_and_the_player_as_sunrise_has_them() {
    let imports = "import net.minecraft.client.Minecraft;\nimport net.minecraft.network.chat.Component;\n";
    let code = "Component text = Component.literal(\"x\");\nif (text.getString().isEmpty()) return;\n\
                if (client.player.onGround() && client.player.isSwimming()) return;";
    let (_, horizon, sunrise) = tick_of(imports, "", code, &[]);
    assert!(horizon.contains("host.text_string(&text).unwrap_or_default()"), "{horizon}");
    assert!(horizon.contains("host.local_is_on_ground() && host.local_is_swimming()"), "{horizon}");
    assert!(sunrise.contains("host.text_string(&text)") && !sunrise.contains("unwrap_or_default"), "{sunrise}");
    assert!(sunrise.contains("p.entity().on_ground(host)") && sunrise.contains("p.entity().is_swimming(host)"), "{sunrise}");
    assert!(!sunrise.contains("local_is_"), "{sunrise}");
}

#[test]
fn settings_stay_java_on_sunrise() {
    let config = "package demo;\npublic class DemoConfig implements ConfigData {\n    public static DemoConfig get() { return null; }\n    \
                  public boolean shown = true;\n}\n";
    let code = "if (DemoConfig.get().shown) return;\nDemoConfig.get().shown = false;";
    let (c, horizon, sunrise) = tick_of("", "", code, &[("demo/DemoConfig.java", config)]);
    assert_eq!(c.settings.len(), 1);
    assert!(horizon.contains("host.setting_bool(\"shown\")") && horizon.contains("host.set_setting(ID, \"shown\""), "{horizon}");
    assert!(!sunrise.contains("host.setting") && !sunrise.contains("set_setting"), "{sunrise}");
    assert_eq!(sunrise.matches("// TODO (Java):").count(), 2, "{sunrise}");
}

#[test]
fn a_field_changed_through_a_static_import_stays_java() {
    for import in ["on", "*"] {
        let other = format!(
            "package demo;\nimport static demo.Main.{import};\npublic class Other {{\n    void reset() {{ on = true; }}\n}}\n"
        );
        let (c, lines, _) = tick_of("", "    static boolean on;", "on = !on;", &[("demo/Other.java", &other)]);
        assert!(c.variables.is_empty(), "{lines}");
        assert!(lines.contains("// TODO (Java): on = !on;"), "{lines}");
    }
}
