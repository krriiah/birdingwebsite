#!/usr/bin/env python3
"""Rebuilds scripts/ebird_data.py from a fresh eBird "Download my data" export.

Usage:
    python3 scripts/import_ebird.py path/to/MyEBirdData.csv
    python3 scripts/build.py          # regenerate the site with the new data

Get a fresh export from https://ebird.org/downloadMyData (emailed as a zip;
unzip it first — this script wants the MyEBirdData.csv inside).

This script does two things a plain scrape can't do safely: it runs entirely
on your own exported data (no ToS questions), and it keeps species grouped
into the same life-list categories every time, instead of re-guessing.

New species since the last export land in GROUPS automatically if they match
an existing common name; a genuinely new species (not seen in a prior import)
will stop the script with a clear list — add it to GROUPS below and rerun.
New *locations* don't need a mapping; they just show up with their eBird name
unless you add a friendlier one to LOC_SHORT.
"""
import csv
import re
import sys

# ---------------------------------------------------------------------------
# Species -> display group. Every species in your export must appear in
# exactly one of these lists, or the import stops and tells you which ones
# are missing. Group names are shown as-is on the site (species.html shelves,
# the home page "Browse" row, and each species page's breadcrumb).
# ---------------------------------------------------------------------------
GROUPS = {
    "Ducks & Geese": ["Canada Goose", "Wood Duck", "Indian Spot-billed Duck", "Mallard", "American Black Duck",
                      "Hooded Merganser", "Lesser Whistling-Duck", "Garganey", "Northern Shoveler"],
    "Pheasants & Junglefowl": ["Gray Junglefowl"],
    "Pigeons & Doves": ["Rock Pigeon", "Spotted Dove", "Mourning Dove"],
    "Cuckoos & Coucals": ["Greater Coucal", "Asian Koel"],
    "Swifts & Hummingbirds": ["Little Swift", "Asian Palm Swift", "Ruby-throated Hummingbird", "Rufous Hummingbird"],
    "Rails, Gallinules & Coots": ["Eurasian Coot", "Gray-headed Swamphen", "White-breasted Waterhen", "Eurasian Moorhen"],
    "Shorebirds & Gulls": ["Black-winged Stilt", "Red-wattled Lapwing", "Laughing Gull", "Bronze-winged Jacana", "Common Sandpiper", "Wood Sandpiper",
                           "Little Ringed Plover", "Jack Snipe"],
    "Grebes": ["Little Grebe"],
    "Storks": ["Asian Openbill", "Painted Stork"],
    "Cormorants & Darters": ["Oriental Darter", "Little Cormorant", "Great Cormorant", "Indian Cormorant"],
    "Herons, Egrets & Ibis": ["Little Egret", "Indian Pond-Heron", "Medium Egret", "Purple Heron", "Black-headed Ibis",
                             "Glossy Ibis", "Gray Heron", "Eastern Cattle-Egret"],
    "Raptors & Owls": ["Turkey Vulture", "Black-winged Kite", "Shikra", "Cooper's Hawk", "Red-tailed Hawk", "Black Kite",
                       "Brahminy Kite", "Bald Eagle", "Spotted Owlet", "Western Marsh Harrier", "Booted Eagle"],
    "Bee-eaters, Kingfishers, Hornbills & Barbets": ["Indian Gray Hornbill", "Asian Green Bee-eater",
                                                      "White-throated Kingfisher", "Common Kingfisher", "Belted Kingfisher", "White-cheeked Barbet",
                                                      "Blue-tailed Bee-eater", "Pied Kingfisher", "Coppersmith Barbet"],
    "Woodpeckers": ["Red-bellied Woodpecker", "Downy Woodpecker", "White-naped Woodpecker"],
    "Parakeets": ["Rose-ringed Parakeet", "Plum-headed Parakeet"],
    "Orioles, Ioras, Drongos & Shrikes": ["Indian Golden Oriole", "Common Iora", "Black Drongo", "Ashy Drongo", "Brown Shrike",
                                          "Spot-breasted Fantail", "Long-tailed Shrike"],
    "Crows & Jays": ["Blue Jay", "Rufous Treepie", "House Crow", "American Crow", "Large-billed Crow"],
    "Tits & Larks": ["Black-capped Chickadee", "Tufted Titmouse", "Asian Tit", "Jerdon's Bushlark", "Oriental Skylark"],
    "Swallows": ["Barn Swallow", "Eastern Red-rumped Swallow"],
    "Bulbuls, Warblers & White-eyes": ["Common Tailorbird", "Ashy Prinia", "Red-whiskered Bulbul",
                                        "Red-vented Bulbul", "Indian White-eye", "Greenish Warbler",
                                        "Zitting Cisticola", "Booted Warbler", "Sedge Warbler", "Paddyfield Warbler",
                                        "Clamorous Reed Warbler", "Common Grasshopper Warbler"],
    "Nuthatches": ["White-breasted Nuthatch"],
    "Starlings, Mynas & Thrushes": ["European Starling", "Common Myna", "Gray Catbird", "Eastern Bluebird",
                                     "American Robin", "Oriental Magpie-Robin", "Pied Bushchat",
                                     "Chestnut-tailed Starling", "Jungle Myna", "Rosy Starling", "Bluethroat", "Siberian Stonechat"],
    "Sparrows, Wagtails & Waxwings": ["House Sparrow", "White-browed Wagtail", "Gray Wagtail", "Cedar Waxwing",
                                      "White Wagtail", "Western Yellow Wagtail", "Paddyfield Pipit"],
    "New World Sparrows & Finches": ["House Finch", "American Goldfinch", "Song Sparrow", "Chipping Sparrow", "White-throated Sparrow"],
    "Cardinals & Blackbirds": ["Northern Cardinal", "Red-winged Blackbird", "Rusty Blackbird", "Common Grackle"],
    "Sunbirds, Flowerpeckers & Munias": ["Pale-billed Flowerpecker", "Purple-rumped Sunbird", "Purple Sunbird", "Loten's Sunbird",
                                          "Scaly-breasted Munia", "White-rumped Munia"],
}

