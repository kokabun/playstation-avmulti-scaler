"""Generate original connector-level KiCad draft from reviewed pin map.
Not a manufacturing schematic: ADC/level translator/DAC circuits remain TODO.
"""
import csv, uuid
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader((ROOT / 'hardware/nano9k-pinmap.csv').open()))
def uid(): return str(uuid.uuid4())
def q(s): return '"' + str(s).replace('\\','\\\\').replace('"','\\"') + '"'
root_id=uid()
libs=[]; bodies=[]
positions={'J5':(63.5,38.1),'J6':(165.1,38.1),'J4':(266.7,38.1),'P2':(63.5,190.5),'TP_LED':(165.1,190.5)}
def label(text,x,y):
    return f'(label {q(text)} (at {x} {y} 0) (effects (font (size 1.0 1.0)) (justify left bottom)) (uuid "{uid()}"))'
for conn, (x,y) in positions.items():
    rr=[r for r in rows if r['connector']==conn]
    h=(len(rr)+1)*2.54
    name='Port_'+conn
    pins=[]
    for k,r in enumerate(rr):
        py=-(k+1)*2.54
        pins.append(f'(pin passive line (at 5.08 {py} 180) (length 2.54) (name {q(r["contact"])} (effects (font (size 1 1)))) (number {q(r["contact"])} (effects (font (size 1 1)))))')
    libs.append(f'''(symbol "Draft:{name}" (pin_names (offset 0) hide) (in_bom yes) (on_board yes)
      (property "Reference" "J" (at 0 0 0) (effects (font (size 1.27 1.27))))
      (property "Value" "{name}" (at 0 2.54 0) (effects (font (size 1.27 1.27))))
      (symbol "{name}_0_1" (rectangle (start -2.54 0) (end 2.54 {-h}) (stroke (width 0) (type default)) (fill (type background))))
      (symbol "{name}_1_1" {''.join(pins)}))''')
    inst=uid()
    ref={'J5':'J1','J6':'J2','J4':'J3','P2':'J4','TP_LED':'J5'}[conn]
    val={'J5':'NANO9K_J5_SOCKET','J6':'NANO9K_J6_SOCKET','J4':'NANO9K_J4_FPC','P2':'NANO9K_P2_FPC','TP_LED':'NANO9K_PIN10_LED_TAP'}[conn]
    bodies.append(f'''(symbol (lib_id "Draft:{name}") (at {x} {y} 0) (unit 1) (in_bom yes) (on_board yes) (dnp no) (uuid "{inst}")
       (property "Reference" "{ref}" (at {x} {y-5.08} 0) (effects (font (size 1.27 1.27))))
       (property "Value" "{val}" (at {x} {y-2.54} 0) (effects (font (size 1.27 1.27))))
       (property "Footprint" "" (at {x} {y} 0) (effects (font (size 1 1)) hide))
       (instances (project "nano9k-interface" (path "/{root_id}" (reference "{ref}") (unit 1)))))''')
    for k,r in enumerate(rr):
        yy=round(y+(k+1)*2.54,4); xx=x+5.08
        if r['signal']=='NC':
            bodies.append(f'(no_connect (at {xx} {yy}) (uuid "{uid()}"))')
        else:
            bodies.append(f'(wire (pts (xy {xx} {yy}) (xy {xx+5.08} {yy})) (stroke (width 0) (type default)) (uuid "{uid()}"))')
            bodies.append(label(r['signal'],xx+5.08,yy))
notes=[
(30,18,'DRAFT - Tang Nano 9K module interface - NOT FOR MANUFACTURE'),
(30,24,'Connector contacts copied as interface facts from Sipeed 3672 schematic, PDF page 2.'),
(30,160,'J4 RGB FPC adds pin50 only; P2 SPI FPC adds pin47 only. Repeated labels are the SAME net.'),
(30,166,'Required: 8-channel 1.8V-to-3.3V DAC translation + pin10 sync translation; MPN/OE/TIMING TODO.'),
(30,172,'3.3V nets: check ADC source timing, module TF LEDs and HDMI AC-coupled loads before connection.'),
(30,178,'Module PIN10 LED tap is a proposed modification. VLED and LCD supply pins are NOT GPIO.'),
(155,240,'FPGA pins79..86 and pin10: 1.8V ONLY. No 3.3V input allowed.'),
(155,246,'ADC/analog/power/DAC/HD15 complete circuits are tracked in nano9k-design.md.'),
(155,252,'No GPIO remains for OE/reset: external hardware sequencing is mandatory (TODO).'),
]
for x,y,t in notes:
    bodies.append(f'(text {q(t)} (at {x} {y} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "{uid()}"))')
out=ROOT/'hardware/kicad/nano9k-interface.kicad_sch'
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(f'(kicad_sch (version 20250114) (generator "eeschema") (uuid "{root_id}") (paper "A3") (lib_symbols '+''.join(libs)+')'+''.join(bodies)+')\n')
(out.parent/'Draft.kicad_sym').write_text('(kicad_symbol_lib (version 20241209) (generator "kicad_symbol_editor") '+''.join(libs).replace('"Draft:','"')+')\n')
(out.parent/'sym-lib-table').write_text('(sym_lib_table (version 7) (lib (name "Draft") (type "KiCad") (uri "${KIPRJMOD}/Draft.kicad_sym") (options "") (descr "Original interface-only symbols")))\n')
print('Generated module interface draft')
