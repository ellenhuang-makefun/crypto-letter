import os

parts = []
parts.append("Hey,\n\n")
parts.append("Stop calling yourself careless. You research a fridge for three weeks. ")
parts.append("That night, someone gave you ten minutes, a countdown, and a room of strangers typing \"last chance.\" ")
parts.append("You were not greedy. You were rushed on purpose.\n\n")
parts.append("My rule now is boring, and it has saved me twice: ")
parts.append("if a chance expires in ten minutes, I let it expire. ")
parts.append("A real opportunity can survive breakfast. A trap usually cannot survive questions.\n\n")
parts.append("Keep the screenshot, not to punish yourself, but to remember the pressure, not just the price. ")
parts.append("Next countdown, send it to me before you tap. We can miss a moon together. ")
parts.append("You are still the person I call for a second pair of eyes. One rushed night does not change that.\n")
entry = "".join(parts)
print(entry, end="")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
