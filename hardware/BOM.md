# Preliminary Bill of Materials

追加部材候補は[9K接続設計](nano9k-design.md)に記載。40pin/8pin FPC、9channelレベル変換、1.8V電源、起動回路が必要。型番・値は未確定。

2026-09-05: See the [Japanese circuit/procurement update](rev0-circuit-plan.md) ([English](rev0-circuit-plan.en.md)). It supersedes the older VGA connector TBD below: CviLux CD0515S21G0-C is primary, HARTING 09561525612 remains an alternate. Store purchases are reported complete but individual items remain to be reconciled.

This is a planning BOM, not a purchasing BOM. `TBD` means the part/value must be derived and reviewed before ordering.

| Block | Ref/descriptive item | Qty | Candidate / requirement | Status |
|---|---:|---:|---|---|
| Input | Sony AV MULTI connector kit | 1 | Retro Access PS2 Connector Kit | Selected for Rev.0; compatibility/wiring verification required |
| Input | Loose AV MULTI male plug | 2–3 suggested | Retro Access PS1–PS3 male plug | Optional spare/future adapter; purchase quantity not fixed |
| Input | Fine insulated hookup wire | TBD | Suitable gauge/insulation for contacts 3/6/7 | Gauge and strain relief TBD |
| Input | Harness/main-board connector | TBD | Polarized, mechanically secure | Pin count/current/ground allocation TBD |
| Input | Video termination resistors | TBD | 1%, bandwidth-appropriate | Values/topology TBD after source/ADC analysis |
| Input | AC-coupling capacitors | TBD | Low-impedance video path | Values/package/dielectric TBD |
| Input | ESD/transient protection | TBD | Low-capacitance video-capable devices | MPN and placement TBD |
| ADC | Video ADC | 1 | **TVP7002PZP**, 100-pin HTQFP PowerPAD | Selected |
| ADC | TVP7002 spare | 1 optional | TVP7002PZP | Procurement decision TBD |
| ADC | PLL/filter/reference passives | TBD | Per TI data sheet/reference design | Do not assign values yet |
| ADC | Decoupling capacitors | TBD | Per-pin/domain network per TI guidance | Values/count/layout TBD |
| ADC | I2C pull-ups | 2 | Value depends on bus voltage/capacitance/speed | Value TBD |
| ADC | Reset/power-down bias/control | TBD | Safe power-up state | Circuit/value TBD |
| Clock | Reference oscillator | 1 | Frequency/level/jitter per final clock plan | Entire selection TBD |
| Power | 3.3 V regulator(s) | TBD | Current/noise/thermal margin required | Topology and MPN TBD |
| Power | 1.9 V regulator(s) | TBD | TVP7002 domains; noise/current requirements | Topology and MPN TBD |
| Power | Input protection/filtering | TBD | Reverse/overcurrent/transient approach | Input source and MPNs TBD |
| FPGA | FPGA module | 1 | Sipeed Tang Nano 9K, GW1NR-9 family | Selected; exact board revision to record |
| FPGA | Female headers/sockets | 2 sets | Match exact Tang Nano 9K headers | Pin count, height, MPN TBD |
| FPGA | Configuration/debug header | TBD | Only if module access is insufficient | TBD |
| Output | DE-15/VGA female connector | 1 | PCB-mount orientation/mechanics TBD | MPN TBD |
| Output | RGB565 DAC resistor network | TBD | 1%; calculated for load and FPGA drive | **All values TBD** |
| Output | RGB output buffer | 0 or TBD | Fit option if electrical analysis requires it | Decision TBD |
| Output | HSYNC/VSYNC interface parts | TBD | Must meet monitor/interface voltage needs | Circuit and values TBD |
| Debug | Test points | TBD | Analog, clocks, sync, I2C, reset, all rails, GND | Footprint/count TBD |
| Mechanical | Mounting hardware | TBD | Board dimensions/enclosure not selected | TBD |

## Before this becomes an orderable BOM

- Add manufacturer part number, supplier SKU, lifecycle, tolerance, voltage/power rating, package, and approved alternatives for every line.
- Calculate rail currents and thermal margin.
- Validate availability of TVP7002PZP from reputable supply channels.
- Confirm assembly capability for the exposed PowerPAD package.
- Verify every connector orientation against mechanical drawings and physical samples.
- Attach calculations/references to every analog-path and DAC value.
