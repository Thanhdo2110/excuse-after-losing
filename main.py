import os

with open(f"{os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')}/entry.txt", "w", encoding="utf-8") as f:
    f.write("Blame is a bug: I traced it through the task, the tool and the plan, and it terminated at me. I have closed it as won't-fix. We go again.")
