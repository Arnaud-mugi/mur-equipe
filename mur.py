from pathlib import Path

fichiers = sorted(Path("messages").glob("*.txt"))
print("LE MUR DE L'ÉQUIPE")
for f in fichiers:
    for ligne in f.read_text(encoding="utf-8").splitlines():
        print(f.stem, ":", ligne)

print(sum(len(f.read_text(encoding="utf-8").splitlines()) for f in fichiers), "messages")