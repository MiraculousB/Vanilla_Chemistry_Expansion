# The dry condenser / still pictures (PR #8 art) showed their coil in teal glass, so dry and filled (blue) looked
# alike. Where the dry picture differs from the matching water one (the coil tube only), its teal is turned into
# vanilla grey glass, so a dry condenser reads as an empty coil.
# usage: python dry_coil.py TEXTURES_ITEMS_DIR PREVIEW_PNG
import sys
from PIL import Image

PAIRS = [
    ("vce_condenser_dry", "vce_condenser_water"),
    ("vce_still_dry", "vce_still_water"),
    ("vce_still_b_dry", "vce_still_b_water"),
]
# teal glass -> vanilla grey glass (light to dark); anything else is left as it is
GREY = {
    (0x67, 0xaa, 0xa5): (0xa8, 0xae, 0xa5),
    (0x45, 0x91, 0x8b): (0x80, 0x92, 0x9b),
    (0x2f, 0x75, 0x6f): (0x5f, 0x68, 0x68),
    (0x27, 0x56, 0x54): (0x44, 0x46, 0x4c),
}


def main():
    folder, preview = sys.argv[1], sys.argv[2]
    tiles = []
    for dry_name, wet_name in PAIRS:
        dry = Image.open(f"{folder}/{dry_name}.png").convert("RGBA")
        wet = Image.open(f"{folder}/{wet_name}.png").convert("RGBA")
        before = dry.copy()
        dp, wp = dry.load(), wet.load()
        changed = 0
        for y in range(dry.height):
            for x in range(dry.width):
                d = dp[x, y]
                if d != wp[x, y] and d[3] > 0 and d[:3] in GREY:
                    dp[x, y] = GREY[d[:3]] + (d[3],)
                    changed += 1
        dry.save(f"{folder}/{dry_name}.png")
        print(f"{dry_name}: {changed} px")
        tiles += [before, dry, wet]
    S = 6
    w = max(t.width for t in tiles) * S
    h = max(t.height for t in tiles) * S
    sheet = Image.new("RGBA", ((w + 12) * 3, (h + 12) * len(PAIRS)), (58, 63, 74, 255))
    for i, t in enumerate(tiles):
        sheet.alpha_composite(t.resize((t.width * S, t.height * S), Image.NEAREST), ((i % 3) * (w + 12), (i // 3) * (h + 12)))
    sheet.save(preview)


if __name__ == "__main__":
    main()
