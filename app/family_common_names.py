"""Friendly common-name labels shown next to each family name in the sidebar

tree, e.g. "Rosaceae (Rose)". These are informal descriptors for a general
audience, not formal taxonomic common names - each entry is whichever of
(a) the family's own well-known common name, or (b) a recognizable plant
actually in this catalog, will mean something to a non-botanist at a glance.

A few "families" used in this catalog aren't real taxonomic groups at all -
Fungi is used as a kingdom-level catch-all across several real fungal
families (see each entry's "Precise family" note), and Unidentified /
Anomalifloraceae aren't real families - so those are left without a
parenthetical, or given a generic one, rather than an invented common name.
"""

FAMILY_COMMON_NAMES = {
    "Adoxaceae": "Viburnum",
    "Amaranthaceae": "Amaranth",
    "Amaryllidaceae": "Onion",
    "Apiaceae": "Carrot",
    "Araliaceae": "Ivy",
    "Asparagaceae": "Asparagus",
    "Asteraceae": "Daisy",
    "Betulaceae": "Birch",
    "Bignoniaceae": "Trumpet Vine",
    "Brassicaceae": "Mustard",
    "Arecaceae": "Palm",
    "Bryaceae": "Moss",
    "Buxaceae": "Boxwood",
    "Campanulaceae": "Bellflower",
    "Cannabaceae": "Hemp",
    "Caprifoliaceae": "Honeysuckle",
    "Celastraceae": "Spindle",
    "Convolvulaceae": "Morning Glory",
    "Cucurbitaceae": "Cucumber",
    "Cupressaceae": "Cypress",
    "Cyperaceae": "Sedge",
    "Dennstaedtiaceae": "Bracken Fern",
    "Elaeagnaceae": "Russian Olive",
    "Equisetaceae": "Horsetail",
    "Ericaceae": "Heather",
    "Fabaceae": "Pea",
    "Fagaceae": "Beech",
    "Fungi": "Mushroom",
    "Hypericaceae": "St. John's Wort",
    "Juglandaceae": "Walnut",
    "Lamiaceae": "Mint",
    "Malvaceae": "Mallow",
    "Melanthiaceae": "Trillium",
    "Moraceae": "Mulberry",
    "Nymphaeaceae": "Water Lily",
    "Oleaceae": "Olive",
    "Oxalidaceae": "Wood Sorrel",
    "Papaveraceae": "Poppy",
    "Pinaceae": "Pine",
    "Plantaginaceae": "Plantain",
    "Poaceae": "Grass",
    "Polygonaceae": "Buckwheat",
    "Ranunculaceae": "Buttercup",
    "Rosaceae": "Rose",
    "Rubiaceae": "Coffee",
    "Rutaceae": "Citrus",
    "Salicaceae": "Willow",
    "Santalaceae": "Mistletoe",
    "Sapindaceae": "Maple",
    "Solanaceae": "Nightshade",
    "Typhaceae": "Cattail",
    "Ulmaceae": "Elm",
    "Urticaceae": "Nettle",
    "Vitaceae": "Grape",
    # Not real taxonomic families - no genuine common name to give, so
    # deliberately left blank rather than inventing one.
    "Anomalifloraceae": "",
    "Unidentified": "",
}


def family_display_name(family: str) -> str:
    """"Rosaceae" -> "Rosaceae (Rose)"; falls back to the bare family name

    if there's no entry for it, or the entry is deliberately blank.
    """
    common = FAMILY_COMMON_NAMES.get(family, "")
    return f"{family} ({common})" if common else family
