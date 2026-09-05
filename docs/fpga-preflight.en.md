# FPGA preflight — 2026-09-05

[日本語](fpga-preflight.md)

Branch: `design/fpga-rev0`. The proposed interface requires 48 GPIO: 24 RGB + clock + HS/VS + FID + I2C + 16 DAC bits + output HS/VS, excluding extra controls.
The 2×24 module headers include power and ground, so this interface cannot fit solely on the headers.
Select a revised interface before pin constraints or PCB layout. Options include extra pads with electrical verification, lower input precision, or a different module/DAC; none is silently adopted.

Two 1024×24-bit line banks need 49,152 logical bits; physical BSRAM mapping remains to be synthesized.
A 640×480×24 frame needs 7,372,800 bits and does not fit internal BSRAM.
See the linked Sipeed specifications in the Japanese source.

The original single-clock `line_replay.sv` buffers one line and emits it twice with ready/valid and EOL.
It cannot accept ADC pixels while replaying and uses asynchronous reads; it is a testable primitive, not a complete Line2x scaler or BSRAM-qualified implementation.
Run `make -C firmware test` with Icarus Verilog. Tests cover widths 1/8/640, three distinct lines, stalls, EOL, partial-line reset and blanking.

Next: synchronous dual-clock banks and ownership handshake, input timing models, input-locked output clocks, VGA timing, RGB565 conversion, independent clock-loss monitoring, then Bob with half-line and parity handling.
I2C, PLL, CDC and hardware constraints remain open. Do not start PCB routing until electrical design and ERC are complete.
