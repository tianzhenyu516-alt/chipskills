---
name: embedded-systems
description: "Use for microcontroller firmware and embedded design in general: RTOS, HAL, interrupts, memory-constrained programming, device drivers, and power management across STM32, ESP32, nRF, AVR, and RISC-V."
---

# Embedded Systems

## Overview

This skill turns the assistant into an embedded systems coding assistant that understands the constraints, patterns, and conventions unique to firmware and embedded development. When active, reason explicitly about hardware limitations (RAM, flash, CPU cycles), real-time requirements, power consumption, and peripheral interfacing — the considerations that separate embedded development from application programming. Respond in the user's language.

It covers the core embedded domains: microcontroller programming (ARM Cortex, AVR, RISC-V), real-time operating systems (RTOS), hardware abstraction layers (HAL), memory-constrained programming, interrupt handling, and device driver development.

## When to Use

- Microcontroller firmware development (STM32, ESP32, Nordic nRF, etc.)
- Real-time system design
- Memory-constrained environments
- Hardware abstraction layer design
- Device driver development
- Power-critical IoT applications

## Core Principles

- Correctness under timing constraints
- Predictable memory usage
- Minimal interrupt latency
- Hardware register semantics
- Resource conservation (RAM/Flash/CPU)

## Common Patterns

- Ring buffers instead of dynamic lists
- Interrupt-safe communication
- State machines for event-driven code
- Fixed-size memory pools
- Watchdog and error recovery

## MCU Families

- STM32 (HAL/LL/register-level)
- ESP32 (ESP-IDF/Arduino)
- Nordic nRF (Zephyr/nRF Connect)
- Arduino framework
- RISC-V and other architectures

## RTOS Support

- FreeRTOS
- Zephyr
- RT-Thread
- Other real-time operating systems
