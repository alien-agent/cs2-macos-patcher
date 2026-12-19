<div align="right">

[English](README.md) · [Українська](README.uk-UA.md) · **Español** · [Русский](README.ru-RU.md)

</div>

# Cities: Skylines 2 — Patcher para macOS / Wine

Corrige fallos de Wine y hace funcionar Paradox Mods en **Cities: Skylines 2** bajo CrossOver en macOS.

**Probado:** Juego `v1.5.8f1`–`v1.7.0f1` · CrossOver `26`–`26.3` · macOS `15`–`27` · Apple Silicon (`M3`–`M5`)

## Inicio rápido

Solo necesitas [Homebrew](https://brew.sh) (si falta `.NET` SDK 9+ o está desactualizado, el parche lo instala automáticamente).

```bash
git clone https://github.com/alien-agent/cs2-macos-patcher && cd cs2-macos-patcher && ./patch.py
```

`patch.py` es interactivo y muestra una vista previa antes de escribir nada. Encuentra el juego en tus botellas de CrossOver (incluidas carpetas personalizadas), guarda copias de seguridad en `*.bak`, aplica todas las correcciones (inicio, assets, menú de pausa, fijación de redes elevadas, Paradox Mods) y repara el Paradox Launcher.

| Situación | Qué hacer |
|---|---|
| **Tras actualizar el juego** | `./patch.py` → **Patch** *(siempre es seguro volver a ejecutarlo)* |
| **Tras actualizar el patcher** | `./patch.py` → **Re-Patch** *(reconstruye desde los `.bak` originales)* |
| **Deshacer los cambios** | `./patch.py` → **Restore original files** |
| **No se encuentra el juego** | `./patch.py "/path/to/Cities2_Data/Managed"` |

## Configuración recomendada

### Botella de CrossOver

| Ajuste | Recomendado | Nota |
|---|---|---|
| **Gráficos** | **D3DMetal** *(o Auto)* | Cambia a **DXMT** si el mundo 3D sale negro en `v1.6.4f1` |
| **Sincronización** | **MSync** | Funciona mejor que ESync en CS2 |
| **DLSS (MetalFX)** | **Activado** *(Desactívalo si falla)* | Activa DLSS también en el juego; desactívalo ante cierres inesperados |
| **Modo de Alta Resolución** | **Activado** *(con resolución limitada)* | Limita el juego a 1080p/1440p o desactívalo en pantallas 5K/6K |
| **Versión de Windows** | **Windows 10 / 11** | Versiones anteriores rompen .NET |
| **AVX** | **Activado** | Más rápido bajo Rosetta (CrossOver 25+) |

> **macOS 26+ (Tahoe y posteriores)** ofrece el mejor soporte para Metal 4 / MetalFX. En Sequoia (15.x) faltan algunas funciones de Metal 4.

### Gráficos dentro del juego

| Ajuste | Recomendado |
|---|---|
| **Modo de visualización** | **Pantalla completa en ventana** *(más rápido que exclusiva)* |
| **Resolución** | **1080p o 1440p** *(evita la resolución nativa Retina)* |
| **Resolución dinámica** | **DLSS Equilibrado** *(con MetalFX)* o **FSR Calidad** |
| **Preferencia de rendimiento** | **Tasa de fotogramas** |
| **VSync · Profundidad de campo · Desenfoque de movimiento** | **Desactivado** |

## Problemas frecuentes

- **Mundo 3D negro en `v1.6.4f1`:** la interfaz funciona, el mapa está negro → cambia Gráficos a **DXMT** + **MSync** ([detalles](docs/troubleshooting.md#black-3d-world-on-v164f1)).
- **Error `exit code null` del launcher (CrossOver 26.2+):** `patch.py` lo corrige → **cierra por completo y vuelve a abrir Steam** dentro de la botella tras parchear ([detalles](docs/troubleshooting.md#launcher-error-exit-code-null)).
- **El launcher no se abre (biblioteca secundaria de Steam):** añade manualmente en los parámetros de lanzamiento de Steam: `%command% --use-angle=swiftshader --enable-unsafe-swiftshader` ([detalles](docs/troubleshooting.md#paradox-launcher-wont-open)).
- **Cierres al escritorio sin error (`assert_cities2.exe_*.dmp`):** desactiva **DLSS (MetalFX)** en CrossOver ([detalles](docs/troubleshooting.md#desktop-crashes-with-metalfx-and-dlss)).
- **Los mods eliminados reaparecen (versiones antiguas):** actualiza el patcher y ejecuta **Re-Patch** ([detalles](docs/troubleshooting.md#deleted-mods-reappear)).

## Documentación

- **[Solución de problemas y compatibilidad](docs/troubleshooting.md)** *(en)* — versiones probadas, soluciones detalladas, restauración manual
- **[Referencia técnica](docs/technical.md)** *(en)* — fallos de Wine, índice de parches IL, depuración y verificación

## Créditos

Basado en [alexqzd/cs2-crossover-patcher](https://github.com/alexqzd/cs2-crossover-patcher) (correcciones originales para CrossOver y Paradox Mods) e [icetear/cs2-net-snap-fix](https://github.com/icetear/cs2-net-snap-fix) (causa raíz del error de fijación de redes en Rosetta/Burst SIMD). Gracias a los jugadores que compartieron soluciones y pruebas en nuevas versiones ([#18](https://github.com/alien-agent/cs2-macos-patcher/issues/18), [#19](https://github.com/alien-agent/cs2-macos-patcher/issues/19), [#20](https://github.com/alien-agent/cs2-macos-patcher/issues/20)).
