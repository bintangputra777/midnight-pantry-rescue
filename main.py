import os

TEXT = """Midnight Tuna-Chilli Spaghetti (1 hungry cook, 12 minutes)
Pantry: 90 g spaghetti, 1 x 145 g tin tuna in oil, 2 garlic cloves (6 g), 3 g chilli flakes, 15 g tomato paste, 5 g soy sauce, 10 g olive oil, 2 g sugar, black pepper, 30 g frozen peas if you have them.
1) Boil spaghetti in well-salted water 1 minute shy of packet time; save 120 g pasta water.
2) Meanwhile warm oil + tuna oil on low; fry sliced garlic and chilli 60 seconds until pale gold, not brown.
3) Stir in tomato paste 90 seconds until brick-red; add soy, sugar, peas and 80 g pasta water.
4) Drain pasta into pan with tuna; toss 60 seconds, loosening with pasta water until glossy.
Pro tip: the starchy water + tuna oil emulsify into a sauce — no cream, no extra pan, no shop trip."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
