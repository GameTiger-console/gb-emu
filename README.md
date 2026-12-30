# Game Boy for GameTiger

Plays Game Boy and Game Boy Color games from the microSD card of the [GameTiger](https://github.com/codetiger/GameTiger) console, with the emulator [Walnut-CGB](third_party/walnut-cgb). It is a program for the slot of the console: `gameboy.tiger` goes into the folder `apps` of the card, and the home screen shows it with its own name and icon.

The games go into the folder `roms` as `.gb` and `.gbc` files. The program copies the chosen one into the flash behind itself, and saves the games with a battery in the folder `saves`, or in the flash if the card fails. It needs firmware newer than v0.8.0.

## Building

```sh
git submodule update --init sdk
export PICO_SDK_PATH=/path/to/pico-sdk      # 2.3.1
./build.sh                                  # writes build/gameboy.tiger
sdk/tools/memory.sh build/gametiger_gameboy.elf 220
tests/run.sh                                # on the computer, with sanitizers
```

`build.sh` needs the Arm toolchain, CMake, and Python with Pillow and NumPy for the icons. A tag such as `v1.0.0` makes the workflow publish `gameboy.tiger` as a release.

## Parts

| Path | Contents |
|---|---|
| `src/screens/gameboyscreen.cpp` | The screen that runs a game, and its saves |
| `src/screens/gameboygames.cpp` | Which files are Game Boy games |
| `src/registry.cpp` | The program starts with the list of games from the SD card |
| `third_party/walnut-cgb` | The emulator, with the changes listed in its `README.md` |
| `linker` | Keeps the table of the instructions in the RAM |
| `app.json`, `assets` | The name and icons for the home screen. `sdk/tools/icons.py` writes `assets/generated/listSprite.h` from `assets/icon.png`. |
| `sdk` | The engine of GameTiger, a submodule from [GameTiger-console/sdk](https://github.com/GameTiger-console/sdk) |

The code of the emulator runs from the RAM, as the flash is too slow for it. The heap must keep 220 KB for the frame buffer and a Game Boy Color game, which the workflow checks.

## How it works

Copy `.gb` and `.gbc` files to a folder called `roms` on the card, or to its top folder. The program copies the chosen game into the flash behind its own code, as it cannot run games from the card. Only the last game is kept there, and starting it again needs no copy. Games of up to 4 MB fit. They have no sound yet.

Saves are in the folder `saves`, as `.sav` files with the name of the game. Other emulators can use them too, and you can replace them with your own. Games with the same file name except for `.gb` and `.gbc` share a save. The program saves about a second after a game has changed its save memory, and when you leave the game by holding Select. Each save is first written to the hidden file `.journal`, so that a power cut does not damage it (`sdk/src/engine/cardsave.cpp`). If a save from the flash replaces a different one on the card, that one is kept as `.sav.old`.

The list is `RomListScreen` of the SDK, and finding and copying games `sdk/src/engine/romstore.cpp`. What is special about Game Boy files is in `src/screens/gameboygames.cpp`. The busiest functions of the emulator run from the RAM (`OVERLAY_CODE`), which takes from the heap: `sdk/tools/memory.sh` in the CI checks that 220 KB stay free.

## License

MIT, see [LICENSE](LICENSE). The other components are in [THIRD_PARTY.md](THIRD_PARTY.md).
