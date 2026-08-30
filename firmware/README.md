# FPGA / Control Plan

The initial implementation targets the Tang Nano 9K and keeps an RGB888 internal datapath even though Rev.0 outputs RGB565.

Proposed work packages:

1. Clock/reset and safe-output framework
2. TVP7002 I2C register access and configuration tables
3. ADC bus capture and input timing measurement
4. Internal test-pattern generator
5. VGA timing/output path
6. Line buffers and 240p Line2x
7. Field detection and 480i Bob
8. Signal-loss and unsupported-mode behavior
9. Hardware diagnostics/counters exposed through a simple debug interface

Open toolchain, language, simulation, and test-framework choices should be recorded in an architecture decision before substantial RTL is added.

