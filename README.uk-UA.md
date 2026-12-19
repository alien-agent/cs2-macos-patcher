<div align="right">

[English](README.md) · **Українська** · [Español](README.es-ES.md) · [Русский](README.ru-RU.md)

</div>

# Cities: Skylines 2 — патчер для macOS / Wine

Усуває збої Wine та забезпечує роботу Paradox Mods у **Cities: Skylines 2** під CrossOver на macOS.

**Перевірено:** Гра `v1.5.8f1`–`v1.7.0f1` · CrossOver `26`–`26.3` · macOS `15`–`27` · Apple Silicon (`M3`–`M5`)

## Швидкий старт

Потрібен лише [Homebrew](https://brew.sh) (якщо `.NET` SDK 9+ немає або версія застаріла, патчер встановить його сам).

```bash
git clone https://github.com/alien-agent/cs2-macos-patcher && cd cs2-macos-patcher && ./patch.py
```

`patch.py` працює інтерактивно й спершу показує майбутні зміни. Сам знаходить гру в контейнерах CrossOver (зокрема в нестандартній теці), зберігає оригінальні DLL у `*.bak`, застосовує всі виправлення (запуск, ассети, меню паузи, прив'язування мереж, Paradox Mods) і лагодить Paradox Launcher.

| Ситуація | Що робити |
|---|---|
| **Після оновлення гри** | `./patch.py` → **Patch** *(повторний запуск безпечний)* |
| **Після оновлення патчера** | `./patch.py` → **Re-Patch** *(перебудує все начисто з `.bak`)* |
| **Скасувати всі зміни** | `./patch.py` → **Restore original files** |
| **Гру не знайдено автоматично** | `./patch.py "/path/to/Cities2_Data/Managed"` |

## Рекомендовані налаштування

### Контейнер CrossOver

| Налаштування | Значення | Примітка |
|---|---|---|
| **Graphics** | **D3DMetal** *(або Auto)* | Якщо на `v1.6.4f1` чорний світ, перемкніть на **DXMT** |
| **Synchronization** | **MSync** | Для CS2 працює краще за ESync |
| **DLSS (MetalFX)** | **On** *(Off, якщо вилітає)* | Увімкніть DLSS і в грі; вимкніть у разі вильотів на робочий стіл |
| **High Resolution Mode** | **On** *(з обмеженою розд. здатністю)* | Обмежте гру до 1080p/1440p або вимкніть на 5K/6K-дисплеях |
| **Windows version** | **Windows 10 / 11** | Старіші версії ламають .NET |
| **AVX** | **On** | Швидше під Rosetta (CrossOver 25+) |

> **macOS 26+ (Tahoe і новіші)** має найкращу підтримку Metal 4 і MetalFX. У Sequoia (15.x) частина можливостей Metal 4 недоступна.

### Графіка в грі

| Налаштування | Значення |
|---|---|
| **Display Mode** | **Fullscreen Windowed** *(швидше за Exclusive Fullscreen)* |
| **Resolution** | **1080p або 1440p** *(уникайте рідної Retina)* |
| **Dynamic resolution** | **DLSS Balanced** *(з MetalFX)* або **FSR Quality** |
| **Performance preference** | **Frame rate** |
| **VSync · Depth of Field · Motion Blur** | **Disabled** |

## Часті проблеми

- **Чорний 3D-світ на `v1.6.4f1`:** інтерфейс працює, мапа чорна → змініть Graphics на **DXMT** + **MSync** ([детальніше](docs/troubleshooting.md#black-3d-world-on-v164f1)).
- **Помилка лаунчера `exit code null` (CrossOver 26.2+):** патчер виправляє це сам → після патчу **повністю закрийте й перезапустіть Steam** у контейнері ([детальніше](docs/troubleshooting.md#launcher-error-exit-code-null)).
- **Лаунчер не відкривається (другорядна бібліотека Steam):** додайте параметри запуску Steam вручну: `%command% --use-angle=swiftshader --enable-unsafe-swiftshader` ([детальніше](docs/troubleshooting.md#paradox-launcher-wont-open)).
- **Раптові вильоти на робочий стіл (`assert_cities2.exe_*.dmp`):** вимкніть **DLSS (MetalFX)** у CrossOver ([детальніше](docs/troubleshooting.md#desktop-crashes-with-metalfx-and-dlss)).
- **Видалені моди повертаються (старі версії патчера):** оновіть патчер і запустіть **Re-Patch** ([детальніше](docs/troubleshooting.md#deleted-mods-reappear)).

## Документація

- **[Вирішення проблем і сумісність](docs/troubleshooting.md)** *(en)* — перевірені версії, докладні рішення, ручне відновлення
- **[Технічні подробиці](docs/technical.md)** *(en)* — помилки Wine, індекс IL-виправлень, відлагодження й перевірка

## Подяки

Спирається на роботу [alexqzd/cs2-crossover-patcher](https://github.com/alexqzd/cs2-crossover-patcher) (базові виправлення для CrossOver і Paradox Mods) та [icetear/cs2-net-snap-fix](https://github.com/icetear/cs2-net-snap-fix) (першопричина помилки прив'язування мереж у Rosetta/Burst SIMD). Дякую гравцям за знайдені рішення й тести нових версій ([#18](https://github.com/alien-agent/cs2-macos-patcher/issues/18), [#19](https://github.com/alien-agent/cs2-macos-patcher/issues/19), [#20](https://github.com/alien-agent/cs2-macos-patcher/issues/20)).
