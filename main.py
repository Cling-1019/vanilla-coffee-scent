import os

LINE = """VANILLA-COFFEE ROOM SCENT (stovetop simmer)
You need: 500ml water, 2 tbsp ground coffee, 1 tsp vanilla extract, 1 cinnamon stick (or 1/2 tsp ground cinnamon), 2 strips of orange peel, and a small saucepan.
1. Add everything to the pan and bring to a gentle boil.
2. Turn to the lowest simmer. Top up with 100ml water every 30 minutes; simmer up to 2 hours.
3. Turn off the heat and let it sit 10 minutes before straining into a heatproof bowl if you like.
It smells like a cozy cafe at opening time: warm roasted coffee first, then soft vanilla and a whisper of orange.
Room scent only - do not apply to skin, and never leave a simmering pan unattended."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
