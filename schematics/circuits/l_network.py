"""An L-network antenna tuner: a series inductor and a shunt capacitor between
the transceiver's 50 ohm output and the feedline to a mismatched antenna. By
adding inductive and capacitive reactance it transforms the antenna system's
impedance to 50 ohms. Used in docs/swr_and_matching.md.
"""

import schemdraw.elements as elm

from style import dark_drawing


def build(path):
    with dark_drawing(file=str(path)) as d:
        d.config(margin=0.6)
        d.add(elm.Dot(open=True).label("from transceiver (50 Ω)", loc="left"))
        d.add(elm.Line().right(1.0))
        d.add(elm.Inductor2(loops=4).right().label("variable L", loc="top"))
        node = d.add(elm.Dot())
        d.add(elm.Line().right(2.5))
        d.add(elm.Dot(open=True).label("to feedline and antenna", loc="right"))
        d.add(elm.Capacitor(variable=True).at(node.center).down().label("variable C", loc="bottom"))
        d.add(elm.Ground())
