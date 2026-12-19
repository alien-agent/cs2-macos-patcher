<div align="right">

[English](README.md) · [Українська](README.uk-UA.md) · [Español](README.es-ES.md) · **Русский**

</div>

# Cities: Skylines 2 — патчер для macOS / Wine

Запускает **Cities: Skylines 2** под CrossOver на macOS: чинит вылеты и включает Paradox Mods.

**Протестировано:** игра `v1.5.8f1`–`v1.7.0f1` · CrossOver `26`–`26.3` · macOS `15`–`27` · Apple Silicon (`M3`–`M5`)

## Быстрый старт

Нужен только [Homebrew](https://brew.sh) (если `.NET` SDK 9+ нет или стоит старый, патчер поставит его сам).

```bash
git clone https://github.com/alien-agent/cs2-macos-patcher && cd cs2-macos-patcher && ./patch.py
```

`patch.py` работает интерактивно и сначала показывает, что собирается поменять. Сам находит игру в бутылках CrossOver (включая нестандартную папку бутылок), сохраняет оригинальные DLL в `*.bak`, ставит все фиксы (запуск, ассеты, меню паузы, привязка дорог, Paradox Mods) и чинит лаунчер Paradox.

| Ситуация | Что делать |
|---|---|
| **После обновления игры** | `./patch.py` → **Patch** *(повторный запуск безопасен)* |
| **После обновления патчера** | `./patch.py` → **Re-Patch** *(пересоберёт всё начисто из `.bak`)* |
| **Откатить все изменения** | `./patch.py` → **Restore original files** |
| **Игра не нашлась сама** | `./patch.py "/path/to/Cities2_Data/Managed"` |

## Рекомендуемые настройки

### Бутылка CrossOver

| Настройка | Значение | Комментарий |
|---|---|---|
| **Graphics** | **D3DMetal** *(или Auto)* | Если на `v1.6.4f1` чёрный мир, переключите на **DXMT** |
| **Synchronization** | **MSync** | С CS2 работает лучше ESync |
| **DLSS (MetalFX)** | **Вкл.** *(Выкл. при вылетах)* | Включите DLSS и в игре; при вылетах на рабочий стол отключите |
| **High Resolution Mode** | **Вкл.** *(если ограничить разрешение)* | В игре поставьте 1080p/1440p, иначе на 5K/6K-экранах лучше выключить |
| **Windows version** | **Windows 10 / 11** | Старые версии ломают .NET |
| **AVX** | **Вкл.** | Быстрее под Rosetta (CrossOver 25+) |

> На **macOS 26+ (Tahoe и новее)** лучшая поддержка Metal 4 и MetalFX. На Sequoia (15.x) часть возможностей Metal 4 недоступна.

### Графика в игре

| Настройка | Значение |
|---|---|
| **Display Mode** | **Fullscreen Windowed** *(быстрее, чем Exclusive Fullscreen)* |
| **Resolution** | **1080p или 1440p** *(не родное Retina)* |
| **Dynamic resolution** | **DLSS Balanced** *(с MetalFX)* или **FSR Quality** |
| **Performance preference** | **Frame rate** |
| **VSync · Depth of Field · Motion Blur** | **Выкл.** |

## Частые проблемы

- **Чёрный 3D-мир на `v1.6.4f1`:** интерфейс работает, карта чёрная → смените Graphics на **DXMT** + **MSync** ([подробнее](docs/troubleshooting.md#black-3d-world-on-v164f1)).
- **Ошибка лаунчера `exit code null` (CrossOver 26.2+):** патчер чинит её сам → после патча **полностью закройте и перезапустите Steam** в бутылке ([подробнее](docs/troubleshooting.md#launcher-error-exit-code-null)).
- **Лаунчер не открывается (вторая библиотека Steam):** пропишите параметры запуска Steam вручную: `%command% --use-angle=swiftshader --enable-unsafe-swiftshader` ([подробнее](docs/troubleshooting.md#paradox-launcher-wont-open)).
- **Молчаливые вылеты на рабочий стол (`assert_cities2.exe_*.dmp`):** выключите **DLSS (MetalFX)** в настройках CrossOver ([подробнее](docs/troubleshooting.md#desktop-crashes-with-metalfx-and-dlss)).
- **Удалённые моды возвращаются (старые версии патчера):** обновитесь и запустите **Re-Patch** ([подробнее](docs/troubleshooting.md#deleted-mods-reappear)).

## Документация

- **[Решение проблем и совместимость](docs/troubleshooting.md)** *(en)* — проверенные версии, разбор проблем, ручной откат
- **[Технические детали](docs/technical.md)** *(en)* — баги Wine, список IL-фиксов, отладка и проверка

## Благодарности

Патчер основан на [alexqzd/cs2-crossover-patcher](https://github.com/alexqzd/cs2-crossover-patcher) (базовые фиксы для CrossOver и Paradox Mods) и [icetear/cs2-net-snap-fix](https://github.com/icetear/cs2-net-snap-fix) (причина бага привязки дорог в Rosetta/Burst SIMD). Спасибо игрокам за найденные обходы и тесты свежих версий ([#18](https://github.com/alien-agent/cs2-macos-patcher/issues/18), [#19](https://github.com/alien-agent/cs2-macos-patcher/issues/19), [#20](https://github.com/alien-agent/cs2-macos-patcher/issues/20)).
