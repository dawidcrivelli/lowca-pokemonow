#!/usr/bin/env python3
"""Karta V-UNION (4 części 2×2): sklej w jeden obraz do przeróbki i potnij wynik z powrotem na 4.

użycie (z katalogu głównego repo):
  python3 tools/vunion.py join kolorowanka/kolor/pikachu-v-union      # -1…-4.png → pikachu-v-union.png (białe tło)
  python3 tools/vunion.py split kolorowanka/kontury/pikachu-v-union   # pikachu-v-union.png → -1…-4.png (dla print_cards.py)
kolejność części: góra lewa, góra prawa, dół lewa, dół prawa
"""
import sys
from PIL import Image

PART = (734, 1024)                                         # skan karty z images.pokemontcg.io
CORNERS = [(0, 0), (1, 0), (0, 1), (1, 1)]                 # (kolumna, wiersz) części 1…4

mode, base = sys.argv[1:3]
w, h = PART
if mode == 'join':
    out = Image.new('RGB', (2 * w, 2 * h), 'white')
    for i, (c, r) in enumerate(CORNERS, 1):
        part = Image.open(f'{base}-{i}.png').convert('RGBA').resize(PART)
        out.paste(part, (c * w, r * h), part)
    out.save(f'{base}.png')
elif mode == 'split':                                      # wynik może mieć inny rozmiar: najpierw do 2×2 części
    whole = Image.open(f'{base}.png').convert('RGB').resize((2 * w, 2 * h), Image.LANCZOS)
    for i, (c, r) in enumerate(CORNERS, 1):
        whole.crop((c * w, r * h, (c + 1) * w, (r + 1) * h)).save(f'{base}-{i}.png')
else:
    sys.exit(__doc__)
print('zapisano', base + ('.png' if mode == 'join' else '-1…-4.png'))
