# Akihabara Rev.0 Shopping Checklist

[日本語（正本）](akihabara-shopping.md)

Buy broadly reusable prototype supplies today, but defer electrically critical parts until calculations and pin planning are complete.

## Reasonable Akizuki purchases today

- [117448: Tang Nano 9K](https://akizukidenshi.com/catalog/g/g117448/)
- Two [110300: cuttable 1×40 female socket strips](https://akizukidenshi.com/catalog/g/g110300/), cut into two independent 1×24 rows
- [111640: AWG28-class ten-color wire](https://akizukidenshi.com/catalog/g/g111640/) for auxiliary and low-speed wiring
- [114559: 0.1 µF X7R 1608M MLCC](https://akizukidenshi.com/catalog/g/g114559/)
- [130343: 22-ohm 1608M resistor](https://akizukidenshi.com/catalog/g/g130343/) as a termination evaluation candidate
- [111619: 0-ohm 1608M jumper](https://akizukidenshi.com/catalog/g/g111619/)
- [112217: TEST-34 through-hole test point](https://akizukidenshi.com/catalog/g/g112217/)

No confirmed thin 75-ohm coaxial cable was found at Akizuki. Do not substitute generic shielded wire whose characteristic impedance is unspecified. Akizuki item 100026 is a standard two-row 15-pin D-sub and is **not VGA-compatible**; do not buy it for this project.

## Marutsu VGA connector candidates

- **Primary Rev.0 candidate:** [CviLux CD0515S21G0-C](https://www.marutsu.co.jp/GoodsDetail.jsp?q=CviLux%20CD0515S21G0-C&salesGoodsCode=3165811&shopNo=3): female high-density three-row 15-position, right-angle through-hole, with #4-40 UNC hardware. The Marutsu Akihabara store page shows in-store stock; recheck on arrival, then compare the purchased part with its data sheet before freezing the footprint.
- **Secondary store candidate:** [GB DJ-VGA14.5](https://www.marutsu.co.jp/pc/i/838015/): female three-row 15-position PCB VGA socket; listed as limited stock

Do not assume these candidates share a PCB footprint with each other or with the Mouser HARTING part. Rev.0 prefers the CviLux part, but the purchased MPN and its data-sheet drawing must be verified before PCB layout.

## Consolidated Mouser purchase after design freeze

- [TVP7002PZP, Mouser 595-TVP7002PZP](https://www.mouser.jp/ProductDetail/Texas-Instruments/TVP7002PZP?qs=0OHPnBYoB%2FlgaFLCNIkynQ%3D%3D): two planned
- Final LDOs, oscillator, MLCCs, resistors, ferrite beads, ESD protection, and buffers/logic
- VGA connector candidate retained: [HARTING 09561525612, Mouser 617-09-56-152-5612](https://www.mouser.jp/ProductDetail/HARTING/09561525612?qs=qa49y27LPCGeAmTrXDjALA%3D%3D), a female three-row 15-position high-density D-sub, right-angle through-hole, with 4-40 UNC hardware
- Record manufacturer part number, quantity, reference designator, substitution policy, and selection evidence

## Defer until the design is calculated

- TVP7002PZP from non-authorized retail sources
- 1.9 V and 3.3 V regulators
- Reference oscillator
- RGB565 DAC resistor values
- Video ESD protection devices
- Production Tang Nano sockets

See the Japanese source for detailed quantities and store checks.