# eBird "spuh"/form entries that should fold into a base species instead of
# appearing as their own life-list entry (e.g. "Rock Pigeon (Feral Pigeon)").
MERGE_TO_BASE = {
    "Rock Pigeon (Feral Pigeon)": "Rock Pigeon",
}

# Sightings that aren't in the eBird export: birds Krish photographed and named
# but hasn't logged. They're added on every import, so a new export doesn't wipe
# them. Once the same bird on the same day is in the export, the entry here is
# skipped automatically (and can be deleted).
# (common name, scientific name, eBird taxonomic order, date, location, count)
EXTRA_SIGHTINGS = [
    ("Eastern Cattle-Egret", "Ardea coromanda", 7790, "2026-12-24", "Kasavanahalli Kere", 1),   # DSC00923
    ("Purple Sunbird", "Cinnyris asiaticus", 30617.5, "2026-12-22", "Devarabisana Halli Lake", 1),   # DSC00761
    ("House Finch", "Haemorhous mexicanus", 32861.0, "2026-12-08", "PSU Arboretum", 1),   # DSC00430
    # Krish confirmed both IDs from the photos (27 Dec). The order numbers are only
    # approximate: they just place each bird next to its closest relative.
    ("Wood Sandpiper", "Tringa glareola", 6180, "2026-12-25", "Mullur Kere", 1),   # DSC01370
    ("Ashy Drongo", "Dicrurus leucophaeus", 20540, "2026-12-25", "Mullur Kere", 1),   # DSC01333
    # Confirmed from the photos, 2 Jan
    ("Paddyfield Pipit", "Anthus rufulus", 31998, "2026-12-31", "Bellandur Kere", 1),   # DSC02766
    ("Wood Sandpiper", "Tringa glareola", 6178, "2026-12-31", "Bellandur Kere", 1),   # DSC02851
]

# Sightings logged on eBird under the wrong bird, corrected here from the photos (Krish
# agreed to each). The date, place and count stay as logged. Once the checklist itself
# is fixed on eBird, the entry here simply stops matching and can be deleted.
# (date, name in the export): (right common name, scientific name, approximate eBird order)
CORRECTIONS = {
    ("2026-12-27", "Eastern Red-rumped Swallow"): ("Barn Swallow", "Hirundo rustica", 24300),   # DSC01912
}

# Verbose eBird hotspot names get a friendlier display name. Anything not
# listed here is used exactly as eBird has it — still accurate, just longer.
LOC_SHORT = {
    "Sapsucker Woods--Parking lot area": "Sapsucker Woods",
    "Saul Kere / Sowl Kere": "Saul Kere",
    "Devarabisana halli lake": "Devarabisana Halli Lake",
    "Central Park--The Pond and Hallett Sanctuary": "Central Park",
    "PSU Arboretum--Bird and Pollinator Garden [garden observations only]": "PSU Arboretum",
    "PSU Arboretum--Botanic Gardens (overall)": "PSU Arboretum",
    "Phase 3, Aadarsh Palm Retreat": "Aadarsh Palm Retreat",
}


