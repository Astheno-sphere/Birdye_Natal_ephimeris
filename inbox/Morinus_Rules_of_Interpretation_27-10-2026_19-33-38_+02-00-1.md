# Morinus Rules of Interpretation

<a name="section-1"></a>
## 1. Document Identity and Navigation

<a name="section-1-1"></a>
### 1.1. Document Metadata and Provenance

```text
DOCUMENT_TITLE=Morinus Rules of Interpretation
DOCUMENT_SCOPE=Morinus interpretation doctrines, house and planetary determinations, ruler and dispositor interactions, aspect transmission, execution matrices, source qualifications, and unresolved technical dependencies
DOCUMENT_VERSION=27-10-2026 19:33:38 +02:00
DOCUMENT_DATE=27-10-2026
DOCUMENT_ROLE=Self-contained source-attributed interpretive rule reference
SOURCE_REFERENCE_FILE=Morinus_Rules_of_Interpretation_RAG_Reference_04-10-2026_18-48-58_+03-00.md
SOURCE_DOCUMENT_TITLE=Morinus Rules of Interpretation - RAG Reference
SOURCE_TYPE=Project-supplied Markdown reference
SOURCE_PROVENANCE=The complete source passages and original MOR-* rule identifiers are retained; no independent source-authority audit or astronomical calculation was performed
DOCUMENT_HEADING_SCHEMA=One unnumbered title root; sequential decimal-numbered Markdown headings at native levels 2 through 4
DOCUMENT_SECTION_ANCHORS=Explicit stable name anchors for each section; rule headings use their unchanged MOR-* IDs as navigation anchors
DOCUMENT_RETRIEVAL_SCHEMA=Section number and parent headings, locally identifying MOR-* rule headings, indexed topic routes, and non-reconciled source qualifications
TEXT_ENCODING=US-ASCII
LINE_ENDINGS=LF
```

<a name="section-1-2"></a>
### 1.2. Complete Hierarchical Table of Contents

