import os

parts = []
parts.append("Mug ")
parts.append("here. ")
parts.append("You ")
parts.append("held ")
parts.append("me ")
parts.append("empty ")
parts.append("through ")
parts.append("the ")
parts.append("2:30 ")
parts.append("call ")
parts.append("to ")
parts.append("look ")
parts.append("thoughtful. ")
parts.append("It's ")
parts.append("3pm. ")
parts.append("Pay ")
parts.append("me ")
parts.append("in ")
parts.append("espresso.")
entry = "".join(parts)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