def slugify(name):
    s = name.lower().replace("'", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)

    with open(sys.argv[1], newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit("No rows found in %s" % sys.argv[1])

    species = {}
    for r in rows:
        fix = CORRECTIONS.get((r["Date"], r["Common Name"]))
        if fix:
            r["Common Name"], r["Scientific Name"], r["Taxonomic Order"] = fix
        cn = MERGE_TO_BASE.get(r["Common Name"], r["Common Name"])
        sci = r["Scientific Name"] if cn == r["Common Name"] else species.get(cn, {}).get("sci") or r["Scientific Name"]
        d = species.setdefault(cn, {"sci": sci, "order": float(r["Taxonomic Order"]), "sightings": []})
        d["order"] = min(d["order"], float(r["Taxonomic Order"]))
        loc = LOC_SHORT.get(r["Location"], r["Location"])
        count = int(r["Count"]) if r["Count"].isdigit() else 1
        d["sightings"].append((r["Date"], loc, count))

    for cn, sci, order, day, loc, count in EXTRA_SIGHTINGS:
        d = species.setdefault(cn, {"sci": sci, "order": float(order), "sightings": []})
        if any(s[0] == day for s in d["sightings"]):
            print("Note: %s on %s is in the export now; its EXTRA_SIGHTINGS line can go." % (cn, day))
        else:
            d["sightings"].append((day, loc, count))

    grouped = {name: group for group, names in GROUPS.items() for name in names}
    unmapped = sorted(set(species) - set(grouped))
    if unmapped:
        sys.exit(
            "These species aren't in any GROUPS list yet — add each to a group in\n"
            "scripts/import_ebird.py (pick whichever existing group fits best, or\n"
            "start a new one) and rerun:\n\n  - " + "\n  - ".join(unmapped)
        )

    for d in species.values():
        d["sightings"].sort(key=lambda s: s[0], reverse=True)

    # shelves are shown in real taxonomic order (each group's earliest
    # species), not the order GROUPS happens to be typed in below — so this
    # stays correct even as you add new groups or species over time.
    group_order = {}
    for group, names in GROUPS.items():
        present = [n for n in names if n in species]
        if present:
            group_order[group] = min(species[n]["order"] for n in present)

    slugs_seen = {}
    lines = ["FAMILIES = ["]
    for group in sorted(group_order, key=lambda g: group_order[g]):
        names = [n for n in GROUPS[group] if n in species]
        if not names:
            continue
        names.sort(key=lambda n: species[n]["order"])
        lines.append('    ("%s", [' % group)
        for n in names:
            d = species[n]
            slug = slugify(n)
            if slug in slugs_seen:
                sys.exit("Slug collision: %r and %r both slugify to %r" % (n, slugs_seen[slug], slug))
            slugs_seen[slug] = n
            sightings_str = ", ".join('("%s", "%s", %d)' % s for s in d["sightings"])
            lines.append('        ("%s", "%s", "%s",' % (slug, n.replace('"', '\\"'), d["sci"]))
            lines.append("         [%s])," % sightings_str)
        lines.append("    ]),")
    lines.append("]")

    patches = {}
    for d in species.values():
        for _, loc, _ in d["sightings"]:
            patches[loc] = patches.get(loc, 0) + 1
    patch_list = sorted(patches.items(), key=lambda kv: -kv[1])
    lines.append("")
    lines.append("PATCHES = [")
    for loc, n in patch_list:
        lines.append('    ("%s", %d),' % (loc.replace('"', '\\"'), n))
    lines.append("]")

    header = '''"""Real data imported from an eBird "Download my data" CSV export.

Generated by scripts/import_ebird.py — do not hand-edit FAMILIES or PATCHES
here; re-run the importer against a fresh export instead. Everything else
in the site (bio copy, gear, field notes) lives in scripts/build.py.
"""

'''
    with open("scripts/ebird_data.py", "w", encoding="utf-8") as f:
        f.write(header + "\n".join(lines) + "\n")

    total_observations = sum(len(d["sightings"]) for d in species.values())
    print("Wrote scripts/ebird_data.py: %d species, %d observations, %d locations."
          % (len(species), total_observations, len(patches)))
    print("Now run: python3 scripts/build.py")


if __name__ == "__main__":
    main()
