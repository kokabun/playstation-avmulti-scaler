# Rev.0 Plan

## Objective

Rev.0 is successful when a PS1 RGB source can be captured through TVP7002, processed by a socketed Tang Nano 9K, and displayed through VGA with stable 240p Line2x and 480i Bob modes. Image quality optimization and broad console compatibility follow basic bring-up.

## Confirmed project decisions

- Main ADC: TVP7002PZP
- FPGA development module: socketed Tang Nano 9K
- RGB888 internal processing
- 240p Line2x and 480i Bob as initial processing modes
- Rev.0 output: VGA using RGB565 resistor DAC
- Rev.0 connector approach: Retro Access PS2 Connector Kit, with required pins 3/6/7 brought out separately by fine wire
- Debug visibility is preferred over compactness
- Future adapter: all 12 contacts to a small adapter PCB, then a short FFC to the main PCB

## Unconfirmed items — do not infer values

- [ ] Authoritative AV MULTI pin table, viewed from both mating faces
- [ ] Signals actually required on contacts 3, 6, and 7 for each target console/mode
- [ ] PS1 RGB amplitude, source impedance, blanking/mode behavior, and sync format
- [ ] PS2/PS3 RGB and YPbPr mode-selection behavior and electrical levels
- [ ] TVP7002 analog input termination, protection, coupling, clamp, and sync networks
- [ ] TVP7002 I2C register sets for 240p-like and 480i sources
- [ ] Power-tree topology, regulator part numbers, current margin, filtering, and sequencing
- [ ] Reference oscillator frequency, tolerance, jitter, logic level, and part number
- [ ] TVP7002 PowerPAD land pattern, thermal vias, and assembly process
- [ ] Tang Nano 9K header footprints, board outline, keepouts, insertion orientation, and mating header part numbers
- [ ] FPGA bank voltage compatibility and complete GPIO/pin assignment
- [ ] RGB565 resistor-DAC values, topology, FPGA drive strength, bandwidth, and need for output buffers
- [ ] VGA HSYNC/VSYNC output circuit and voltage levels
- [ ] Output raster/timing for Line2x and Bob modes
- [ ] Line-buffer resource choice and clock-domain-crossing design
- [ ] Mechanical dimensions and mounting holes

## Schematic sheet proposal

1. `00_block` — hierarchy and project notes
2. `01_power` — input power, regulators, filtering, sequencing, test points
3. `02_avmulti_input` — connector harness, protection, termination/coupling, sync routing
4. `03_tvp7002` — ADC, PowerPAD, reference/PLL components, decoupling, I2C/reset
5. `04_fpga_module` — Tang Nano 9K sockets, ADC bus, clocks, control, debug
6. `05_vga_output` — RGB565 DAC, sync interface, DE-15, protection
7. `06_debug` — optional headers and measurement points

## Staged implementation

### Stage 1: evidence and interfaces

- Freeze a verified AV MULTI pin/orientation table with cited sources and continuity-test notes
- Extract every TVP7002 supply, reference, clamp, PLL, sync, and decoupling requirement from the TI data sheet
- Review the TI PCB Layout Guidelines
- Locate and review at least one proven open schematic using TVP7002; record license and revision
- Freeze Tang Nano 9K header geometry and usable I/O list from official design files
- Write interface tables: analog input, ADC-to-FPGA, control, power, and VGA

Exit criterion: every schematic net has a known electrical purpose; open component choices remain marked TODO.

### Stage 2: calculations and part selection

- Calculate supply current budgets with startup and worst-case margin
- Choose regulators based on voltage, current, noise, transient response, thermal rise, availability, and layout guidance
- Calculate analog termination/coupling and sync thresholds
- Select clock source from the ADC requirements and sampling plan
- Calculate/simulate the VGA DAC into the intended 75-ohm load
- Select connectors, test points, protection devices, passives, and exact orderable MPNs

Exit criterion: reviewed schematic and BOM with no placeholder values in build-critical paths.

### Stage 3: PCB design

- Place analog input and TVP7002 first
- Place regulator/decoupling networks per current loops and reference guidance
- Validate PowerPAD and thermal-via construction with the selected fabricator
- Route clocks and parallel data with timing/return paths in mind
- Keep the Tang Nano module removable and accessible
- Keep all first-bring-up test points probeable
- Run ERC/DRC and independent pin-orientation review

Exit criterion: manufacturing package passes checklist and visual review.

### Stage 4: FPGA minimum viable pipeline

- Establish deterministic ADC capture and a test-pattern path
- Add timing measurement and signal-loss diagnostics
- Display a pass-through/cropped test image before implementing scaling
- Implement 240p Line2x
- Implement field-aware 480i Bob
- Add controlled RGB888-to-RGB565 truncation/dithering decision

Exit criterion: simulation coverage for timing generators and line/field handling; hardware image is stable.

### Stage 5: bring-up

1. Inspect assembly and verify resistance-to-ground on each rail
2. Power from a current-limited bench supply without a console or FPGA module as appropriate
3. Verify every rail, reset, and reference clock
4. Verify I2C access and TVP7002 identity/register readback behavior
5. Use a known test signal before connecting valuable consoles where practical
6. Verify ADC clock/sync/data with test equipment
7. Install/program FPGA and use internal test pattern to validate VGA output
8. Connect PS1 through a continuity-verified harness
9. Capture measurements and update the design log before modifications

## Required test access

- R, G, B analog nodes at connector side and ADC side
- Selected sync input and processed HS/VS outputs
- TVP7002 data clock
- I2C SDA/SCL
- ADC reset/power-down control
- Each supply rail and multiple low-inductance grounds
- VGA R/G/B and HS/VS near the connector

## Immediate next tasks

1. Create the verified AV MULTI pin/orientation matrix
2. Extract TVP7002 reference-circuit requirements into a schematic checklist
3. Import or create reviewed KiCad symbols/footprints for TVP7002PZP and the Tang Nano 9K module
4. Build a candidate Tang Nano GPIO table without assigning pins prematurely
5. Define the exact Rev.0 supported input/output timing matrix
6. Calculate the power budget and then shortlist regulators and oscillator candidates

