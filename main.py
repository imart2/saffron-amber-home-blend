"""One-line entry for make.fun bounty u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670."""
import os

ENTRY = "Saffron-Amber Home Blend (inspired by Baccarat Rouge 540, not the commercial formula)\n\nBuy pre-diluted aroma materials from a perfumery supplier. For ~5 ml concentrate (100 drops), add base first, then heart, then top:\n30 drops amberwood accord, 20 ambroxan 10%, 15 ethyl maltol 10% (sugar-cane sweetness), 8 Atlas cedar, 6 fir balsam, 3 ambergris accord, 3 oakmoss absolute 10%, 7 jasmine absolute 10%, 8 saffron accord.\nStir, cap, rest 7 days in the dark. Dilute with 20 ml perfumer's alcohol for a ~20% eau de parfum. Macerate 3–4 weeks cool and dark, shaking daily the first week; it has settled when the saffron's sharp edge rounds into warm amber-sugar. Filter if cloudy.\nPatch-test first; alcohol is flammable, so mix ventilated, away from flame. Wear 1–2 sprays only — it projects and causes nose-blindness fast. Store upright, cool and dark."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
