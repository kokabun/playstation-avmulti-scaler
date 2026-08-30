# Architecture

## System overview

```text
Sony AV MULTI source
        |
        v
Rev.0 connector/wiring
(Retro Access PS2 Connector Kit;
 pins 3/6/7 wired directly where required)
        |
        v
Input protection / coupling / termination / sync routing
        |
        v
TVP7002PZP video ADC
  - analog RGB initially
  - RGB or YPbPr in later revisions
  - I2C configuration
  - sampled RGB + timing to FPGA
        |
        v
Socketed Tang Nano 9K (GW1NR-9 family)
  - capture and timing normalization
  - RGB888 internal datapath
  - 240p Line2x
  - 480i Bob
        |
        v
Rev.0 RGB565 resistor DAC + HSYNC/VSYNC
        |
        v
VGA DE-15 output
```

## Design boundaries

### AV MULTI input

Rev.0 uses a readily available connector kit to reduce mechanical risk. The Retro Access PS2 kit documentation instructs builders to remove connector pins 3, 6, and 7 before soldering its PCB. This project may still need signals on those positions, so Rev.0 preserves them by routing the required contacts separately with fine insulated wire. The exact signal-to-pin table must be verified against authoritative console/service documentation and continuity measurements before schematic capture.

The architecture must not assume that every PlayStation generation presents the same electrical video format merely because the physical connector is related. Mode selection, console configuration, RGB switching behavior, sync type, and YPbPr support require per-console verification.

### Analog front end and TVP7002

The TVP7002 is a triple video/graphics ADC supporting RGB and YPbPr, AC- or DC-coupled input, clamp functions, sync-on-green/luma extraction, discrete sync processing, a programmable sampling PLL, and I2C control. Its PZP package is a 100-pin PowerPAD HTQFP.

The following are architecture requirements, not yet circuit values:

- Correct source termination and input amplitude for each supported source mode
- ESD/transient protection chosen for video bandwidth and console safety
- Coupling/clamp network derived from the TVP7002 data sheet and a proven reference design
- Separate treatment of analog, PLL, core, and I/O supply domains as required by TI
- Short, impedance-aware analog paths and careful return-current control
- Accessible test points for analog inputs, sync, sampling clock, digital timing, I2C, reset, and power rails

### Digital capture interface

The intended internal precision is 8 bits per color channel (RGB888). The exact TVP7002 output format, bus width, clock edge, sync signals, and FPGA pin assignment remain open until all of the following are checked together:

1. TVP7002 output-mode and timing requirements
2. Tang Nano 9K bank voltages and available I/O
3. Board-header pin accessibility and reserved onboard functions
4. Place-and-route timing margin at the selected sampling clocks

No GPIO mapping is approved merely because it is convenient on the header.

### Processing pipeline

#### 240p Line2x

The initial Line2x mode repeats each captured active line once and produces a progressive output with doubled line rate. Implementation must preserve field interpretation for 240p-like signals and must not automatically treat every alternating sync pattern as interlaced video.

Open decisions include sampling geometry, active-window detection, horizontal resampling policy, output timing standard, line-buffer implementation, and handling of nonstandard console timing.

#### 480i Bob

The initial low-latency deinterlacing mode converts each field to a frame by vertically expanding the available field lines. The simplest implementation duplicates/interpolates lines with field-aware vertical phase. Exact cadence, field detection, interpolation method, and output timing remain TODOs.

### Rev.0 VGA output

Rev.0 reduces FPGA RGB888 to RGB565 at the output boundary and uses a resistor DAC to drive the VGA color channels. The resistor network, source impedance, FPGA drive configuration, connector loading, sync voltage/interface circuit, and required buffering must be calculated and simulated before the schematic is frozen. No resistor values are selected in this planning revision.

## Clock and reset strategy

The TVP7002 requires its clocking and PLL support network to follow TI guidance. Whether Rev.0 uses a dedicated oscillator, another reference source, or a particular frequency is intentionally unresolved. FPGA clock-domain boundaries between ADC sampling, processing, and output timing must be documented before RTL implementation.

Reset sequencing and I2C initialization must leave the ADC and FPGA outputs in safe states during power-up, reconfiguration, signal loss, and unsupported input modes.

## Future architecture

```text
AV MULTI 12-pin plug
        |
small adapter PCB (mechanical transition, protection as appropriate)
        |
short FFC
        |
main PCB: input selection -> TVP7002 -> FPGA -> RGB888 video DAC
```

The FFC pinout should interleave grounds around sensitive signals where practical and must be based on signal-integrity and connector constraints, not simply pin-number order.

