← [README](../README.md) · **Troubleshooting & Compatibility** · [Technical Reference](technical.md)

# Troubleshooting & Compatibility

## Confirmed compatibility

| Game version | CrossOver | Graphics / Sync | Notes |
|---|---|---|---|
| **v1.7.0f1** (`1452.d68f`) | 26.3 | D3DMetal or Auto + MSync | Confirmed on macOS 27.2.1, Apple M4 Max & M5 Pro ([#19](https://github.com/alien-agent/cs2-macos-patcher/issues/19), [#20](https://github.com/alien-agent/cs2-macos-patcher/issues/20)) |
| **v1.6.4f1** (`1097.158a`) | 26.x | **DXMT** + MSync | D3DMetal can render a black 3D world; DXMT fixes it ([#18](https://github.com/alien-agent/cs2-macos-patcher/issues/18)) |
| **v1.6.0f1** | 26.x | D3DMetal + MSync | Confirmed working ([#5](https://github.com/alien-agent/cs2-macos-patcher/issues/5), [#6](https://github.com/alien-agent/cs2-macos-patcher/pull/6)) |
| **v1.5.10** | 26.x | D3DMetal + MSync | Confirmed working ([#3](https://github.com/alien-agent/cs2-macos-patcher/issues/3)) |
| **v1.5.8f1** | 26 | D3DMetal + MSync | Initial baseline, Apple Silicon M3 Pro to M5 Max ([#1](https://github.com/alien-agent/cs2-macos-patcher/issues/1)) |

All five DLLs patch cleanly through `v1.7.0f1` (`Backtrace.Unity.dll` 1, `Colossal.IO.dll` 3, `Colossal.IO.AssetDatabase.dll` 1, `Game.dll` 5, `PDX.SDK.dll` 33).

---

## Black 3D world on v1.6.4f1

On `v1.6.4f1`, some setups load the game with a working UI while the entire 3D map (terrain, roads, buildings) stays black. A fresh bottle, clean user folder, launch flags, and lower graphics settings did not help ([#18](https://github.com/alien-agent/cs2-macos-patcher/issues/18)).

**Fix:** in CrossOver bottle settings, change:

- **Graphics:** **DXMT** instead of D3DMetal
- **Synchronization:** **MSync**

No re-patch is needed. If D3DMetal renders the world normally on your version (including `v1.7.0f1`), you don't need to switch.

---

## Launcher error: exit code null

Starting with CrossOver 26.2, Wine resolves executables differently and the Paradox Launcher can no longer start `Cities2.exe`. Launches fail immediately with *"The game appears to have crashed or terminated unexpectedly (exit code null)"* (`spawn Cities2.exe ENOENT` in the launcher log), even when the game is patched properly ([#10](https://github.com/alien-agent/cs2-macos-patcher/pull/10)).

**Fix:** `patch.py` handles this automatically by adding the game directory to the bottle's user `PATH` (`HKCU\Environment`). After patching, **fully quit Steam inside the bottle and start it again** so the launcher picks up the updated environment.

---

## Paradox Launcher won't open

Paradox Launcher `v2.2026.8+` needs Chromium's software renderer (SwiftShader) under Wine. Normally `patch.py` writes the required flags into Steam's `localconfig.vdf` inside the bottle automatically.

If the game is installed in a **secondary Steam library** outside the bottle's `drive_c`, `patch.py` cannot locate Steam's config automatically ([#19](https://github.com/alien-agent/cs2-macos-patcher/issues/19)).

**Fix:** set Launch Options manually in **Steam → Cities: Skylines II → Properties**:

```text
%command% --use-angle=swiftshader --enable-unsafe-swiftshader
```

---

## Desktop crashes with MetalFX and DLSS

**DLSS (powered by MetalFX)** in CrossOver 26 gives a large FPS boost (requires DLSS enabled in-game too), but on some setups (high resolution, large cities, or heavy asset mods) D3DMetal crashes to desktop after a few minutes without an error dialog, and Steam writes an `assert_cities2.exe_*.dmp` dump ([#16](https://github.com/alien-agent/cs2-macos-patcher/pull/16)).

**Fix:** turn **DLSS (powered by MetalFX)** **Off** in CrossOver bottle settings and switch in-game Dynamic resolution to **FSR Quality**. A long session without new `.dmp` files confirms it.

**High Resolution Mode note:** keeping High Resolution Mode **On** makes the UI sharp on Retina displays, but also lets CS2 render at native resolution (~5K/6K on external displays), which hurts FPS and makes MetalFX crashes more likely. Only keep it **On** if you cap the in-game **Resolution** to 1080p or 1440p; otherwise turn it **Off** on high-DPI monitors.

---

## Deleted mods reappear

Older releases of this patcher (and upstream patchers carrying FIX 6) broke recursive deletion in `PDX.SDK.dll`, leaving deleted mods, old versions, and `.downloading` folders on disk ([#15](https://github.com/alien-agent/cs2-macos-patcher/pull/15)).

**Fix:** update the patcher and run `./patch.py` → **Re-Patch**. The rebuilt `PDX.SDK.dll` no longer carries FIX 6.

- **Pre-manifest installs** (no `.cs2patch.json` next to the DLLs): **Re-Patch** still fixes the deletion bug in place and keeps your backups. To refresh all other fixes too, choose **Restore original files**, then **Patch**.
- **Locked files:** if another process holds a mod file open, the SDK may silently leave that file and its folder behind. Close whatever holds the file and delete the mod again.

---

## Game not found automatically

Pass the `Managed` folder path directly:

```bash
./patch.py "/path/to/Cities2_Data/Managed"
```

Typical location inside a CrossOver bottle:

```text
~/Library/Application Support/CrossOver/Bottles/<bottle-name>/drive_c/
  Program Files (x86)/.../Cities2_Data/Managed
```

---

## Manual DLL restore

The easiest way is `./patch.py` → **Restore original files**. Because the `.bak` files are plain copies, you can also restore them by hand:

```bash
cd "<path-to>/Cities2_Data/Managed"
cp Backtrace.Unity.dll.bak Backtrace.Unity.dll
cp Colossal.IO.dll.bak Colossal.IO.dll
cp Colossal.IO.AssetDatabase.dll.bak Colossal.IO.AssetDatabase.dll
cp Game.dll.bak Game.dll
cp PDX.SDK.dll.bak PDX.SDK.dll
```
