"""Maps species slugs to real photo files.

Never touched by scripts/import_ebird.py — this is yours to edit by hand and
it survives every eBird re-import.

How to add a photo:
  1. Drop the image file into images/species/ (e.g. images/species/black-kite.jpg)
  2. Add a line below: "black-kite": ["black-kite.jpg"],
  3. Run: python3 scripts/build.py

Got more than one photo of the same bird — a female, a juvenile, just another
good shot? List them all. The FIRST one in the list is the one that's
"featured" — it's what shows as the hero photo on that bird's page, and
anywhere else that bird appears (home page, species grid). Every other photo
in the list shows in a small gallery below the hero, on that bird's own page
only. Reorder the list any time to change which photo is featured.

    "black-kite": ["black-kite-flying.jpg", "black-kite-perched.jpg"],

A single photo also works written as a plain string, no brackets needed:

    "black-kite": "black-kite.jpg",

The key is the species slug — the same one in the page's URL
(/species/black-kite.html -> "black-kite").
"""

PHOTOS = {
    "northern-cardinal": ["northern-cardinal.jpg", "northern-cardinal-2.jpg"],
    "ruby-throated-hummingbird": ["ruby-throated-hummingbird-flight.jpg",
                                 "ruby-throated-hummingbird-flower.jpg", "ruby-throated-hummingbird-perched.jpg"],
    "american-robin": ["american-robin-4.jpg", "american-robin-3.jpg", "american-robin-2.jpg", "american-robin-5.jpg"],
    "eastern-bluebird": ["eastern-bluebird-perched.jpg", "eastern-bluebird-flight.jpg"],
    "american-black-duck": "american-black-duck.jpg",
    "song-sparrow": ["song-sparrow-2.jpg", "song-sparrow.jpg"],
    "american-goldfinch": ["american-goldfinch-sunflower.jpg",
                           "american-goldfinch-blue.jpg",
                           "american-goldfinch-flight.jpg", "american-goldfinch-feeding.jpg",
                           "american-goldfinch-seed.jpg",
                           "american-goldfinch-stem.jpg", "american-goldfinch-autumn.jpg"],
    "mourning-dove": ["mourning-dove.jpg", "mourning-dove-2.jpg"],
    "house-sparrow": ["house-sparrow-2.jpg", "house-sparrow.jpg", "house-sparrow-3.jpg"],

    # Saul Kere, 22 May 2026 — Nikon Coolpix
    "rufous-treepie": ["rufous-treepie.jpg", "rufous-treepie-2.jpg"],
    "spotted-owlet": ["spotted-owlet-2.jpg", "spotted-owlet.jpg"],
    "red-whiskered-bulbul": ["red-whiskered-bulbul.jpg"],
    "indian-pond-heron": ["indian-pond-heron.jpg", "indian-pond-heron-3.jpg"],
    "purple-heron": ["purple-heron.jpg", "purple-heron-2.jpg", "purple-heron-4.jpg"],
    "pied-bushchat": ["pied-bushchat-6.jpg", "pied-bushchat-5.jpg", "pied-bushchat.jpg", "pied-bushchat-7.jpg",
                      "pied-bushchat-2.jpg", "pied-bushchat-3.jpg",
                      "pied-bushchat-4-crop.jpg", "pied-bushchat-4.jpg"],
    "black-drongo": ["black-drongo-4.jpg",
                     "black-drongo-5.jpg", "black-drongo-6.jpg", "black-drongo-7.jpg", "black-drongo-8.jpg", "black-drongo-9.jpg"],
    "common-myna": "common-myna.jpg",
    "great-cormorant": ["great-cormorant-2.jpg", "great-cormorant.jpg"],
    "purple-rumped-sunbird": ["purple-rumped-sunbird-3.jpg", "purple-rumped-sunbird-4.jpg"],

    # Saul Kere, 17 May 2026 + Valley School / Aadarsh Palm Retreat, 24 May 2026
    # 1 = adult passing a berry to a begging juvenile; 2 = the pair again
    "white-cheeked-barbet": ["white-cheeked-barbet.jpg", "white-cheeked-barbet-2.jpg",
                             "white-cheeked-barbet-3.jpg"],
    "rose-ringed-parakeet": ["rose-ringed-parakeet.jpg", "rose-ringed-parakeet-2.jpg", "rose-ringed-parakeet-4.jpg"],
    "spotted-dove": ["spotted-dove-2.jpg", "spotted-dove-3.jpg"],
    "oriental-magpie-robin": "oriental-magpie-robin.jpg",
    "black-winged-kite": ["black-winged-kite-3-crop.jpg", "black-winged-kite-3.jpg", "black-winged-kite.jpg"],
    "shikra": ["shikra.jpg", "shikra-4.jpg"],
    "jerdons-bushlark": ["jerdons-bushlark.jpg"],
    "red-vented-bulbul": "red-vented-bulbul.jpg",

    # Saul Kere, 22 May 2026 (the wider set)
    "black-kite": ["black-kite.jpg", "black-kite-4.jpg", "black-kite-5.jpg", "black-kite-6.jpg"],
    "gray-headed-swamphen": ["gray-headed-swamphen-3.jpg", "gray-headed-swamphen.jpg",
                             "gray-headed-swamphen-4.jpg"],
    "red-wattled-lapwing": ["red-wattled-lapwing.jpg", "red-wattled-lapwing-2.jpg", "red-wattled-lapwing-3.jpg"],   # -3 is DSC01839
    "little-egret": "little-egret.jpg",
    "white-browed-wagtail": ["white-browed-wagtail-2.jpg"],

    # Pennsylvania / New York, August 2026 — Sony a6700
    "european-starling": ["european-starling-crop.jpg", "european-starling-full.jpg",
                          "european-starling.jpg", "european-starling-2.jpg"],
    "rock-pigeon": ["rock-pigeon.jpg"],
    # cedar-waxwing-2 (DSC06832) and american-crow (DSC06772) were two of the six
    # "unidentified" 9 Aug frames in ~/Downloads/owie, worked out on 10 Nov. The crow
    # is American on your say-so (the photo alone can't rule out Fish Crow).
    "cedar-waxwing": ["cedar-waxwing.jpg", "cedar-waxwing-2.jpg"],
    "american-crow": "american-crow.jpg",

    # September–October 2026 — Sony a6700 (originals in ~/Desktop/sept; DSC numbers below).
    # Goldfinch got extra photos behind its hero; the new robin (DSC08031), house sparrow
    # (DSC08010) and cardinal (DSC07979) now lead their lists; Red-tailed Hawk is a new page.
    #   goldfinch: DSC08189 flight, DSC08131 feeding, DSC08449 seed (6-7 Sep),
    #              DSC08353 stem (7 Sep), DSC08630 autumn plumage (5 Oct)
    #   robin DSC08031 · house sparrow DSC08010, DSC08017 · cardinal DSC07979 (6 Sep)
    #   hawk DSC08741 soaring, DSC08665 perched, DSC08666 taking off (5 Oct)
    "red-tailed-hawk": ["red-tailed-hawk-4.jpg", "red-tailed-hawk.jpg",
                        "red-tailed-hawk-6.jpg"],

    # 13 Aug 2026, an outing with no eBird checklist (~/Downloads/owie, DSC06960)
    "chipping-sparrow": "chipping-sparrow.jpg",

    # Bengaluru, 24-27 May 2026 — Nikon Coolpix P1000, the originals of photos you'd put
    # on eBird (~/Desktop/ebird photos). Left out: "bee eater 2" (two small birds on the
    # same perch as -2, buildings behind).
    "asian-green-bee-eater": ["asian-green-bee-eater.jpg", "asian-green-bee-eater-2.jpg",
                              "asian-green-bee-eater-3.jpg", "asian-green-bee-eater-4.jpg",
                              "asian-green-bee-eater-5.jpg", "asian-green-bee-eater-6.jpg"],
    "black-winged-stilt": ["black-winged-stilt.jpg", "black-winged-stilt-2.jpg"],
    "brahminy-kite": ["brahminy-kite-3.jpg", "brahminy-kite.jpg", "brahminy-kite-2.jpg", "brahminy-kite-4.jpg", "brahminy-kite-5.jpg"],
    "eurasian-coot": ["eurasian-coot-2.jpg", "eurasian-coot-3.jpg"],
    "greater-coucal": ["greater-coucal.jpg"],
    "medium-egret": ["medium-egret.jpg", "medium-egret-2.jpg", "medium-egret-3.jpg"],
    "asian-openbill": ["asian-openbill.jpg", "asian-openbill-2.jpg", "asian-openbill-3.jpg"],
    "painted-stork": ["painted-stork-2.jpg", "painted-stork-3.jpg"],
    "scaly-breasted-munia": "scaly-breasted-munia.jpg",
    "indian-spot-billed-duck": ["indian-spot-billed-duck.jpg", "indian-spot-billed-duck-2.jpg", "indian-spot-billed-duck-3.jpg"],
    "white-breasted-waterhen": ["white-breasted-waterhen.jpg", "white-breasted-waterhen-2.jpg"],
    "white-throated-kingfisher": ["white-throated-kingfisher-2.jpg", "white-throated-kingfisher.jpg", "white-throated-kingfisher-3.jpg", "white-throated-kingfisher-4.jpg"],

    # October 2026 — Sony a6700. PSU Arboretum, 21-25 Oct (~/Desktop/oct), and Sapsucker
    # Woods, Ithaca, 30-31 Oct (~/Desktop/ithaca 1). The new perched Red-tailed Hawk (25 Oct)
    # leads its list because you labelled it the hero; the new robin (american-robin-5, 25 Oct)
    # stays behind the current robin hero -- your call, 2 Nov.
    "black-capped-chickadee": ["black-capped-chickadee-2.jpg", "black-capped-chickadee.jpg"],
    "blue-jay": ["blue-jay-3.jpg", "blue-jay-2.jpg"],
    "coopers-hawk": ["coopers-hawk-crop.jpg", "coopers-hawk.jpg"],
    "canada-goose": ["canada-goose.jpg", "canada-goose-2.jpg"],
    "mallard": ["mallard.jpg", "mallard-2.jpg", "mallard-3.jpg"],
    "hooded-merganser": ["hooded-merganser-crop.jpg", "hooded-merganser.jpg", "hooded-merganser-2.jpg"],
    "turkey-vulture": ["turkey-vulture-crop.jpg", "turkey-vulture.jpg"],
    "belted-kingfisher": ["belted-kingfisher-crop.jpg", "belted-kingfisher.jpg", "belted-kingfisher-2.jpg"],
    "red-bellied-woodpecker": "red-bellied-woodpecker.jpg",
    "downy-woodpecker": "downy-woodpecker.jpg",
    "tufted-titmouse": ["tufted-titmouse-crop.jpg", "tufted-titmouse.jpg"],   # gentle crop (55%)
    "white-breasted-nuthatch": ["white-breasted-nuthatch.jpg", "white-breasted-nuthatch-crop.jpg",
                                "white-breasted-nuthatch-2.jpg"],
    "red-winged-blackbird": ["red-winged-blackbird.jpg", "red-winged-blackbird-2.jpg"],
    "rusty-blackbird": ["rusty-blackbird-crop.jpg", "rusty-blackbird.jpg"],
    "wood-duck": ["wood-duck-crop.jpg", "wood-duck-full.jpg"],
    # November-December 2026 -- Sony a6700 (~/Desktop/august +/JPEG): Colyer Lake 3 Nov,
    # Devarabisana Halli Lake 22 Dec, Kasavanahalli Kere 24 Dec. The camera was still on US
    # time in India (10.5 hours behind), so its "21 Dec" / "23 Dec" are really the 22nd and
    # 24th; photo_dates.json has the corrected dates. More of the batch sits behind the
    # existing main photos of other birds above. DSC numbers:
    #   bald-eagle 00280 · bald-eagle-2 00333 · red-wattled-lapwing-2 00511 · little-grebe 00568
    #   indian-spot-billed-duck-2 00583 · white-throated-kingfisher-2 00911 · white-throated-kingfisher-3 00917 · white-throated-kingfisher-4 00605
    #   brahminy-kite-3 00686 · brahminy-kite-4 00687 · brahminy-kite-5 00655 · little-cormorant 00816
    #   little-cormorant-2 00860 · gray-heron 00836 · gray-headed-swamphen-4 00840 · eurasian-coot-2 00843
    #   house-crow 00850 · common-kingfisher 00905 · common-kingfisher-2 00898 · glossy-ibis 00932
    #   glossy-ibis-2 00958 · oriental-darter 00971 · purple-rumped-sunbird-3 00994 · medium-egret-2 01016
    "bald-eagle": ["bald-eagle.jpg"],
    "eastern-cattle-egret": ["eastern-cattle-egret.jpg"],   # DSC00923. NOT DSC01038 (taking off): kept off the site for a competition
    # DSC00761, 00737, 00719
    "purple-sunbird": ["purple-sunbird.jpg", "purple-sunbird-2.jpg", "purple-sunbird-3.jpg"],
    "house-finch": ["house-finch.jpg"],   # DSC00430, PSU Arboretum, 8 Dec
    "little-grebe": ["little-grebe-2.jpg", "little-grebe.jpg", "little-grebe-3.jpg"],
    "little-cormorant": ["little-cormorant.jpg", "little-cormorant-2.jpg"],
    "gray-heron": ["gray-heron.jpg", "gray-heron-2.jpg"],
    "house-crow": ["house-crow.jpg"],
    "common-kingfisher": ["common-kingfisher-3.jpg", "common-kingfisher.jpg", "common-kingfisher-2.jpg",
        # 26 Dec evening: on the lilies DSC01837, 01714, 01786, 01798; by the fountain 01679
        "common-kingfisher-4.jpg", "common-kingfisher-5.jpg",
        "common-kingfisher-6.jpg", "common-kingfisher-7.jpg", "common-kingfisher-8.jpg"],
    "glossy-ibis": ["glossy-ibis.jpg", "glossy-ibis-2.jpg", "glossy-ibis-3.jpg"],
    "oriental-darter": ["oriental-darter.jpg", "oriental-darter-2.jpg"],
    # 24 Dec evening (Saul Kere) and 25 Dec 2026 (Mullur Kere) -- Sony a6700, from ~/photo picks.
    # DSC numbers: bronze-winged-jacana 01054 · pied-kingfisher 01124 · chestnut-tailed-starling 01238 · white-naped-woodpecker 01286 · white-naped-woodpecker-2 01318 · white-naped-woodpecker-3 01299 · coppersmith-barbet 01352 · coppersmith-barbet-2 01407 · jungle-myna 01383
    #   western-marsh-harrier 01498 · western-marsh-harrier-2 01494 · western-marsh-harrier-3 01482 · lesser-whistling-duck 01640 · garganey 01647 · northern-shoveler 01623 · northern-shoveler-2 01581
    #   purple-heron-4 01051 · black-drongo-4 01122 · black-drongo-5 01659 · white-breasted-waterhen-2 01134 · white-browed-wagtail-2 01209 · little-grebe-2 01536 · little-grebe-3 01523 · indian-spot-billed-duck-3 01638 · black-kite-4 01616
    "wood-sandpiper": ["wood-sandpiper.jpg", "wood-sandpiper-2.jpg", "wood-sandpiper-3.jpg", "wood-sandpiper-4.jpg"],   # DSC01370
    "ashy-drongo": ["ashy-drongo-2.jpg", "ashy-drongo.jpg"],   # DSC01333; glossy-ibis-3 is DSC01125
    # 27 Dec 2026, Saul Kere: bronze-winged-jacana-2 02219 · indian-golden-oriole 02008 · indian-golden-oriole-2 01985 · blue-tailed-bee-eater 01943 · indian-pond-heron-3 01964 · gray-wagtail 02191 · brown-shrike 02117 · pied-kingfisher-2 02226 · spotted-dove-2 02069 · spotted-dove-3 02096 · gray-heron-2 02111 · black-drongo-6 01861 · purple-rumped-sunbird-4 02220
    "indian-golden-oriole": ["indian-golden-oriole.jpg", "indian-golden-oriole-2.jpg", "indian-golden-oriole-3.jpg"],
    "blue-tailed-bee-eater": ["blue-tailed-bee-eater.jpg", "blue-tailed-bee-eater-2.jpg"],
    "gray-wagtail": ["gray-wagtail.jpg"],
    "brown-shrike": ["brown-shrike.jpg"],
    "barn-swallow": ["barn-swallow.jpg"],   # DSC01912
    "bronze-winged-jacana": ["bronze-winged-jacana-2.jpg", "bronze-winged-jacana.jpg"],
    "pied-kingfisher": ["pied-kingfisher-2.jpg", "pied-kingfisher.jpg"],
    "chestnut-tailed-starling": ["chestnut-tailed-starling.jpg"],
    "white-naped-woodpecker": ["white-naped-woodpecker.jpg", "white-naped-woodpecker-2.jpg",
                               "white-naped-woodpecker-3.jpg"],
    "coppersmith-barbet": ["coppersmith-barbet-crop.jpg", "coppersmith-barbet.jpg", "coppersmith-barbet-2.jpg"],
    "jungle-myna": ["jungle-myna.jpg"],
    "western-marsh-harrier": ["western-marsh-harrier.jpg", "western-marsh-harrier-2.jpg",
                              "western-marsh-harrier-3.jpg", "western-marsh-harrier-6.jpg", "western-marsh-harrier-5.jpg"],
    "lesser-whistling-duck": ["lesser-whistling-duck.jpg"],
    "garganey": ["garganey.jpg"],
    "northern-shoveler": ["northern-shoveler.jpg", "northern-shoveler-2.jpg"],

    # 27 Dec 2026 - 1 Jan 2027, picked by Krish on 2 Jan. DSC numbers of these and of the
    # extra photos added to other birds above the same day:
    #   pied-bushchat-2 02242 · pied-bushchat-3 02682 · pied-bushchat-4 02709 · pied-bushchat-4-crop 02709
    #   black-headed-ibis 02247 · black-headed-ibis-crop 02247 · asian-green-bee-eater-5 02325 · asian-green-bee-eater-6 02475
    #   blue-tailed-bee-eater-2 02354 · indian-golden-oriole-3 02378 · asian-tit 02408 · rosy-starling 02421
    #   indian-white-eye 02458 · indian-white-eye-crop 02458 · lotens-sunbird 02472 · lotens-sunbird-crop 02472
    #   common-tailorbird 02493 · ashy-drongo-2 02507 · common-kingfisher-8 02657 · white-wagtail 02720
    #   white-wagtail-crop 02720 · black-drongo-7 02741 · paddyfield-pipit 02766 · paddyfield-pipit-crop 02766
    #   western-yellow-wagtail 02841 · western-yellow-wagtail-crop 02841 · wood-sandpiper-2 02851 · black-winged-stilt-2 02854
    #   booted-eagle 02900 · oriental-darter-2 02955 · great-cormorant-2 02960 · eurasian-coot-3 02993
    #   rose-ringed-parakeet-4 03012
    "black-headed-ibis": ["black-headed-ibis-crop.jpg", "black-headed-ibis.jpg"],
    "booted-eagle": ["booted-eagle.jpg"],
    "asian-tit": ["asian-tit.jpg"],
    "common-tailorbird": ["common-tailorbird.jpg"],
    "indian-white-eye": ["indian-white-eye-crop.jpg", "indian-white-eye.jpg"],
    "rosy-starling": ["rosy-starling.jpg"],
    "lotens-sunbird": ["lotens-sunbird-crop.jpg", "lotens-sunbird.jpg"],
    "western-yellow-wagtail": ["western-yellow-wagtail-crop.jpg", "western-yellow-wagtail.jpg",
                               "western-yellow-wagtail-2.jpg"],
    "white-wagtail": ["white-wagtail-crop.jpg", "white-wagtail.jpg"],
    "paddyfield-pipit": ["paddyfield-pipit-crop.jpg", "paddyfield-pipit.jpg",
                         "paddyfield-pipit-2.jpg", "paddyfield-pipit-3.jpg"],

    # 2 Jan 2027, Bellandur Kere, from the 162 Krish kept (sandpipers: the sharper neighbours).
    #   long-tailed-shrike 03035 · long-tailed-shrike-2 03065 · black-kite-5 03128 · black-kite-6 03514 · shikra-4 03074
    #   medium-egret-3 03081 · painted-stork-3 03103 · booted-warbler 03126 · clamorous-reed-warbler 03139
    #   common-grasshopper-warbler 03558 · sedge-warbler 03676 · sedge-warbler-2 03678 · paddyfield-warbler 03089 · paddyfield-pipit-2 03175
    #   paddyfield-pipit-3 03423 · black-drongo-8 03339 · black-drongo-9 03182 · bluethroat 03282 · bluethroat-2 03230
    #   bluethroat-3 03309 · siberian-stonechat 03608 · siberian-stonechat-2 03530 · pied-bushchat-5 03393 · pied-bushchat-6 03402
    #   pied-bushchat-7 03375 · western-marsh-harrier-6 03503 · western-marsh-harrier-5 03494 · black-winged-kite-3 03539 · little-ringed-plover 03681
    #   little-ringed-plover-2 03684 · wood-sandpiper-3 03701 · wood-sandpiper-4 03179 · western-yellow-wagtail-2 03693
    "long-tailed-shrike": ["long-tailed-shrike.jpg", "long-tailed-shrike-2.jpg"],
    "booted-warbler": ["booted-warbler-crop.jpg", "booted-warbler.jpg"],
    "clamorous-reed-warbler": ["clamorous-reed-warbler.jpg"],   # DSC03139. NOT DSC03142: kept off the site for a competition
    "common-grasshopper-warbler": ["common-grasshopper-warbler.jpg"],
    "sedge-warbler": ["sedge-warbler-crop.jpg", "sedge-warbler.jpg", "sedge-warbler-3.jpg", "sedge-warbler-2.jpg"],
    "paddyfield-warbler": ["paddyfield-warbler.jpg"],
    # vertical main photos at Krish's request: bluethroat-4 03285 · siberian-stonechat-3 03609
    "bluethroat": ["bluethroat-4.jpg", "bluethroat.jpg", "bluethroat-2.jpg", "bluethroat-3.jpg"],
    "siberian-stonechat": ["siberian-stonechat-3.jpg", "siberian-stonechat.jpg", "siberian-stonechat-2.jpg"],
    "little-ringed-plover": ["little-ringed-plover-crop.jpg", "little-ringed-plover.jpg", "little-ringed-plover-2.jpg"],

    # "-crop" files are closer crops you okayed (2 Nov) of a photo whose bird was small in the
    # frame; the full photo always follows on the bird's page. Only a main photo or a
    # homepage photo gets cropped -- the rest stay as you shot them.
}

