import os

parts = []
parts.append("Hey,\n\n")
parts.append("I know you keep replaying that tap, hoping the screen will change its mind. ")
parts.append("I did the same after my first mistake, refreshing my wallet at 2 a.m. as if shame could reverse it.\n\n")
parts.append("What helped me most was simple: tell one person before you make your next move. ")
parts.append("Not everyone, just someone steady. ")
parts.append("Saying it out loud turned mine from a secret I had to win back into one bad decision I could learn from.\n\n")
parts.append("You are still my careful, trusted friend. Money was lost; your worth was not. ")
parts.append("Come over this week. No charts unless you ask. ")
parts.append("I will make tea, and we will decide nothing that night.\n")
entry = "".join(parts)
print(entry, end="")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
