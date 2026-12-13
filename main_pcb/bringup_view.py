#!/usr/bin/env python3
"""Writes the main board's bring-up page (German): the parts' side as kicad-cli plots it, with
the test points of ../assembly/bringup.md (steps 0-8, the ones that touch this board) marked
on it, step by step: where to measure, against what, and what to expect.
Positions come from the board (pads and footprints by reference), so the page follows the layout.

usage: bringup_view.py main_pcb.kicad_pcb OUT.html      (KiCad's python and kicad-cli)"""
import json, os, re, subprocess, sys, tempfile
import pcbnew

PCB, OUT = sys.argv[1], sys.argv[2]
b = pcbnew.LoadBoard(PCB)
fp = {f.GetReference(): f for f in b.GetFootprints()}

# the plot: copper, silkscreen and the outline of the parts' side, the page fitted to the board
with tempfile.TemporaryDirectory() as tmp:
    svgf = os.path.join(tmp, "b.svg")
    subprocess.run(["kicad-cli", "pcb", "export", "svg", "-o", svgf, "--layers", "F.Cu,F.Silkscreen,Edge.Cuts",
                    "--page-size-mode", "2", "--exclude-drawing-sheet", PCB], check=True, capture_output=True)
    svg = open(svgf).read()
# the plot's origin against the board's: the outline's leftmost and topmost points
edge = [d for d in b.GetDrawings() if d.GetLayer() == pcbnew.Edge_Cuts]
ex = min(min(d.GetStart().x, d.GetEnd().x) for d in edge) / 1e6
ey = min(min(d.GetStart().y, d.GetEnd().y) for d in edge) / 1e6
svg = svg[svg.index("<svg"):]
# colours as tokens, so the page follows light and dark
for c, t in [("#C83434", "var(--cu)"), ("#F2EDA1", "var(--silk)"), ("#AFAFAF", "var(--fab)"), ("#D0D2CD", "var(--edge)"),
             ("#FFFFFF", "var(--hole)"), ("#000000", "var(--fab)")]:
    svg = svg.replace(c, t).replace(c.lower(), t)
svg = re.sub(r'<title>.*?</title>|<desc>.*?</desc>', '', svg, flags=re.S)
svg = re.sub(r'\swidth="[^"]+"\s+height="[^"]+"', ' id="pcb" preserveAspectRatio="xMidYMid meet"', svg, count=1)
# the board's x, y -> the plot's: the outline alone, plotted the same way, gives the offset
with tempfile.TemporaryDirectory() as tmp:
    ef = os.path.join(tmp, "e.svg")
    subprocess.run(["kicad-cli", "pcb", "export", "svg", "-o", ef, "--layers", "Edge.Cuts", "--page-size-mode", "2",
                    "--exclude-drawing-sheet", PCB], check=True, capture_output=True)
    e = open(ef).read()
ep = [(float(a), float(c)) for a, c in re.findall(r'M\s?([0-9.]+)[ ,]([0-9.]+)', e)]
ox, oy = min(p[0] for p in ep) - ex, min(p[1] for p in ep) - ey
# the view: the board and 3.5 mm round it (the labels), not the plot's whole page
ex1 = max(max(d.GetStart().x, d.GetEnd().x) for d in edge) / 1e6
ey1 = max(max(d.GetStart().y, d.GetEnd().y) for d in edge) / 1e6
vb = [round(ex + ox - 3.5, 3), round(ey + oy - 3.5, 3), round(ex1 - ex + 7, 3), round(ey1 - ey + 7, 3)]
svg = re.sub(r'viewBox="[^"]+"', 'viewBox="%g %g %g %g"' % tuple(vb), svg, count=1)

def at_pad(ref):
    p = fp[ref].GetPosition(); return [round(p.x / 1e6 + ox, 3), round(p.y / 1e6 + oy, 3)]
def box(ref):
    q = fp[ref].GetCourtyard(pcbnew.F_CrtYd).BBox() if fp[ref].GetCourtyard(pcbnew.F_CrtYd).OutlineCount() else fp[ref].GetBoundingBox(False, False)
    return [round(q.GetLeft() / 1e6 + ox, 3), round(q.GetTop() / 1e6 + oy, 3), round(q.GetWidth() / 1e6, 3), round(q.GetHeight() / 1e6, 3)]
def net(ref):
    return fp[ref].Pads()[0].GetNetname() if len(fp[ref].Pads()) else ""

