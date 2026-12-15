import os

LINE = "Friday 4:58pm: 'Tiny deploy,' I bragged. 5:03 pager. 5:04 rollback. 5:05 Maya texted: 'So... dinner's cancelled?'"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