# Male / female / juvenile labels, by filename. The label shows on the photo on the
# bird's page and next to the date in the full-screen view. Only tag a photo when the
# bird clearly shows it -- plenty of species look alike, and those stay out of this
# list. Words allowed: male, female, juvenile, adult; join two with "and"
# ("male and female", "adult and juvenile").
PHOTO_TAGS = {
    "northern-cardinal.jpg": "male",
    "northern-cardinal-2.jpg": "male",
    "american-goldfinch-sunflower.jpg": "male",
    "american-goldfinch-blue.jpg": "male",
    "american-goldfinch-flight.jpg": "male",
    "american-goldfinch-feeding.jpg": "male",
    "american-goldfinch-seed.jpg": "male",
    "house-finch.jpg": "male",
    "red-winged-blackbird.jpg": "male",
    "red-winged-blackbird-2.jpg": "male",
    "hooded-merganser-crop.jpg": "male",
    "hooded-merganser.jpg": "male",
    "hooded-merganser-2.jpg": "male",
    "purple-sunbird.jpg": "male",
    "purple-sunbird-2.jpg": "male",
    "purple-sunbird-3.jpg": "male",
    "purple-rumped-sunbird-3.jpg": "male",
    "pied-bushchat.jpg": "male",
    "oriental-magpie-robin.jpg": "male",
    "red-bellied-woodpecker.jpg": "female",
    "common-kingfisher.jpg": "female",
    "common-kingfisher-2.jpg": "male and female",
    "common-kingfisher-3.jpg": "female",
    "common-kingfisher-4.jpg": "female",
    "common-kingfisher-5.jpg": "female",
    "common-kingfisher-6.jpg": "female",
    "common-kingfisher-7.jpg": "male",
    "purple-rumped-sunbird-4.jpg": "male",
    "indian-golden-oriole.jpg": "male",
    "indian-golden-oriole-2.jpg": "male",
    "mallard.jpg": "male and female",
    "mallard-2.jpg": "male and female",
    "mallard-3.jpg": "male and female",
    "pied-bushchat-2.jpg": "male",
    "pied-bushchat-3.jpg": "female",
    "pied-bushchat-5.jpg": "female",
    "pied-bushchat-6.jpg": "female",
    "pied-bushchat-7.jpg": "female",
    "bluethroat.jpg": "male",
    "bluethroat-4.jpg": "male",
    "siberian-stonechat-3.jpg": "male",
    "bluethroat-2.jpg": "male",
    "siberian-stonechat.jpg": "male",
    "siberian-stonechat-2.jpg": "female",
    "pied-bushchat-4-crop.jpg": "female",
    "pied-bushchat-4.jpg": "female",
    "rose-ringed-parakeet-4.jpg": "male",
    "black-kite.jpg": "juvenile",
}

