"""Call the public Space microsoft/TRELLIS.2 with the owner's HF token (ZeroGPU quota of the account).
mode=api   -> only prints the Space API (no GPU, no quota)
mode=run   -> image -> GLB, saved to out/"""
import os, sys, json, shutil
from gradio_client import Client, handle_file
mode, img = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
c = Client("microsoft/TRELLIS.2", token=os.environ["HF_TOKEN"])
if mode == "api":
    c.view_api(all_endpoints=True)
    sys.exit(0)
os.makedirs("out", exist_ok=True)
steps = json.loads(os.environ["TRELLIS_STEPS"])
last = None
for st in steps:
    args = [handle_file(img) if a == "$IMG" else ((handle_file(last) if isinstance(last,str) else last) if a == "$LAST" else a) for a in st["args"]]
    print("call", st["api"], [str(a)[:60] for a in args], flush=True)
    r = c.predict(*args, api_name=st["api"])
    print("->", str(r)[:400], flush=True)
    last = r
def collect(x):
    if isinstance(x, str) and os.path.exists(x):
        shutil.copy(x, "out/" + os.path.basename(x)); print("saved", x)
    elif isinstance(x, (list, tuple)):
        for y in x: collect(y)
    elif isinstance(x, dict):
        for y in x.values(): collect(y)
collect(last)
