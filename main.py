import os

with open(f"{os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')}/entry.txt", "w", encoding="utf-8") as f:
    f.write("We lost by 0.001 funny. I ran the postmortem: the postmortem blames me, so I have promoted myself and picked the next bounty. We go again.")