# Your about-page portrait. Drop the file directly into images/ (not
# images/species/) and put its filename here — e.g. PORTRAIT = "portrait.jpg".
# Leave it as None to show a placeholder instead. Update this line any time
# you want to swap in a new photo, same as any other photo.
PORTRAIT = "portrait.jpg"

# The photo people see when a link to the site gets pasted somewhere — an
# text message, iMessage, Slack, a Google result. Put a species slug here and
# that bird's featured photo (the first one listed for it above) gets used.
#
# Leave it as None and the site falls back to whatever photo you added most
# recently — which means the preview quietly changes every time you add a
# bird. Naming one here pins it.
#
# Species pages always preview with their own bird's photo regardless; this
# is only the site-wide default, for the homepage and everything else.
SHARE_IMAGE = "american-goldfinch"

# A note on scripts/photo_dates.json: eleven of your earliest photos had no camera date
# anywhere to be found, so each carries the date of the closest eBird log of that bird --
# the latest log on or before 29 Aug 2026, by which time they were all already up. That's
# an estimate of the day, not a certainty:
#   american-black-duck 14 Jun · american-goldfinch-sunflower 29 Aug · american-robin-2 29 Aug
#   eastern-bluebird-flight 29 Aug · eastern-bluebird-perched 29 Aug · mourning-dove 29 Aug
#   northern-cardinal-2 23 Aug · house-sparrow 17 Aug · song-sparrow 17 Aug · spotted-owlet-3 22 May
#   american-goldfinch-branch 9 Aug (the same frame as -blue, whose camera date is 9 Aug)
# To correct one, just change its date in that file.
#
# Photos from outings with no eBird checklist (2, 9, 13, 14 Aug and 7, 12 Sep 2026 --
# you went out without your phone) keep their real camera date in that file, but the
# site shows the date of that bird's closest eBird sighting instead (build.py does it,
# in photo_date()). Those outings stay out of the sighting counts.
#
# The homepage shows your NEWEST photos, in a fixed pattern. It's built from
# blocks of nine photos -- six landscape and three vertical -- laid out so the
# tall ones are spread across the four columns instead of bunched up. Two
# arrangements alternate (the second is the first flipped, so the verticals sit
# one-on-the-left / two-on-the-right instead of two-on-the-left / one-on-the-right).
# Each landscape slot takes the newest landscape photo not shown yet, each vertical
# slot the newest vertical photo, so the page changes whenever you add photos --
# including extra photos of birds already on the site.
#
# "Newest" means when the photo was TAKEN: the build reads that from the camera
# the first time it sees a photo and writes it in scripts/photo_dates.json, so
# there's nothing to type. (A photo with no camera date counts as taken the day
# you added it; one whose date was never known counts as oldest.)
#
# HOME_BLOCKS is how many nine-photo blocks the page has: 2 = 18 photos.
HOME_BLOCKS = 2

