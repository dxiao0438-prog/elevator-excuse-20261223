# Candidates:
# 1. Sorry I'm late, I was having an existential crisis between floors.
# 2. I stopped because the stairs dared me to prove I could quit.
# 3. I'm not stuck, I'm just socially recharging with the doors closed.
# 4. Blame the guy who pressed every button like it was a piano.
# 5. I needed a minute: carrying everyone else's Mondays is heavy.
import os
LINE = "Sorry, I panicked at floor 9. Twenty years in this job and it only just hit me: I'm afraid of heights. Please don't tell the stairs."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
