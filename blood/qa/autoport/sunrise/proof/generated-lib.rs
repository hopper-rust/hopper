//! Generated native hook body from the Blood converter output.
use mod_api::{self, ClientHost, ClientTickPostEvent, Hooks, Text};
#[derive(Default)]
struct Mod;
#[mod_api::sunrise_mod]
impl Hooks for Mod {
    fn client_tick_post(&self, host: &mut dyn ClientHost, _event: &mut ClientTickPostEvent) {
        if host.local_player().is_none() {
            return;
        }
        let _ = host.chat_line(Text::literal("Hello from Java"));
    }
}
