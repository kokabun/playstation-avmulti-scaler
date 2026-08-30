# Acknowledgements, References, and Licensing Policy

[日本語（正本）](acknowledgements.md)

This project respectfully acknowledges prior open hardware, open-source software, and manufacturer documentation. It distinguishes direct derivation from technical reference and follows the applicable licenses.

## Open Source Scan Converter (OSSC)

- Principal author: Markus Hiienkari (marqs) and OSSC contributors
- Project: <https://github.com/marqs85/ossc>
- PCB material: <https://github.com/marqs85/ossc_pcb>
- Referenced topics: TVP7002 support circuitry, supply separation, decoupling, input handling, digital-output series termination, and low-latency line multiplication
- OSSC repository license shown by GitHub: GPL-3.0
- Current use: technical reference only; no OSSC schematic, PCB, RTL, or source has been copied into this repository

If OSSC-derived design data or code is incorporated later, the affected files and provenance will be recorded and distributed under terms compliant with GPL-3.0. Material in `ossc_pcb` will not be copied until its repository-specific licensing is confirmed.

## Other primary references

- Sipeed Tang Nano 9K: <https://wiki.sipeed.com/hardware/en/tang/Tang-Nano-9K/Nano-9K>
- Tang Nano 9K schematic: <https://dl.sipeed.com/fileList/TANG/Nano%209K/2_Schematic/Tang_Nano_9k_3672_Schematic.pdf>
- Texas Instruments TVP7002: <https://www.ti.com/product/TVP7002>
- TVP7002 data sheet: <https://www.ti.com/lit/ds/symlink/tvp7002.pdf>
- TVP7002 PCB Layout Guidelines: <https://www.ti.com/lit/an/slea084/slea084.pdf>
- Retro Access PS2 Connector Kit: <https://retro-access.com/product/connector-kit-ps2/>

Manufacturer documents are used to verify interfaces and specifications and are not redistributed without permission.

## Licensing rules

- Confirm licensing and redistribution terms before directly incorporating external material.
- Manage hardware, RTL, software, and documentation under separate licenses or SPDX identifiers when needed.
- Do not copy material with an unknown license.
- Record source, affected area, changes, license, and copyright notice.
- Select the repository's final license after the actual scope of OSSC-derived work is known. Until then, the project is explicitly not offered under a general reuse license.

