<div align="right">

**English** · [Українська](README.uk-UA.md) · [Español](README.es-ES.md) · [Русский](README.ru-RU.md)

</div>

# Cities: Skylines 2 — macOS / Wine Patcher

Fixes Wine crashes and makes Paradox Mods work for Cities: Skylines 2 under CrossOver on macOS.

Tested: Game `v1.5.8f1`–`v1.7.0f1` · CrossOver `26`–`26.3` · macOS `15`–`27` · Apple Silicon (`M3`–`M5`)

Docs: [Troubleshooting & compatibility](docs/troubleshooting.md) · [Technical reference](docs/technical.md)

## Quick start

Requires [Homebrew](https://brew.sh) (if `.NET` 9+ SDK is missing or outdated, the patcher installs it automatically).

```bash
git clone https://github.com/alien-agent/cs2-macos-patcher && cd cs2-macos-patcher && ./patch.py
```

`patch.py` is interactive and previews changes before writing anything. It finds the game across CrossOver bottles (including custom bottle folders), backs up original DLLs as `*.bak`, applies all fixes (launch, assets, pause menu, elevated-network snapping, Paradox Mods), and fixes the Paradox Launcher.

| Situation | Action |
|---|---|
| After a game update | `./patch.py` → Patch *(safe to re-run)* |
| After updating the patcher | `./patch.py` → Re-Patch *(rebuilds cleanly from `.bak`)* |
| Undo all changes | `./patch.py` → Restore original files |
| Game not found | `./patch.py "/path/to/Cities2_Data/Managed"` |

### Optional frame pacing experiment

With the game closed, run `./patch.py --workers` to preview a nine-worker Unity
configuration. You can pass the path to `Cities2_Data/Managed` after the flag.
Run the same command again to restore the original `boot.config`. This option
is independent of Patch, Re-Patch and Restore and requires no .NET installation.

On one M2 Max at 1920×1200 with D3DMetal and Direct3D 11, four paired
benchmarks on v1.7.0f1 recorded 50 frames over 100 ms at the default worker
count and 41 with nine workers. Average FPS rose from 19.27 to 19.46.
Results may differ with other CPUs and cities. Compare the same save before
and after, checking both frame pacing and simulation speed.

Existing worker overrides are left alone. The original is saved beside the
file as `boot.config.cs2patch-original`. If Steam updates the file, the tool
refuses to restore a mismatched backup. Move that backup aside before trying
the option on the new version.

## Recommended settings

### CrossOver bottle

| Setting | Recommended | Note |
|---|---|---|
| Graphics | D3DMetal *(or Auto)* | Switch to DXMT if the 3D world is black on `v1.6.4f1` |
| Synchronization | MSync | Better than ESync for CS2 |
| DLSS (MetalFX) | On *(Off if crashing)* | Also enable DLSS in-game; turn Off on desktop crashes |
| High Resolution Mode | On *(with capped res)* | Cap in-game resolution to 1080p/1440p, or turn Off on 5K/6K displays |
| Windows version | Windows 10 / 11 | Older versions break .NET |
| AVX | On | Faster under Rosetta (CrossOver 25+) |

> macOS 26+ (Tahoe and newer) has the best Metal 4 / MetalFX support. Sequoia (15.x) misses some Metal 4 features.

### In-game graphics

| Setting | Recommended |
|---|---|
| Display Mode | Fullscreen Windowed *(faster than Exclusive Fullscreen)* |
| Resolution | 1080p or 1440p *(avoid native Retina)* |
| Dynamic resolution | DLSS Balanced *(with MetalFX)* or FSR Quality |
| Performance preference | Frame rate |
| VSync · Depth of Field · Motion Blur | Off |

## Common issues

- [Black 3D world on `v1.6.4f1`](docs/troubleshooting.md#black-3d-world-on-v164f1) — UI works, map is black; switch Graphics to DXMT + MSync.
- [Launcher `exit code null` (CrossOver 26.2+)](docs/troubleshooting.md#launcher-error-exit-code-null) — handled by `patch.py`; fully quit and restart Steam in the bottle after patching.
- [Launcher won't open (secondary Steam library)](docs/troubleshooting.md#paradox-launcher-wont-open) — set Steam Launch Options manually to `%command% --use-angle=swiftshader --enable-unsafe-swiftshader`.
- [Silent desktop crashes (`assert_cities2.exe_*.dmp`)](docs/troubleshooting.md#desktop-crashes-with-metalfx-and-dlss) — turn DLSS (MetalFX) Off in CrossOver.
- [Deleted mods reappear (old patcher releases)](docs/troubleshooting.md#deleted-mods-reappear) — update and run Re-Patch.

## Credits

Built on [alexqzd/cs2-crossover-patcher](https://github.com/alexqzd/cs2-crossover-patcher) (original CrossOver & Paradox Mods fixes) and [icetear/cs2-net-snap-fix](https://github.com/icetear/cs2-net-snap-fix) (Rosetta Burst SIMD snapping root cause). Thanks to the players who reported workarounds and tested new releases ([#18](https://github.com/alien-agent/cs2-macos-patcher/issues/18), [#19](https://github.com/alien-agent/cs2-macos-patcher/issues/19), [#20](https://github.com/alien-agent/cs2-macos-patcher/issues/20)).
