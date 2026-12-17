# Cool Side, Warm Betrayal: entry for u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.
# Brief: satu baris maksimal 140 karakter diakhiri titik: pesan teks tengah malam dari bantal ke orang yang tidur di atasnya; judge menilai suara bantal, timing punchline, kesegaran ide, lucu paling utama.
import os

TEXT = "We need to talk: you've drooled on me, flipped me for the 'cool side,' and still tell people the couch is the one who really gets you."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)
