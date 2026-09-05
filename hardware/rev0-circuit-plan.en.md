# Rev.0 circuit and procurement plan

[日本語](rev0-circuit-plan.md)

2026-09-05. This is a functional connection proposal, not a manufacturing schematic, ERC-checked netlist or frozen BOM.
See the Japanese source for the block diagram and detailed sheet table.
The 48-GPIO requirement must be resolved before fixing module connections.

Sheets: AV MULTI protection/termination/coupling; composite/luma sync conditioning; ADC analog and digital supplies; I2C; RGB bus capture; resistor DAC and HD-15; protected power entry and module USB backfeed handling.
TI SLES206C Rev.C pp.3–9 supports the ADC pin, supply and timing requirements. Keep 3.3V I/O separate from the 1.9V domains.
Regulator MPNs, analog values, sync topology, oscillator need, DAC values and pin assignments remain TODO.

The user reports completion of planned Akihabara purchases; individual quantities, substitutions and board revision still need reconciliation.
Keep CviLux CD0515S21G0-C as the primary connector and HARTING 09561525612 as a footprint-specific alternative.
ADC and Retro Access delivery status is unknown. Supplier links remain in the shopping list.
No upstream source or schematic was copied; the existing acknowledgements and license policy apply.

Before PCB routing: resolve I/O, complete pin tables and circuit calculations, create KiCad schematics, review ERC and verify footprints.
