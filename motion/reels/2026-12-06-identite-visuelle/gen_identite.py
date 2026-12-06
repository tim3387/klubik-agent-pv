import re, sys
tpl, out, U = sys.argv[1], sys.argv[2], float(sys.argv[3])
s = open(tpl).read()
s = re.sub(r"\{\{b:([\d.]+)\}\}", lambda m: f"{float(m.group(1))*U:.3f}", s)
s = re.sub(r"\{\{d:([\d.]+):([\d.]+)\}\}", lambda m: f"{(float(m.group(2))-float(m.group(1)))*U:.3f}", s)
s = s.replace("{{U}}", f"{U:.4f}")
open(out, "w").write(s)