# points: id -> [kind, label, x, y | box]
P = {}
for r in [f"P{i}" for i in list(range(1, 16)) + [19, 20, 21]] + [f"TP{i}" for i in range(1, 6)]:
    # the wire pads stand in two rows 2.4 apart: the lower row's labels go under it
    P[r] = {"kind": "pad", "label": r, "net": net(r), "value": fp[r].GetValue(), "at": at_pad(r),
            "below": r.startswith("P") and fp[r].GetPosition().y / 1e6 > 97.7}
for r, name in [("J1", "J1 USB-C"), ("U3", "Lader BQ24074"), ("U5", "Wandler 3,3 V"), ("U7", "DAC"), ("U6", "1,8 V DAC"),
                ("D1", "Lade-LED"), ("Q2", "Q2 System"), ("Q3", "Q3 Diskant"), ("U2", "USB-ESD"), ("F1", "Sicherung"), ("L1", "Spule")]:
    P[r] = {"kind": "part", "label": name, "box": box(r)}

# VBUS where a probe finds it: C4's pad 1 (4.7 uF at the charger's input; USB-C's own pins are
# 0.6 mm wide) [2026-12-12: the user could not find J1 to measure on]
c4 = [pd for pd in fp["C4"].Pads() if pd.GetNumber() == "1"][0]
assert c4.GetNetname() == "VBUS", c4.GetNetname()
P["C4"] = {"kind": "pad", "label": "C4", "net": "VBUS (Pad 1)", "value": "4u7",
           "at": [round(c4.GetPosition().x / 1e6 + ox, 3), round(c4.GetPosition().y / 1e6 + oy, 3)], "below": False}

# more pads for the search when the 3.3 V is low [2026-12-12: 1.9 V found at P7]
def pad_point(ref, num, label, netlabel):
    pd = [q for q in fp[ref].Pads() if q.GetNumber() == num][0]
    P[label] = {"kind": "pad", "label": label, "net": netlabel or pd.GetNetname(), "value": fp[ref].GetValue(),
                "at": [round(pd.GetPosition().x / 1e6 + ox, 3), round(pd.GetPosition().y / 1e6 + oy, 3)], "below": False}
pad_point("C5", "1", "C5", "VSYS (Pad 1)")
pad_point("R16", "1", "R16", "EN_SYS (Pad 1)")
pad_point("C12", "1", "C12", "+3V3 (Pad 1)")

