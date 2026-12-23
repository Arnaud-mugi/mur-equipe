from pathlib import Path

fichiers = sorted(Path("messages").glob("*.txt"))
print("LE MUR DE L'ÉQUIPE")
for f in fichiers[1:]:
    print(f.stem, ":", f.read_text(encoding="utf-8").splitlines()[0])
    print(f.stem, ":", f.read_text(encoding="utf-8").splitlines()[1])

print(len(fichiers), "messages")