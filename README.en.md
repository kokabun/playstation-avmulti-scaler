[日本語（正本）](README.md)

# PlayStation AV MULTI Scaler

An open hardware/FPGA project for digitizing Sony PlayStation AV MULTI video and producing a low-latency progressive output.

The first hardware revision is intentionally a bring-up platform: it prioritizes observable signals, replaceable modules, and rapid iteration over connector and enclosure polish.

## Rev.0 target

- Source: PS1/PS2/PS3 AV MULTI, with PS1 RGB as the first bring-up target
- Input assembly: Retro Access PS2 Connector Kit
  - Use the kit PCB for the signals it exposes
  - Bring pins 3, 6, and 7 out with fine insulated wire where required
- Video ADC: TI TVP7002PZP
- FPGA module: socketed Sipeed Tang Nano 9K (GW1NR-9 family)
- Internal video representation: RGB888
- Initial processing modes:
  - 240p to progressive Line2x
  - 480i to progressive Bob deinterlace
- Rev.0 output: VGA (DE-15) through an RGB565 resistor DAC, plus HSYNC/VSYNC
- Development priority: obtain a stable picture, then measure and refine

## Explicit non-goals for Rev.0

- A production-ready AV MULTI adapter or enclosure
- Final support for every PS1/PS2/PS3 video mode
- A high-performance RGB888 video DAC
- Finalized component values or FPGA pin assignments before reference designs and electrical constraints are verified

## Planned evolution

- Full 12-pin AV MULTI plug to a small adapter PCB
- Short FFC between the adapter and main PCB
- RGB888 video DAC output
- PS2/PS3 RGB and YPbPr input modes
- Cleaner mechanical design and protection suitable for repeated use

## Repository map

- `docs/architecture.md` — system boundaries, signal flow, and processing model
- `docs/rev0-plan.md` — staged Rev.0 design and bring-up plan
- `docs/references.md` — source URLs and what each source supports
- `hardware/BOM.md` — preliminary BOM with confidence and TODO status
- `hardware/README.md` — intended KiCad structure and schematic-sheet plan
- `firmware/README.md` — FPGA/bring-up work breakdown

## Project status

Planning and evidence gathering. No schematic values, PCB layout, or FPGA I/O map should be treated as final yet.

## Safety

AV MULTI connectors and console outputs can be damaged by incorrect wiring or contention. Verify connector orientation, signal identity, voltage levels, termination, and ground continuity before connecting a console. Use current-limited bench power for first board bring-up.
