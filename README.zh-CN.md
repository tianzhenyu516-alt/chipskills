# ChipSkills（中文说明）

**一键让你的 AI 编程助手学会嵌入式开发。**

[English](README.md)

AI 写网页代码很溜，一碰嵌入式就开始胡编寄存器名、忘记 `volatile`、在中断里阻塞、
配出一个根本产生不了目标频率的定时器。ChipSkills 用 18 个实战打磨过的 Skill 解决
这个问题，让 Claude Code / Kilo / Codex 真正懂 STM32、ESP32-S3、TI MSPM0、K230、
OpenMV、FreeRTOS、Keil、IAR、CCS、PlatformIO、RT-Thread、嵌入式 Linux。

## 安装（30 秒）

零依赖，只需要 Python 3.9+。

**桌面安装器**——选芯片包，点安装：

```bash
python installer.py
```

**或者命令行：**

```bash
python installer.py list                              # 查看技能包和技能
python installer.py install --preset stm32 --target claude
python installer.py install --preset esp32 --target codex
python installer.py uninstall --target claude         # 干净卸载
```

已有同名 Skill 文件夹会**自动备份**再替换；卸载只删 ChipSkills 装的东西。
加 `--dry-run` 可以先预览不执行。

装完重启你的 AI 助手，直接描述板子和任务即可，例如：

> 「STM32F407，TIM3 CH1 输出 20kHz PWM 驱动电机，HAL 库，给出 CubeMX 配置和代码。」

## 技能包

| 技能包 | 适用 | 包含 |
|---|---|---|
| `stm32` | STM32 + Keil/IAR | stm32、keil、iar、freertos、c-pro、embedded-systems、cmake-build |
| `esp32` | ESP32-S3 + PlatformIO | esp32s3、platformio、freertos、c-pro、edge-ai |
| `ti` | TI MSPM0 + CCS | ccs、stm32、freertos、c-pro、embedded-testing |
| `vision` | K230 / OpenMV | k230、openmv、edge-ai、c-pro |
| `linux` | 嵌入式 Linux | embedded-linux、linux-driver、c-pro、cmake-build、embedded-testing |
| `arduino` | Arduino | arduino、c-pro、embedded-systems |
| `all` | 全部 | 18 个技能全装 |

18 个技能的完整清单见 [英文 README](README.md#all-18-skills)。

## 路线图

- [ ] 技能正文英文翻译
- [ ] 更多芯片：RP2040、GD32、CH32、nRF52、Zephyr
- [ ] 每个技能包配工程模板（CubeMX / ESP-IDF / PlatformIO 起步工程）
- [ ] Windows/macOS 单文件安装包（免 Python）
- [ ] MCP 配套：串口监视、编译/烧录

## 参与贡献

新芯片、新工具链、或者踩坑踩出来的调试清单，都欢迎 PR：在 `skills/` 下新建文件夹
放 `SKILL.md`（YAML 头：`name`、`description`），在 `catalog.json` 里登记，
提交前跑 `python -m unittest discover -s tests`。

## 许可证

MIT © tian