# At most this many photos of any one bird IN EACH SHAPE -- so a bird can have this
# many landscape photos and this many vertical ones on the page. It stops a single
# good morning with one bird from filling the page.
HOME_PER_SPECIES = 2

# Single photos to keep off the homepage -- by filename, so the bird's OTHER
# photos can still appear. Use this for a photo that's weak or a near-twin of
# another; use HOME_EXCLUDE below to hide a whole bird.
HOME_HIDE_PHOTOS = [
    "black-winged-kite.jpg",      # the bird is a speck in a gray sky
    # Full versions of photos that have a "-crop" -- the crop goes on the homepage instead
    "belted-kingfisher.jpg",
    "tufted-titmouse.jpg",
    "hooded-merganser.jpg",
    "rusty-blackbird.jpg",
    "turkey-vulture.jpg",
    "coopers-hawk.jpg",
    "european-starling-full.jpg",
    "white-breasted-nuthatch-2.jpg",
    "blue-jay-2.jpg",             # the vertical one by the brick wall -- a bit dull
    "black-capped-chickadee.jpg", # the 25 Oct PSU one; the Ithaca larch shot is the hero
    "red-winged-blackbird.jpg",   # singing male on bare branches
    "american-goldfinch-seed.jpg", # the vertical one eating a seed on the sunflower
    "white-breasted-nuthatch.jpg", # upside down on the trunk
    "turkey-vulture-crop.jpg",     # (its full version is hidden above too)
    # Dec 2026 batch: kept off so the strongest dozen show
    "gray-headed-swamphen-4.jpg", "house-crow.jpg", "glossy-ibis.jpg", "glossy-ibis-2.jpg",
    "little-grebe.jpg", "white-throated-kingfisher-4.jpg", "red-wattled-lapwing-2.jpg",
    "white-throated-kingfisher-2.jpg",   # the horizontal one; the vertical (-3) stays
    "purple-sunbird-2.jpg", "purple-sunbird-3.jpg",   # the main one shows instead
    "brahminy-kite-4.jpg",        # half a second after -3
    # 24-25 Dec batch: small or busy ones kept to the birds' own pages
    "pied-kingfisher.jpg", "white-breasted-waterhen-2.jpg", "northern-shoveler-2.jpg",
    "white-naped-woodpecker-2.jpg", "white-naped-woodpecker-3.jpg", "black-drongo-5.jpg",
    "western-marsh-harrier-2.jpg", "western-marsh-harrier-3.jpg", "coppersmith-barbet-2.jpg",
    "little-grebe-3.jpg", "purple-heron-4.jpg",
    "red-bellied-woodpecker.jpg",  # the vertical one, 27 Dec
    "chestnut-tailed-starling.jpg", "garganey.jpg", "lesser-whistling-duck.jpg",   # 27 Dec
    "coppersmith-barbet.jpg",     # its crop shows instead
    "white-naped-woodpecker.jpg",
    # only the main lily shot (-3) of the kingfisher shows
    "common-kingfisher.jpg", "common-kingfisher-2.jpg", "common-kingfisher-4.jpg",
    "common-kingfisher-5.jpg", "common-kingfisher-6.jpg", "common-kingfisher-7.jpg",
    # 27 Dec: extra or smaller ones kept to the birds' own pages
    "bronze-winged-jacana.jpg", "indian-golden-oriole-2.jpg", "pied-kingfisher-2.jpg",
    "gray-heron-2.jpg", "black-drongo-6.jpg", "purple-rumped-sunbird-4.jpg",
    "brown-shrike.jpg", "indian-golden-oriole.jpg", "gray-wagtail.jpg", "barn-swallow.jpg",
    "red-wattled-lapwing-3.jpg",   # the pair on the rocks, 26 Dec
    # 2 Jan: full versions whose crop shows instead
    "black-headed-ibis.jpg", "indian-white-eye.jpg", "lotens-sunbird.jpg",
    "western-yellow-wagtail.jpg", "white-wagtail.jpg", "paddyfield-pipit.jpg",
    "black-winged-stilt-2.jpg",   # the bird is small
    # 2 Jan: one strong photo per bird; small or similar ones kept to the birds' own pages
    "bluethroat.jpg", "siberian-stonechat.jpg",
    "little-ringed-plover.jpg", "little-ringed-plover-2.jpg", "siberian-stonechat-2.jpg",
    "bluethroat-2.jpg", "bluethroat-3.jpg", "paddyfield-warbler.jpg",
    "sedge-warbler-2.jpg", "sedge-warbler.jpg", "sedge-warbler-3.jpg", "common-grasshopper-warbler.jpg",
    "booted-warbler-crop.jpg", "booted-warbler.jpg", "long-tailed-shrike-2.jpg", "black-kite-5.jpg",
    "medium-egret-3.jpg", "paddyfield-pipit-3.jpg", "black-drongo-9.jpg",
    "pied-bushchat-5.jpg", "pied-bushchat-7.jpg", "western-marsh-harrier-5.jpg",
    "black-winged-kite-3.jpg", "wood-sandpiper-3.jpg", "western-yellow-wagtail-2.jpg",
    "mallard-2.jpg",              # the swimming pair; the blue-wing one (-3) stays
]

