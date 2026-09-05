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

## Planned purchases

Prices and stock can change and must be rechecked before ordering.

| Item | Planned quantity | Selection / use | Link |
|---|---:|---|---|
| Retro Access PS2 Connector Kit | 1 | Rev.0 AV MULTI input. Select the **75Ω Coaxial Pro** cable option for its approximately 9 mm strain-relief opening; cable is not included | [Product page](https://retro-access.com/product/connector-kit-ps2/) |
| Loose AV MULTI male plug | 2–3 | Spares and future all-12-pin adapter PCB prototypes | [Product page](https://retro-access.com/product/connector-male-ps/) |
| TVP7002PZP | 2 | One Rev.0 video ADC plus one assembly/failure spare; use the PZP 100-pin HTQFP PowerPAD variant | [Mouser](https://www.mouser.jp/ProductDetail/Texas-Instruments/TVP7002PZP?qs=0OHPnBYoB%2FlgaFLCNIkynQ%3D%3D) / [TI part page](https://www.ti.com/product/TVP7002/part-details/TVP7002PZP) |
| Sipeed Tang Nano 9K | 1 | Socketed FPGA module; verify the GW1NR-9 family and board revision when ordering | [Akizuki](https://akizukidenshi.com/catalog/g/g117448/) / [Official product documentation](https://wiki.sipeed.com/hardware/en/tang/Tang-Nano-9K/Nano-9K) |
| CviLux CD0515S21G0-C | 1 | Primary Rev.0 VGA-output candidate: female three-row 15-position HD-15, right-angle through-hole. Freeze the footprint only after checking the purchased part against its data sheet | [Marutsu](https://www.marutsu.co.jp/GoodsDetail.jsp?q=CviLux%20CD0515S21G0-C&salesGoodsCode=3165811&shopNo=3) |

Rev.0 also needs the following items, but they must not be ordered before their specifications are finalized:

- Tang Nano 9K female headers
- Thin 75-ohm coaxial cable for R/G/B/sync
- Fine insulated wire for AV MULTI contacts 3/6/7
- VGA connector footprint, after verifying the CviLux pin layout, mounting holes, and board-edge position; Mouser HARTING 09561525612 remains an alternative
- Termination, coupling and protection parts, LDOs, oscillator, decoupling, and RGB565 resistor-DAC parts

## Repository map

- `docs/architecture.md` — system boundaries, signal flow, and processing model
- `docs/rev0-plan.md` — staged Rev.0 design and bring-up plan
- `docs/references.md` — source URLs and what each source supports
- `hardware/BOM.md` — preliminary BOM with confidence and TODO status
- `hardware/README.md` — intended KiCad structure and schematic-sheet plan
- `firmware/README.md` — FPGA/bring-up work breakdown
- `docs/acknowledgements.en.md` — upstream credits, provenance, and licensing policy
- `docs/akihabara-shopping.en.md` — Rev.0 shopping checklist

## Project status

See the [9K-only interface draft](hardware/nano9k-design.en.md): 48 GPIO using headers, FPC and an LED tap; nine translated channels and board modifications are required. KiCad currently covers the module interface only. The RGB565 formatter passes all 65,536 codes. ADC, power, DAC and PCB remain unfinished.

2026-09-05: branch `design/fpga-rev0` adds [FPGA preflight](docs/fpga-preflight.en.md), a tested line-replay primitive, and a [circuit plan](hardware/rev0-circuit-plan.en.md). The 48-GPIO requirement exceeds the module header capacity. Full Line2x/Bob, KiCad schematics and PCB remain unfinished. The following paragraph records the initial planning state.

As of 2026-08-30, planning, source collection, and initial purchase candidates are documented. No schematic, PCB layout, or FPGA implementation has been created yet; component values, power rails, clocks, and FPGA I/O assignments remain open.

If the development machine or ChatGPT session changes, resume from [Development status and resumption guide](docs/status.en.md). It records frozen decisions, open issues, immediate next tasks, and repository setup instructions.

## Safety

AV MULTI connectors and console outputs can be damaged by incorrect wiring or contention. Verify connector orientation, signal identity, voltage levels, termination, and ground continuity before connecting a console. Use current-limited bench power for first board bring-up.
