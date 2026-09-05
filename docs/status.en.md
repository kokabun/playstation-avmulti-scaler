# Development Status and Resumption Guide

[日本語](status.md)

Last updated: 2026-09-05

Latest: [9K interface](../hardware/nano9k-design.en.md), KiCad and CSV verified for 48 unique GPIO and netlist agreement. LED tap and nine translated channels are required. RGB565 RTL added. Next: ADC, start-up, translation and DAC circuits; resolve the 26 isolated-label ERC warnings through real connections.

Active branch: `design/fpga-rev0`. A line-replay primitive and tests now exist; the older not-started RTL entry below is superseded. Resume from [FPGA preflight](fpga-preflight.en.md) and [circuit plan](../hardware/rev0-circuit-plan.en.md). Resolve the 48-GPIO requirement next. Akihabara purchases are reported complete; individual MPNs and quantities remain unverified. Full video processing, KiCad schematics and PCB remain unfinished.

This file is the handoff record for resuming development after changing the macOS workstation or losing the ChatGPT app session.

## Current position

- Repository: `playstation-avmulti-scaler`; default branch: `main`
- Phase: Rev.0 requirements, primary-source collection, and purchase candidates
- Not started: KiCad schematic, PCB layout, FPGA RTL, control firmware, and hardware bring-up
- Japanese documents are authoritative; English translations use `.en.md`
- Commits follow Conventional Commits 1.0.0
- Git author is `kokabun` with the GitHub-provided `noreply` address

## Frozen Rev.0 direction

- PS1/PS2/PS3 AV MULTI input, with PS1 RGB as the first bring-up target
- Retro Access PS2 Connector Kit; contacts 3/6/7 are taken out with fine wire as required
- TVP7002PZP, socketed Tang Nano 9K, internal RGB888, 240p Line2x, and 480i Bob
- RGB565 resistor DAC plus HSYNC/VSYNC to an HD-15 VGA output
- Primary VGA connector candidate: CviLux `CD0515S21G0-C`, subject to physical and data-sheet footprint verification after purchase
- Mouser HARTING `09561525612` remains the alternate VGA connector

## Do not freeze without evidence

TVP7002 analog values, power devices and rails, oscillator, FPGA pin assignments, RGB565 DAC values, sync circuits, module sockets, complete AV MULTI pin behavior, PS2/PS3 RGB/YPbPr switching, and the overall project license remain open.

## Immediate next tasks

1. Cross-check the TVP7002 data sheet and layout guide with the published OSSC design, recording what is referenced and what is original.
2. Create schematic sheets for power, clock, analog RGB, sync, I2C, and RGB888.
3. Verify the physical Tang Nano 9K and official schematic, then create the pin-assignment table.
4. Build and double-check a CviLux-specific KiCad footprint from the purchased part and data sheet.
5. Freeze the power budget, DAC calculation, test points, and bring-up procedure before PCB layout.

## Resume on another Mac

```sh
git clone https://github.com/kokabun/playstation-avmulti-scaler.git
cd playstation-avmulti-scaler
git config user.name kokabun
git config user.email "<noreply address shown in GitHub Settings>"
git status
```

Read `README.md`, `AGENTS.md`, `docs/status.md`, `docs/rev0-plan.md`, and `hardware/BOM.md` first. Ask an AI agent to read `AGENTS.md` and `docs/status.md`, continue from the immediate next tasks without guessing open specifications, keep Japanese authoritative, and update both the translation and status after changes.

Update this file whenever a design decision, purchase, measurement, implementation result, or blocker changes. Never record credentials, order numbers, addresses, or private email addresses.