- [1. Document Identity and Navigation](#section-1)
  - [1.1. Document Metadata and Provenance](#section-1-1)
  - [1.2. Complete Hierarchical Table of Contents](#section-1-2)
  - [1.3. Semantic Retrieval and Source Attribution Guide](#section-1-3)
- [2. Retrieval and Interpretation Framework](#section-2)
  - [2.1. Scope and doctrine handling](#section-2-1)
  - [2.2. Required chart inputs for Morinus interpretation](#section-2-2)
  - [2.3. Master interpretation procedure for a house or topic](#section-2-3)
  - [2.4. Recommended output fields for a Morinus topical judgment](#section-2-4)
  - [2.5. General determination hierarchy and its qualification](#section-2-5)
  - [2.6. Four possible outcomes of a planetary determination](#section-2-6)
  - [2.7. Zodiacal state and terrestrial state](#section-2-7)
  - [2.8. House meanings and source-specific house polarity](#section-2-8)
  - [2.9. Retrieval route by chart situation](#section-2-9)
- [3. Accidental Determination of Celestial Agents](#section-3)
  - [3.1. Agency, nature, and the limits of determination](#section-3-1)
    - [3.1.1. MOR-DET-001 - Each planet, sign, and fixed star produces distinct, specific effects in each house; no celestial agent behaves identically in all houses](#mor-det-001)
    - [3.1.2. MOR-DET-002 - Even in the same house, each planet, sign, and fixed star yields different types of effects according to its own nature and determinations](#mor-det-002)
    - [3.1.3. MOR-DET-003 - A single planet generates different effects through conjunction, opposition, trine, square, and other aspects](#mor-det-003)
    - [3.1.4. MOR-DET-004 - The same geometric aspect produces different concrete results when it is sent from different planets; the sending planet's nature matters](#mor-det-004)
    - [3.1.5. MOR-DET-005 - One planet can yield different results depending on which houses it rules; house rulership changes its line of action](#mor-det-005)
    - [3.1.6. MOR-DET-006 - A zodiacal point occupied by a planet in the nativity transmits that planet's influence to the native for life, according to the planet's properties](#mor-det-006)
    - [3.1.7. MOR-DET-007 - The same zodiacal degree can be Ascendant for one native and some other cusp for another](#mor-det-007)
    - [3.1.8. MOR-DET-008 - All rules given about planets apply analogously to their aspects: aspects are themselves carriers of planetary determination](#mor-det-008)
    - [3.1.9. MOR-DET-009 - Every celestial agent acts only according to its own nature and power; nothing acts outside its own capacity](#mor-det-009)
    - [3.1.10. MOR-DET-010 - The range of effects a celestial agent can cause for a given native is limited by that native's capacity to receive and respond to the influence](#mor-det-010)
    - [3.1.11. MOR-DET-011 - The same agent, in the same conditions, always produces the same effects in the same subject; variation comes from changed conditions or subjects](#mor-det-011)
  - [3.2. Distinct properties of houses, planets, signs, aspects, and fixed stars](#section-3-2)
    - [3.2.1. MOR-DET-012 - Each house is distinct from every other by its own proper significations and properties](#mor-det-012)
    - [3.2.2. MOR-DET-013 - Each planet differs from every other by its nature and active qualities of influx](#mor-det-013)
    - [3.2.3. MOR-DET-014 - All zodiacal signs differ from one another by elemental nature, active properties, or both](#mor-det-014)
    - [3.2.4. MOR-DET-015 - Different aspects from the same planet differ in properties and power; not all aspects from one planet are equivalent](#mor-det-015)
    - [3.2.5. MOR-DET-016 - Fixed stars do not all share the same nature or properties; each has its own character](#mor-det-016)
  - [3.3. Combined influences and subject-specific causal effects](#section-3-3)
    - [3.3.1. MOR-DET-017 - Diverse astral influences always combine within the native; events arise from combined influences, not a single factor](#mor-det-017)
    - [3.3.2. MOR-DET-018 - The same planet in the same sign repeatedly produces the same specific effects (elemental and 'influential') in the same subject](#mor-det-018)
    - [3.3.3. MOR-DET-019 - No two planets, whether acting separately or together, can each produce exactly the same effects in one chart; each has unique output](#mor-det-019)
    - [3.3.4. MOR-DET-020 - One planet can produce different effects in the same subject at different times or in different determinations](#mor-det-020)
    - [3.3.5. MOR-DET-021 - No planet's influence has exactly the same effect on subjects of different sorts, nor identically on many subjects of the same sort](#mor-det-021)
    - [3.3.6. MOR-DET-022 - When a planet is outside its own sign, it acts one way through the house it occupies and another way through the house(s) it rules](#mor-det-022)
    - [3.3.7. MOR-DET-023 - A planet signifies a thing only insofar as it actually tends to bring that thing about causally](#mor-det-023)
- [4. General Interpretation of the Celestial Figure](#section-4)
  - [4.1. Planetary, zodiacal, and terrestrial states](#section-4-1)
    - [4.1.1. MOR-GEN-001 - Each planet always acts together with the sign it occupies; its effects are composite: planetary nature plus sign](#mor-gen-001)
    - [4.1.2. MOR-GEN-002 - Each sign always operates according to the nature and zodiacal state of its ruler](#mor-gen-002)
    - [4.1.3. MOR-GEN-003 - Each planet acts according to the nature and zodiacal state of its dispositor, often also according to the dispositor's terrestrial state, and partly according to a secondary ruler](#mor-gen-003)
    - [4.1.4. MOR-GEN-004 - First, determine a planet's zodiacal state, because that governs the quality (good, bad, mixed) of its effects](#mor-gen-004)
    - [4.1.5. MOR-GEN-005 - Next, determine a planet's terrestrial state (house position relative to the horizon), because that governs the category of affairs it affects](#mor-gen-005)
    - [4.1.6. MOR-GEN-006 - Zodiacal state = essential nature of the planet + variable elements: sign nature, dispositor's nature and state, and quality of received aspects](#mor-gen-006)
    - [4.1.7. MOR-GEN-007 - Terrestrial state = the planet's house position relative to the horizon; the house expresses where and on what affairs the planet acts](#mor-gen-007)
  - [4.2. Beneficence, maleficence, and house outcomes](#section-4-2)
    - [4.2.1. MOR-GEN-008 - Any planet in favorable zodiacal state is counted as benefic in that chart, regardless of house](#mor-gen-008)
    - [4.2.2. MOR-GEN-009 - Saturn and Mars, even in good zodiacal state, still produce dangerous effects in the 8th, 12th, and partially in the 7th](#mor-gen-009)
    - [4.2.3. MOR-GEN-010 - Any planet in unfavorable zodiacal state acts as malefic in any house; this strongly intensifies the harm of naturally malefic planets](#mor-gen-010)
    - [4.2.4. MOR-GEN-011 - A planet in mediocre zodiacal state has intermediate influence between benefic and malefic; its output is mixed or moderate](#mor-gen-011)
    - [4.2.5. MOR-GEN-012 - Benefics by nature and zodiacal state in fortunate houses directly produce advantages](#mor-gen-012)
    - [4.2.6. MOR-GEN-013 - Malefics by nature or zodiacal state in unfortunate houses directly cause misfortune; in fortunate houses, they block and spoil advantages](#mor-gen-013)
  - [4.3. Specific determination, natural analogy, and priority](#section-4-3)
    - [4.3.1. MOR-GEN-014 - A planet is directed toward a particular signification by](#mor-gen-014)
    - [4.3.2. MOR-GEN-015 - Natural analogies of a planet are too general to constitute specific determination](#mor-gen-015)
    - [4.3.3. MOR-GEN-016 - When natural analogies conflict with accidental determinations, they cannot completely cancel those determinations](#mor-gen-016)
    - [4.3.4. MOR-GEN-017 - Connection with another planet involves two determinations](#mor-gen-017)
    - [4.3.5. MOR-GEN-018 - Physical house position is the strongest determination; next is disposition/rulership; last are aspects, in strength ranking](#mor-gen-018)
  - [4.4. Realization and the quality of events](#section-4-4)
    - [4.4.1. MOR-GEN-019 - For any particular determination, planetary action may: realize its object, prevent its realization, destroy it once realized, or convert its realization into happiness or unhappiness for the native](#mor-gen-019)
    - [4.4.2. MOR-GEN-020 - House position or rulership shows whether certain classes of events may or may not befall the native, but does not itself guarantee realization](#mor-gen-020)
    - [4.4.3. MOR-GEN-021 - Realization (or not), and the quality and nature of the affairs produced, depend on the planet's nature, its dispositor, and their zodiacal states](#mor-gen-021)
- [5. Empty-House Judgment](#section-5)
  - [5.1. MOR-EMPTY-001 - If a house has no planets, judge realization, non-realization, and quality of its affairs from the nature and state of its ruler](#mor-empty-001)
  - [5.2. MOR-EMPTY-002 - If the Ascendant is empty, it still speaks more strongly about life and constitution than its absent ruler](#mor-empty-002)
- [6. One Planet in a House](#section-6)
  - [6.1. Occupied-house principles and natural analogy](#section-6-1)
    - [6.1.1. MOR-ONE-001 - If only one planet occupies a house, it chiefly decides whether the house's affairs are realized and what quality they have](#mor-one-001)
    - [6.1.2. MOR-ONE-002 - A planet with natural analogy to the house's significations (by position or rulership) realizes those matters, beneficially or harmfully according to its zodiacal harmony or disharmony with the house](#mor-one-002)
    - [6.1.3. MOR-ONE-003 - If a planet's nature is contrary to the house's significations, it tends to hinder, prevent, destroy, or turn any realization into trouble](#mor-one-003)
  - [6.2. Planets in fortunate houses](#section-6-2)
    - [6.2.1. MOR-ONE-004 - A planet benefic by nature and zodiacal state in a fortunate house (1, 2, 3, 4, 5, 6, 7, 9, 10, 11) realizes the house's inherent advantages](#mor-one-004)
    - [6.2.2. MOR-ONE-005 - A naturally benefic in a fortunate house, but hindered by sign or afflicted by bad aspects, fails to realize the house's advantages or realizes them with obstacles, morally questionable means, small quantity, poor quality, short duration, or practical uselessness](#mor-one-005)
    - [6.2.3. MOR-ONE-006 - A naturally benefic in mediocre zodiacal state in a fortunate house does realize house matters more reliably than if badly disposed](#mor-one-006)
    - [6.2.4. MOR-ONE-007 - A planet malefic by nature and zodiacal state in a fortunate house blocks its advantages from being achieved and, if any advantages arise, turns them into sources of misfortune](#mor-one-007)
    - [6.2.5. MOR-ONE-008 - A planet malefic by nature but in favorable zodiacal state in a fortunate house can bring about the house's good](#mor-one-008)
    - [6.2.6. MOR-ONE-009 - A planet malefic by nature, in mediocre zodiacal state, in a fortunate house neither grants nor fully removes advantages](#mor-one-009)
  - [6.3. Planets in unfortunate houses](#section-6-3)
    - [6.3.1. MOR-ONE-010 - A planet benefic by nature and good zodiacal state in an unfortunate house (8th or 12th) suppresses or mitigates the misfortunes signified there](#mor-one-010)
    - [6.3.2. MOR-ONE-011 - A planet benefic by nature but in bad zodiacal state in the 8th or 12th, or ruling them from elsewhere, will not prevent severe illness or violent death](#mor-one-011)
    - [6.3.3. MOR-ONE-012 - A planet benefic by nature, in mediocre zodiacal state, in the 8th or 12th neither causes nor removes misfortune](#mor-one-012)
    - [6.3.4. MOR-ONE-013 - A planet malefic by nature, in favorable zodiacal state, in an unfortunate house does not prevent misfortune (natural malice is still active)](#mor-one-013)
    - [6.3.5. MOR-ONE-014 - If the same malefic's favorable zodiacal state consists only in being in domicile or exaltation and lacks good benefic aspects, its malefic power is intensified instead of softened](#mor-one-014)
    - [6.3.6. MOR-ONE-015 - A planet malefic by nature and in bad zodiacal state in an unfortunate house strongly promotes realization of that house's troubles, leads to their onset, and tends toward disgrace, infamy, or violent outcomes](#mor-one-015)
    - [6.3.7. MOR-ONE-016 - A planet malefic by nature and in mediocre zodiacal state in an unfortunate house contributes to misfortune](#mor-one-016)
  - [6.4. Essential meanings, rulership, and aspect connections](#section-6-4)
    - [6.4.1. MOR-ONE-017 - Each house has essential meanings (its own) and accidental meanings (from its opposite)](#mor-one-017)
    - [6.4.2. MOR-ONE-018 - A malefic in any zodiacal state, by opposition to an opposite house, hinders fortunate accidental meanings or realizes unfortunate ones](#mor-one-018)
    - [6.4.3. MOR-ONE-019 - When a planet both rules a house and is physically in it, its effects in that house become especially strong and intense](#mor-one-019)
    - [6.4.4. MOR-ONE-020 - When a planet rules a house different from the house it occupies, its action can combine the significations of both houses](#mor-one-020)
    - [6.4.5. MOR-ONE-021 - Among the possible combinations, those most in accord with the planet's nature, zodiacal state, and analogies are the most likely to be realized](#mor-one-021)
    - [6.4.6. MOR-ONE-022 - Beyond house position, a planet can be further determined through conjunction or aspect with another planet toward the other planet's analogies](#mor-one-022)
    - [6.4.7. MOR-ONE-023 - Aspects a planet receives further determine it toward the significations of the planet sending the aspect, based on the sender's position and rulership in the nativity](#mor-one-023)
  - [6.5. Dispositorship, reversals, and source application](#section-6-5)
    - [6.5.1. MOR-ONE-024 - A planet depends more directly on its dispositor when in conjunction or close aspect with it](#mor-one-024)
    - [6.5.2. MOR-ONE-025 - If a planet is in bad zodiacal or terrestrial state but its dispositor is in good state, affairs signified by the first go badly at first but later improve, especially if the first approaches a good aspect from its dispositor](#mor-one-025)
    - [6.5.3. MOR-ONE-026 - Conversely, if the planet is in good zodiacal state but its dispositor is in bad state, initial success or happiness turns later into misfortune](#mor-one-026)
    - [6.5.4. MOR-ONE-027 - All rules about planetary states and determinations from Rule 35-47 and 49-51 (in the source) also apply to house rulers](#mor-one-027)
- [7. Many Planets in a House](#section-7)
  - [7.1. Relative influence among several occupants](#section-7-1)
    - [7.1.1. MOR-MANY-001 - The more planets physically together in a house, the more the affairs of that house will be marked by something extraordinary or notable](#mor-many-001)
    - [7.1.2. MOR-MANY-002 - When many planets occupy one house, each acts according to its own nature and determinations](#mor-many-002)
    - [7.1.3. MOR-MANY-003 - In a multi-planet house, the strongest influence on the house's meanings comes first from the planet that rules the house, second from the planet exalted in that sign, third from the planet whose nature is closest to the house's significations](#mor-many-003)
    - [7.1.4. MOR-MANY-004 - If rulership and natural analogy fall in different planets, consider those two or three planets together as co-determiners](#mor-many-004)
    - [7.1.5. MOR-MANY-005 - Fourth in power is the planet nearest to the house cusp](#mor-many-005)
  - [7.2. Competing and combined planetary testimony](#section-7-2)
    - [7.2.1. MOR-MANY-006 - If some of the planets in a house are analogous to its significations and others contrary, compare group strength](#mor-many-006)
    - [7.2.2. MOR-MANY-007 - If all occupying planets are benefics, they strongly promote fulfillment of the house's good and suppression of its misfortunes](#mor-many-007)
    - [7.2.3. MOR-MANY-008 - If all occupying planets are malefics, they promote misfortune unless their zodiacal state is good and the house is favorable](#mor-many-008)
    - [7.2.4. MOR-MANY-009 - When benefics and malefics are mixed in one house, carefully determine which group is stronger and judge realization or frustration accordingly](#mor-many-009)
  - [7.3. Temporal sequence and shared dispositorship](#section-7-3)
    - [7.3.1. MOR-MANY-010 - In a fortunate house: a benefic followed (in diurnal motion) by another benefic signals stable good from the house's affairs](#mor-many-010)
    - [7.3.2. MOR-MANY-011 - In a fortunate house: a benefic followed by a malefic shows that gained fortune will later be lost](#mor-many-011)
    - [7.3.3. MOR-MANY-012 - In an unfortunate house: a benefic followed by another benefic shows that misfortune will not fully realize, or will be realized only in a very limited way](#mor-many-012)
    - [7.3.4. MOR-MANY-013 - In an unfortunate house: a benefic followed by a malefic shows that misfortune will occur, but the native will escape it](#mor-many-013)
    - [7.3.5. MOR-MANY-014 - In an unfortunate house: a malefic followed by another malefic shows very serious misfortunes from which the native cannot escape](#mor-many-014)
    - [7.3.6. MOR-MANY-015 - 'Benefic' and 'malefic' in these sequence rules must be interpreted according to the earlier definitions based on nature and zodiacal state](#mor-many-015)
    - [7.3.7. MOR-MANY-016 - 'Followed' in these sequence rules refers to the order of bodies along diurnal motion](#mor-many-016)
    - [7.3.8. MOR-MANY-017 - When many planets are together in a house and their dispositor is in another house, the affairs of the dispositor's house form the starting point or channel for the fortune or misfortune produced by the group](#mor-many-017)
- [8. House Rulers and House Combinations](#section-8)
  - [8.1. House rulers occupying their own houses](#section-8-1)
    - [8.1.1. MOR-RULER-001 - When a house ruler is physically in its own house, it realizes that house's advantages powerfully](#mor-ruler-001)
    - [8.1.2. MOR-RULER-002 - In an unfortunate house, a ruler in its own house tends to deliver the native from that house's troubles (except death, which is a natural necessity)](#mor-ruler-002)
    - [8.1.3. MOR-RULER-003 - Even Saturn and Mars as rulers in the 8th or 12th can often deliver the native from difficulties there](#mor-ruler-003)
  - [8.2. Rulers connecting the topics of different houses](#section-8-2)
    - [8.2.1. MOR-RULER-004 - When the ruler of one house is placed in another, the significations of the two houses can combine](#mor-ruler-004)
    - [8.2.2. MOR-RULER-005 - House-combination via the ruler follows the real possibilities of the houses' affairs](#mor-ruler-005)
    - [8.2.3. MOR-RULER-006 - A ruler of one house placed in another shows that affairs of the first house become the cause or starting point for various affairs of the second](#mor-ruler-006)
    - [8.2.4. MOR-RULER-007 - When the ruler of the 1st is placed in another house, or the ruler of some other house is placed in the 1st, the meanings of these houses always combine](#mor-ruler-007)
    - [8.2.5. MOR-RULER-008 - Ruler of the 1st in another house shows that the native's inclinations and intellectual tendencies are primarily directed toward that house's topics](#mor-ruler-008)
  - [8.3. Opposite-house meanings and additional connections](#section-8-3)
    - [8.3.1. MOR-RULER-009 - Although each house accidentally contains the meanings of its opposite, the ruler of a house directly affects only the essential significations of its own house, not the accidental meanings, unless it is physically in the house or disposes the opposite house's ruler](#mor-ruler-009)
    - [8.3.2. MOR-RULER-010 - When a ruler is in its own house, its influence on accidental meanings (from the opposite house) is negative, because the opposite is then its detriment](#mor-ruler-010)
    - [8.3.3. MOR-RULER-011 - A planet in a house also influences the houses in trine to that house](#mor-ruler-011)
    - [8.3.4. MOR-RULER-012 - A planet ruling one house but occupying another acts by the meanings of both the ruled and occupied houses and by the planets located in the houses it rules](#mor-ruler-012)
  - [8.4. Debility and death-related rulership](#section-8-4)
    - [8.4.1. MOR-RULER-013 - Ruler of the 1st or 10th in detriment or fall is especially destructive for life, status, or career](#mor-ruler-013)
    - [8.4.2. MOR-RULER-014 - Ruler of a given house in the 8th indicates that the native's death will be caused directly by people or things signified by the house it rules](#mor-ruler-014)
    - [8.4.3. MOR-RULER-015 - Ruler of the 8th in another house indicates that death will come through people or things signified by that other house](#mor-ruler-015)
- [9. Several Rulers and One Planet Ruling Several Houses](#section-9)
  - [9.1. MOR-MULTI-001 - When a planet rules many houses but occupies none of them, it predicts a combination of those houses' meanings](#mor-multi-001)
  - [9.2. MOR-MULTI-002 - When several planets can be counted as rulers of one house, choose primarily the one ruling the cusp](#mor-multi-002)
  - [9.3. MOR-MULTI-003 - Secondary rulers must not be neglected; if one of them is more powerful than the cusp ruler by natural analogy, zodiacal state, or terrestrial state, it can outweigh the cusp ruler in importance](#mor-multi-003)
- [10. Domicile, Exaltation, and Triplicity Determination](#section-10)
  - [10.1. MOR-DIGN-001 - The domicile ruler of a house is more important than the planet exalted there](#mor-dign-001)
  - [10.2. MOR-DIGN-002 - Triplicity rulers also determine affairs, but triplicity is the weakest dignity, weaker even than aspects](#mor-dign-002)
  - [10.3. MOR-DIGN-003 - Domicile rulership indicates stability and permanence; exaltation indicates sudden, notable changes; triplicity indicates combinations and associations](#mor-dign-003)
  - [10.4. MOR-DIGN-004 - Planets spread across several triplicities grant many diverse abilities](#mor-dign-004)
- [11. Detriment, Fall, and Peregrine Condition](#section-11)
  - [11.1. MOR-DEB-001 - Essential debilities (detriment and fall) only function as determining factors when the debilitated planet aspects](#mor-deb-001)
  - [11.2. MOR-DEB-002 - Determination arising from essential debility is always negative; it signifies harm, lack, or distortion](#mor-deb-002)
  - [11.3. MOR-DEB-003 - Mere peregrine state behaves as an intermediate condition between benefic and malefic zodiacal state](#mor-deb-003)
- [12. Aspects and Aspect Transmission](#section-12)
  - [12.1. Aspect transmission and channels of determination](#section-12-1)
    - [12.1.1. MOR-ASP-001 - Aspect endpoints (zodiacal points where aspect arcs terminate) are determined toward the nature and accidental state of the planet sending the aspect; these points also receive local determination from the house where the aspect falls](#mor-asp-001)
    - [12.1.2. MOR-ASP-002 - Planetary aspects thus transmit the planets' determinations through specific zodiacal points and houses](#mor-asp-002)
    - [12.1.3. MOR-ASP-003 - Influence by aspects is often more important than influence by rulership](#mor-asp-003)
    - [12.1.4. MOR-ASP-004 - Every planet acts through its aspects by its nature, its zodiacal state, and its terrestrial state (house position and positions of its domiciles)](#mor-asp-004)
    - [12.1.5. MOR-ASP-005 - A planet does not always act simultaneously by both components of terrestrial state](#mor-asp-005)
    - [12.1.6. MOR-ASP-006 - Because a planet forms aspects of different types, it simultaneously exerts constructive and destructive influences in various domains](#mor-asp-006)
  - [12.2. Constructive and destructive aspect effects](#section-12-2)
    - [12.2.1. MOR-ASP-007 - In conjunctions, the quality of the effects depends on the combined benefic/malefic natures and zodiacal states of the planets involved](#mor-asp-007)
    - [12.2.2. MOR-ASP-008 - Planets act constructively via good aspects (trine, sextile, semi-sextile) and destructively via bad aspects (opposition, square, quincunx)](#mor-asp-008)
    - [12.2.3. MOR-ASP-009 - Good aspects from a naturally benefic planet generate positive effects easily and abundantly](#mor-asp-009)
    - [12.2.4. MOR-ASP-010 - Bad aspects from a naturally benefic planet cause difficulties, troubles, and losses](#mor-asp-010)
    - [12.2.5. MOR-ASP-011 - A naturally benefic in bad zodiacal or terrestrial state produces small advantages with its good aspects and significant damage with its bad aspects](#mor-asp-011)
    - [12.2.6. MOR-ASP-012 - Bad aspects from a naturally malefic planet cause serious troubles in the affairs of the houses they fall in](#mor-asp-012)
    - [12.2.7. MOR-ASP-013 - A naturally malefic in bad zodiacal or terrestrial state intensifies the harm of its bad aspects; good zodiacal state mitigates their harm](#mor-asp-013)
    - [12.2.8. MOR-ASP-014 - By good aspects, a naturally malefic can bring some success or fortune](#mor-asp-014)
    - [12.2.9. MOR-ASP-015 - A malefic in bad zodiacal state receiving a bad aspect from another malefic becomes more malignant](#mor-asp-015)
    - [12.2.10. MOR-ASP-016 - A benefic by nature in bad zodiacal state, when struck by a malefic aspect, turns harmful in its action](#mor-asp-016)
  - [12.3. Topic dependence and combined planetary action](#section-12-3)
    - [12.3.1. MOR-ASP-017 - The same aspect between the same two planets can be benefic for one matter and malefic for another, depending on the houses and topics involved](#mor-asp-017)
    - [12.3.2. MOR-ASP-018 - Two planets in mutual aspect determine each other toward the significations of the houses they occupy](#mor-asp-018)
    - [12.3.3. MOR-ASP-019 - The concrete effects of the same aspect between the same two planets vary with the signs they occupy and the houses they reside in](#mor-asp-019)
    - [12.3.4. MOR-ASP-020 - In combined action of two planets in aspect, the Sun dominates the Moon, the Moon dominates the other planets, and superior planets dominate inferior ones; the planet with better or more powerful zodiacal state also dominates](#mor-asp-020)
  - [12.4. Application, separation, and planetary motion](#section-12-4)
    - [12.4.1. MOR-ASP-021 - Approaching aspects are more effective than separating aspects in producing events](#mor-asp-021)
    - [12.4.2. MOR-ASP-022 - Of two planets about to perfect an aspect, the one advancing toward the other in zodiacal motion acts more strongly on the other's significations](#mor-asp-022)
- [13. Execution Matrices for Morinus House Judgment](#section-13)
  - [13.1. Realization and quality by natural nature, zodiacal state, and house type](#section-13-1)
  - [13.2. Sequence of planets in one house by diurnal motion](#section-13-2)
  - [13.3. Aspect effect by sender nature and sender state](#section-13-3)
- [14. Source Qualifications and Non-Reconciliation Rules](#section-14)
  - [14.1. Physical house position versus aspect influence](#section-14-1)
  - [14.2. Natural malefic ruling and occupying its own unfortunate house](#section-14-2)
  - [14.3. Seventh-house fortunate and unfortunate classifications](#section-14-3)
  - [14.4. Natural analogy does not replace accidental determination](#section-14-4)
- [15. Dependencies and Blocked Fields](#section-15)
- [16. Compact Retrieval Index](#section-16)
  - [16.1. House occupancy and house rulers](#section-16-1)
  - [16.2. Planetary condition and dignity](#section-16-2)
  - [16.3. Aspects and realization](#section-16-3)
  - [16.4. Temporal sequence and causal house combinations](#section-16-4)

<a name="section-1-3"></a>
### 1.3. Semantic Retrieval and Source Attribution Guide

- The document's single title root is followed by the numbered section hierarchy. The complete Table of Contents gives the same decimal identifier and exact heading as each document node. Explicit anchors remain functional when titles contain punctuation.
- The source's original first section begins at Section [2](#section-2). Its remaining main sections follow in their original order through Section [16](#section-16). Group headings were added only within long rule families, without changing the sequence or wording of the source's individual rules.
- Each original `MOR-*` rule identifier is retained in its heading. Its stable URL fragment is the lowercase identifier, for example [MOR-DET-001](#mor-det-001) and [MOR-ASP-003](#mor-asp-003). Section-level identifiers are `section-N` and `section-N-M` with hyphen-separated components.
- To judge a subject, retrieve the smallest applicable MOR rule alongside its containing group, its main rule family, and the controlling chart input requirements in Section [2.2](#section-2-2). Then check the other rule families identified by the retrieval matrix in Section [2.9](#section-2-9), execution matrices in Section [13](#section-13), and source qualifications in Section [14](#section-14).
- Rules marked `[SOURCE_QUALIFICATION]` limit or refine other source rules and are not harmonized with them. Rules marked `[PROJECT_CONVENTION]` describe external execution choices, not doctrine attributable to Morinus. `[BLOCKED_STEP]` identifies an unavailable chart input, method, or table without authorizing invented or substituted values.
- Historical astrological interpretations are maintained as source doctrines. Preserving them does not establish empirical predictive accuracy, historical primary-text verification, or medical validity. No new ephemeris or chart calculations are included in this restructuring.


<a name="section-2"></a>
## 2. Retrieval and Interpretation Framework

<a name="section-2-1"></a>
### 2.1. Scope and doctrine handling

This reference organizes the Morinus interpretation rules as atomic, locally complete units for chart judgment. The doctrine treats astrological signification as causal efficacy: a planet, sign, fixed star, aspect, house placement, or rulership is relevant insofar as it tends to bring the signified matter about.

All unlabelled rule units below are source doctrine. `[SOURCE_QUALIFICATION]` marks a source rule that limits or refines another rule. `[PROJECT_CONVENTION]` marks an implementation rule supplied by the astrology project rather than by Morinus doctrine. `[UNCERTAINTY]` marks a concept or threshold left undefined by the rules. `[BLOCKED_STEP]` marks a required datum or procedure not supplied by this rule corpus.

Do not harmonize competing determinations into a universal rule. Judge the active network of house position, rulership, dispositorship, zodiacal state, aspects, natural analogy, and source qualifications.

<a name="section-2-2"></a>
### 2.2. Required chart inputs for Morinus interpretation

- house cusps and planetary house positions.
- sign placement of each relevant planet.
- domicile ruler of each relevant sign or house cusp.
- exaltation ruler where the rule requires exaltation.
- triplicity ruler or rulers where the rule requires triplicity.
- detriment, fall, or peregrine condition where present.
- dispositor of every relevant planet.
- conjunctions and aspects, including aspect type.
- applying or separating status when available.
- planetary natural qualities and analogies when the judgment requires them.
- relative proximity of planets to the relevant house cusp.
- order of planets in diurnal motion when applying the multi-planet sequence rules.

[BLOCKED_STEP] The Morinus rules do not define a house-system calculation. Use the controlling chart source for house cusps and house placement, and keep that implementation choice separate from Morinus doctrine.

<a name="section-2-3"></a>
### 2.3. Master interpretation procedure for a house or topic

1. Define the exact topic and identify its house.
2. Determine whether the house is empty, occupied by one planet, or occupied by several planets.
3. For every relevant planet, judge zodiacal state before judging terrestrial state.
4. Judge physical house position. Physical position is normally the most immediate accidental determination.
5. Judge the planet's dispositor and the dispositor's state.
6. Judge house rulerships and any house combinations created by ruler placement.
7. Add exaltation and triplicity only at the weight supplied by the Morinus rules.
8. Add aspects as determinations transmitted from the sending planets.
9. Use natural analogy as confirmation or contradiction, never as a substitute for concrete accidental determination.
10. When testimonies compete, compare strength, natural analogy, zodiacal state, terrestrial state, cusp proximity, and aspect condition.
11. Determine whether the topic is realized, prevented, destroyed after realization, or converted into happiness or unhappiness.
12. Determine quality, quantity, durability, obstacles, practical or moral condition, and later reversal only where the rules support those judgments.
13. State the causal channel explicitly: occupied house, ruled house, dispositor house, or the houses carried by an aspecting planet.
14. Preserve material counter-testimony instead of forcing a one-factor judgment.

<a name="section-2-4"></a>
### 2.4. Recommended output fields for a Morinus topical judgment

```text
TOPIC:
HOUSE:
HOUSE MODE: empty / one planet / many planets
PRIMARY DETERMINERS:
ZODIACAL STATE:
TERRESTRIAL STATE:
RULERSHIP LINKS:
DISPOSITOR LINKS:
ASPECT LINKS:
NATURAL ANALOGY:
REALIZATION: realize / prevent / destroy / mixed / uncertain
QUALITY:
DURABILITY:
CAUSAL CHANNEL:
SEQUENCE OR REVERSAL:
COUNTER-TESTIMONY:
FINAL SYNTHESIS:
```

<a name="section-2-5"></a>
### 2.5. General determination hierarchy and its qualification

The general Morinus hierarchy is: physical house position first, disposition or rulership second, and aspects third. This hierarchy is a default, not an absolute ranking.

[SOURCE_QUALIFICATION] [MOR-ASP-003](#mor-asp-003) states that aspect influence is often more important than rulership, especially when Saturn or Mars sends a hard aspect to the Ascendant. A strong aspect may therefore outweigh rulership where the source explicitly supports that comparison. Do not convert these statements into fixed numerical weights.

<a name="section-2-6"></a>
### 2.6. Four possible outcomes of a planetary determination

For a particular house or topic, a planetary determination may produce one of four basic outcomes:

1. realize the matter;
2. prevent realization;
3. destroy what has already been realized;
4. make the realized matter a cause of happiness or unhappiness for the native.

<a name="section-2-7"></a>
### 2.7. Zodiacal state and terrestrial state

Zodiacal state governs the quality of a planet's action. In these rules, zodiacal state is assembled from the planet's essential nature, the sign occupied, the nature and state of the dispositor, and the quality of aspects received.

Terrestrial state is the planet's house position relative to the horizon. Terrestrial state identifies the class of affairs in which the planet acts.

A planet in good zodiacal state functions benefically in the chart, although Saturn and Mars retain dangerous potential in the 8th house, 12th house, and partly the 7th house. A planet in bad zodiacal state functions malefically, and natural malefics become more harmful. A planet in mediocre zodiacal state has mixed, moderate, or incomplete effects.

<a name="section-2-8"></a>
### 2.8. House meanings and source-specific house polarity

A house has essential meanings belonging directly to that house and accidental meanings received from the opposite house. A house ruler directly governs the essential meanings of its own house unless another source rule extends that action.

The Morinus rules explicitly treat the 8th and 12th houses as unfortunate. The 7th house is partially unfortunate when it signifies battles and open enemies. [MOR-ONE-004](#mor-one-004) nevertheless lists houses 1, 2, 3, 4, 5, 6, 7, 9, 10, and 11 as fortunate for the purpose of that rule. `[SOURCE_QUALIFICATION]` The 7th house therefore cannot be assigned one global fortunate or unfortunate status; judge the specific 7th-house topic.

<a name="section-2-9"></a>
### 2.9. Retrieval route by chart situation

| Chart situation | Controlling rule family | Supporting rule families |
| --- | --- | --- |
| Empty house | MOR-EMPTY-* | MOR-GEN-*, MOR-RULER-*, MOR-ASP-* |
| One planet in a house | MOR-ONE-* | MOR-GEN-*, MOR-RULER-*, MOR-ASP-* |
| Several planets in a house | MOR-MANY-* | MOR-GEN-*, MOR-RULER-*, MOR-ASP-* |
| House ruler in another house | MOR-RULER-* | MOR-ONE-*, MOR-ASP-* |
| One planet ruling several houses | MOR-MULTI-* | MOR-RULER-*, MOR-GEN-* |
| Domicile, exaltation, or triplicity | MOR-DIGN-* | MOR-RULER-*, MOR-GEN-* |
| Detriment, fall, or peregrine condition | MOR-DEB-* | MOR-GEN-*, MOR-ASP-* |
| Aspect judgment | MOR-ASP-* | MOR-GEN-*, MOR-DET-* |

<a name="section-3"></a>
## 3. Accidental Determination of Celestial Agents

<a name="section-3-1"></a>
### 3.1. Agency, nature, and the limits of determination

<a name="mor-det-001"></a>
#### 3.1.1. MOR-DET-001 - Each planet, sign, and fixed star produces distinct, specific effects in each house; no celestial agent behaves identically in all houses

Each planet, sign, and fixed star produces distinct, specific effects in each house; no celestial agent behaves identically in all houses.

<a name="mor-det-002"></a>
#### 3.1.2. MOR-DET-002 - Even in the same house, each planet, sign, and fixed star yields different types of effects according to its own nature and determinations

Even in the same house, each planet, sign, and fixed star yields different types of effects according to its own nature and determinations.

<a name="mor-det-003"></a>
#### 3.1.3. MOR-DET-003 - A single planet generates different effects through conjunction, opposition, trine, square, and other aspects

A single planet generates different effects through conjunction, opposition, trine, square, and other aspects; the aspect form changes the outcome.

<a name="mor-det-004"></a>
#### 3.1.4. MOR-DET-004 - The same geometric aspect produces different concrete results when it is sent from different planets; the sending planet's nature matters

The same geometric aspect produces different concrete results when it is sent from different planets; the sending planet's nature matters.

<a name="mor-det-005"></a>
#### 3.1.5. MOR-DET-005 - One planet can yield different results depending on which houses it rules; house rulership changes its line of action

One planet can yield different results depending on which houses it rules; house rulership changes its line of action.

<a name="mor-det-006"></a>
#### 3.1.6. MOR-DET-006 - A zodiacal point occupied by a planet in the nativity transmits that planet's influence to the native for life, according to the planet's properties

A zodiacal point occupied by a planet in the nativity transmits that planet's influence to the native for life, according to the planet's properties.

<a name="mor-det-007"></a>
#### 3.1.7. MOR-DET-007 - The same zodiacal degree can be Ascendant for one native and some other cusp for another

The same zodiacal degree can be Ascendant for one native and some other cusp for another; its effects follow whichever house it occupies in that chart.

<a name="mor-det-008"></a>
#### 3.1.8. MOR-DET-008 - All rules given about planets apply analogously to their aspects: aspects are themselves carriers of planetary determination

All rules given about planets apply analogously to their aspects: aspects are themselves carriers of planetary determination.

<a name="mor-det-009"></a>
#### 3.1.9. MOR-DET-009 - Every celestial agent acts only according to its own nature and power; nothing acts outside its own capacity

Every celestial agent acts only according to its own nature and power; nothing acts outside its own capacity.

<a name="mor-det-010"></a>
#### 3.1.10. MOR-DET-010 - The range of effects a celestial agent can cause for a given native is limited by that native's capacity to receive and respond to the influence

The range of effects a celestial agent can cause for a given native is limited by that native's capacity to receive and respond to the influence.

<a name="mor-det-011"></a>
#### 3.1.11. MOR-DET-011 - The same agent, in the same conditions, always produces the same effects in the same subject; variation comes from changed conditions or subjects

The same agent, in the same conditions, always produces the same effects in the same subject; variation comes from changed conditions or subjects.

<a name="section-3-2"></a>
### 3.2. Distinct properties of houses, planets, signs, aspects, and fixed stars

<a name="mor-det-012"></a>
#### 3.2.1. MOR-DET-012 - Each house is distinct from every other by its own proper significations and properties

Each house is distinct from every other by its own proper significations and properties.

<a name="mor-det-013"></a>
#### 3.2.2. MOR-DET-013 - Each planet differs from every other by its nature and active qualities of influx

Each planet differs from every other by its nature and active qualities of influx.

<a name="mor-det-014"></a>
#### 3.2.3. MOR-DET-014 - All zodiacal signs differ from one another by elemental nature, active properties, or both

All zodiacal signs differ from one another by elemental nature, active properties, or both.

<a name="mor-det-015"></a>
#### 3.2.4. MOR-DET-015 - Different aspects from the same planet differ in properties and power; not all aspects from one planet are equivalent

Different aspects from the same planet differ in properties and power; not all aspects from one planet are equivalent.

<a name="mor-det-016"></a>
#### 3.2.5. MOR-DET-016 - Fixed stars do not all share the same nature or properties; each has its own character

Fixed stars do not all share the same nature or properties; each has its own character.

<a name="section-3-3"></a>
### 3.3. Combined influences and subject-specific causal effects

<a name="mor-det-017"></a>
#### 3.3.1. MOR-DET-017 - Diverse astral influences always combine within the native; events arise from combined influences, not a single factor

Diverse astral influences always combine within the native; events arise from combined influences, not a single factor.

<a name="mor-det-018"></a>
#### 3.3.2. MOR-DET-018 - The same planet in the same sign repeatedly produces the same specific effects (elemental and 'influential') in the same subject

The same planet in the same sign repeatedly produces the same specific effects (elemental and 'influential') in the same subject.

<a name="mor-det-019"></a>
#### 3.3.3. MOR-DET-019 - No two planets, whether acting separately or together, can each produce exactly the same effects in one chart; each has unique output

No two planets, whether acting separately or together, can each produce exactly the same effects in one chart; each has unique output.

<a name="mor-det-020"></a>
#### 3.3.4. MOR-DET-020 - One planet can produce different effects in the same subject at different times or in different determinations

One planet can produce different effects in the same subject at different times or in different determinations.

<a name="mor-det-021"></a>
#### 3.3.5. MOR-DET-021 - No planet's influence has exactly the same effect on subjects of different sorts, nor identically on many subjects of the same sort

No planet's influence has exactly the same effect on subjects of different sorts, nor identically on many subjects of the same sort.

<a name="mor-det-022"></a>
#### 3.3.6. MOR-DET-022 - When a planet is outside its own sign, it acts one way through the house it occupies and another way through the house(s) it rules

When a planet is outside its own sign, it acts one way through the house it occupies and another way through the house(s) it rules.

<a name="mor-det-023"></a>
#### 3.3.7. MOR-DET-023 - A planet signifies a thing only insofar as it actually tends to bring that thing about causally

A planet signifies a thing only insofar as it actually tends to bring that thing about causally; 'signify' is tied to efficacy, not mere symbolism.

<a name="section-4"></a>
## 4. General Interpretation of the Celestial Figure

<a name="section-4-1"></a>
### 4.1. Planetary, zodiacal, and terrestrial states

<a name="mor-gen-001"></a>
#### 4.1.1. MOR-GEN-001 - Each planet always acts together with the sign it occupies; its effects are composite: planetary nature plus sign

Each planet always acts together with the sign it occupies; its effects are composite: planetary nature plus sign.

<a name="mor-gen-002"></a>
#### 4.1.2. MOR-GEN-002 - Each sign always operates according to the nature and zodiacal state of its ruler

Each sign always operates according to the nature and zodiacal state of its ruler, but not always according to that ruler's local (house) determination.

<a name="mor-gen-003"></a>
#### 4.1.3. MOR-GEN-003 - Each planet acts according to the nature and zodiacal state of its dispositor, often also according to the dispositor's terrestrial state, and partly according to a secondary ruler

Each planet acts according to the nature and zodiacal state of its dispositor, often also according to the dispositor's terrestrial state, and partly according to a secondary ruler.

<a name="mor-gen-004"></a>
#### 4.1.4. MOR-GEN-004 - First, determine a planet's zodiacal state, because that governs the quality (good, bad, mixed) of its effects

First, determine a planet's zodiacal state, because that governs the quality (good, bad, mixed) of its effects.

<a name="mor-gen-005"></a>
#### 4.1.5. MOR-GEN-005 - Next, determine a planet's terrestrial state (house position relative to the horizon), because that governs the category of affairs it affects

Next, determine a planet's terrestrial state (house position relative to the horizon), because that governs the category of affairs it affects.

<a name="mor-gen-006"></a>
#### 4.1.6. MOR-GEN-006 - Zodiacal state = essential nature of the planet + variable elements: sign nature, dispositor's nature and state, and quality of received aspects

Zodiacal state = essential nature of the planet + variable elements: sign nature, dispositor's nature and state, and quality of received aspects.

<a name="mor-gen-007"></a>
#### 4.1.7. MOR-GEN-007 - Terrestrial state = the planet's house position relative to the horizon; the house expresses where and on what affairs the planet acts

Terrestrial state = the planet's house position relative to the horizon; the house expresses where and on what affairs the planet acts.

<a name="section-4-2"></a>
### 4.2. Beneficence, maleficence, and house outcomes

<a name="mor-gen-008"></a>
#### 4.2.1. MOR-GEN-008 - Any planet in favorable zodiacal state is counted as benefic in that chart, regardless of house

Any planet in favorable zodiacal state is counted as benefic in that chart, regardless of house.

<a name="mor-gen-009"></a>
#### 4.2.2. MOR-GEN-009 - Saturn and Mars, even in good zodiacal state, still produce dangerous effects in the 8th, 12th, and partially in the 7th

Saturn and Mars, even in good zodiacal state, still produce dangerous effects in the 8th, 12th, and partially in the 7th.

<a name="mor-gen-010"></a>
#### 4.2.3. MOR-GEN-010 - Any planet in unfavorable zodiacal state acts as malefic in any house; this strongly intensifies the harm of naturally malefic planets

Any planet in unfavorable zodiacal state acts as malefic in any house; this strongly intensifies the harm of naturally malefic planets.

<a name="mor-gen-011"></a>
#### 4.2.4. MOR-GEN-011 - A planet in mediocre zodiacal state has intermediate influence between benefic and malefic; its output is mixed or moderate

A planet in mediocre zodiacal state has intermediate influence between benefic and malefic; its output is mixed or moderate.

<a name="mor-gen-012"></a>
#### 4.2.5. MOR-GEN-012 - Benefics by nature and zodiacal state in fortunate houses directly produce advantages

Benefics by nature and zodiacal state in fortunate houses directly produce advantages; in unfortunate houses, they suppress or mitigate disadvantages.

<a name="mor-gen-013"></a>
#### 4.2.6. MOR-GEN-013 - Malefics by nature or zodiacal state in unfortunate houses directly cause misfortune; in fortunate houses, they block and spoil advantages

Malefics by nature or zodiacal state in unfortunate houses directly cause misfortune; in fortunate houses, they block and spoil advantages.

<a name="section-4-3"></a>
### 4.3. Specific determination, natural analogy, and priority

<a name="mor-gen-014"></a>
#### 4.3.1. MOR-GEN-014 - A planet is directed toward a particular signification by

A planet is directed toward a particular signification by: house position, essential dignity, aspects and antiscions, and dispositional ties with other bodies.

<a name="mor-gen-015"></a>
#### 4.3.2. MOR-GEN-015 - Natural analogies of a planet are too general to constitute specific determination

Natural analogies of a planet are too general to constitute specific determination; they confirm, but do not override, concrete accidental determinations that agree with them.

<a name="mor-gen-016"></a>
#### 4.3.3. MOR-GEN-016 - When natural analogies conflict with accidental determinations, they cannot completely cancel those determinations

When natural analogies conflict with accidental determinations, they cannot completely cancel those determinations.

<a name="mor-gen-017"></a>
#### 4.3.4. MOR-GEN-017 - Connection with another planet involves two determinations

Connection with another planet involves two determinations: the other planet's nature and analogies, and the other planet's own determinations in the chart.

<a name="mor-gen-018"></a>
#### 4.3.5. MOR-GEN-018 - Physical house position is the strongest determination; next is disposition/rulership; last are aspects, in strength ranking

Physical house position is the strongest determination; next is disposition/rulership; last are aspects, in strength ranking.

<a name="section-4-4"></a>
### 4.4. Realization and the quality of events

<a name="mor-gen-019"></a>
#### 4.4.1. MOR-GEN-019 - For any particular determination, planetary action may: realize its object, prevent its realization, destroy it once realized, or convert its realization into happiness or unhappiness for the native

For any particular determination, planetary action may: realize its object, prevent its realization, destroy it once realized, or convert its realization into happiness or unhappiness for the native.

<a name="mor-gen-020"></a>
#### 4.4.2. MOR-GEN-020 - House position or rulership shows whether certain classes of events may or may not befall the native, but does not itself guarantee realization

House position or rulership shows whether certain classes of events may or may not befall the native, but does not itself guarantee realization.

<a name="mor-gen-021"></a>
#### 4.4.3. MOR-GEN-021 - Realization (or not), and the quality and nature of the affairs produced, depend on the planet's nature, its dispositor, and their zodiacal states

Realization (or not), and the quality and nature of the affairs produced, depend on the planet's nature, its dispositor, and their zodiacal states.

<a name="section-5"></a>
## 5. Empty-House Judgment

<a name="mor-empty-001"></a>
### 5.1. MOR-EMPTY-001 - If a house has no planets, judge realization, non-realization, and quality of its affairs from the nature and state of its ruler

If a house has no planets, judge realization, non-realization, and quality of its affairs from the nature and state of its ruler.

<a name="mor-empty-002"></a>
### 5.2. MOR-EMPTY-002 - If the Ascendant is empty, it still speaks more strongly about life and constitution than its absent ruler

If the Ascendant is empty, it still speaks more strongly about life and constitution than its absent ruler; aspects to the Ascendant are stronger than aspects to its ruler in that case, and similarly for the Midheaven.

<a name="section-6"></a>
## 6. One Planet in a House

<a name="section-6-1"></a>
### 6.1. Occupied-house principles and natural analogy

<a name="mor-one-001"></a>
#### 6.1.1. MOR-ONE-001 - If only one planet occupies a house, it chiefly decides whether the house's affairs are realized and what quality they have

If only one planet occupies a house, it chiefly decides whether the house's affairs are realized and what quality they have; its dispositor participates secondarily.

<a name="mor-one-002"></a>
#### 6.1.2. MOR-ONE-002 - A planet with natural analogy to the house's significations (by position or rulership) realizes those matters, beneficially or harmfully according to its zodiacal harmony or disharmony with the house

A planet with natural analogy to the house's significations (by position or rulership) realizes those matters, beneficially or harmfully according to its zodiacal harmony or disharmony with the house.

<a name="mor-one-003"></a>
#### 6.1.3. MOR-ONE-003 - If a planet's nature is contrary to the house's significations, it tends to hinder, prevent, destroy, or turn any realization into trouble

If a planet's nature is contrary to the house's significations, it tends to hinder, prevent, destroy, or turn any realization into trouble.

<a name="section-6-2"></a>
### 6.2. Planets in fortunate houses

<a name="mor-one-004"></a>
#### 6.2.1. MOR-ONE-004 - A planet benefic by nature and zodiacal state in a fortunate house (1, 2, 3, 4, 5, 6, 7, 9, 10, 11) realizes the house's inherent advantages

A planet benefic by nature and zodiacal state in a fortunate house (1, 2, 3, 4, 5, 6, 7, 9, 10, 11) realizes the house's inherent advantages; harmonies between its nature and house meanings must still be evaluated.

<a name="mor-one-005"></a>
#### 6.2.2. MOR-ONE-005 - A naturally benefic in a fortunate house, but hindered by sign or afflicted by bad aspects, fails to realize the house's advantages or realizes them with obstacles, morally questionable means, small quantity, poor quality, short duration, or practical uselessness

A naturally benefic in a fortunate house, but hindered by sign or afflicted by bad aspects, fails to realize the house's advantages or realizes them with obstacles, morally questionable means, small quantity, poor quality, short duration, or practical uselessness.

<a name="mor-one-006"></a>
#### 6.2.3. MOR-ONE-006 - A naturally benefic in mediocre zodiacal state in a fortunate house does realize house matters more reliably than if badly disposed

A naturally benefic in mediocre zodiacal state in a fortunate house does realize house matters more reliably than if badly disposed, but the quality, quantity, and duration of the gains are mediocre.

<a name="mor-one-007"></a>
#### 6.2.4. MOR-ONE-007 - A planet malefic by nature and zodiacal state in a fortunate house blocks its advantages from being achieved and, if any advantages arise, turns them into sources of misfortune

A planet malefic by nature and zodiacal state in a fortunate house blocks its advantages from being achieved and, if any advantages arise, turns them into sources of misfortune.

<a name="mor-one-008"></a>
#### 6.2.5. MOR-ONE-008 - A planet malefic by nature but in favorable zodiacal state in a fortunate house can bring about the house's good

A planet malefic by nature but in favorable zodiacal state in a fortunate house can bring about the house's good, provided it is not opposed by planets analogous to the house; even then, the advantages are imperfect, achieved by problematic methods, difficult, or followed by unhappiness.

<a name="mor-one-009"></a>
#### 6.2.6. MOR-ONE-009 - A planet malefic by nature, in mediocre zodiacal state, in a fortunate house neither grants nor fully removes advantages

A planet malefic by nature, in mediocre zodiacal state, in a fortunate house neither grants nor fully removes advantages, but significantly obstructs their full realization, especially when contrary by nature to the house.

<a name="section-6-3"></a>
### 6.3. Planets in unfortunate houses

<a name="mor-one-010"></a>
#### 6.3.1. MOR-ONE-010 - A planet benefic by nature and good zodiacal state in an unfortunate house (8th or 12th) suppresses or mitigates the misfortunes signified there

A planet benefic by nature and good zodiacal state in an unfortunate house (8th or 12th) suppresses or mitigates the misfortunes signified there; the 7th is partially unfortunate insofar as it signifies battles and open enemies.

<a name="mor-one-011"></a>
#### 6.3.2. MOR-ONE-011 - A planet benefic by nature but in bad zodiacal state in the 8th or 12th, or ruling them from elsewhere, will not prevent severe illness or violent death

A planet benefic by nature but in bad zodiacal state in the 8th or 12th, or ruling them from elsewhere, will not prevent severe illness or violent death.

<a name="mor-one-012"></a>
#### 6.3.3. MOR-ONE-012 - A planet benefic by nature, in mediocre zodiacal state, in the 8th or 12th neither causes nor removes misfortune

A planet benefic by nature, in mediocre zodiacal state, in the 8th or 12th neither causes nor removes misfortune, but softens its quality and limits its extent.

<a name="mor-one-013"></a>
#### 6.3.4. MOR-ONE-013 - A planet malefic by nature, in favorable zodiacal state, in an unfortunate house does not prevent misfortune (natural malice is still active)

A planet malefic by nature, in favorable zodiacal state, in an unfortunate house does not prevent misfortune (natural malice is still active), but allows escape or mitigates severity, provided its favorable state includes good aspects from benefics.

<a name="mor-one-014"></a>
#### 6.3.5. MOR-ONE-014 - If the same malefic's favorable zodiacal state consists only in being in domicile or exaltation and lacks good benefic aspects, its malefic power is intensified instead of softened

If the same malefic's favorable zodiacal state consists only in being in domicile or exaltation and lacks good benefic aspects, its malefic power is intensified instead of softened.

<a name="mor-one-015"></a>
#### 6.3.6. MOR-ONE-015 - A planet malefic by nature and in bad zodiacal state in an unfortunate house strongly promotes realization of that house's troubles, leads to their onset, and tends toward disgrace, infamy, or violent outcomes

A planet malefic by nature and in bad zodiacal state in an unfortunate house strongly promotes realization of that house's troubles, leads to their onset, and tends toward disgrace, infamy, or violent outcomes.

<a name="mor-one-016"></a>
#### 6.3.7. MOR-ONE-016 - A planet malefic by nature and in mediocre zodiacal state in an unfortunate house contributes to misfortune

A planet malefic by nature and in mediocre zodiacal state in an unfortunate house contributes to misfortune, but in reduced scope compared to a fully bad zodiacal state.

<a name="section-6-4"></a>
### 6.4. Essential meanings, rulership, and aspect connections

<a name="mor-one-017"></a>
#### 6.4.1. MOR-ONE-017 - Each house has essential meanings (its own) and accidental meanings (from its opposite)

Each house has essential meanings (its own) and accidental meanings (from its opposite); a benefic in good zodiacal state in an unfortunate house diminishes essential misfortune there but arouses accidental good-fortune significations.

<a name="mor-one-018"></a>
#### 6.4.2. MOR-ONE-018 - A malefic in any zodiacal state, by opposition to an opposite house, hinders fortunate accidental meanings or realizes unfortunate ones

A malefic in any zodiacal state, by opposition to an opposite house, hinders fortunate accidental meanings or realizes unfortunate ones.

<a name="mor-one-019"></a>
#### 6.4.3. MOR-ONE-019 - When a planet both rules a house and is physically in it, its effects in that house become especially strong and intense

When a planet both rules a house and is physically in it, its effects in that house become especially strong and intense.

<a name="mor-one-020"></a>
#### 6.4.4. MOR-ONE-020 - When a planet rules a house different from the house it occupies, its action can combine the significations of both houses

When a planet rules a house different from the house it occupies, its action can combine the significations of both houses, but not always; it may act by position, by one rulership, by the other rulership, or by combinations thereof, as permitted by the affairs involved.

<a name="mor-one-021"></a>
#### 6.4.5. MOR-ONE-021 - Among the possible combinations, those most in accord with the planet's nature, zodiacal state, and analogies are the most likely to be realized

Among the possible combinations, those most in accord with the planet's nature, zodiacal state, and analogies are the most likely to be realized.

<a name="mor-one-022"></a>
#### 6.4.6. MOR-ONE-022 - Beyond house position, a planet can be further determined through conjunction or aspect with another planet toward the other planet's analogies

Beyond house position, a planet can be further determined through conjunction or aspect with another planet toward the other planet's analogies.

<a name="mor-one-023"></a>
#### 6.4.7. MOR-ONE-023 - Aspects a planet receives further determine it toward the significations of the planet sending the aspect, based on the sender's position and rulership in the nativity

Aspects a planet receives further determine it toward the significations of the planet sending the aspect, based on the sender's position and rulership in the nativity.

<a name="section-6-5"></a>
### 6.5. Dispositorship, reversals, and source application

<a name="mor-one-024"></a>
#### 6.5.1. MOR-ONE-024 - A planet depends more directly on its dispositor when in conjunction or close aspect with it

A planet depends more directly on its dispositor when in conjunction or close aspect with it; the tighter the aspect, the stronger this dependence.

<a name="mor-one-025"></a>
#### 6.5.2. MOR-ONE-025 - If a planet is in bad zodiacal or terrestrial state but its dispositor is in good state, affairs signified by the first go badly at first but later improve, especially if the first approaches a good aspect from its dispositor

If a planet is in bad zodiacal or terrestrial state but its dispositor is in good state, affairs signified by the first go badly at first but later improve, especially if the first approaches a good aspect from its dispositor.

<a name="mor-one-026"></a>
#### 6.5.3. MOR-ONE-026 - Conversely, if the planet is in good zodiacal state but its dispositor is in bad state, initial success or happiness turns later into misfortune

Conversely, if the planet is in good zodiacal state but its dispositor is in bad state, initial success or happiness turns later into misfortune.

<a name="mor-one-027"></a>
#### 6.5.4. MOR-ONE-027 - All rules about planetary states and determinations from Rule 35-47 and 49-51 (in the source) also apply to house rulers

All rules about planetary states and determinations from Rule 35-47 and 49-51 (in the source) also apply to house rulers.

<a name="section-7"></a>
## 7. Many Planets in a House

<a name="section-7-1"></a>
### 7.1. Relative influence among several occupants

<a name="mor-many-001"></a>
#### 7.1.1. MOR-MANY-001 - The more planets physically together in a house, the more the affairs of that house will be marked by something extraordinary or notable

The more planets physically together in a house, the more the affairs of that house will be marked by something extraordinary or notable.

<a name="mor-many-002"></a>
#### 7.1.2. MOR-MANY-002 - When many planets occupy one house, each acts according to its own nature and determinations

When many planets occupy one house, each acts according to its own nature and determinations; first evaluate each individually according to the earlier rules.

<a name="mor-many-003"></a>
#### 7.1.3. MOR-MANY-003 - In a multi-planet house, the strongest influence on the house's meanings comes first from the planet that rules the house, second from the planet exalted in that sign, third from the planet whose nature is closest to the house's significations

In a multi-planet house, the strongest influence on the house's meanings comes first from the planet that rules the house, second from the planet exalted in that sign, third from the planet whose nature is closest to the house's significations.

<a name="mor-many-004"></a>
#### 7.1.4. MOR-MANY-004 - If rulership and natural analogy fall in different planets, consider those two or three planets together as co-determiners

If rulership and natural analogy fall in different planets, consider those two or three planets together as co-determiners.

<a name="mor-many-005"></a>
#### 7.1.5. MOR-MANY-005 - Fourth in power is the planet nearest to the house cusp

Fourth in power is the planet nearest to the house cusp.

<a name="section-7-2"></a>
### 7.2. Competing and combined planetary testimony

<a name="mor-many-006"></a>
#### 7.2.1. MOR-MANY-006 - If some of the planets in a house are analogous to its significations and others contrary, compare group strength

If some of the planets in a house are analogous to its significations and others contrary, compare group strength: if the analogous group is stronger, the house's affairs are realized; if the contrary group dominates, realization is impeded or prevented.

<a name="mor-many-007"></a>
#### 7.2.2. MOR-MANY-007 - If all occupying planets are benefics, they strongly promote fulfillment of the house's good and suppression of its misfortunes

If all occupying planets are benefics, they strongly promote fulfillment of the house's good and suppression of its misfortunes, unless badly disposed.

<a name="mor-many-008"></a>
#### 7.2.3. MOR-MANY-008 - If all occupying planets are malefics, they promote misfortune unless their zodiacal state is good and the house is favorable

If all occupying planets are malefics, they promote misfortune unless their zodiacal state is good and the house is favorable.

<a name="mor-many-009"></a>
#### 7.2.4. MOR-MANY-009 - When benefics and malefics are mixed in one house, carefully determine which group is stronger and judge realization or frustration accordingly

When benefics and malefics are mixed in one house, carefully determine which group is stronger and judge realization or frustration accordingly.

<a name="section-7-3"></a>
### 7.3. Temporal sequence and shared dispositorship

<a name="mor-many-010"></a>
#### 7.3.1. MOR-MANY-010 - In a fortunate house: a benefic followed (in diurnal motion) by another benefic signals stable good from the house's affairs

In a fortunate house: a benefic followed (in diurnal motion) by another benefic signals stable good from the house's affairs.

<a name="mor-many-011"></a>
#### 7.3.2. MOR-MANY-011 - In a fortunate house: a benefic followed by a malefic shows that gained fortune will later be lost

In a fortunate house: a benefic followed by a malefic shows that gained fortune will later be lost.

<a name="mor-many-012"></a>
#### 7.3.3. MOR-MANY-012 - In an unfortunate house: a benefic followed by another benefic shows that misfortune will not fully realize, or will be realized only in a very limited way

In an unfortunate house: a benefic followed by another benefic shows that misfortune will not fully realize, or will be realized only in a very limited way.

<a name="mor-many-013"></a>
#### 7.3.4. MOR-MANY-013 - In an unfortunate house: a benefic followed by a malefic shows that misfortune will occur, but the native will escape it

In an unfortunate house: a benefic followed by a malefic shows that misfortune will occur, but the native will escape it.

<a name="mor-many-014"></a>
#### 7.3.5. MOR-MANY-014 - In an unfortunate house: a malefic followed by another malefic shows very serious misfortunes from which the native cannot escape

In an unfortunate house: a malefic followed by another malefic shows very serious misfortunes from which the native cannot escape.

<a name="mor-many-015"></a>
#### 7.3.6. MOR-MANY-015 - 'Benefic' and 'malefic' in these sequence rules must be interpreted according to the earlier definitions based on nature and zodiacal state

'Benefic' and 'malefic' in these sequence rules must be interpreted according to the earlier definitions based on nature and zodiacal state.

<a name="mor-many-016"></a>
#### 7.3.7. MOR-MANY-016 - 'Followed' in these sequence rules refers to the order of bodies along diurnal motion

'Followed' in these sequence rules refers to the order of bodies along diurnal motion: the planet nearer the cusp precedes; the farther one follows.

<a name="mor-many-017"></a>
#### 7.3.8. MOR-MANY-017 - When many planets are together in a house and their dispositor is in another house, the affairs of the dispositor's house form the starting point or channel for the fortune or misfortune produced by the group

When many planets are together in a house and their dispositor is in another house, the affairs of the dispositor's house form the starting point or channel for the fortune or misfortune produced by the group.

<a name="section-8"></a>
## 8. House Rulers and House Combinations

<a name="section-8-1"></a>
### 8.1. House rulers occupying their own houses

<a name="mor-ruler-001"></a>
#### 8.1.1. MOR-RULER-001 - When a house ruler is physically in its own house, it realizes that house's advantages powerfully

When a house ruler is physically in its own house, it realizes that house's advantages powerfully, especially when naturally analogous to the house.

<a name="mor-ruler-002"></a>
#### 8.1.2. MOR-RULER-002 - In an unfortunate house, a ruler in its own house tends to deliver the native from that house's troubles (except death, which is a natural necessity)

In an unfortunate house, a ruler in its own house tends to deliver the native from that house's troubles (except death, which is a natural necessity).

<a name="mor-ruler-003"></a>
#### 8.1.3. MOR-RULER-003 - Even Saturn and Mars as rulers in the 8th or 12th can often deliver the native from difficulties there

Even Saturn and Mars as rulers in the 8th or 12th can often deliver the native from difficulties there, unless tied to other malefics or in hard aspect to the Lights or the Ascendant ruler.

<a name="section-8-2"></a>
### 8.2. Rulers connecting the topics of different houses

<a name="mor-ruler-004"></a>
#### 8.2.1. MOR-RULER-004 - When the ruler of one house is placed in another, the significations of the two houses can combine

When the ruler of one house is placed in another, the significations of the two houses can combine, but not always; the planet sometimes acts by position only, sometimes by one rulership, sometimes by the other, and sometimes by multiple determinations at once.

<a name="mor-ruler-005"></a>
#### 8.2.2. MOR-RULER-005 - House-combination via the ruler follows the real possibilities of the houses' affairs

House-combination via the ruler follows the real possibilities of the houses' affairs; those combinations best matching the ruler's nature, zodiacal state, and analogies are most likely to manifest.

<a name="mor-ruler-006"></a>
#### 8.2.3. MOR-RULER-006 - A ruler of one house placed in another shows that affairs of the first house become the cause or starting point for various affairs of the second

A ruler of one house placed in another shows that affairs of the first house become the cause or starting point for various affairs of the second.

<a name="mor-ruler-007"></a>
#### 8.2.4. MOR-RULER-007 - When the ruler of the 1st is placed in another house, or the ruler of some other house is placed in the 1st, the meanings of these houses always combine

When the ruler of the 1st is placed in another house, or the ruler of some other house is placed in the 1st, the meanings of these houses always combine.

<a name="mor-ruler-008"></a>
#### 8.2.5. MOR-RULER-008 - Ruler of the 1st in another house shows that the native's inclinations and intellectual tendencies are primarily directed toward that house's topics

Ruler of the 1st in another house shows that the native's inclinations and intellectual tendencies are primarily directed toward that house's topics.

<a name="section-8-3"></a>
### 8.3. Opposite-house meanings and additional connections

<a name="mor-ruler-009"></a>
#### 8.3.1. MOR-RULER-009 - Although each house accidentally contains the meanings of its opposite, the ruler of a house directly affects only the essential significations of its own house, not the accidental meanings, unless it is physically in the house or disposes the opposite house's ruler

Although each house accidentally contains the meanings of its opposite, the ruler of a house directly affects only the essential significations of its own house, not the accidental meanings, unless it is physically in the house or disposes the opposite house's ruler.

<a name="mor-ruler-010"></a>
#### 8.3.2. MOR-RULER-010 - When a ruler is in its own house, its influence on accidental meanings (from the opposite house) is negative, because the opposite is then its detriment

When a ruler is in its own house, its influence on accidental meanings (from the opposite house) is negative, because the opposite is then its detriment.

<a name="mor-ruler-011"></a>
#### 8.3.3. MOR-RULER-011 - A planet in a house also influences the houses in trine to that house

A planet in a house also influences the houses in trine to that house.

<a name="mor-ruler-012"></a>
#### 8.3.4. MOR-RULER-012 - A planet ruling one house but occupying another acts by the meanings of both the ruled and occupied houses and by the planets located in the houses it rules

A planet ruling one house but occupying another acts by the meanings of both the ruled and occupied houses and by the planets located in the houses it rules.

<a name="section-8-4"></a>
### 8.4. Debility and death-related rulership

<a name="mor-ruler-013"></a>
#### 8.4.1. MOR-RULER-013 - Ruler of the 1st or 10th in detriment or fall is especially destructive for life, status, or career

Ruler of the 1st or 10th in detriment or fall is especially destructive for life, status, or career.

<a name="mor-ruler-014"></a>
#### 8.4.2. MOR-RULER-014 - Ruler of a given house in the 8th indicates that the native's death will be caused directly by people or things signified by the house it rules

Ruler of a given house in the 8th indicates that the native's death will be caused directly by people or things signified by the house it rules.

<a name="mor-ruler-015"></a>
#### 8.4.3. MOR-RULER-015 - Ruler of the 8th in another house indicates that death will come through people or things signified by that other house

Ruler of the 8th in another house indicates that death will come through people or things signified by that other house.

Interpretation boundary: [MOR-RULER-014](#mor-ruler-014) and [MOR-RULER-015](#mor-ruler-015) are historical astrological source rules about death channels. They are not medical or forensic conclusions.

<a name="section-9"></a>
## 9. Several Rulers and One Planet Ruling Several Houses

<a name="mor-multi-001"></a>
### 9.1. MOR-MULTI-001 - When a planet rules many houses but occupies none of them, it predicts a combination of those houses' meanings

When a planet rules many houses but occupies none of them, it predicts a combination of those houses' meanings; the house closest in analogy to the planet's nature will dominate.

<a name="mor-multi-002"></a>
### 9.2. MOR-MULTI-002 - When several planets can be counted as rulers of one house, choose primarily the one ruling the cusp

When several planets can be counted as rulers of one house, choose primarily the one ruling the cusp, especially if naturally analogous to the house and strong in zodiacal state.

<a name="mor-multi-003"></a>
### 9.3. MOR-MULTI-003 - Secondary rulers must not be neglected; if one of them is more powerful than the cusp ruler by natural analogy, zodiacal state, or terrestrial state, it can outweigh the cusp ruler in importance

Secondary rulers must not be neglected; if one of them is more powerful than the cusp ruler by natural analogy, zodiacal state, or terrestrial state, it can outweigh the cusp ruler in importance.

<a name="section-10"></a>
## 10. Domicile, Exaltation, and Triplicity Determination

<a name="mor-dign-001"></a>
### 10.1. MOR-DIGN-001 - The domicile ruler of a house is more important than the planet exalted there

The domicile ruler of a house is more important than the planet exalted there, but the exalted planet still functions as a determiner of that house's affairs, even if absent.

<a name="mor-dign-002"></a>
### 10.2. MOR-DIGN-002 - Triplicity rulers also determine affairs, but triplicity is the weakest dignity, weaker even than aspects

Triplicity rulers also determine affairs, but triplicity is the weakest dignity, weaker even than aspects.

<a name="mor-dign-003"></a>
### 10.3. MOR-DIGN-003 - Domicile rulership indicates stability and permanence; exaltation indicates sudden, notable changes; triplicity indicates combinations and associations

Domicile rulership indicates stability and permanence; exaltation indicates sudden, notable changes; triplicity indicates combinations and associations.

<a name="mor-dign-004"></a>
### 10.4. MOR-DIGN-004 - Planets spread across several triplicities grant many diverse abilities

Planets spread across several triplicities grant many diverse abilities; concentrated in one triplicity, they confer narrower but more remarkable abilities in that direction.

<a name="section-11"></a>
## 11. Detriment, Fall, and Peregrine Condition

<a name="mor-deb-001"></a>
### 11.1. MOR-DEB-001 - Essential debilities (detriment and fall) only function as determining factors when the debilitated planet aspects

Essential debilities (detriment and fall) only function as determining factors when the debilitated planet aspects, especially by malefic aspect, the house or planets that constitute its detriment or fall.

<a name="mor-deb-002"></a>
### 11.2. MOR-DEB-002 - Determination arising from essential debility is always negative; it signifies harm, lack, or distortion

Determination arising from essential debility is always negative; it signifies harm, lack, or distortion.

<a name="mor-deb-003"></a>
### 11.3. MOR-DEB-003 - Mere peregrine state behaves as an intermediate condition between benefic and malefic zodiacal state

Mere peregrine state behaves as an intermediate condition between benefic and malefic zodiacal state: weak and unrooted, but not inherently destructive.

<a name="section-12"></a>
## 12. Aspects and Aspect Transmission

<a name="section-12-1"></a>
### 12.1. Aspect transmission and channels of determination

<a name="mor-asp-001"></a>
#### 12.1.1. MOR-ASP-001 - Aspect endpoints (zodiacal points where aspect arcs terminate) are determined toward the nature and accidental state of the planet sending the aspect; these points also receive local determination from the house where the aspect falls

Aspect endpoints (zodiacal points where aspect arcs terminate) are determined toward the nature and accidental state of the planet sending the aspect; these points also receive local determination from the house where the aspect falls.

<a name="mor-asp-002"></a>
#### 12.1.2. MOR-ASP-002 - Planetary aspects thus transmit the planets' determinations through specific zodiacal points and houses

Planetary aspects thus transmit the planets' determinations through specific zodiacal points and houses.

<a name="mor-asp-003"></a>
#### 12.1.3. MOR-ASP-003 - Influence by aspects is often more important than influence by rulership

Influence by aspects is often more important than influence by rulership; for example, a hard aspect to the Ascendant from Saturn or Mars is worse than the Ascendant merely being ruled by them.

<a name="mor-asp-004"></a>
#### 12.1.4. MOR-ASP-004 - Every planet acts through its aspects by its nature, its zodiacal state, and its terrestrial state (house position and positions of its domiciles)

Every planet acts through its aspects by its nature, its zodiacal state, and its terrestrial state (house position and positions of its domiciles).

<a name="mor-asp-005"></a>
#### 12.1.5. MOR-ASP-005 - A planet does not always act simultaneously by both components of terrestrial state

A planet does not always act simultaneously by both components of terrestrial state; sometimes its aspect acts via its own house position, sometimes via the houses it rules, sometimes by both.

<a name="mor-asp-006"></a>
#### 12.1.6. MOR-ASP-006 - Because a planet forms aspects of different types, it simultaneously exerts constructive and destructive influences in various domains

Because a planet forms aspects of different types, it simultaneously exerts constructive and destructive influences in various domains.

<a name="section-12-2"></a>
### 12.2. Constructive and destructive aspect effects

<a name="mor-asp-007"></a>
#### 12.2.1. MOR-ASP-007 - In conjunctions, the quality of the effects depends on the combined benefic/malefic natures and zodiacal states of the planets involved

In conjunctions, the quality of the effects depends on the combined benefic/malefic natures and zodiacal states of the planets involved.

<a name="mor-asp-008"></a>
#### 12.2.2. MOR-ASP-008 - Planets act constructively via good aspects (trine, sextile, semi-sextile) and destructively via bad aspects (opposition, square, quincunx)

Planets act constructively via good aspects (trine, sextile, semi-sextile) and destructively via bad aspects (opposition, square, quincunx).

<a name="mor-asp-009"></a>
#### 12.2.3. MOR-ASP-009 - Good aspects from a naturally benefic planet generate positive effects easily and abundantly

Good aspects from a naturally benefic planet generate positive effects easily and abundantly; they realize the advantages of the houses they fall in and prevent the corresponding disadvantages.

<a name="mor-asp-010"></a>
#### 12.2.4. MOR-ASP-010 - Bad aspects from a naturally benefic planet cause difficulties, troubles, and losses

Bad aspects from a naturally benefic planet cause difficulties, troubles, and losses.

<a name="mor-asp-011"></a>
#### 12.2.5. MOR-ASP-011 - A naturally benefic in bad zodiacal or terrestrial state produces small advantages with its good aspects and significant damage with its bad aspects

A naturally benefic in bad zodiacal or terrestrial state produces small advantages with its good aspects and significant damage with its bad aspects.

<a name="mor-asp-012"></a>
#### 12.2.6. MOR-ASP-012 - Bad aspects from a naturally malefic planet cause serious troubles in the affairs of the houses they fall in

Bad aspects from a naturally malefic planet cause serious troubles in the affairs of the houses they fall in.

<a name="mor-asp-013"></a>
#### 12.2.7. MOR-ASP-013 - A naturally malefic in bad zodiacal or terrestrial state intensifies the harm of its bad aspects; good zodiacal state mitigates their harm

A naturally malefic in bad zodiacal or terrestrial state intensifies the harm of its bad aspects; good zodiacal state mitigates their harm.

<a name="mor-asp-014"></a>
#### 12.2.8. MOR-ASP-014 - By good aspects, a naturally malefic can bring some success or fortune

By good aspects, a naturally malefic can bring some success or fortune, but in the midst of moderate difficulty; if its state is bad, even its good aspects inflict heavy harm.

<a name="mor-asp-015"></a>
#### 12.2.9. MOR-ASP-015 - A malefic in bad zodiacal state receiving a bad aspect from another malefic becomes more malignant

A malefic in bad zodiacal state receiving a bad aspect from another malefic becomes more malignant; a good aspect from a benefic mitigates this malignity.

<a name="mor-asp-016"></a>
#### 12.2.10. MOR-ASP-016 - A benefic by nature in bad zodiacal state, when struck by a malefic aspect, turns harmful in its action

A benefic by nature in bad zodiacal state, when struck by a malefic aspect, turns harmful in its action.

<a name="section-12-3"></a>
### 12.3. Topic dependence and combined planetary action

<a name="mor-asp-017"></a>
#### 12.3.1. MOR-ASP-017 - The same aspect between the same two planets can be benefic for one matter and malefic for another, depending on the houses and topics involved

The same aspect between the same two planets can be benefic for one matter and malefic for another, depending on the houses and topics involved.

<a name="mor-asp-018"></a>
#### 12.3.2. MOR-ASP-018 - Two planets in mutual aspect determine each other toward the significations of the houses they occupy

Two planets in mutual aspect determine each other toward the significations of the houses they occupy; any such aspect always has a double meaning, one from each planet's side.

<a name="mor-asp-019"></a>
#### 12.3.3. MOR-ASP-019 - The concrete effects of the same aspect between the same two planets vary with the signs they occupy and the houses they reside in

The concrete effects of the same aspect between the same two planets vary with the signs they occupy and the houses they reside in.

<a name="mor-asp-020"></a>
#### 12.3.4. MOR-ASP-020 - In combined action of two planets in aspect, the Sun dominates the Moon, the Moon dominates the other planets, and superior planets dominate inferior ones; the planet with better or more powerful zodiacal state also dominates

In combined action of two planets in aspect, the Sun dominates the Moon, the Moon dominates the other planets, and superior planets dominate inferior ones; the planet with better or more powerful zodiacal state also dominates.

<a name="section-12-4"></a>
### 12.4. Application, separation, and planetary motion

<a name="mor-asp-021"></a>
#### 12.4.1. MOR-ASP-021 - Approaching aspects are more effective than separating aspects in producing events

Approaching aspects are more effective than separating aspects in producing events.

<a name="mor-asp-022"></a>
#### 12.4.2. MOR-ASP-022 - Of two planets about to perfect an aspect, the one advancing toward the other in zodiacal motion acts more strongly on the other's significations

Of two planets about to perfect an aspect, the one advancing toward the other in zodiacal motion acts more strongly on the other's significations.

[PROJECT_CONVENTION] The broader astrology project normally privileges major Ptolemaic aspects. When this Morinus reference is selected, preserve its explicit semi-sextile and quincunx rules as a Morinus-specific layer rather than silently deleting them.

[UNCERTAINTY] The Morinus rules do not define numerical aspect orbs, exact application thresholds, or a complete motion algorithm. Do not invent those values from this reference.

<a name="section-13"></a>
## 13. Execution Matrices for Morinus House Judgment

The matrices in this section restate combinations already controlled by the atomic rules. They are retrieval and execution aids, not separate doctrine.

<a name="section-13-1"></a>
### 13.1. Realization and quality by natural nature, zodiacal state, and house type

| Planet condition | Fortunate-house operation | Unfortunate-house operation | Controlling rules |
| --- | --- | --- | --- |
| Naturally benefic and good zodiacal state | Realizes advantages directly | Suppresses or mitigates disadvantages | [MOR-GEN-012](#mor-gen-012), [MOR-ONE-004](#mor-one-004), [MOR-ONE-010](#mor-one-010) |
| Naturally benefic and mediocre zodiacal state | Realizes matters with mediocre quality, quantity, and duration | Neither causes nor removes misfortune; softens quality and extent | [MOR-ONE-006](#mor-one-006), [MOR-ONE-012](#mor-one-012) |
| Naturally benefic and bad zodiacal state | Advantages fail, shrink, become obstructed, poor, brief, or useless | Does not reliably prevent severe misfortune | [MOR-ONE-005](#mor-one-005), [MOR-ONE-011](#mor-one-011) |
| Naturally malefic and good zodiacal state | May produce imperfect good through difficulty or problematic means | Does not erase misfortune; may allow escape or mitigation when benefic support is present | [MOR-ONE-008](#mor-one-008), [MOR-ONE-013](#mor-one-013) |
| Naturally malefic and mediocre zodiacal state | Substantially obstructs full good | Contributes to misfortune in reduced scope | [MOR-ONE-009](#mor-one-009), [MOR-ONE-016](#mor-one-016) |
| Naturally malefic and bad zodiacal state | Blocks or spoils advantages and may make gains harmful | Strongly realizes trouble, disgrace, infamy, or violent outcomes | [MOR-ONE-007](#mor-one-007), [MOR-ONE-015](#mor-one-015) |

[SOURCE_QUALIFICATION] A natural malefic in an unfortunate house whose only favorable condition is domicile or exaltation, without good aspects from benefics, may have its malefic power intensified rather than softened. See [MOR-ONE-014](#mor-one-014).

<a name="section-13-2"></a>
### 13.2. Sequence of planets in one house by diurnal motion

| House type | Planet nearer cusp | Planet following in diurnal motion | Judgment | Controlling rule |
| --- | --- | --- | --- | --- |
| Fortunate | benefic | benefic | Stable good | [MOR-MANY-010](#mor-many-010) |
| Fortunate | benefic | malefic | Acquired fortune is later lost | [MOR-MANY-011](#mor-many-011) |
| Unfortunate | benefic | benefic | Misfortune is prevented or realized only in a very limited way | [MOR-MANY-012](#mor-many-012) |
| Unfortunate | benefic | malefic | Misfortune occurs, but the native escapes it | [MOR-MANY-013](#mor-many-013) |
| Unfortunate | malefic | malefic | Very serious misfortune; escape is not indicated | [MOR-MANY-014](#mor-many-014) |

For this matrix, `benefic` and `malefic` must be judged from the combined natural nature and zodiacal state defined by [MOR-MANY-015](#mor-many-015). `Followed` refers to diurnal-motion order: the planet nearer the house cusp precedes, and the planet farther from the cusp follows, as defined by [MOR-MANY-016](#mor-many-016).

<a name="section-13-3"></a>
### 13.3. Aspect effect by sender nature and sender state

| Sending planet | Sending planet state | Constructive aspect | Destructive aspect | Controlling rules |
| --- | --- | --- | --- | --- |
| Naturally benefic | good | Positive effects arise easily and abundantly | Difficulty, trouble, and loss | [MOR-ASP-009](#mor-asp-009), [MOR-ASP-010](#mor-asp-010) |
| Naturally benefic | bad zodiacal or terrestrial state | Small advantages | Significant damage; the benefic may act harmfully | [MOR-ASP-011](#mor-asp-011), [MOR-ASP-016](#mor-asp-016) |
| Naturally malefic | good | Some success or fortune amid difficulty | Serious trouble, with harm mitigated by good state | [MOR-ASP-012](#mor-asp-012), [MOR-ASP-013](#mor-asp-013), [MOR-ASP-014](#mor-asp-014) |
| Naturally malefic | bad zodiacal or terrestrial state | Even good aspects may inflict heavy harm | Harm is intensified | [MOR-ASP-013](#mor-asp-013), [MOR-ASP-014](#mor-asp-014), [MOR-ASP-015](#mor-asp-015) |

The Morinus source classifies trine, sextile, and semi-sextile as constructive aspects, and opposition, square, and quincunx as destructive aspects. A conjunction has no single universal polarity; judge the combined natures and zodiacal states of the planets involved. See [MOR-ASP-007](#mor-asp-007) and [MOR-ASP-008](#mor-asp-008).

<a name="section-14"></a>
## 14. Source Qualifications and Non-Reconciliation Rules

<a name="section-14-1"></a>
### 14.1. Physical house position versus aspect influence

[SOURCE_QUALIFICATION] [MOR-GEN-018](#mor-gen-018) ranks physical house position above rulership and aspects, while [MOR-ASP-003](#mor-asp-003) says aspect influence is often more important than rulership and gives a hard aspect from Saturn or Mars to the Ascendant as an example. Keep physical position as the default first determination, but permit a strong aspect to outweigh rulership when the source explicitly supports that comparison. Do not assign invented numerical weights.

<a name="section-14-2"></a>
### 14.2. Natural malefic ruling and occupying its own unfortunate house

[SOURCE_QUALIFICATION] [MOR-RULER-002](#mor-ruler-002) and [MOR-RULER-003](#mor-ruler-003) state that a ruler in its own unfortunate house, including Saturn or Mars in the 8th or 12th when ruling that house, can deliver the native from troubles unless additional harmful conditions intervene. [MOR-ONE-014](#mor-one-014) states that a natural malefic in an unfortunate house may instead have its malefic power intensified when its only favorable condition is domicile or exaltation and it lacks good aspects from benefics. Preserve both branches. Judge ties to other malefics, hard aspects to the Lights or Ascendant ruler, and benefic support.

<a name="section-14-3"></a>
### 14.3. Seventh-house fortunate and unfortunate classifications

[SOURCE_QUALIFICATION] [MOR-ONE-004](#mor-one-004) includes the 7th house in its fortunate-house list, while [MOR-GEN-009](#mor-gen-009) and [MOR-ONE-010](#mor-one-010) treat the 7th as partly dangerous or unfortunate for battles and open enemies. Use the specific 7th-house topic rather than imposing one universal classification.

<a name="section-14-4"></a>
### 14.4. Natural analogy does not replace accidental determination

Natural analogy can strengthen or weaken the likelihood of a concrete manifestation, but [MOR-GEN-015](#mor-gen-015) and [MOR-GEN-016](#mor-gen-016) do not permit natural analogy to cancel a concrete accidental determination by itself.

<a name="section-15"></a>
## 15. Dependencies and Blocked Fields

The Morinus rule set is an interpretation system, not a complete astronomical or chart-calculation manual. The following dependencies are required for execution but are not fully supplied by these rules:

- [BLOCKED_STEP] complete planetary natural-quality and natural-analogy tables.
- [BLOCKED_STEP] complete sign nature, element, and property tables.
- [BLOCKED_STEP] domicile, exaltation, detriment, and fall tables.
- [BLOCKED_STEP] triplicity-ruler tables.
- [BLOCKED_STEP] fixed-star natures and fixed-star application rules.
- [BLOCKED_STEP] antiscion calculation and application details beyond antiscion being named as a determination.
- [BLOCKED_STEP] aspect orbs and numerical application thresholds.
- [BLOCKED_STEP] a source-specific house-system calculation.
- [BLOCKED_STEP] a numerical scoring system for comparing competing determinations.

When project-canonical chart data supplies a missing astronomical or dignity fact, treat that fact as project data used to execute Morinus doctrine. Do not attribute the external table or calculation to Morinus.

<a name="section-16"></a>
## 16. Compact Retrieval Index

<a name="section-16-1"></a>
### 16.1. House occupancy and house rulers

- Empty house: MOR-EMPTY-*
- One planet in a house: MOR-ONE-*
- Several planets in a house: MOR-MANY-*
- House rulers and house combinations: MOR-RULER-*
- Several rulers of one house or one planet ruling several houses: MOR-MULTI-*

<a name="section-16-2"></a>
### 16.2. Planetary condition and dignity

- General zodiacal and terrestrial state: [MOR-GEN-004](#mor-gen-004) through [MOR-GEN-013](#mor-gen-013)
- Dispositor dependence and reversal: [MOR-GEN-003](#mor-gen-003), [MOR-ONE-024](#mor-one-024) through [MOR-ONE-026](#mor-one-026)
- Domicile, exaltation, and triplicity: MOR-DIGN-* plus MOR-RULER-* where relevant
- Detriment, fall, and peregrine condition: MOR-DEB-*

<a name="section-16-3"></a>
### 16.3. Aspects and realization

- General determination by aspect: [MOR-DET-003](#mor-det-003), [MOR-DET-004](#mor-det-004), [MOR-DET-008](#mor-det-008), [MOR-GEN-014](#mor-gen-014), [MOR-GEN-017](#mor-gen-017)
- Aspect transmission and aspect quality: MOR-ASP-*
- Applying and separating aspects: [MOR-ASP-021](#mor-asp-021) and [MOR-ASP-022](#mor-asp-022)
- Position versus aspect strength: [MOR-GEN-018](#mor-gen-018) and [MOR-ASP-003](#mor-asp-003)
- Four realization outcomes: [MOR-GEN-019](#mor-gen-019) through [MOR-GEN-021](#mor-gen-021)
- Benefic and malefic realization conditions: [MOR-ONE-004](#mor-one-004) through [MOR-ONE-016](#mor-one-016)
- Multi-planet realization: [MOR-MANY-006](#mor-many-006) through [MOR-MANY-009](#mor-many-009)

<a name="section-16-4"></a>
### 16.4. Temporal sequence and causal house combinations

- Benefic and malefic sequence in one house: [MOR-MANY-010](#mor-many-010) through [MOR-MANY-016](#mor-many-016)
- Dispositor reversal: [MOR-ONE-025](#mor-one-025) and [MOR-ONE-026](#mor-one-026)
- Ruler of one house in another: [MOR-RULER-004](#mor-ruler-004) through [MOR-RULER-008](#mor-ruler-008) and [MOR-RULER-012](#mor-ruler-012)
- First-house special combination: [MOR-RULER-007](#mor-ruler-007) and [MOR-RULER-008](#mor-ruler-008)
- Death-channel rules: [MOR-RULER-014](#mor-ruler-014) and [MOR-RULER-015](#mor-ruler-015)
- One planet ruling several houses: [MOR-MULTI-001](#mor-multi-001)

END OF FILE: Morinus Rules of Interpretation
