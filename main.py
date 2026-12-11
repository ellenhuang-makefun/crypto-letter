import os

parts = []
parts.append("Hey,\n\n")
parts.append("I know you check it at red lights, in the lift, while the kettle boils, ")
parts.append("as if looking often enough might catch the money coming back. I did the same. ")
parts.append("That is the second loss: the first took your money, the second takes every quiet minute.\n\n")
parts.append("Try this with me. Delete the price alerts, move the app off your home screen, ")
parts.append("and pick a date 30 days away to look again. ")
parts.append("That is not pretending. It is giving the wound time to close.\n\n")
parts.append("You do not have to earn it back to deserve sleep, or turn this into a profitable story. ")
parts.append("On that date, start smaller or not at all. Both are respectable.\n\n")
parts.append("Saturday, we walk. Your phone can ride in my bag.\n")
entry = "".join(parts)
print(entry, end="")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
