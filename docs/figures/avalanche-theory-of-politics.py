"""Figure for "The avalanche theory of politics", in the Seeds of Renaissance diagram style
(~/src/life-itself/design/sor-design-system/diagrams.md). Illustrative curves, not data.

Run from the repo root (needs fonttools, uharfbuzz, and Chrome for the PNGs):
  python docs/figures/avalanche-theory-of-politics.py images/avalanche-theory-of-politics/nothing-happens-then-everything-does
"""
import math, os, pathlib, sys

SOR = pathlib.Path(os.environ.get("SOR_SYSTEM", pathlib.Path.home() / "src/life-itself/design/sor-design-system/system"))
sys.path.insert(0, str(SOR / "build"))
from outline import apfel, apfel_m, write_figure, INK, RED, DISC  # noqa: E402

M, SIG_FOOT = 72, 56
TINT, GREY, RULE = "#fbdbdb", "#8a847a", "#e0dacf"
LW, LW2 = 4, 2
TITLE, SUBTITLE, LABEL, SECOND, TAG = 46, 28, 29, 26, 21
W, H = 1600, 1010
X0, X1, BASE, TOP = M, 1300, 800, 250          # plot area; labels sit to the right of X1
PH = BASE - TOP


def text(s, size, x, y, face=apfel, opacity=1.0, anchor="start", colour=None, track=0.0):
    d, w = face.path(s, size, 0, 0, track=track)
    dx = x - {"start": 0, "middle": w / 2, "end": w}[anchor]
    attrs = (f' fill-opacity="{opacity}"' if opacity < 1 else "") + (f' fill="{colour}"' if colour else "")
    return f'<path transform="translate({dx:.1f} {y:.1f})" d="{d}"{attrs}/>'


def tag(s, x, y, anchor="start", opacity=1.0):
    return text(s.upper(), TAG, x, y, apfel_m, anchor=anchor, track=TAG * 0.1, opacity=opacity)


def line(pts, colour, sw):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'


THRESH, FLAT = 0.5, 0.05
support = lambda u: 0.12 + 0.68 * u ** 2.2                      # builds steadily, compounding
UC = ((THRESH - 0.12) / 0.68) ** (1 / 2.2)                      # where support crosses the threshold
visible = lambda u: FLAT + (0.90 - FLAT) / (1 + math.exp(-(u - UC - 0.022) * 170)) + 0.04 * max(0, u - UC)
px = lambda u: X0 + (X1 - X0) * u
py = lambda v: BASE - PH * v

N = 400
sp = [(px(i / N), py(support(i / N))) for i in range(N + 1)]
vp = [(px(i / N), py(visible(i / N))) for i in range(N + 1)]
k = round(UC * N)
xc = px(UC)

out = []
# the key area: what builds unseen, between support and what you can see, up to the threshold
area = sp[:k + 1] + vp[:k + 1][::-1]
out.append(f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in area)} Z" fill="{TINT}"/>')
# scaffolding: the threshold (a hairline), the crossing, the time axis
out += [line([(X0, py(THRESH)), (X1, py(THRESH))], RULE, LW2),
        line([(xc, py(THRESH)), (xc, BASE)], RULE, LW2),
        line([(X0, BASE), (X1, BASE)], INK, LW2),
        text("Threshold: a majority, a critical mass", SECOND, X0, py(THRESH) - 16, opacity=0.6)]
# the two lines: support in grey, what you can see in red (the one the figure is about)
out += [line(sp, GREY, LW), line(vp, RED, LW),
        f'<circle cx="{sp[-1][0]:.1f}" cy="{sp[-1][1]:.1f}" r="7" fill="{GREY}"/>',
        f'<circle cx="{vp[-1][0]:.1f}" cy="{vp[-1][1]:.1f}" r="7" fill="{RED}"/>',
        text("What you can see:", LABEL, X1 + 24, vp[-1][1] - 12, apfel_m),
        text("laws, votes, policy", LABEL, X1 + 24, vp[-1][1] + 26),
        text("Support", LABEL, X1 + 24, sp[-1][1] + 34, apfel_m)]
# the key area's label, in red, inside it
ul = UC * 0.80
out.append(text("Building, unseen", LABEL, px(ul) - 20, py((support(ul) + FLAT) / 2) + 10, apfel_m, anchor="middle", colour=RED))
# under the axis: the two stretches of time
out += [tag("Years, or even decades: “nothing is happening”", (X0 + xc) / 2, BASE + 44, anchor="middle"),
        tag("Then months", xc + 14, BASE + 44)]
# title, subtitle, signature (the site's address; no Seeds of Renaissance mark on a personal post)
out += [text("Nothing Happens, Then Everything Does", TITLE, M, M + 42),
        text("Support builds steadily. What you can see moves only when it crosses a threshold · illustrative", SUBTITLE, M, M + 84, opacity=0.6),
        text("RUFUSPOLLOCK.COM", 20, W - M, H - SIG_FOOT - DISC / 2 + 7, apfel_m, opacity=0.6, anchor="end", track=2)]

if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "figure"
    write_figure(pathlib.Path(name + ".svg"), "Nothing happens, then everything does", "".join(out), W, H, M, SIG_FOOT)
