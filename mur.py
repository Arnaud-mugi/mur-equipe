from pathlib import Path

fichiers = sorted(Path("messages").glob("*.txt"))
print("LE MUR DE L'ÉQUIPE")
for f in fichiers[1:]:
    for ligne in f.read_text(encoding="utf-8").splitlines():
        print(f.stem, ":", ligne)

print(len(fichiers), "messages")