"""A pi-section low-pass filter: shunt capacitors to ground at each end, a series
inductor between. Series L blocks high frequencies and shunt C shorts them to
ground, so low frequencies pass and harmonics are stopped. Topology only (no
values); real HF transmitter filters cascade several sections. Used in
docs/curing_interference.md.
"""

import schemdraw.elements as elm

from style import dark_drawing


def build(path):
    with dark_drawing(file=str(path)) as d:
        d.config(margin=0.6)
        d.add(elm.Dot(open=True).label("from transmitter", loc="left"))
        d.add(elm.Line().right(1.2))
        n1 = d.add(elm.Dot())
        d.add(elm.Inductor2(loops=4).right().label("series L", loc="top"))
        n2 = d.add(elm.Dot())
        d.add(elm.Line().right(1.2))
        d.add(elm.Dot(open=True).label("to antenna", loc="right"))
        d.add(elm.Capacitor().at(n1.center).down().label("shunt C", loc="bottom"))
        d.add(elm.Ground())
        d.add(elm.Capacitor().at(n2.center).down().label("shunt C", loc="bottom"))
        d.add(elm.Ground())
