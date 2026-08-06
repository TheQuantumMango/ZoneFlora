# Identification changelog

Every taxonomic ID change made to `data/plants.json`, in one scannable table.
The README's "Data outliers" section has the full prose reasoning for each;
this file exists so a change never has to be dug out of paragraphs again -
skim the table, click through to the README section only if you want the
detail.

Going forward: any time a genus/species is added, swapped, merged, split, or
retired, a new row gets added here in the same pass.

## High confidence (clear error, clear fix)

| Entry now | Was | Why | Session |
|---|---|---|---|
| Glechoma hederacea (Ground ivy) | Dichondra repens (Kidney weed) | Dichondra is Australian/NZ, not frost-hardy at all - climate-impossible here. Glechoma confirmed in local iNat extent (7 obs.), leaf shape matches. | This session |
| Prunus padus (Bird cherry) | Unidentified shrub (ovoid toothed leaves) | Abrupt drip-tip, fine sharp marginal serration, and dark leaf color all match. Common native of Ukrainian floodplain/Polissia forest. Confirmed by user judgment; not confirmed by flower/fruit (none in this texture). | This session, user-confirmed |
| Humulus lupulus | Humulus lupulus **var. lupuloides** | var. lupuloides is specifically the North American variety; European wild hop is the nominate var. lupulus. | This session |
| Galium aparine (Cleavers) | "Galium arvense" | Not a valid taxonomic name - the combination belongs to a different genus (Asperula arvensis). Texture itself is genuine whorled-leaf Galium; aparine confirmed locally. | This session |
| Alopecurus sp. (Foxtail grass) | Mnesithea sp. | Mnesithea is tropical/subtropical only (Africa/Asia/Australia/Pacific), no European range. Own reference photo showed the wrong habitat. | This session |
| Cyperus fuscus (Brown flatsedge) | Cyperus rotundus | rotundus's range tops out around France/Austria and isn't cold-hardy enough for Ukraine. fuscus is a cold-hardy Eurasian wetland sedge with matching spikelet color. | This session |
| Quercus rubra retired, split in two | "Quercus rubra" (Northern red oak) | Texture never showed oak at all - real English oak (Q. robur) already had its own 35-image entry. Split into 2 Unidentified entries by position. | Prior session |
| Hepatica nobilis | Anemone nemorosa | Flowers in the texture are purple/blue (sometimes red), star-shaped, prominent stamens - not wood anemone's plain white open flower. | Prior session |
| Papaver rhoeas var. somniferoides | Papaver somniferum | Foliage is hairy/finely-dissected (corn poppy), not smooth/waxy/coarse-lobed (true opium poppy). Anomalous variety name invented for the in-game narcotic effect, which real P. rhoeas chemistry doesn't produce. | Prior session |
| Achillea millefolium (merged) | Achillea borealis (separate entry) | Geographically implausible second species; its own images 3-5 actually showed common yarrow anyway. | Prior session |
| Hypericum perforatum (split out) | (shared Achillea millefolium texture) | Simple undivided oval leaves, not yarrow's fern-dissected foliage. Confirmed near CNPP via iNat. | Prior session |
| Larix decidua (new) / Picea abies (narrowed) | Single "Abies alba" → Picea abies bundle, 23 images | Cone/needle shape matching: only image 21 is true spruce, rest match European larch. | Prior session |
| Equisetum pratense | Equisetum laevigatum | laevigatum is North American only. | Prior session |
| Campanula rapunculoides | Campanula tatrae | tatrae is a narrow Tatra-mountains endemic, geographically implausible. | Prior session |
| Heracleum sosnowskyi | Heracleum mantegazzianum | Better fit per iNaturalist cross-check (Sosnowsky's hogweed). | Prior session |
| Paris quadrifolia (Herb Paris) | "Deadly nightshade" (Atropa belladonna), partial | Star-shaped dried perianth + single blue-black berry is diagnostic for Herb Paris, not belladonna. | Prior session |

## Medium confidence (reasoned swap, not airtight)

| Entry now | Was | Why | Session |
|---|---|---|---|
| Pinus sylvestris | Pinus sp. | Dominant regional pine; best cone/needle match across a 56-image set. | Prior session |
| Anthriscus cerefolium (Chervil) | Pimpinella anisum (Anise) | Lacks anise's heterophylly (rounded toothed basal + fine upper leaves); matches chervil's even bipinnate pattern instead. | Prior session |
| Salix rosmarinifolia | Salix alba/rosmarinifolia/acutifolia/pentandra (multi-candidate) | Narrow, near-linear leaves match rosmarinifolia specifically; reference photo still needs replacing (too broad/silvery, reads as S. alba). | Prior session |
| Bryum caespiticium (Tufted thread-moss) | "Moss (various)" generic placeholder | Narrowed to species; reference photo still needs replacing (shows a lush forest carpet, not this species' small cushion tufts). | Prior session |
| Vicia cracca (Tufted vetch) | Vicia incana | Re-examined actual texture, better fit. | Prior session |
| Ulmus glabra (Wych elm) | Ulmus pumila | No texture to compare directly; range/plausibility reasoning. | Prior session |
| Persicaria amphibia (Water knotweed) | Persicaria glabra | Re-examined texture, better fit. | Prior session |
| Sonchus oleraceus (Common sow-thistle) | Sonchus arvensis var. maritimus | Coastal/saline variety implausible inland at the CNPP; oleraceus confirmed locally and ubiquitous. Texture itself fits either about equally - habitat plausibility drove this one, not leaf shape. | Prior session |

## Flagged, not changed (documented uncertainty, needs your call)

| Entry | Issue | Status |
|---|---|---|
| Clinopodium brownei | Native to the Americas (tropical/subtropical), not cold-hardy - geographically odd, still unexplained. No confident European Clinopodium substitute found locally. Prunella vulgaris (self-heal) noted as a possible alternative but texture shows leafless young sprigs only, nothing to confirm against. | Open |
| Nymphaea candida | Expanded local iNat extent confirms N. alba locally, not candida - the opposite of the ID. Kept as candida per your explicit direction (cleaner visual match, "another working of the Zone" framing added to description). | Resolved - kept as-is, by your call |
| Lycopodium clavatum retired, split into 2 Unidentified | Neither source texture actually shows clubmoss's growth form. No confident replacement ID found. | Open |
| Yellow Asteraceae (left side of woolly vetch composite) | Three candidates researched (Pulicaria dysenterica, Inula britannica, Buphthalmum salicifolium) - all ruled out on disc-floret count per your feedback. | Open, kept Unidentified |
| "Nightshade" berries + monocot leaves | Resolved - this was Paris quadrifolia all along (the berry, tepal fragments, and the star-shaped dried perianth remnant in the top-right corner are all parts of the same Paris quadrifolia plant, confirmed by you). No separate monocot unknown remains. | Resolved |

## Splits and new entries

| Entry | Split from / added because | Session |
|---|---|---|
| Hepatica nobilis var. chornobylensis (Chornobylensis liverleaf) | Split off Hepatica nobilis's second texture (anemone-nemorosa_02.png), identical plant but scarlet-red flowers instead of violet-blue - no real-world red-flowered form exists, so catalogued as an anomalous in-universe variant rather than a misidentification. | This session, user-directed |

## SIRCAA ornamentals identified from real-world photos (this session)

A batch of `SIRCAA*`-prefixed photos (not game textures) needed
identifying. Two confirmed existing wild-flora entries (photos added, no
ID change); five are landscaping/ornamental plants, now flagged
`ornamental: true` and given a steel-blue border/badge distinct from the
amber anomalous styling. Full reasoning in the README's "SIRCAA
ornamentals" section.

| Entry | Confidence | Notes |
|---|---|---|
| Fagus sylvatica (photo added, no new entry) | High | Wavy-toothed ovate leaves at the base of a birch trunk match the existing entry. |
| Betula pendula (photo added, no new entry) | High | Classic white peeling bark. |
| Buxus sempervirens (Common boxwood, new entry) | High | Clipped hedges and dome/spire topiary, textbook boxwood. |
| Ligustrum vulgare (Wild privet, new entry) | Medium | Small un-toothed oval leaves, twiggy foundation-hedge habit; night photo too dark to confirm margins with full certainty. User-directed species call. |
| Unidentified fern (ornamental, new entry) | N/A - deliberately unidentified | SIRCAA green-wall trellis fern; fronds broader/more widely-spaced than the existing wild bracken (Pteridium aquilinum) entry, so kept separate rather than merged. |
| Dypsis lutescens (Areca palm, new entry) | Medium | Potted interior palm; yellow-green canes and feathery fronds are a reasonable match, but single-photo palm IDs are inherently approximate. |
| Thuja occidentalis (retroactively flagged `ornamental`) | Already established | Pre-existing entry, already documented as SIRCAA-only landscaping - just gained the flag and new badge/border. |

## Lower confidence, likely sampling gaps rather than real errors

Re-checked this session, left as-is: Rosa canina/cinnamomea (texture too
low-res to distinguish), Erigeron canadensis, Senecio jacobaea. Flagged in
earlier passes, still unresolved: Picea abies vs. pungens, Tilia
platyphyllos, Prunus cerasus/spinosa, Acer platanoides, Trifolium repens,
Plantago major, Bromus sterilis, Koeleria macrantha.
