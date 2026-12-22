import os

LINE = "I ate page two of your boarding pass because in March you shook my cyan cartridge, called it 'basically empty,' and I saved my revenge for takeoff."

assert len(LINE) <= 160, len(LINE)
assert "\n" not in LINE
assert not (LINE.startswith('"') and LINE.endswith('"'))

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
print(len(LINE))
