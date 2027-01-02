package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingHelper;
import net.minecraft.client.KeyMapping;
import com.mojang.blaze3d.platform.InputConstants;
import net.minecraft.network.chat.Component;
public final class Main implements ClientModInitializer {
    private static final KeyMapping OPEN = new KeyMapping("key.autoport_fixture.open", InputConstants.Type.KEYBOARD, InputConstants.KEY_O, KeyMapping.Category.MISC);
    @Override
    public void onInitializeClient() {
        KeyMappingHelper.registerKeyMapping(OPEN);
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            if (client.player == null) return;
            while (OPEN.consumeClick()) {
                client.player.sendSystemMessage(Component.literal("Autoport key"));
            }
        });
    }
}
