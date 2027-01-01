# Łowca Pokémonów

Gra dla dzieci: wpisz imię Pokémona, rzuć Poké Ballem, złap go do Pokédexu, wystaw na arenę.
Wersja Pokémon [Łowcy Dinozaurów](https://dawidcrivelli.github.io/lowca-dinozaurow/) (gałąź `pokemon`).

**Zagraj:** https://dawidcrivelli.github.io/lowca-pokemonow/

## Co jest w środku

- **616 Pokémonów**: 151 z Kanto (Red/Blue, seria Indigo), z **2. sezonu Horyzontów** („The Search for Laqua”, HZ046–HZ089) te aktywne w odcinkach
  (wymienione w fabule), z 1. sezonu te, które pojawiają się też w 2. (lista: `tools/horizons.json`), z filmu **„Arceus i Klejnot Życia”** (2009; `tools/movies.json`), z talii **Battle Academy 2022** (Pikachu V, Eevee V, Cinderace V; `tools/academy.json`) oraz **10 najsłynniejszych z nowszych gier** (Lucario, Greninja, Mimikyu,
  Sylveon, Garchomp, Dragapult, Decidueye, Zoroark, Cinderace, Incineroar; `tools/famous.json`) oraz **125 z albumu kart dzieci** z całymi liniami ewolucji (`tools/album.json`, polskie teksty: `tools/pl_album.py`) — wszystkie z ewolucjami potrzebnymi kartom.
  Dwa filtry naraz: seria / serial (⭐ 🗺️ Kanto, 📺 Horyzonty 1 / 2, 🎬 Arceus (film), 🃏 Battle Academy, 🌟 Sławne, 📒 Album) × typ. Niezłapane to czarne sylwetki: „Kto to za Pokémon?”; przytrzymaj sylwetkę, a pokaże kolor i imię (z dźwiękiem: czyta je na głos) — w siatce i w oknie niezłapanego Pokémona („👆 przytrzymaj”).
- **Polskie podpowiedzi i ciekawostki** z Pokédexu; filtr po typach; wyszukiwarka odporna na literówki.
- **Poké Ball wg rzadkości**: Poké / Great / Ultra / Master Ball (legendarne).
- **📺 Odcinki** (w nagłówku) — Horyzonty 2 jak na Netflixie (1–44): Pokémony z odcinka w kolorze, imię po przytrzymaniu („jak się nazywał ten dzisiaj?”);
  pamięta ostatni odcinek, ◀ ▶ następny, lista wszystkich z miniaturkami.
- **Arena** (⚔️ w oknie Pokémona) — jak w grach, na poziomie 50: 4 ruchy z gry (Scarlet/Violet, wybór: `tools/moves.js`), wzór na obrażenia, premia za własny typ,
  tabela typów, stany (☠️ 🔥 ⚡ 💤 🧊 💫), zmiany statystyk, ładowanie i odpoczynek; życie ×2,5, żeby walka trwała ~5 rund.
  🔍 przy wyborze Pokémona (arena i drużyna do kart): pole po dotknięciu, fragment imienia albo literówka, Enter przy jednym wyniku = wybór.
  Teren daje premię swoim typom (Wyspa Cynamonowa: 🔥…). Tryby ▶️ oglądam / 👆 walczę (4 przyciski ruchów z PP i podpowiedzią na tego rywala: 💥 ×2 / 😕 ×½ / 🚫, pasek ile życia zabierze, co robi ruch bez obrażeń, ⭐ ruch, który wybrałby komputer — `bestMove`, `moveHint`; w dzienniku dlaczego: „🔥 na 🌿 ×2”), widok 3D
  (pociski w kolorze typu, pioruny, ikony stanów). Forma (jeden przycisk): ⚪ zwykła → 🧬 Mega (50 form, statystyki z gier) →
  💎 Tera (jeden typ, w nim premia ×2); rywal w tej samej formie, jeśli ją ma. Komputer wybiera ruch o największych oczekiwanych obrażeniach albo stan / wzmocnienie
  (każdą statystykę wzmacnia najwyżej raz i nigdy dwa takie ruchy z rzędu); zmienione statystyki widać pod paskiem życia (👊+1 💨+1).
- **Karty** z zestawu „Pokémon 151” (Scarlet & Violet, 2023), dla Horyzontów z innych zestawów (`tools/pick_cards.js`);
  niezłapane: rewers z sylwetką. U góry przełącznik 🎨 Pokémony / 🃏 Karty
  (siatka i karta Pokémona); dotknij karty lub obrazka → pełny ekran.
  Okno Pokémona: przyciski form (⚪ zwykły / 🧬 Mega / 💎 Tera — obrazek, typy i statystyki), linia ewolucji z obrazkami (dotknij → ten Pokémon),
  ciekawostka, waga i wzrost pod „📖 Więcej”.
  🎨 **Kolorowanka** (przycisk w oknie złapanego Pokémona, `js/paint.js`): kontury liczone z grafiki (piksele ciemniejsze od otoczenia), 🖍️ kredka nie wychodzi z pola, 🖌️ pędzel, 🧽 gąbka kryje też kontury, 🪄 magia = prawdziwe kolory, 3 grubości (pod obrazkiem, przy palecie), 26 kolorów + błyszczące złoto, ⬜ od nowa; bez zapisu (zrzut ekranu). Demo bez aplikacji: `node tools/paint_demo.js`.
  W oknie złapanego Pokémona 🃏 wszystkie jego karty do obejrzenia (ze wszystkich zestawów, bez powtórek tej samej karty w innej grafice): najpierw VMAX, VSTAR, Mega, ex, GX, V, inne specjalne, potem zwykłe, w grupach od największego HP (`allCards` w `tools/pick_cards.js`).
- **Walka kartami** (🃏 w oknie Pokémona) — uproszczone zasady Battle Academy: drużyna 3 Pokémonów Podstawowych, co turę
  energia (dochodzi sama; gdy nie ma nic do zrobienia, tura kończy się sama), ewolucja (tylko w złapane — komputer też, żeby było uczciwie), odwrót, ataki z prawdziwym kosztem i obrażeniami, słabość ×2, 3 nagrody (ex daje 2).
  Efekty z opisu ataku (wzorce w `tools/build_species.js`): stany (☠️ 🔥 💤 ⚡ 💫, jak w grze), leczenie, obrażenia na ławce i w siebie,
  zrzut energii (swojej i rywala), 😮‍💨 odpoczynek po mocnym ataku, 🛡️ ochrona w turze rywala, „×” / „+” wg opisu (monety, energia, rany,
  ławka, stan rywala, ex…; bez rozpoznanego opisu: rzut monetą). Energia po ataku zostaje — jak w prawdziwych kartach. Po 60 turach koniec czasu.
- **Trening** — Twój Pokémon (🙂 Ty) zdobywa EXP po każdej walce na arenie: za wygraną zależnie od siły rywala (równy ~25, słabeusz ~1–3,
  silniejszy do 50), za przegraną trochę. 50 EXP = poziom wyżej (statystyki jak w grach), limit poziom 60 (⭐10). Wytrenowane mają znaczek ⭐N (na kafelkach w Pokédexie linijka ⭐N · EXP),
  w karcie pasek EXP; strojenie: `TRAIN` w `js/battle.js`. Walka kartami bez zmian.
  Każda ⭐ odblokowuje też późniejsze ruchy z gry: ⭐N = ruchy do poziomu 50 + 5·N (⭐2 → do 60, ⭐10 → do 100), np. Charizard ⭐3 Ognisty Szturm,
  Mewtwo ⭐5 Psychiczne Uderzenie; po walce „✨ nowy ruch”. Statystyki dalej tylko do poziomu 60.
- **Tryb rodzica** — przytrzymaj ⚙️ przez sekundę: dotknięcie kafelka łapie albo wypuszcza Pokémona, trening wł./wył. (wyłączony: wszyscy na poziomie 50, EXP zostaje), zerowanie treningu, zapis/odczyt pliku, reset.

## Uruchomienie

Otwórz `index.html` w przeglądarce — bez budowania. Obrazki i głosy ładują się z repozytoriów [PokeAPI](https://github.com/PokeAPI), karty z [pokemontcg.io](https://pokemontcg.io) (potrzebny internet przy pierwszym obejrzeniu).

## Struktura

| plik | co robi |
|---|---|
| `js/species.js` | Pokédex (generowany: `node tools/fetch.js && node tools/build_species.js`; polskie teksty w `tools/pl.json`, nazwy ataków w `tools/attacks_pl.json`, ruchów w `tools/moves_pl.json`) |
| `js/battle.js` | typy, stany, tereny, silnik walki i komputer, bez DOM; strojenie: `TUNE`, potem `node tools/sim.js` |
| `js/cards.js` | zasady walki kartami, bez DOM; `node tools/sim_cards.js` — długość gier komputer vs komputer |
| `js/paint.js`, `css/paint.css` | kolorowanka: kontury i pola z grafiki, narzędzia; bez DOM aplikacji (`Paint.open(host, src)`) |
| `js/app.js` | interfejs: łowy, Pokédex, karty, arena, walka kartami, tryb rodzica |
| `js/arena3d.js`, `vendor/three.min.js` | widok walki 3D na terenie low-poly: modele z gier ([Pokemon-3D-api](https://github.com/Pokemon-3D-api/assets), z CDN, z animacjami, jeśli są), bez nich wytłoczone grafiki |
| `js/sfx.js`, `sounds/` | odgłosy walki (CC0) |

Zrzuty ekranu: `node tools/ui_shot.js [ui_steps_3d.json | ui_steps_cards.json]` → `tmp/`. Walka kartami na telefonie bez przewijania: `node tools/duel_fit.js 393 740`.
Karty TCG do druku (PDF 3×3 na A4, prawdziwy rozmiar, linijka do kalibracji skali): `python3 tools/print_cards.py tools/ba2020_missing.txt [--scale 1.02] [--calibrate]` — lista: ilość, zestaw, numer; szukanie innych kart: `--find pikachu [--set 151] [--preview]`.

`tools/` — skrypty i dane źródłowe (w repo); `tmp/` — cache i wyniki (`tmp/pokeapi/`, `tmp/en.json`, zrzuty), poza repo.

Pokémon © Nintendo / Game Freak / The Pokémon Company. Fanowska, niekomercyjna gra dla dzieci.
