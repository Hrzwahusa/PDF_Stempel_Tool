"""
Erstellt Test-PDF/DFQ-Paare mit frei erfundenen Programmen für den Lernmodus.
Ausgabe: test_lernmodus/  (zum Testen in den PDF-Eingangsordner kopieren)
Je Programm 2 Paare, um zu prüfen, dass nur EINMAL pro Programm gefragt wird.
"""
import os
import fitz
from datetime import datetime, timedelta

import sys
SET = sys.argv[1] if len(sys.argv) > 1 else "1"   # "1" oder "2" (andere Programmnamen)
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "test_lernmodus" if SET == "1" else f"test_lernmodus_{SET}")
os.makedirs(OUTPUT_DIR, exist_ok=True)

PROGRAMME = [
    ("0001 111 111 (A)", "0001 111 111 (b)", "LERN-GEAR4ZF"),   # -> Gear4ZF wählen
    ("0001 222 222 (A)", "0001 222 222 (b)", "LERN-EIQMI"),     # -> Stempeltool + EiQMI Ja
    ("0001 333 333 (A)", "0001 333 333 (b)", "LERN-OQIS"),      # -> Stempeltool + EiQMI Nein
]
if SET == "2":
    PROGRAMME = [
        ("0002 444 444 (C)", "0002 444 444 (d)", "ZZ-GEAR4ZF"),
        ("0002 555 555 (C)", "0002 555 555 (d)", "ZZ-EIQMI"),
        ("0002 666 666 (C)", "0002 666 666 (d)", "ZZ-OQIS"),
    ]
if SET == "3":
    # Wiederholung: Programme von Satz 1 UND 2 (gleiche Namen), nur neue Zeitstempel.
    # Zum Prüfen, dass bekannte Programme NICHT erneut abgefragt werden.
    PROGRAMME = [
        ("0001 111 111 (A)", "0001 111 111 (b)", "LERN-GEAR4ZF"),
        ("0001 222 222 (A)", "0001 222 222 (b)", "LERN-EIQMI"),
        ("0001 333 333 (A)", "0001 333 333 (b)", "LERN-OQIS"),
        ("0002 444 444 (C)", "0002 444 444 (d)", "ZZ-GEAR4ZF"),
        ("0002 555 555 (C)", "0002 555 555 (d)", "ZZ-EIQMI"),
        ("0002 666 666 (C)", "0002 666 666 (d)", "ZZ-OQIS"),
    ]
if SET == "5":
    # Wie Satz 4 (alle vier Antworten), aber neue Namen..
    PROGRAMME = [
        ("0005 111 222 (G)", "0005 111 222 (h)", "N5-GEAR4ZF"),
        ("0005 333 444 (G)", "0005 333 444 (h)", "N5-EIQMI"),
        ("0005 555 666 (G)", "0005 555 666 (h)", "N5-OQIS"),
        ("0005 777 888 (G)", "0005 777 888 (h)", "N5-STABI"),
    ]
if SET == "4":
    # Neue Namen, alle vier Antworten: Gear4ZF, Stempeltool+EiQMI, Stempeltool ohne EiQMI, Stabilitätsprüfung
    PROGRAMME = [
        ("0003 777 777 (E)", "0003 777 777 (f)", "NEU-GEAR4ZF"),
        ("0003 888 888 (E)", "0003 888 888 (f)", "NEU-EIQMI"),
        ("0003 999 999 (E)", "0003 999 999 (f)", "NEU-OQIS"),
        ("0003 123 456 (E)", "0003 123 456 (f)", "NEU-STABI"),
    ]
BASE = {"1": datetime(2026, 6, 15, 8, 0, 0), "2": datetime(2026, 6, 16, 9, 0, 0),
        "3": datetime(2026, 6, 17, 7, 0, 0), "4": datetime(2026, 6, 18, 7, 0, 0), "5": datetime(2026, 6, 19, 7, 0, 0)}.get(SET, datetime(2026, 6, 20, 7, 0, 0))

for i, (p1, p2, p3) in enumerate(PROGRAMME):
    for j in range(2):
        dt = BASE + timedelta(minutes=i * 20 + j * 7)
        ts = dt.strftime("%Y%m%d_%H%M%S") if j else dt.strftime("%Y%m%d%H%M%S")
        raw = dt.strftime("%Y%m%d%H%M%S")
        name = f"{p1};{p2};{p3}_{ts}"
        doc = fitz.open()
        for pg in range(2):
            page = doc.new_page(width=595, height=842)
            page.insert_text((60, 80), f"TESTPROTOKOLL Seite {pg + 1}", fontsize=18, color=(0.2, 0.2, 0.6))
            page.insert_text((60, 120), f"{p1} / {p2} / {p3}", fontsize=11)
            page.insert_text((60, 140), f"Zeitstempel: {ts}", fontsize=11)
        doc.save(os.path.join(OUTPUT_DIR, name + ".pdf"))
        doc.close()
        with open(os.path.join(OUTPUT_DIR, name + ".dfq"), "w", encoding="utf-8") as f:
            f.write(f"K0100 1\nK0101 {p1}\nK0102 {p2}\nK0103 {p3}\nK1001 {raw}\nK2001/1 12.003\n")
        print(name)
