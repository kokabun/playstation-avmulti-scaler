"""Check pin allocation and KiCad-exported XML against the reviewed CSV."""
import csv, collections, sys, xml.etree.ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((root/'hardware/nano9k-pinmap.csv').open()))
pins={}
for r in rows:
    if r['fpga_pin']:
        p=int(r['fpga_pin'])
        sig=(r['signal'],r['voltage'])
        assert p not in pins or pins[p]==sig, ('conflict',p)
        pins[p]=sig
assert len(pins)==48
assert len({v[0] for v in pins.values()})==48
assert sum(v[1]=='1.8' for v in pins.values())==9
headers={int(r['fpga_pin']) for r in rows if r['connector'] in ('J5','J6') and r['fpga_pin']}
assert len(headers)==45
assert {int(r['fpga_pin']) for r in rows if r['connector']=='J4' and r['fpga_pin']}-headers=={50}
assert {int(r['fpga_pin']) for r in rows if r['connector']=='P2' and r['fpga_pin']}-headers=={47}
assert all(v[1]=='3.3' for v in pins.values() if v[0].startswith('ADC_'))
assert pins[35][0]=='ADC_DATACLK'
if len(sys.argv)>1:
    tree=ET.parse(sys.argv[1]); net_by_node={}
    for net in tree.findall('.//nets/net'):
        for n in net.findall('node'):
            net_by_node[(n.attrib['ref'],n.attrib['pin'])]=net.attrib['name'].lstrip('/')
    refs={'J5':'J1','J6':'J2','J4':'J3','P2':'J4','TP_LED':'J5'}
    for r in rows:
        if r['signal']=='NC': continue
        assert net_by_node[(refs[r['connector']],r['contact'])]==r['signal'],r
print('PASS: 48 unique GPIO, 9 at 1.8V, FPC additions, clock, and exported nets')