# the steps (assembly/bringup.md): [title, what, rows [point, against, expect], points to mark]
STEPS = [
 ["0 · Sichtprüfung", "Mit der Lupe, stromlos.",
  [["J1", "", "Keine Brücken zwischen den feinen Pins, Schirmbeine gelötet"],
   ["U3", "", "Lader (QFN): keine Brücken"], ["U5", "", "Wandler (QFN): keine Brücken"],
   ["U7", "", "DAC (QFN): keine Brücken"], ["D1", "", "Richtig herum: die markierte Seite ist C1 (rot)"]],
  ["J1", "U3", "U5", "U7", "D1"]],
 ["1 · Kurzschlüsse", "Stromlos, Multimeter auf Widerstand, schwarze Spitze auf GND (TP5 oder P4).",
  [["C4", "TP5", "VBUS, an Pad 1 von C4 (näher an der USB-Buchse J1): nicht unter 1 kΩ"], ["P15", "TP5", "Akku +: nicht unter 1 kΩ"],
   ["P7", "TP5", "3,3 V: nicht unter 100 Ω"], ["P2", "TP5", "3,3 V Diskant: hochohmig (Q3 aus)"]],
  ["C4", "J1", "P15", "P7", "P2", "TP5"]],
 ["2 · An USB, ohne Firmware", "Ohne Akku, nur USB (am besten über einen USB-Messadapter).",
  [["J1", "", "USB-Kabel hier; Strom unter 150 mA"], ["C4", "TP5", "VBUS: etwa 5 V"], ["P7", "P8", "3,25 … 3,35 V"], ["P2", "P4", "0 V (ohne DET bleibt der Diskant aus)"],
   ["D1", "", "Ohne Akku schwach grün, kein Rot: USB erkannt, der Lader lädt ohne NTC nicht (1,5 mA je Farbe)"],
   ["J1", "", "Am PC erscheint ein Espressif-Gerät (lsusb: 303a:1001), auch ohne Firmware"]],
  ["J1", "C4", "TP5", "P7", "P8", "P2", "P4", "D1"]],
 ["2b · 3,3 V zu niedrig?", "Nur wenn P7 nicht 3,25 … 3,35 V zeigt. USB dran, alles gegen TP5; dann die Wärme: einen Finger auf U5, das Modul, den DAC und U6.",
  [["C5", "TP5", "VSYS, der Eingang des Wandlers: 4,4 … 5 V. Viel weniger: der Lader begrenzt, Last zu groß"],
   ["R16", "TP5", "EN des Wandlers: etwa 4,6 V (VBUS über D2). Unter 1,2 V: Wandler aus"],
   ["C12", "TP5", "3,3 V direkt am Wandler: wie an P7? Dann sitzt die Last irgendwo an der Schiene"],
   ["U5", "", "Wird U5 warm: er läuft in die Strombegrenzung, irgendwo zieht etwas zu viel"],
   ["P7", "TP5", "USB ab: Widerstand gegen GND, beide Polungen. Unter etwa 50 Ω: Kurzschluss an der 3,3 V"]],
  ["C5", "R16", "C12", "U5", "P7", "TP5", "L1"]],
 ["3 · Firmware flashen", "TP1 (Boot) beim Einstecken auf GND halten, dann meldet sich der Chip als /dev/ttyACM0; idf.py -p /dev/ttyACM0 flash.",
  [["TP1", "TP5", "beim Einstecken verbinden (Boot)"], ["TP2", "", "Reset: kurz auf GND startet neu"],
   ["TP3", "", "TX, nur falls USB nicht geht: an RX des USB-Seriell-Adapters (3,3 V)"], ["TP4", "", "RX: an TX des Adapters"]],
  ["TP1", "TP5", "TP2", "TP3", "TP4"]],
 ["4 · Konsole: i2c, status", "Im Terminal auf /dev/ttyACM0.",
  [["U7", "", "i2c: Bus 2 zeigt 18h (DAC), Bus 1 nichts"], ["J1", "", "status: USB yes, offers … mA; battery um 0 mV"]],
  ["U7", "U6"]],
 ["5 · Ton", "Kopfhörerbuchse auf Zeit anlöten, Kopfhörer leise; play 1 0 4.",
  [["P19", "", "Spitze, Draht weiß (links)"], ["P20", "", "Ring, Draht rot (rechts)"], ["P21", "", "Hülse, Draht schwarz (GND)"]],
  ["P19", "P20", "P21"]],
 ["6 · Akku und Laden", "Vorher an der Zelle messen: Polarität, NTC etwa 10 kΩ.",
  [["P15", "", "Akku + (neben der Sicherung F1)"], ["P12", "", "Akku −"], ["P14", "P13", "NTC: TS und sein Rückleiter"],
   ["D1", "", "USB an: rot (lädt), am Ende grün"], ["P5", "P4", "DET auf GND brücken: läuft aus dem Akku"],
   ["P2", "P4", "dann 3,3 V am Diskant-Ausgang"]],
  ["P15", "P12", "P14", "P13", "D1", "P5", "P4", "P2", "F1"]],
 ["7 · Bass-Tastenplatine", "JST-Kabel der Bass-Platine; Achtung, J1 der Bass-Platine hat eine andere Reihenfolge (INT, 3V3, SDA, SCL, GND).",
  [["P7", "", "3,3 V"], ["P8", "", "GND"], ["P9", "", "INT"], ["P10", "", "SCL"], ["P11", "", "SDA"]],
  ["P7", "P8", "P9", "P10", "P11"]],
 ["8 · Kontakte zum Diskant", "Stiftplatine; die Padplatine legt DET auf GND und schaltet so ein.",
  [["P1", "", "INT"], ["P2", "", "3,3 V Diskant"], ["P3", "", "SCL"], ["P4", "", "GND"], ["P5", "", "DET"], ["P6", "", "SDA"]],
  ["P1", "P2", "P3", "P4", "P5", "P6", "Q3"]],
]
data = {"points": P, "steps": STEPS, "vb": vb}

page = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bringup_view.html")).read()
page = page.replace("<!--SVG-->", svg).replace("/*DATA*/{}", json.dumps(data, ensure_ascii=False))
open(OUT, "w").write(page)
print("bringup view:", OUT, f"({len(P)} points, {len(STEPS)} steps)")
