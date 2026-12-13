"""Give every icon in assets/*.svg a looping wiggle. Runs after the Expressive Profile render."""
import glob, re

CSS = (".ico{transform-box:fill-box;transform-origin:center;animation:ico 2s ease-in-out infinite}"
       "@keyframes ico{0%,72%,100%{transform:none}80%{transform:rotate(-14deg) scale(1.18)}"
       "88%{transform:rotate(10deg) scale(1.18)}}")
ICON = re.compile(r'<path d="[^"]+" fill="[^"]+" transform="translate\([^)]+\) scale\([\d.]+\)"/>')

for f in glob.glob("assets/*.svg"):
    s = open(f).read()
    if "@keyframes ico" in s:
        continue
    n = 0
    def wrap(m):
        global n
        n += 1
        return f'<g class="ico" style="animation-delay:{0.3 + n * 0.12:.2f}s">{m.group(0)}</g>'
    s2 = ICON.sub(wrap, s)
    if n:
        open(f, "w").write(s2.replace("</style>", CSS + "</style>", 1))