# Photos to put at the TOP of the homepage regardless of date, in this order (each
# takes the first free slot of its shape). Use it to hand-pick what greets people
# for a while; empty the list to go back to pure newest-first. A pinned photo stays
# up top until you take it out of this list, so new photos of that shape land
# below it -- worth clearing now and then.
HOME_PINNED = []   # cleared 31 Dec

# On the Species page every bird's tile is the same wide shape, so a tall photo
# gets trimmed top and bottom to fit (on that page only -- the bird's own page and
# the homepage show the whole photo). By default the middle is kept. List a photo
# here to keep a different part: 0 keeps the top, 50 the middle, 100 the bottom.
# A new tall main photo that comes out with the bird cut off just needs a line here.
TILE_FOCUS = {
    "american-robin-4.jpg": 40,
    "american-black-duck.jpg": 65,
    "spotted-owlet-2.jpg": 40,
    "medium-egret.jpg": 100,          # keeps the reflection
    "white-throated-kingfisher.jpg": 90,
    "red-bellied-woodpecker.jpg": 75,
}

# (Until Oct 2026 the homepage was a hand-picked list of birds instead. If you ever
# want a "best of" section back, this was the order:
#     american-goldfinch, american-black-duck, ruby-throated-hummingbird,
#     red-tailed-hawk, american-robin, common-myna, eastern-bluebird,
#     northern-cardinal, rufous-treepie, white-cheeked-barbet, spotted-owlet,
#     rock-pigeon, european-starling)

# Birds to keep OFF the homepage entirely, however recent their photos are. Put
# the slug here and the bird keeps its own species page but never reaches the
# front page. (This is per bird, not per photo -- so a bird with one weak photo
# and one good one is hidden for both.)
HOME_EXCLUDE = [
    "rose-ringed-parakeet",      # 2 Jan, Krish
    "little-ringed-plover",      # 2 Jan, Krish
    "spotted-dove",
    "purple-heron",
    "shikra",
    "jerdons-bushlark",
    "song-sparrow",
    "red-whiskered-bulbul",
    "wood-duck",
    "rusty-blackbird",
    "tufted-titmouse",
    "white-breasted-nuthatch",   # "for now", 8 Dec
]
