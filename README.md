# ChipSkills

**Teach your AI coding agent embedded development — in one click.**

[中文说明](README.zh-CN.md)

Your AI agent writes great web code, then hallucinates register names, forgets
`volatile`, blocks inside an ISR, and configures a timer that could never
produce your PWM frequency. ChipSkills fixes that: 18 battle-tested skills
that give Claude Code / Kilo / Codex real embedded know-how — STM32, ESP32-S3,
TI MSPM0, K230, OpenMV, FreeRTOS, Keil, IAR, CCS, PlatformIO, RT-Thread,
embedded Linux and more.

## Install (30 seconds)

No dependencies. Python 3.9+ only.

**Desktop installer** — pick your chip pack, click Install:

```bash
python installer.py
```

**Or from the terminal:**

```bash
python installer.py list                              # see packs & skills
python installer.py install --preset stm32 --target claude
python installer.py install --preset esp32 --target codex
python installer.py install --skills stm32,keil,freertos --dest ~/.claude/skills
python installer.py uninstall --target claude         # clean removal
```

Existing skill folders are **backed up automatically** before replacement, and
uninstall only removes what ChipSkills installed. Add `--dry-run` to preview.

Then restart your agent and just describe your board:

> "STM32F407, TIM3 CH1 PWM at 20 kHz for a motor driver, HAL, show the CubeMX settings and code."

## Skill packs

| Pack | For | Includes |
|---|---|---|
| `stm32` | STM32 + Keil/IAR | stm32, keil, iar, freertos, c-pro, embedded-systems, cmake-build |
| `esp32` | ESP32-S3 + PlatformIO | esp32s3, platformio, freertos, c-pro, edge-ai |
| `ti` | TI MSPM0 + CCS | ccs, stm32, freertos, c-pro, embedded-testing |
| `vision` | K230 / OpenMV | k230, openmv, edge-ai, c-pro |
| `linux` | Embedded Linux | embedded-linux, linux-driver, c-pro, cmake-build, embedded-testing |
| `arduino` | Arduino | arduino, c-pro, embedded-systems |
| `all` | Everything | all 18 skills |

## All 18 skills

