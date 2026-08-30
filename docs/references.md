# References

Sources here support requirements or investigation. Inclusion does not mean a circuit value or design has been approved.

## Primary component sources

- Texas Instruments, TVP7002 product page  
  <https://www.ti.com/product/TVP7002>  
  Device status, package, overview, documentation, and design resources.

- Texas Instruments, TVP7002 data sheet, SLES206C  
  <https://www.ti.com/lit/ds/symlink/tvp7002.pdf>  
  Electrical limits, supplies, pin functions, analog front end, sync, PLL, digital formats, I2C registers, package, and reference information. Design work must cite the document revision used.

- Texas Instruments, TVP7002 PCB Layout Guidelines (linked from product page)  
  <https://www.ti.com/product/TVP7002#tech-docs>  
  Mandatory review before component placement and routing.

- Sipeed Wiki, Tang Nano 9K  
  <https://wiki.sipeed.com/hardware/en/tang/Tang-Nano-9K/Nano-9K>  
  Official board overview and links to hardware resources. Header geometry, bank voltages, onboard peripheral conflicts, and FPGA device variant must be checked against the exact board revision in hand.

## Connector sources

- Retro Access, Connector Kit, PlayStation 2, AV Multi Out  
  <https://retro-access.com/product/connector-kit-ps2/>  
  Rev.0 mechanical/input kit. Its installation instructions call for removal of pins 3, 6, and 7; this project instead needs to evaluate direct fine-wire access for any required signals.

- Retro Access, male AV Multi-Out connector for PlayStation 1–3  
  <https://retro-access.com/product/connector-male-ps/>  
  Candidate loose plug for the future all-12-pin adapter work.

## References still required

- [ ] Authoritative Sony AV MULTI pinout/service documentation for PS1, PS2, and PS3
- [ ] Official Tang Nano 9K schematic, dimensions, and pin map for the exact module revision
- [ ] Gowin GW1NR-9 device/package and bank-voltage documentation
- [ ] A proven, license-compatible TVP7002 reference schematic (for comparison, not blind copying)
- [ ] VGA electrical/interface references applicable to analog RGB and sync outputs
- [ ] Console timing measurements or reliable references for 240p and 480i edge cases

## Evidence policy

- Prefer manufacturer data sheets, service manuals, board design files, and standards.
- Record document revision and access date when a value enters the schematic.
- Cross-check community pinouts against continuity measurements and authoritative documents.
- Label assumptions explicitly; an uncited value does not become final by appearing in a draft schematic.

