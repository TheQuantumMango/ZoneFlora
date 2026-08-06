# Field Guide to the Flora of the Zone

A field guide app for identifying plants found in S.T.A.L.K.E.R. 2: Heart
of Chornobyl - 152 species, real-world and game-texture reference photos, and a
Pokédex-style collection tracker.


To run it, download the latest `.zip` from the
**[Releases page](https://github.com/TheQuantumMango/ZoneFlora/releases)**,
extract it anywhere, and double-click `FieldGuide.exe`.


## License & asset rights

This is an unofficial, non-commercial fan project not affiliated with
or endorsed by GSC Game World. The `LICENSE` file's MIT terms cover the
original source code only. The game textures in `data/photos/` are
extracted from S.T.A.L.K.E.R. 2: Heart of Chornobyl and remain GSC's
property; the real-world `*_web.*` reference photos carry their own
source licenses (mostly Wikimedia Commons, noted where sourced below);
and `data/plants.json`'s identification writeups are derivative of both.
See the NOTICE section at the bottom of `LICENSE` for additional details.


## Sidebar features

- **Search** — live text search across common name, family, genus,
  species, description, and your own field notes.
- **Show only foodstuffs / anomalous / ornamental** checkbox
  filters.
- **Collection View** — a Pokedex-style grid of all 152 species. Seen
  entries show their real-world reference photo and name; unseen entries
  show a grayscale silhouette and "???". Click any tile to jump straight
  to that page. Shows a live "X / 152 discovered" counter, plus a stats
  breakdown header with a "📥 Download Stats" button to save
  that breakdown as a `.png` (shareable image) or `.txt`.
- **Export Field Journal** — saves every logged species plus your field
  notes, grouped by family, to a `.txt` file - a shareable/backupable
  record of your progress.


## Known gaps (work in progress)

- Most descriptions are still placeholder text.
- `Abies alba` was relabeled to Picea abies (Norway spruce) and European larch (Larix decidua).
- `Pinus sp.` has been identified to species as Scots pine (Pinus
  sylvestris) - the dominant pine of Ukrainian Polissia and the best match
  for the cone/needle shapes visible across its 56-image texture set.
- `Larix decidua` (new entry, split off from the old Picea/Abies bundle).
- The Poppy Field anomaly's flora was relabeled from Papaver somniferum
  to **Papaver rhoeas var. somniferoides** (see "Data outliers" below).
- "Found growing near CNPP (2026)." has been added to any entry whose
  species shows up either in the original folder notes' "(NPP)" markers,
  or as a confirmed observation in iNaturalist data for the CNPP grounds
  themselves: Acer platanoides, Erigeron canadensis, Euonymus europaeus,
  Syringa vulgaris, Tussilago farfara, Typha latifolia, Ulmus pumila,
  Tanacetum vulgare, Betula pendula, Robinia pseudoacacia, Quercus robur,
  Thymus serpyllum, Pinus sylvestris, Populus nigra, Populus tremula, and
  Viscum album.
- `Hypericum perforatum` (St. John's wort) already had its own properly
  textured entry, but it turns out to also be the plant growing in the
  center of the Achillea millefolium texture (mislabeled as yarrow) -
  that image has been added to the Hypericum entry too.
- **Robinia pseudoacacia**: source folder called it "Honey locust," which
  is actually a different tree (Gleditsia triacanthos). Catalogued as
  "Black locust," the correct common name for Robinia pseudoacacia.
- **Campsis radicans** (trumpet creeper) and **Thuja occidentalis**
  (American arborvitae): both North American natives. Trumpet creeper is
  specifically confirmed as naturalized/cultivated in parts of Europe as
  an ornamental, so its inclusion is plausible rather than a likely error
  - probably an intentional ornamental planting rather than native Zone
  flora. Re-examined its leaf shape/margins directly (pinnately compound,
  ovate leaflets with serrate margins on a central rachis) against the
  full iNaturalist CNPP species list looking for a better match; nothing
  in that list is a clearly better fit for a climbing/vining habit, and
  the leaflet shape and serration are actually reasonably consistent with
  true Campsis radicans. 
- **Pimpinella anisum → Anthriscus cerefolium**: the source texture
  doesn't show anise's characteristic heterophylly (rounded, coarsely
  toothed basal leaves alongside finely cut upper leaves) - only an
  evenly bipinnate, lacy leaflet pattern throughout, too coarse/toothed
  to be fennel's near-filiform foliage. Matches chervil better. Relabeled
  to *Anthriscus cerefolium* ("Chervil," distinct from the already-
  catalogued wild chervil, *Anthriscus sylvestris*); old anise web photo
  removed, needs `anthriscus-cerefolium_web.jpg` added.
- **Shared multi-specimen composite sheet (thyme / cornsalad / Queen
  Anne's lace)**: `thymus-serpyllum_01.png` and `valerianella-locusta_01.png`
  turned out to be the same composite reference sheet under two
  filenames. Cornsalad (*Valerianella locusta*) is the first and second
  fragments from the top left (two rosettes); Thymus serpyllum is the
  pair of dense clusters top right; Daucus carota (Queen Anne's lace) is
  textures #5 and #6 from top left. Two "Unidentified forb" entries that
  had been added for the top-left fragments (before the cornsalad match
  was made) were removed as redundant. All three real entries now
  cross-reference each other and the same image is linked to each with
  its position noted.
- **Potentilla sp. / Unidentified eelgrass-like grass**: confirmed these
  share one photo (filed under two different names,
  `potentilla-sp_01.png` and `unidentified-eelgrass-like-grass_01.png`).
  The cinquefoil is the small feathery cluster in the lower left; the
  grass-like blades and tangled thin blades dominating the rest of the
  frame are the eelgrass-like entry. Both descriptions now say so.
- **Quercus rubra retired, texture split in two**: the willow-like sprig
  texture never actually showed oak, and the real English oak (Quercus
  robur) already has its own solid 35-image entry, so the species entry
  was retired. Looking again at the same image under the new "one entry
  per plant in a composite" policy, it actually shows two different
  plants - the dominant willow-like sprig (center, most of the frame)
  and a few small toothed oval leaves scattered elsewhere (the leaves
  that suggested oak in the first place). Split into two Unidentified
  entries, each noting its position in the shared image.
- **Anemone nemorosa → Hepatica nobilis**: the source textures are
  heavily kaleidoscope-mirrored composites, but the flowers visible in
  them are purple/blue (sometimes red) with a star shape and prominent
  stamens - not the plain white, more open flowers of true wood anemone.
  Liverleaf (*Hepatica nobilis*), a genuine European woodland native,
  fits the coloring and form far better. Relabeled accordingly; kept the
  original game textures, removed the old (wrong-species) web photo.
- **Picea abies / "Abies alba" bundle split**: the 23-image tree-texture
  set was originally a single Picea abies entry with a note that the
  images "couldn't be reliably split." In-game visual matching (cone
  shape, needle clustering) found that only image 21 matches true spruce
  - the rest match European larch (*Larix decidua*), which is
  documented in Ukrainian Polissia and fits a Zone setting well; jack
  pine (an earlier candidate) isn't naturalized in Europe and was ruled
  out. Split into Picea abies (image 21 only) and a new Larix decidua
  entry (images 1-20, 22-23).
- **Pinus sp. → Pinus sylvestris**: previously identified only to genus
  given the huge number of tree-texture variants (56 images, burned/dry/
  dead/healthy). Scots pine is the dominant pine of the region and the
  best match for the cone and needle shapes visible across the set, so
  the entry has been identified to species. Old generic web photo
  removed; needs `pinus-sylvestris_web.jpg` added.
- **Papaver somniferum → Papaver rhoeas var. somniferoides**: the source
  texture (filed as "papaver-somniferum") shows finely dissected,
  bristly-hairy leaves and a hairy stem - textbook corn poppy (*Papaver
  rhoeas*), not the smooth, waxy, coarsely-lobed foliage of true opium
  poppy (*P. somniferum*). In-game screenshots of the Poppy Field also
  show a dense wild "sea of red," the classic corn-poppy-field look,
  rather than a cultivated opium crop. Relabeled to *Papaver rhoeas*, but
  given a fictional anomalous varietal name - **var. somniferoides** -
  since the anomaly's narcotic aerosol effect has nothing to do with
  ordinary corn poppy chemistry (which produces no meaningful morphine)
  and closely resembles true opium poppy's effect instead; the
  description frames this as an in-universe biochemical anomaly rather
  than a real botanical variety. Original game textures kept; the old
  (wrong-species) web photo was removed and a real corn-poppy photo
  added as `papaver-rhoeas_web.jpg`. Zonanthus occultodora's "See also"
  cross-reference was updated to match.
- **Achillea borealis merged into Achillea millefolium**: the first two
  of Achillea borealis's five game textures didn't actually show yarrow
  at all - image 1 is a stand of dried, spike-covered seed heads
  (wild teasel, *Dipsacus fullonum*, now its own entry) and image 2 is
  an unresolved multi-plant composite (now an Unidentified forb entry).
  Images 3-5 are genuine yarrow foliage, but a genus-level iNaturalist
  check found only *Achillea millefolium* observed near CNPP, not
  *borealis* - which makes sense, since *A. borealis* is a boreal/arctic
  species (North America, NE Asia) with no real business in a
  Ukraine-set catalog, and its foliage is visually indistinguishable
  from common yarrow anyway. Merged images 3-5 and the web photo into
  the existing Achillea millefolium entry rather than keep a
  geographically implausible second species; the Achillea borealis
  entry no longer exists.
- **Hypericum perforatum / Achillea millefolium shared texture**: the
  plant growing in the center of the Achillea millefolium texture has
  simple, undivided oval leaves - not yarrow's finely feathery,
  fern-dissected foliage. It's a clean match for St. John's wort instead,
  which already had its own separately-textured entry; that image has
  been added there too rather than creating a duplicate species entry.
  Confirmed present near the CNPP itself via iNaturalist (2 research-grade
  observations within the plant site's grounds).
- **Thymus serpyllum position refined**: the shared thyme/cornsalad/Queen
  Anne's lace composite sheet (`thymus-serpyllum_01.png` /
  `valerianella-locusta_01.png`) has thyme specifically at textures #3 and
  #4 from top left (refined from an earlier looser "top right" estimate).
  The same sheet's bottom rows (grass-blade fragments) also match the
  Unidentified eelgrass-like grass entry, so that image was added there
  too.
- **Salix alba/rosmarinifolia/acutifolia/pentandra composite**: like
  several other multi-plant texture sheets in this catalog, image 01 in
  this 8-image set is itself a mixed composite - thin, narrow willow-type
  leaves only in the top-left corner; the rest of that frame is unrelated
  dried autumn maple/oak-shaped leaves and bare woody twig fragments.
  Description now calls out the top-left position specifically.
- **Vicia incana / new Unidentified aster-like flower entry**: woolly
  vetch's pinnately-compound leaflets occupy the right side of
  `vicia-incana_01.png`; an orange/yellow daisy-type composite flower on
  the left side of the same image is a different, unrelated plant.
  Checked it against the existing Symphyotrichum sp. entry (dried,
  yellow-brown button-headed specimens) - doesn't match - so it's filed
  as a new, separate Unidentified entry rather than folded into either
  existing aster entry.
- **Thuja occidentalis**: labeled "cypress" in the game's own files;
  per user knowledge of the source game, only appears as landscaping
  plantings at SIRCAA, consistent with the existing note that it's more
  likely an old ornamental planting than true wild Zone flora.
- **Nymphaea candida/alba simplified to "Dwarf water lily"**: dropped the
  dual-candidate species listing (`candida / alba`) down to just *N.
  candida*, common name "Dwarf water lily," per user direction.
- **Lycopodium clavatum (Stag's-horn clubmoss) - likely misidentified,
  no confident replacement found yet**: neither game texture shows true
  clubmoss's growth form (dense scale/needle leaves packed around the
  entire stem, ending in narrow upright cone-like strobili). Image 01 is
  a set of wiry vertical stems with sparse feathery/bristly thread
  clusters at intervals - more consistent with a young conifer twig or a
  hanging lichen-type texture than ground-creeping clubmoss. Image 02 is
  a completely different, unrelated dried-specimen sheet: multiple
  finely-dissected feathery-leaved stems (Artemisia/Tanacetum-type
  foliage, both already catalogued elsewhere), a couple of red-stemmed
  branching seed clusters (dock/knotweed-type), a tan dried grass or
  flower panicle, and one tangled reddish-brown wiry mass that reads more
  like a dodder (*Cuscuta*) infestation than any part of a clubmoss. The
  two images don't even match each other, let alone clubmoss - this looks
  like a generic "dried weeds" texture bundle rather than a photo of one
  species. No single confident replacement ID; flagging for a follow-up
  decision rather than guessing.
- **"Unidentified" consolidated to one family value**: a few entries had
  drifted to `"family": "Unclassified"` instead of `"Unidentified"`
  (Lichen, and a mistagged eelgrass-like grass entry) - all genuinely-
  unidentified entries now consistently use `"Unidentified"`. Moss moved
  out of this category entirely (see below). Fungi keeps its own
  separate family as before - deliberate, not an inconsistency.
- **Rubus caesius marked not-Foodstuffs**: edible in real life, but the
  `edible` flag here tracks the game's own Foodstuffs item category, and
  this entry isn't confirmed as a catalogued in-game item (no texture
  yet, added on a probable sighting) - so `edible` is `false` even though
  the plant itself is edible.
- **Hop-like shrub merged into Humulus lupulus**: the separate
  "Unidentified shrub (hop-like)" entry's texture
  (`unidentified-hop-bush_01.png`) has been added to the confirmed Wild
  hops entry instead of kept apart.
- **Willow narrowed to Salix rosmarinifolia**: the multi-candidate
  listing (alba / rosmarinifolia / acutifolia / pentandra) has been
  narrowed to Salix rosmarinifolia (rosemary willow) specifically. The
  existing web photo shows broader, more silvery leaves consistent with
  S. alba rather than rosmarinifolia's much narrower, near-linear
  foliage - needs replacing (see missing/replacement web photos below).
- **Moss identified to species: tufted thread-moss (*Bryum
  caespiticium*)**: narrowed down from the generic "Moss (various)"
  placeholder (which also moved it out of the `Unclassified`/
  `Unidentified` family entirely, into `Bryaceae`). The existing web
  photo is a generic lush forest-floor moss carpet, not the small
  cushion-forming tufts characteristic of this specific species - needs
  replacing (see below).
- **Teasel checked against Eryngium planum**: doesn't fit as well as
  teasel - Eryngium's flower heads are smaller, rounder, and ringed with
  spiny bracts on branched stems, while the actual texture shows
  elongated egg/cone-shaped heads on tall unbranched stems, the
  classic teasel silhouette. Left as Dipsacus fullonum.
- **"Deadly nightshade" split into two entries, one confirmed as Herb
  Paris**: on closer look, the dark blue-black berry belongs with a
  cluster of narrow leaf/tepal fragments and a dried star-shaped
  calyx/perianth remnant in the corners of the texture - not with the
  large toothed ovoid leaves that dominate the rest of the frame. Split
  into Paris quadrifolia (confirmed) and "Unidentified shrub (ovoid
  toothed leaves)" (still unresolved). The star-shaped dried perianth
  around the berry is a distinctive match for Herb Paris's berry-in-a-
  star-shaped-husk look, confirmed over the earlier alternative
  (Solomon's seal, whose bell-shaped flowers don't explain the star
  shape). The old (wrong-species) Atropa belladonna web photo was
  dropped in favor of a genuine Paris quadrifolia reference photo.
- **Yellow Asteraceae on the left side of the woolly vetch composite**:
  candidate IDs researched (*Pulicaria dysenterica*, *Inula britannica*,
  *Buphthalmum salicifolium*) but all ruled out - each has noticeably
  more disc florets packed into the flower center than the texture
  actually shows. Left as Unidentified (yellow Asteraceae) pending a
  better match.
- **Lycopodium clavatum retired, split into two Unidentified entries**:
  per the above, neither game texture actually shows clubmoss. Image 01
  (wiry stems, sparse thread-like clusters) and image 02 (an unrelated
  mixed dried-specimen sheet - feathery Artemisia/Tanacetum-type foliage,
  dock-like seed stalks, a dried grass panicle, and a tangled wiry mass
  resembling dodder) are now separate "Unidentified" entries. The old
  `lycopodium-clavatum_web.jpg` reference photo is now orphaned on disk
  (file left in place per the no-delete policy, just unreferenced).
- **Black poplar / Norway maple / willow / two Unidentified entries share
  one composite sheet**: turns out `populus-nigra_01.png`,
  `acer-platanoides_04.png`, `salix-alba-rosmarinifolia-acutifolia-
  pentandra_01.png`, and `quercus_rubra_01.png` (used by the two
  Unidentified "willow-like sprig" / "small toothed leaves" entries) are
  all the same underlying multi-plant reference image saved under four
  different filenames. Positions identified: black poplar is the small
  dried diamond-shaped leaves bottom-left; Norway maple is the lobed
  autumn-colored leaves top-right; willow is the thin leaves top-left;
  the rest (bare twigs, small toothed leaves) stays filed as
  Unidentified. All five entries now cross-reference each other.
- **European mistletoe position noted**: `viscum-album_01.png` is
  dominated by maple bark and leaves; the mistletoe itself is the small
  twiggy sprigs with paired leaflets tucked into the corners/edges of the
  frame, not the center. Description now says so.
- **"Deadly nightshade" (Atropa belladonna) flagged, not yet resolved**:
  the actual texture shows toothed, pointed, net-veined leaves and a
  cluster of small dark round berries - not belladonna's smooth-margined
  ovate leaves. Compared against blue bead-lily (*Clintonia borealis*)
  per a spot-check suggestion: true Clintonia doesn't reach Europe (its
  only Asian relative, *C. udensis*, is confined to the Russian Far
  East/Siberia), and the local iNaturalist extent shows neither it nor
  the closest European blue/black-berried lily relatives (*Paris
  quadrifolia*, *Polygonatum*) in the tight CNPP bounding box - likely a
  sampling gap rather than proof of absence, but also beside the point:
  the leaf shape itself isn't a monocot/lily leaf at all, which argues
  against any Clintonia-type ID regardless of range. The texture is a
  closer visual match for a toothed-leaf, dark-berried dicot shrub -
  most plausibly the already-catalogued *Vaccinium myrtillus* (bilberry)
  or an uncatalogued *Actaea spicata* (baneberry, also highly toxic and
  genuinely found in Ukraine). No confident replacement chosen yet -
  flagged in the description for a follow-up decision.
- **New entry: Rubus caesius (European dewberry)**: added on the
  strength of a probable in-game sighting, no confirmed texture yet -
  needs a screenshot to verify. Web reference photo sourced (see missing
  web photos below); marked Foodstuffs since dewberries are edible.
- **Water lily reference photo needs replacing**: the existing
  `nymphaea-candida-alba_web.jpg` shows a large many-petaled flower more
  consistent with the full-size *N. alba* than the smaller, fewer-
  petaled *N. candida* the entry is now specifically named for. A
  better-matched photo has been sourced (see missing web photos below)
  and should overwrite the existing file under the same name.
- **Humulus lupulus var. lupuloides → Humulus lupulus**: dropped the
  variety tag. Var. lupuloides is specifically the North American
  variety of common hop (eastern US/Canada); European wild hop is the
  nominate var. lupulus.
- **Galium arvense → Galium aparine (cleavers)**: "Galium arvense" isn't
  a valid taxonomic name - the combination is a synonym of Asperula
  arvensis (field madder), a different genus entirely with broader
  leaves and blue flowers that doesn't match the texture. The texture
  itself shows genuine whorled Galium foliage with axillary fruit
  clusters, so the genus was right and just needed a valid species;
  Galium aparine is confirmed in the expanded local extent.
- **Mnesithea sp. → Alopecurus sp. (foxtail grass)**: Mnesithea is a
  tropical/subtropical genus (Africa, Asia, Australia, Pacific) with no
  European range - the entry's own existing reference photo showed an
  obviously wrong habitat (savanna bunchgrass, non-European setting).
  The dense soft cylindrical seed spikes in the actual game texture
  match Alopecurus, a common Eurasian meadow grass, much better. 
- **Cyperus rotundus → Cyperus fuscus (brown flatsedge)**: rotundus's
  native range only reaches as far north as France/Austria and it's not
  cold-tolerant enough for Ukraine's continental climate. No Cyperus
  species turned up at all in the local iNat extent (likely a sampling
  gap - the genus is well-supported visually by the texture's umbellate
  reddish-brown spikelet clusters). Swapped to C. fuscus, a cold-hardy
  Eurasian wetland sedge with matching spikelet coloring. 
- **Dichondra repens (Kidney weed) → Glechoma hederacea (Ground ivy)**:
  Dichondra repens is native to Australia/New Zealand and isn't frost
  hardy - not viable in this climate at all. Glechoma hederacea is
  confirmed in the expanded local extent (7 observations) and its
  rounded, crenate-margined leaves are a strong match for the texture's
  kidney-shaped, scallop-edged leaves. 