| Skill | What it knows |
|---|---|
| `arduino` | Use for Arduino-framework development across AVR, ESP32, and ARM (STM32duino) boards: sketch and library setup, arduino-cli builds, and combining Arduino APIs with direct register-level control for timing-critical work. |
| `c-pro` | Use when writing or reviewing C code where memory ownership, pointers, and resource constraints matter: embedded firmware, systems programming, kernel modules, and performance-critical code. |
| `ccs` | Use for TI Code Composer Studio (CCS) development and debugging, especially MSPM0G3507 (ARM Cortex-M0+): project setup, headless builds, DriverLib peripheral code, and build-log analysis. |
| `cmake-build` | Use for CMake cross-compilation and embedded builds: toolchain files, STM32/ESP-IDF project structure, linker scripts, diagnosing build and link errors, and clangd/IDE integration. |
| `edge-ai` | Use for edge AI deployment on microcontrollers and vision boards: model conversion and int8 quantization, TFLite Micro/ONNX, and on-device inference on OpenMV, K230, and ESP32-S3. |
| `embedded-linux` | Use for embedded Linux system configuration, boot chain (BootROM/U-Boot/kernel/rootfs), BuildRoot/Yocto image building, process and systemd service management, shell debugging, and board bring-up troubleshooting. |
| `embedded-systems` | Use for microcontroller firmware and embedded design in general: RTOS, HAL, interrupts, memory-constrained programming, device drivers, and power management across STM32, ESP32, nRF, AVR, and RISC-V. |
| `embedded-testing` | Use for embedded testing strategy and implementation: Unity/CMock unit tests, HAL abstraction and mocking, hardware-in-the-loop benches with pytest + serial, static analysis, and CI. |
| `esp32s3` | Use for ESP32-S3 firmware with ESP-IDF and FreeRTOS (usually built via PlatformIO): dual-core task design, GPIO/IO MUX, GDMA, low power, security engines, LCD/USB/MCPWM/camera, interrupts, PIE SIMD, and ULP. |
| `freertos` | Use for FreeRTOS real-time system design and debugging on STM32 and ESP-IDF: task scheduling, queues/semaphores/task notifications, heap management, ISR safety, and stack-overflow diagnosis. |
| `iar` | Use for IAR Embedded Workbench development and debugging: project/workspace configuration, ICC compiler and ILINK linker settings, .icf linker files, C-SPY debugging, flash download, and IarBuild command-line builds for ARM/MSP430/8051 targets. |
| `k230` | Use for Canaan K230 vision-controller development: CanMV MicroPython, camera/display bring-up, kmodel conversion with nncase, KPU/NPU inference, and hybrid traditional-CV + neural-network object recognition pipelines. |
| `keil` | Use for Keil µVision5 (MDK-ARM) embedded development and debugging, mainly STM32/Cortex-M: command-line builds with UV4.exe, build.log analysis, project configuration checks, and STM32 code review. |
| `linux-driver` | Use for Linux kernel driver development: character devices, device tree, platform/I2C/SPI subsystems, interrupt handling, concurrency safety, and debugging probe and oops problems. |
| `openmv` | Use for OpenMV embedded vision development: MicroPython camera scripts, traditional CV (color/shape/texture), FOMO object detection with Edge Impulse, and TFLite Micro model deployment on OpenMV H7 boards. |
| `platformio` | Use for PlatformIO + ESP-IDF embedded development in VS Code: platformio.ini and sdkconfig configuration, project structure, build/flash/monitor workflows, and ESP32-family debugging. |
| `rt-thread` | Use for RT-Thread RTOS and RT-Thread Studio development: BSPs, Kconfig/package configuration, SCons builds, kernel APIs, device drivers, and STM32/ESP32-S3/ESP-WROOM-32D targets. |
| `stm32` | Use for STM32 peripheral configuration and application development (e.g. F103C8T6, F407VET6; HAL/LL/CMSIS, CubeMX + DAPLink), including clock tree, GPIO/EXTI, UART, timers, ADC+DMA, SPI/I2C, and HardFault/reset debugging. |

> Every skill ships in English (`SKILL.md`) with the Chinese original alongside
> (`SKILL.zh-CN.md`) — install once, read in whichever language you prefer.

## Why not just paste a prompt?

Because embedded mistakes are silent: wrong clock tree, DMA buffer in the wrong
memory region, priority inversion that only shows up on the bench. These skills
encode checklists and constraints an agent applies *every* time — peripheral
configuration order, ISR rules, RTOS stack sizing, toolchain quirks — not a
one-off prompt you have to remember.

## Also in this repo

This repository grew out of the earlier *AI Agent Skills Toolkit* layout, kept
for existing links: [`embedded/`](embedded/) (including Hi3861/OpenHarmony),
[`code-quality/`](code-quality/), [`data-science/`](data-science/) and
[`workflow/`](workflow/). New work lands in [`skills/`](skills/) above.

## Roadmap

- [x] English translation of all skill bodies (Chinese originals kept alongside)
- [ ] More chips: RP2040, GD32, CH32, nRF52, Zephyr
- [ ] Project templates per pack (CubeMX / ESP-IDF / PlatformIO starters)
- [ ] One-file Windows/macOS installer builds (no Python needed)
- [ ] MCP companions: serial monitor, build/flash runners

## Contributing

New chip, toolchain, or a hard-won debugging checklist? Add a folder under
`skills/` with a `SKILL.md` (YAML frontmatter: `name`, `description`), register
it in `catalog.json`, and open a PR. Run `python -m unittest discover -s tests`
before submitting.

## License

MIT © tian
