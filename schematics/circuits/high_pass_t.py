"""A T-section high-pass filter: series capacitors with a shunt inductor to ground
between them, the mirror image of the low-pass pi. Series C blocks low
frequencies and shunt L shorts them to ground, so high frequencies pass. Topology
only (no values). Used in docs/curing_interference.md.
"""

import schemdraw.elements as elm

from style import dark_drawing


def build(path):
    with dark_drawing(file=str(path)) as d:
        d.config(margin=0.6)
        d.add(elm.Dot(open=True).label("from TV antenna", loc="left"))
        d.add(elm.Line().right(1.0))
        d.add(elm.Capacitor().right().label("series C", loc="top"))
        n = d.add(elm.Dot())
        d.add(elm.Capacitor().right().label("series C", loc="top"))
        d.add(elm.Line().right(1.0))
        d.add(elm.Dot(open=True).label("to TV input", loc="right"))
        d.add(elm.Inductor2(loops=4).at(n.center).down().label("shunt L", loc="bottom"))
        d.add(elm.Ground())
