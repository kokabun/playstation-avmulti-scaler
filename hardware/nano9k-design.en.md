# Nano 9K interface design

[日本語](nano9k-design.md)

2026-09-05. Conditional modified-board proposal, not approved for manufacture.
The KiCad module interface draft and CSV now map 48 unique GPIO: headers 45, RGB FPC adds FPGA50, SPI FPC adds FPGA47, LED tap adds FPGA10. Nine pins are 1.8V.
Keep all 24 ADC bits plus clock/HS/VS/FID, I2C, 16 DAC bits and two VGA sync outputs. No GPIO remains for reset/OE.
The eight low-voltage DAC bits and LED-tap HS require nine translation channels. A separate 1.8V supply and external safe-start circuitry remain TODO.
P2 reset capacitor C8 must be isolated/removed for VS use; TF LEDs and HDMI AC-coupled loading need evaluation. HDMI termination is after the series capacitors, not a direct DC pull-up on FPGA pins. Physical modifications need revision-specific verification.
The Japanese document contains the full assignment, ADC pin list and source URLs. The connector sheet is original; vendor schematics are not redistributed.
ADC, power, translator, DAC and HD-15 sheets remain unfinished. Isolated-label ERC findings reflect missing downstream circuits and must not be waived as completed electrical validation.
