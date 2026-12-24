"""Checks that scripts/check_library.py finds a made-up host function or API type, and lets real ones by."""
import pathlib
import unittest

import sdk_names

data = pathlib.Path(__file__).resolve().parent.parent / "core" / "data"
GAMES = [sdk_names.Names(data / "names.txt"), sdk_names.Names(data / "sunrise" / "names.txt", sdk_names.SUNRISE_PLAIN)]

REAL = [
    "host.commands().run_command", "host.setting_bool / setting_f64", "host.transaction", "draw.text / host.text_width",
    "Registrar.register_setting", "Registrar::block_container", "level.weather", "LevelRef::is_village",
    "mod_api::text::TextClick", "TextClick::OpenUrl", "TextStyle::font", "mod_api::block::fluid_util", "mod_api::ITEMS",
    "ids and keys (BlockKey, ItemKey)", 'item ids ("minecraft:diamond")', "#[derive(Wire)]", "the host argument",
]
MADE_UP = [
    "host.make_coffee", "host.commands().make_coffee", "host.kitchen().run_command", "host.setting_bool / setting_coffee",
    "host.LevelRef", "draw.make_coffee", "Registrar.make_coffee", "Registrar::make_coffee", "level.make_coffee",
    "LevelRef::make_coffee", "mod_api::Coffee", "Coffee", "TextClick::Coffee", "Vec<mod_api::Coffee>",
    "ids and keys (BlockKey, CoffeeKey)", "make_coffee",
    "mod_api::TextClick",  # a real type under the wrong path
]


class Unknown(unittest.TestCase):
    def test_real_names(self):
        for names in GAMES:
            for text in REAL:
                self.assertEqual(names.unknown(text), [], text)

    def test_made_up_names(self):
        for names in GAMES:
            for text in MADE_UP:
                self.assertTrue(names.unknown(text), text)

    def test_one_game_only(self):
        horizon, sunrise = GAMES
        self.assertEqual(horizon.unknown("mod_api::AttachmentType"), [])
        self.assertTrue(sunrise.unknown("mod_api::AttachmentType"))
        self.assertTrue(horizon.unknown("mod_api::AttachmentDescriptor"))
        self.assertEqual(sunrise.unknown("mod_api::AttachmentDescriptor"), [])
        self.assertTrue(horizon.unknown("mod_api::tags::c"))
        self.assertEqual(sunrise.unknown("mod_api::tags::c"), [])


SOURCE = """
pub trait Hooks: Send {
fn subscribed(&self) -> bool { true }
fn tick(&self, host: &mut dyn ClientHost, event: &mut TickEvent<'_>) -> Flow { Flow::Continue }
fn both(&self, host: HostSide) { let _ = host; }
}
pub trait BlockPart: Send {
fn both(&self, level: LevelSide) { let _ = level; }
fn path_type(&self, host: &dyn Host) -> Option < Option < mod_api :: PathType > > { None }
}
impl Hooks for Other {
fn made_up(&self) { }
}
pub trait Dispatch {
fn other(&self) { }
}
"""


class Signatures(unittest.TestCase):
    def test_each_hook_has_its_trait(self):
        self.assertEqual(sdk_names.signatures(SOURCE), {
            "tick": "fn tick(&self, host: &mut dyn ClientHost, event: &mut TickEvent<'_>) -> Flow",
            "both": "fn both(&self, host: HostSide)",
            "path_type": "fn path_type(&self, host: &dyn Host) -> Option<Option<PathType>>\tBlockPart",
        })


if __name__ == "__main__":
    unittest.main()
