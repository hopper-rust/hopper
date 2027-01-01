## The original's files

The original has no code that does anything in the game, only files, so this may be the whole port: test it in game. The game reads them from the original's jar, named in `horizon-mod.toml`; they aren't copied into this project. To test the port, download that jar and run this once, so that `cargo horizon-mod run` finds it:

```sh
cargo horizon-mod use-jar path/to/the-original.jar
```
