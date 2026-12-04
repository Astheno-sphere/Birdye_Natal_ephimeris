<a id="planetary-and-node-correspondences"></a>
# Planetary and Node Correspondences - Operational Knowledge Base

CONTENT_REVISION_DATETIME=10-10-2026 06:26:14 +03:00

<a id="section-1"></a>
## 1. Purpose and Operating Rules

- Purpose: convert the compact correspondence research file into a high-speed runtime knowledge base for traditional astrological retrieval.
- Scope: Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon, North Node, and South Node across 45 audit categories and 8 named authorities.
- CORR records retained: 4,686; affirmative correspondence records: 4,681; five retained records are not-located research-status statements (CORR-00343, CORR-00573, CORR-00574, CORR-01556, CORR-01557).
- Negative-evidence body/category cells retained: 405 compressed matrix rows representing the original 2,509 authority/body/category not-located cells.
- Authority testimony remains separate. Do not harmonize a disagreement merely because multiple authorities discuss the same body and category.
- Mechanical recurrence means only that two or more authorities use the same normalized correspondence wording. It is evidence of repetition, not proof of a universal doctrine.
- A missing-category result means `not located in the documented research pass`; it is not proof of historical absence.
- Historical medical, religious, magical, social-class, and injury/death correspondences are preserved as historical astrological doctrine, not modern factual or medical claims.
- Source representation is normalized to US-ASCII for this Project. No semantic reconciliation is intended by transliteration or typography normalization.

<a id="section-1-1"></a>
### 1.1. Document Metadata and Source Provenance

```yaml
document:
  title: "Planetary and Node Correspondences - Operational Knowledge Base"
  scope: "Traditional planetary and lunar-node correspondences across nine bodies, 45 categories, and eight named historical authorities, with discrepancies, recurrence, and negative-evidence audits."
  version: "27-10-2026 21:23:22 +02:00"
  date: "27-10-2026"
  source_project_file: "Planetary_and_Node_Correspondences_Operational_Knowledgebase_10-10-2026_06-26-14_+03-00.md"
  source_content_revision: "10-10-2026 06:26:14 +03:00"
  source_sha256: "1933a06b75d1a1c9cc27638d251b7be7f552ff39f151be01182cca5cec82e3c8"
  source_line_count: 6229
  source_type: "Project-provided operational Markdown knowledgebase"
  organization: "Root title; numbered topical sections; nine body-specific record trees; missing-evidence matrices by body."
  records: "4,686 CORR identifiers; 4,681 affirmative; five not-located status records"
  authorities: 8
  body_count: 9
  audit_category_count: 45
  text_status: "Original nonheading source lines preserved verbatim in source order; section headings renumbered and reparented; editorial metadata, contents, and navigation added."
  encoding: "US-ASCII"
  line_endings: "LF"
```

The original `CONTENT_REVISION_DATETIME` above identifies the source data snapshot, not the date of this structural edition.
This edition adds navigational headings without correcting or reconciling the eight authorities' correspondence testimonies.

<a id="section-1-2"></a>
### 1.2. Complete Hierarchical Table of Contents

- [1. Purpose and Operating Rules](#section-1)
  - [1.1. Document Metadata and Source Provenance](#section-1-1)
  - [1.2. Complete Hierarchical Table of Contents](#section-1-2)
  - [1.3. Runtime Priority and Query Sequence](#section-1-3)
- [2. Query Modes](#section-2)
  - [2.1. Body -> correspondence](#section-2-1)
  - [2.2. Correspondence -> body](#section-2-2)
  - [2.3. Category -> all bodies](#section-2-3)
  - [2.4. Authority-specific](#section-2-4)
  - [2.5. Cross-authority comparison](#section-2-5)
  - [2.6. Negative-evidence query](#section-2-6)
- [3. Body and Node Aliases](#section-3)
- [4. Authority Router](#section-4)
  - [4.1. Tradition selection](#section-4-1)
- [5. Category Router and Aliases](#section-5)
  - [5.1. Empty audit category](#section-5-1)
- [6. Discrepancy Router](#section-6)
  - [6.1. Broad unresolved source differences](#section-6-1)
  - [6.2. Record-level discrepancy tags](#section-6-2)
- [7. Mechanical Repeated-Testimony Index](#section-7)
  - [7.1. Saturn](#section-7-1)
  - [7.2. Jupiter](#section-7-2)
  - [7.3. Mars](#section-7-3)
  - [7.4. Sun](#section-7-4)
  - [7.5. Venus](#section-7-5)
  - [7.6. Mercury](#section-7-6)
  - [7.7. Moon](#section-7-7)
  - [7.8. North Node](#section-7-8)
  - [7.9. South Node](#section-7-9)
- [8. Master Runtime Correspondence Rows](#section-8)
  - [8.1. Saturn](#section-8-1)
    - [8.1.1. Saturn - Fundamental nature/quality](#section-8-1-1)
    - [8.1.2. Saturn - Benefic/malefic status](#section-8-1-2)
    - [8.1.3. Saturn - Gender/sex](#section-8-1-3)
    - [8.1.4. Saturn - Sect/day-night](#section-8-1-4)
    - [8.1.5. Saturn - Element/humor/temperament](#section-8-1-5)
    - [8.1.6. Saturn - Properties/form](#section-8-1-6)
    - [8.1.7. Saturn - General significations/actions/events](#section-8-1-7)
    - [8.1.8. Saturn - Manners/character](#section-8-1-8)
    - [8.1.9. Saturn - People/social classes](#section-8-1-9)
    - [8.1.10. Saturn - Family/relations](#section-8-1-10)
    - [8.1.11. Saturn - Occupations/crafts](#section-8-1-11)
    - [8.1.12. Saturn - Religion/spiritual](#section-8-1-12)
    - [8.1.13. Saturn - Language](#section-8-1-13)
    - [8.1.14. Saturn - Body/sense/organ](#section-8-1-14)
    - [8.1.15. Saturn - Bodily substance/humor](#section-8-1-15)
    - [8.1.16. Saturn - Disease/affliction](#section-8-1-16)
    - [8.1.17. Saturn - Age/life stage](#section-8-1-17)
    - [8.1.18. Saturn - Physiognomy](#section-8-1-18)
    - [8.1.19. Saturn - Color](#section-8-1-19)
    - [8.1.20. Saturn - Taste](#section-8-1-20)
    - [8.1.21. Saturn - Odor](#section-8-1-21)
    - [8.1.22. Saturn - Clothing/fabric](#section-8-1-22)
    - [8.1.23. Saturn - Metal](#section-8-1-23)
    - [8.1.24. Saturn - Mineral/ore](#section-8-1-24)
    - [8.1.25. Saturn - Stone/gem](#section-8-1-25)
    - [8.1.26. Saturn - Tree](#section-8-1-26)
    - [8.1.27. Saturn - Herb/plant/crop](#section-8-1-27)
    - [8.1.28. Saturn - Food/fruit/grain/drink](#section-8-1-28)
    - [8.1.29. Saturn - Incense/aromatic/spice](#section-8-1-29)
    - [8.1.30. Saturn - Animal/quadruped](#section-8-1-30)
    - [8.1.31. Saturn - Bird](#section-8-1-31)
    - [8.1.32. Saturn - Fish/aquatic](#section-8-1-32)
    - [8.1.33. Saturn - Reptile/insect/vermin](#section-8-1-33)
    - [8.1.34. Saturn - Place/building/terrain](#section-8-1-34)
    - [8.1.35. Saturn - Country/region/climate](#section-8-1-35)
    - [8.1.36. Saturn - Weather/wind](#section-8-1-36)
    - [8.1.37. Saturn - Direction](#section-8-1-37)
    - [8.1.38. Saturn - Day/hour/time](#section-8-1-38)
    - [8.1.39. Saturn - Talismanic image/iconography](#section-8-1-39)
    - [8.1.40. Saturn - Injury/death mode](#section-8-1-40)
    - [8.1.41. Saturn - Friends/enemies](#section-8-1-41)
    - [8.1.42. Saturn - Orb/timing/lifespan](#section-8-1-42)
  - [8.2. Jupiter](#section-8-2)
    - [8.2.1. Jupiter - Fundamental nature/quality](#section-8-2-1)
    - [8.2.2. Jupiter - Benefic/malefic status](#section-8-2-2)
    - [8.2.3. Jupiter - Gender/sex](#section-8-2-3)
    - [8.2.4. Jupiter - Sect/day-night](#section-8-2-4)
    - [8.2.5. Jupiter - Element/humor/temperament](#section-8-2-5)
    - [8.2.6. Jupiter - Properties/form](#section-8-2-6)
    - [8.2.7. Jupiter - General significations/actions/events](#section-8-2-7)
    - [8.2.8. Jupiter - Manners/character](#section-8-2-8)
    - [8.2.9. Jupiter - People/social classes](#section-8-2-9)
    - [8.2.10. Jupiter - Family/relations](#section-8-2-10)
    - [8.2.11. Jupiter - Occupations/crafts](#section-8-2-11)
    - [8.2.12. Jupiter - Sciences/arts/learning](#section-8-2-12)
    - [8.2.13. Jupiter - Religion/spiritual](#section-8-2-13)
    - [8.2.14. Jupiter - Language](#section-8-2-14)
    - [8.2.15. Jupiter - Body/sense/organ](#section-8-2-15)
    - [8.2.16. Jupiter - Bodily substance/humor](#section-8-2-16)
    - [8.2.17. Jupiter - Disease/affliction](#section-8-2-17)
    - [8.2.18. Jupiter - Age/life stage](#section-8-2-18)
    - [8.2.19. Jupiter - Physiognomy](#section-8-2-19)
    - [8.2.20. Jupiter - Color](#section-8-2-20)
    - [8.2.21. Jupiter - Taste](#section-8-2-21)
    - [8.2.22. Jupiter - Clothing/fabric](#section-8-2-22)
    - [8.2.23. Jupiter - Metal](#section-8-2-23)
    - [8.2.24. Jupiter - Mineral/ore](#section-8-2-24)
    - [8.2.25. Jupiter - Stone/gem](#section-8-2-25)
    - [8.2.26. Jupiter - Tree](#section-8-2-26)
    - [8.2.27. Jupiter - Herb/plant/crop](#section-8-2-27)
    - [8.2.28. Jupiter - Food/fruit/grain/drink](#section-8-2-28)
    - [8.2.29. Jupiter - Incense/aromatic/spice](#section-8-2-29)
    - [8.2.30. Jupiter - Animal/quadruped](#section-8-2-30)
    - [8.2.31. Jupiter - Bird](#section-8-2-31)
    - [8.2.32. Jupiter - Reptile/insect/vermin](#section-8-2-32)
    - [8.2.33. Jupiter - Place/building/terrain](#section-8-2-33)
    - [8.2.34. Jupiter - Country/region/climate](#section-8-2-34)
    - [8.2.35. Jupiter - Weather/wind](#section-8-2-35)
    - [8.2.36. Jupiter - Day/hour/time](#section-8-2-36)
    - [8.2.37. Jupiter - Talismanic image/iconography](#section-8-2-37)
    - [8.2.38. Jupiter - Friends/enemies](#section-8-2-38)
    - [8.2.39. Jupiter - Orb/timing/lifespan](#section-8-2-39)
  - [8.3. Mars](#section-8-3)
    - [8.3.1. Mars - Fundamental nature/quality](#section-8-3-1)
    - [8.3.2. Mars - Benefic/malefic status](#section-8-3-2)
    - [8.3.3. Mars - Gender/sex](#section-8-3-3)
    - [8.3.4. Mars - Sect/day-night](#section-8-3-4)
    - [8.3.5. Mars - Element/humor/temperament](#section-8-3-5)
    - [8.3.6. Mars - Properties/form](#section-8-3-6)
    - [8.3.7. Mars - General significations/actions/events](#section-8-3-7)
    - [8.3.8. Mars - Manners/character](#section-8-3-8)
    - [8.3.9. Mars - People/social classes](#section-8-3-9)
    - [8.3.10. Mars - Family/relations](#section-8-3-10)
    - [8.3.11. Mars - Occupations/crafts](#section-8-3-11)
    - [8.3.12. Mars - Religion/spiritual](#section-8-3-12)
    - [8.3.13. Mars - Language](#section-8-3-13)
    - [8.3.14. Mars - Body/sense/organ](#section-8-3-14)
    - [8.3.15. Mars - Bodily substance/humor](#section-8-3-15)
    - [8.3.16. Mars - Disease/affliction](#section-8-3-16)
    - [8.3.17. Mars - Age/life stage](#section-8-3-17)
    - [8.3.18. Mars - Physiognomy](#section-8-3-18)
    - [8.3.19. Mars - Color](#section-8-3-19)
    - [8.3.20. Mars - Taste](#section-8-3-20)
    - [8.3.21. Mars - Clothing/fabric](#section-8-3-21)
    - [8.3.22. Mars - Metal](#section-8-3-22)
    - [8.3.23. Mars - Mineral/ore](#section-8-3-23)
    - [8.3.24. Mars - Stone/gem](#section-8-3-24)
    - [8.3.25. Mars - Herb/plant/crop](#section-8-3-25)
    - [8.3.26. Mars - Food/fruit/grain/drink](#section-8-3-26)
    - [8.3.27. Mars - Incense/aromatic/spice](#section-8-3-27)
    - [8.3.28. Mars - Animal/quadruped](#section-8-3-28)
    - [8.3.29. Mars - Bird](#section-8-3-29)
    - [8.3.30. Mars - Reptile/insect/vermin](#section-8-3-30)
    - [8.3.31. Mars - Place/building/terrain](#section-8-3-31)
    - [8.3.32. Mars - Country/region/climate](#section-8-3-32)
    - [8.3.33. Mars - Weather/wind](#section-8-3-33)
    - [8.3.34. Mars - Day/hour/time](#section-8-3-34)
    - [8.3.35. Mars - Friends/enemies](#section-8-3-35)
    - [8.3.36. Mars - Orb/timing/lifespan](#section-8-3-36)
  - [8.4. Sun](#section-8-4)
    - [8.4.1. Sun - Fundamental nature/quality](#section-8-4-1)
    - [8.4.2. Sun - Benefic/malefic status](#section-8-4-2)
    - [8.4.3. Sun - Gender/sex](#section-8-4-3)
    - [8.4.4. Sun - Sect/day-night](#section-8-4-4)
    - [8.4.5. Sun - Element/humor/temperament](#section-8-4-5)
    - [8.4.6. Sun - Properties/form](#section-8-4-6)
    - [8.4.7. Sun - General significations/actions/events](#section-8-4-7)
    - [8.4.8. Sun - Manners/character](#section-8-4-8)
    - [8.4.9. Sun - People/social classes](#section-8-4-9)
    - [8.4.10. Sun - Family/relations](#section-8-4-10)
    - [8.4.11. Sun - Religion/spiritual](#section-8-4-11)
    - [8.4.12. Sun - Language](#section-8-4-12)
    - [8.4.13. Sun - Body/sense/organ](#section-8-4-13)
    - [8.4.14. Sun - Bodily substance/humor](#section-8-4-14)
    - [8.4.15. Sun - Disease/affliction](#section-8-4-15)
    - [8.4.16. Sun - Age/life stage](#section-8-4-16)
    - [8.4.17. Sun - Physiognomy](#section-8-4-17)
    - [8.4.18. Sun - Color](#section-8-4-18)
    - [8.4.19. Sun - Taste](#section-8-4-19)
    - [8.4.20. Sun - Clothing/fabric](#section-8-4-20)
    - [8.4.21. Sun - Metal](#section-8-4-21)
    - [8.4.22. Sun - Mineral/ore](#section-8-4-22)
    - [8.4.23. Sun - Stone/gem](#section-8-4-23)
    - [8.4.24. Sun - Tree](#section-8-4-24)
    - [8.4.25. Sun - Herb/plant/crop](#section-8-4-25)
    - [8.4.26. Sun - Food/fruit/grain/drink](#section-8-4-26)
    - [8.4.27. Sun - Incense/aromatic/spice](#section-8-4-27)
    - [8.4.28. Sun - Animal/quadruped](#section-8-4-28)
    - [8.4.29. Sun - Bird](#section-8-4-29)
    - [8.4.30. Sun - Fish/aquatic](#section-8-4-30)
    - [8.4.31. Sun - Reptile/insect/vermin](#section-8-4-31)
    - [8.4.32. Sun - Place/building/terrain](#section-8-4-32)
    - [8.4.33. Sun - Country/region/climate](#section-8-4-33)
    - [8.4.34. Sun - Weather/wind](#section-8-4-34)
    - [8.4.35. Sun - Day/hour/time](#section-8-4-35)
    - [8.4.36. Sun - Friends/enemies](#section-8-4-36)
    - [8.4.37. Sun - Orb/timing/lifespan](#section-8-4-37)
  - [8.5. Venus](#section-8-5)
    - [8.5.1. Venus - Fundamental nature/quality](#section-8-5-1)
    - [8.5.2. Venus - Benefic/malefic status](#section-8-5-2)
    - [8.5.3. Venus - Gender/sex](#section-8-5-3)
    - [8.5.4. Venus - Sect/day-night](#section-8-5-4)
    - [8.5.5. Venus - Element/humor/temperament](#section-8-5-5)
    - [8.5.6. Venus - Properties/form](#section-8-5-6)
    - [8.5.7. Venus - General significations/actions/events](#section-8-5-7)
    - [8.5.8. Venus - Manners/character](#section-8-5-8)
    - [8.5.9. Venus - People/social classes](#section-8-5-9)
    - [8.5.10. Venus - Family/relations](#section-8-5-10)
    - [8.5.11. Venus - Occupations/crafts](#section-8-5-11)
    - [8.5.12. Venus - Religion/spiritual](#section-8-5-12)
    - [8.5.13. Venus - Language](#section-8-5-13)
    - [8.5.14. Venus - Body/sense/organ](#section-8-5-14)
    - [8.5.15. Venus - Bodily substance/humor](#section-8-5-15)
    - [8.5.16. Venus - Disease/affliction](#section-8-5-16)
    - [8.5.17. Venus - Age/life stage](#section-8-5-17)
    - [8.5.18. Venus - Physiognomy](#section-8-5-18)
    - [8.5.19. Venus - Color](#section-8-5-19)
    - [8.5.20. Venus - Taste](#section-8-5-20)
    - [8.5.21. Venus - Clothing/fabric](#section-8-5-21)
    - [8.5.22. Venus - Metal](#section-8-5-22)
    - [8.5.23. Venus - Mineral/ore](#section-8-5-23)
    - [8.5.24. Venus - Stone/gem](#section-8-5-24)
    - [8.5.25. Venus - Herb/plant/crop](#section-8-5-25)
    - [8.5.26. Venus - Food/fruit/grain/drink](#section-8-5-26)
    - [8.5.27. Venus - Incense/aromatic/spice](#section-8-5-27)
    - [8.5.28. Venus - Animal/quadruped](#section-8-5-28)
    - [8.5.29. Venus - Bird](#section-8-5-29)
    - [8.5.30. Venus - Fish/aquatic](#section-8-5-30)
    - [8.5.31. Venus - Reptile/insect/vermin](#section-8-5-31)
    - [8.5.32. Venus - Place/building/terrain](#section-8-5-32)
    - [8.5.33. Venus - Country/region/climate](#section-8-5-33)
    - [8.5.34. Venus - Weather/wind](#section-8-5-34)
    - [8.5.35. Venus - Day/hour/time](#section-8-5-35)
    - [8.5.36. Venus - Friends/enemies](#section-8-5-36)
    - [8.5.37. Venus - Orb/timing/lifespan](#section-8-5-37)
  - [8.6. Mercury](#section-8-6)
    - [8.6.1. Mercury - Fundamental nature/quality](#section-8-6-1)
    - [8.6.2. Mercury - Benefic/malefic status](#section-8-6-2)
    - [8.6.3. Mercury - Gender/sex](#section-8-6-3)
    - [8.6.4. Mercury - Sect/day-night](#section-8-6-4)
    - [8.6.5. Mercury - Element/humor/temperament](#section-8-6-5)
    - [8.6.6. Mercury - Properties/form](#section-8-6-6)
    - [8.6.7. Mercury - General significations/actions/events](#section-8-6-7)
    - [8.6.8. Mercury - Manners/character](#section-8-6-8)
    - [8.6.9. Mercury - People/social classes](#section-8-6-9)
    - [8.6.10. Mercury - Family/relations](#section-8-6-10)
    - [8.6.11. Mercury - Occupations/crafts](#section-8-6-11)
    - [8.6.12. Mercury - Sciences/arts/learning](#section-8-6-12)
    - [8.6.13. Mercury - Religion/spiritual](#section-8-6-13)
    - [8.6.14. Mercury - Body/sense/organ](#section-8-6-14)
    - [8.6.15. Mercury - Bodily substance/humor](#section-8-6-15)
    - [8.6.16. Mercury - Disease/affliction](#section-8-6-16)
    - [8.6.17. Mercury - Age/life stage](#section-8-6-17)
    - [8.6.18. Mercury - Physiognomy](#section-8-6-18)
    - [8.6.19. Mercury - Color](#section-8-6-19)
    - [8.6.20. Mercury - Taste](#section-8-6-20)
    - [8.6.21. Mercury - Clothing/fabric](#section-8-6-21)
    - [8.6.22. Mercury - Metal](#section-8-6-22)
    - [8.6.23. Mercury - Mineral/ore](#section-8-6-23)
    - [8.6.24. Mercury - Stone/gem](#section-8-6-24)
    - [8.6.25. Mercury - Herb/plant/crop](#section-8-6-25)
    - [8.6.26. Mercury - Food/fruit/grain/drink](#section-8-6-26)
    - [8.6.27. Mercury - Incense/aromatic/spice](#section-8-6-27)
    - [8.6.28. Mercury - Animal/quadruped](#section-8-6-28)
    - [8.6.29. Mercury - Bird](#section-8-6-29)
    - [8.6.30. Mercury - Fish/aquatic](#section-8-6-30)
    - [8.6.31. Mercury - Reptile/insect/vermin](#section-8-6-31)
    - [8.6.32. Mercury - Place/building/terrain](#section-8-6-32)
    - [8.6.33. Mercury - Country/region/climate](#section-8-6-33)
    - [8.6.34. Mercury - Weather/wind](#section-8-6-34)
    - [8.6.35. Mercury - Day/hour/time](#section-8-6-35)
    - [8.6.36. Mercury - Friends/enemies](#section-8-6-36)
    - [8.6.37. Mercury - Orb/timing/lifespan](#section-8-6-37)
  - [8.7. Moon](#section-8-7)
    - [8.7.1. Moon - Fundamental nature/quality](#section-8-7-1)
    - [8.7.2. Moon - Benefic/malefic status](#section-8-7-2)
    - [8.7.3. Moon - Gender/sex](#section-8-7-3)
    - [8.7.4. Moon - Sect/day-night](#section-8-7-4)
    - [8.7.5. Moon - Element/humor/temperament](#section-8-7-5)
    - [8.7.6. Moon - Properties/form](#section-8-7-6)
    - [8.7.7. Moon - General significations/actions/events](#section-8-7-7)
    - [8.7.8. Moon - Manners/character](#section-8-7-8)
    - [8.7.9. Moon - People/social classes](#section-8-7-9)
    - [8.7.10. Moon - Family/relations](#section-8-7-10)
    - [8.7.11. Moon - Occupations/crafts](#section-8-7-11)
    - [8.7.12. Moon - Religion/spiritual](#section-8-7-12)
    - [8.7.13. Moon - Language](#section-8-7-13)
    - [8.7.14. Moon - Body/sense/organ](#section-8-7-14)
    - [8.7.15. Moon - Bodily substance/humor](#section-8-7-15)
    - [8.7.16. Moon - Disease/affliction](#section-8-7-16)
    - [8.7.17. Moon - Age/life stage](#section-8-7-17)
    - [8.7.18. Moon - Physiognomy](#section-8-7-18)
    - [8.7.19. Moon - Color](#section-8-7-19)
    - [8.7.20. Moon - Taste](#section-8-7-20)
    - [8.7.21. Moon - Clothing/fabric](#section-8-7-21)
    - [8.7.22. Moon - Metal](#section-8-7-22)
    - [8.7.23. Moon - Mineral/ore](#section-8-7-23)
    - [8.7.24. Moon - Stone/gem](#section-8-7-24)
    - [8.7.25. Moon - Tree](#section-8-7-25)
    - [8.7.26. Moon - Herb/plant/crop](#section-8-7-26)
    - [8.7.27. Moon - Food/fruit/grain/drink](#section-8-7-27)
    - [8.7.28. Moon - Incense/aromatic/spice](#section-8-7-28)
    - [8.7.29. Moon - Animal/quadruped](#section-8-7-29)
    - [8.7.30. Moon - Bird](#section-8-7-30)
    - [8.7.31. Moon - Fish/aquatic](#section-8-7-31)
    - [8.7.32. Moon - Reptile/insect/vermin](#section-8-7-32)
    - [8.7.33. Moon - Place/building/terrain](#section-8-7-33)
    - [8.7.34. Moon - Country/region/climate](#section-8-7-34)
    - [8.7.35. Moon - Weather/wind](#section-8-7-35)
    - [8.7.36. Moon - Day/hour/time](#section-8-7-36)
    - [8.7.37. Moon - Friends/enemies](#section-8-7-37)
    - [8.7.38. Moon - Orb/timing/lifespan](#section-8-7-38)
  - [8.8. North Node](#section-8-8)
    - [8.8.1. North Node - Fundamental nature/quality](#section-8-8-1)
    - [8.8.2. North Node - Benefic/malefic status](#section-8-8-2)
    - [8.8.3. North Node - Gender/sex](#section-8-8-3)
    - [8.8.4. North Node - Node augmentation/diminution](#section-8-8-4)
  - [8.9. South Node](#section-8-9)
    - [8.9.1. South Node - Fundamental nature/quality](#section-8-9-1)
    - [8.9.2. South Node - Benefic/malefic status](#section-8-9-2)
    - [8.9.3. South Node - Gender/sex](#section-8-9-3)
    - [8.9.4. South Node - Node augmentation/diminution](#section-8-9-4)
- [9. Compressed Missing-Evidence Matrix](#section-9)
  - [9.1. Saturn](#section-9-1)
  - [9.2. Jupiter](#section-9-2)
  - [9.3. Mars](#section-9-3)
  - [9.4. Sun](#section-9-4)
  - [9.5. Venus](#section-9-5)
  - [9.6. Mercury](#section-9-6)
  - [9.7. Moon](#section-9-7)
  - [9.8. North Node](#section-9-8)
  - [9.9. South Node](#section-9-9)
- [10. Coverage and Use Limits](#section-10)
  - [10.1. Retained CORR-record counts by authority](#section-10-1)
  - [10.2. Retained CORR-record counts by body](#section-10-2)
  - [10.3. Negative evidence](#section-10-3)
  - [10.4. Authority asymmetry](#section-10-4)
- [11. Operational Synthesis Protocol](#section-11)
- [12. Completeness and Integrity Audit](#section-12)
  - [12.1. Verification limitation](#section-12-1)
- [13. Sources, Plugins, and Skills Used](#section-13)
  - [13.1. Sources](#section-13-1)
  - [13.2. Plugins](#section-13-2)
  - [13.3. Skills](#section-13-3)

The current section identifiers are editorial coordinates. Each `CORR-` identifier remains the controlling
record key, and every correspondence retains its original body, category, authority, wording, locus,
work override if present, and discrepancy tag if present.

To retrieve a single correspondence, navigate to the body under [Section 8](#section-8) and then
its category. For gaps consult [Section 9](#section-9). For agreement across authorities consult
[Section 7](#section-7), and for contradictions consult [Section 6](#section-6).
The category router is in [Section 5](#section-5) and the authority router is in [Section 4](#section-4).
Do not infer historical absence from a not-located research status. The source research audit
remains a dated record, not a newly executed verification.

<a id="section-1-3"></a>
### 1.3. Runtime Priority and Query Sequence

Use this order:

1. Determine whether the query is body-first, category-first, reverse-object, authority-specific, or cross-authority.
2. Search the self-contained record rows in Section 8.
3. If comparing authorities, keep each authority's rows distinct.
4. Check Section 6 when the topic touches a known source discrepancy.
5. Check Section 9 before concluding that an authority is silent.
6. Use Section 7 recurrence only as a quick convergence aid, then inspect the underlying records.

<a id="section-2"></a>
## 2. Query Modes

<a id="section-2-1"></a>
### 2.1. Body -> correspondence

Example runtime query: `Saturn + Metal`.
Search Section 8 for `Saturn | Metal |` and compare the returned authority rows.

<a id="section-2-2"></a>
### 2.2. Correspondence -> body

Example runtime query: `lead`.
Search Section 8 for `| lead |`. Every result line contains the body, category, authority, record ID, and locus on that same line.

<a id="section-2-3"></a>
### 2.3. Category -> all bodies

Example: `Stone/gem`.
Search the category name and compare results across all nine bodies.

<a id="section-2-4"></a>
### 2.4. Authority-specific

Example: `Lilly + Moon + Herb/plant/crop`.
Filter by body, category, and authority. Do not import another authority to fill a gap unless the user asks for comparison.

<a id="section-2-5"></a>
### 2.5. Cross-authority comparison

Return:

- repeated testimony;
- authority-specific additions;
- direct contradictions;
- missing testimony;
- tradition/period differences where useful.

Do not collapse those layers into one synthetic list unless explicitly requested.

<a id="section-2-6"></a>
### 2.6. Negative-evidence query

If a requested authority/body/category has no positive row, inspect Section 9. Report `not located in the documented research pass` when that matrix says it is missing.

<a id="section-3"></a>
## 3. Body and Node Aliases

- Saturn: Saturn.
- Jupiter: Jupiter.
- Mars: Mars.
- Sun: Sun; solar.
- Venus: Venus.
- Mercury: Mercury.
- Moon: Moon; lunar.
- North Node: North Node; Dragon's Head; ascending node.
- South Node: South Node; Dragon's Tail; descending node.

<a id="section-4"></a>
## 4. Authority Router

| Label | Full name | Period | Default work | Retained CORR records | Affirmative correspondences |
| --- | --- | --- | --- | ---: | ---: |
| Valens | Vettius Valens | Hellenistic | Anthologies | 343 | 342 |
| Ptolemy | Claudius Ptolemy | Hellenistic | Tetrabiblos | 231 | 229 |
| al-Biruni | Abu Rayhan al-Biruni | Medieval Arabic and Persian | Book of Instruction in the Elements of the Art of Astrology | 983 | 981 |
| Abu Ma'shar | Abu Ma'shar | Medieval Arabic and Persian | Great Introduction; Abbreviation of the Introduction | 399 | 399 |
| Picatrix | Picatrix / Ghayat al-Hakim (The Goal of the Wise) | Medieval Arabic and Persian | Picatrix | 457 | 457 |
| Bonatti | Guido Bonatti | Medieval Latin | Liber Astronomiae / On Nativities | 276 | 276 |
| Lilly | William Lilly | Renaissance | Christian Astrology | 1419 | 1419 |
| Ramesey | William Ramesey | Renaissance | Astrologia Restaurata / An Introduction to the Judgment of the Stars | 578 | 578 |

<a id="section-4-1"></a>
### 4.1. Tradition selection

- Hellenistic request: begin with Valens and Ptolemy.
- Medieval Arabic/Persian request: begin with al-Biruni, Abu Ma'shar, and Picatrix.
- Medieval Latin request: begin with Bonatti.
- Renaissance request: begin with Lilly and Ramesey.
- Generic traditional request: inspect all available authorities, but report disagreement rather than averaging it away.
- Picatrix sometimes contains multiple internal correspondence lists. Keep them distinct when loci differ.

<a id="section-5"></a>
## 5. Category Router and Aliases

| Canonical category | Useful query aliases |
| --- | --- |
| Fundamental nature/quality | nature; hot/cold; dry/moist; elemental quality; basic quality |
| Benefic/malefic status | benefic; malefic; fortune; infortune |
| Gender/sex | gender; sex; masculine; feminine |
| Sect/day-night | sect; diurnal; nocturnal; day/night |
| Element/humor/temperament | element; humor; temperament |
| Properties/form | properties; form; physical qualities |
| General significations/actions/events | significations; actions; events; things ruled |
| Manners/character | character; manners; behavior; disposition |
| People/social classes | people; social class; persons; ranks |
| Family/relations | family; relations; relatives |
| Occupations/crafts | occupation; profession; craft; trade; work |
| Sciences/arts/learning | science; art; learning; study |
| Religion/spiritual | religion; spirituality; sects; devotion |
| Language | language; speech language |
| Body/sense/organ | body part; organ; sense; anatomy |
| Bodily substance/humor | bodily substance; bodily humor; fluid |
| Disease/affliction | disease; illness; sickness; affliction |
| Age/life stage | age; life stage; period of life |
| Physiognomy | appearance; body shape; complexion; physiognomy |
| Color | color; colour |
| Taste | taste; flavor; flavour |
| Odor | odor; smell; scent |
| Clothing/fabric | clothing; fabric; textile; cloth |
| Metal | metal |
| Mineral/ore | mineral; ore |
| Stone/gem | stone; gem; jewel; crystal |
| Tree | tree |
| Herb/plant/crop | herb; plant; crop; vegetation |
| Food/fruit/grain/drink | food; fruit; grain; drink |
| Incense/aromatic/spice | incense; aromatic; spice; suffumigation |
| Animal/quadruped | animal; beast; quadruped |
| Bird | bird; fowl |
| Fish/aquatic | fish; aquatic; shellfish |
| Reptile/insect/vermin | reptile; insect; vermin |
| Place/building/terrain | place; building; terrain; location |
| Country/region/climate | country; region; climate; nation |
| Weather/wind | weather; wind; meteorology |
| Direction | direction; compass |
| Day/hour/time | day; hour; weekday; planetary hour; time |
| Talismanic image/iconography | talisman; image; iconography; planetary image |
| Magical/ritual correspondence | magic; magical; ritual; ceremonial correspondence |
| Node augmentation/diminution | node; increase; decrease; augmentation; diminution |
| Injury/death mode | injury; death; manner of death |
| Friends/enemies | friends; enemies; allies; adversaries |
| Orb/timing/lifespan | orb; timing; planetary years; lifespan; life span |

<a id="section-5-1"></a>
### 5.1. Empty audit category

- `Magical/ritual correspondence` is part of the 45-category audit taxonomy but contains no positive correspondence rows in the current Master_DB.
- Do not move Picatrix talismanic images, incense, colors, or other records into that category merely because they can be used ritually; preserve their original categories.

<a id="section-6"></a>
## 6. Discrepancy Router

<a id="section-6-1"></a>
### 6.1. Broad unresolved source differences

1. Venus elemental nature: Ptolemy retains warmth with moisture predominating; al-Biruni calls Venus moderately cold and moist. Do not reconcile.
2. Mercury base quality: Ptolemy varies drying/moistening by solar relation; al-Biruni gives a moderately cold/dry base with adaptation near other planets. Different causal formulations.
3. North Node with a malefic: Abu Ma'shar/Picatrix increase the malefic harm; Lilly's own practice says the North Node lessens the malefic signification. Direct contradiction.
4. South Node with a malefic: Abu Ma'shar/Picatrix diminish malefic harm; Lilly's own practice intensifies/doubles or trebles harm. Direct contradiction.
5. Nodes generally: Ramesey reports mutually contradictory schools; Lilly reports inherited doctrine and a different experiential doctrine. No Renaissance consensus.
6. Picatrix planetary materials: Book II ch. 10 and Book III ch. 1 preserve different material lists. Keep loci separate.
7. Planetary correspondence method: Valens is strongly concrete/worldly/bodily/occupational; Ptolemy emphasizes effective qualities and causal/mundane principles. Do not force them into identical taxonomies.

<a id="section-6-2"></a>
### 6.2. Record-level discrepancy tags

- D1: Valens uses the nodes technically, but not as a full nine-body correspondence list.
- D2: Ptolemy retains some warmth for Venus; al-Biruni instead calls Venus moderately cold and moist.
- D3: Later traditions supply explicit nodal doctrines that are not present here.
- D4: Ptolemy differs on Venus, retaining warmth from solar proximity.
- D5: This differs from Lilly's own reported practice, where the North Node mitigates malefics.
- D6: This differs from Lilly's own reported practice, where the South Node intensifies malefics.
- D7: Separate Book III ch. 3 ritual/color list; not reconciled with Book III ch. 1 color list.
- D8: Internal Picatrix variant list; kept separate from Book III.
- D9: Lilly then explicitly rejects/qualifies this inherited rule from his own practice.
- D10: Contradicts Abu Ma'shar/Picatrix increase-of-whatever-is-joined rule for malefics.
- D11: Lilly explicitly reports a different result from his own practice.
- D12: Directly conflicts with Abu Ma'shar/Picatrix diminution of malefic harm.
- D13: Ramesey reports multiple contradictory schools without reconciling them.
- D14: Reported school, not a harmonized verdict.
- D15: Ramesey reports multiple contradictory schools.

<a id="section-7"></a>
## 7. Mechanical Repeated-Testimony Index

This index contains 215 exact-normalized correspondences that occur for the same body and category under at least two different authorities.

Interpretation rule: `authority count` is a recurrence count only. It does not establish doctrinal superiority or erase variants.

<a id="section-7-1"></a>
### 7.1. Saturn

- Fundamental nature/quality | dry | authorities: Abu Ma'shar, Bonatti, Lilly, Ramesey | authority count: 4
- Fundamental nature/quality | cold | authorities: Abu Ma'shar, Lilly, Ramesey | authority count: 3
- Fundamental nature/quality | melancholic | authorities: Abu Ma'shar, Lilly, Ramesey | authority count: 3
- Gender/sex | masculine | authorities: Ptolemy, al-Biruni, Bonatti, Lilly, Ramesey | authority count: 5
- Sect/day-night | diurnal | authorities: Ptolemy, al-Biruni, Bonatti, Lilly | authority count: 4
- General significations/actions/events | poverty | authorities: Ptolemy, al-Biruni, Abu Ma'shar | authority count: 3
- General significations/actions/events | fear | authorities: Ptolemy, Abu Ma'shar | authority count: 2
- General significations/actions/events | fraud | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- General significations/actions/events | mourning | authorities: Ptolemy, Abu Ma'shar | authority count: 2
- General significations/actions/events | retentive power | authorities: al-Biruni, Picatrix | authority count: 2
- Manners/character | suspicious | authorities: al-Biruni, Bonatti, Lilly | authority count: 3
- Manners/character | miserable | authorities: Valens, Bonatti | authority count: 2
- Manners/character | proud | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- Manners/character | secretive | authorities: Valens, Abu Ma'shar | authority count: 2
- Manners/character | solitary | authorities: Valens, Abu Ma'shar | authority count: 2
- People/social classes | eunuchs | authorities: al-Biruni, Abu Ma'shar, Bonatti | authority count: 3
- People/social classes | old men | authorities: Abu Ma'shar, Lilly, Ramesey | authority count: 3
- People/social classes | Clowns | authorities: Lilly, Ramesey | authority count: 2
- People/social classes | Day-labourers | authorities: Lilly, Ramesey | authority count: 2
- People/social classes | fathers | authorities: Abu Ma'shar, Lilly | authority count: 2
- People/social classes | Grand-fathers | authorities: Lilly, Ramesey | authority count: 2
- People/social classes | Jesuits | authorities: Lilly, Ramesey | authority count: 2
- People/social classes | magicians | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- People/social classes | Monks | authorities: Lilly, Ramesey | authority count: 2
- People/social classes | slaves | authorities: Abu Ma'shar, Bonatti | authority count: 2
- Family/relations | older brothers | authorities: al-Biruni, Bonatti | authority count: 2
- Occupations/crafts | agriculture | authorities: Valens, Abu Ma'shar, Picatrix, Bonatti | authority count: 4
- Occupations/crafts | building | authorities: Abu Ma'shar, Picatrix | authority count: 2
- Body/sense/organ | spleen | authorities: Ptolemy, al-Biruni, Picatrix, Lilly, Ramesey | authority count: 5
- Body/sense/organ | right ear | authorities: Ptolemy, al-Biruni, Picatrix | authority count: 3
- Body/sense/organ | bladder | authorities: Valens, Ptolemy | authority count: 2
- Body/sense/organ | bones | authorities: Ptolemy, al-Biruni | authority count: 2
- Body/sense/organ | knees | authorities: Valens, al-Biruni | authority count: 2
- Bodily substance/humor | melancholy | authorities: Picatrix, Lilly, Ramesey | authority count: 3
- Disease/affliction | black Jaundies | authorities: Lilly, Ramesey | authority count: 2
- Disease/affliction | Consumptions | authorities: Lilly, Ramesey | authority count: 2
- Disease/affliction | Dropsie | authorities: Lilly, Ramesey | authority count: 2
- Disease/affliction | gout | authorities: Valens, al-Biruni | authority count: 2
- Age/life stage | old age | authorities: al-Biruni, Ramesey | authority count: 2
- Physiognomy | thick lips | authorities: al-Biruni, Lilly | authority count: 2
- Color | leaden | authorities: Lilly, Ramesey | authority count: 2
- Color | pale | authorities: Lilly, Ramesey | authority count: 2
- Color | wan | authorities: Lilly, Ramesey | authority count: 2
- Taste | bitter | authorities: Picatrix, Lilly, Ramesey | authority count: 3
- Taste | astringent | authorities: Valens, al-Biruni | authority count: 2
- Taste | Sharp | authorities: Lilly, Ramesey | authority count: 2
- Metal | lead | authorities: Valens, al-Biruni, Picatrix | authority count: 3
- Animal/quadruped | cat | authorities: al-Biruni, Ramesey | authority count: 2
- Animal/quadruped | mouse | authorities: al-Biruni, Ramesey | authority count: 2
- Place/building/terrain | deserts | authorities: al-Biruni, Picatrix | authority count: 2
- Place/building/terrain | wells | authorities: al-Biruni, Lilly | authority count: 2
- Day/hour/time | Saturday | authorities: al-Biruni, Lilly, Ramesey | authority count: 3
- Friends/enemies | friends: Jupiter, Sun, Mercury | authorities: Lilly, Ramesey | authority count: 2
<a id="section-7-2"></a>
### 7.2. Jupiter

- Fundamental nature/quality | airy | authorities: Abu Ma'shar, Bonatti, Lilly, Ramesey | authority count: 4
- Fundamental nature/quality | moist | authorities: Abu Ma'shar, Lilly, Ramesey | authority count: 3
- Fundamental nature/quality | sanguine | authorities: Bonatti, Lilly, Ramesey | authority count: 3
- Fundamental nature/quality | temperately hot | authorities: Lilly, Ramesey | authority count: 2
- Benefic/malefic status | greater fortune / benefic | authorities: Lilly, Ramesey | authority count: 2
- Gender/sex | masculine | authorities: Ptolemy, al-Biruni, Bonatti, Lilly | authority count: 4
- Sect/day-night | diurnal | authorities: Ptolemy, al-Biruni, Bonatti, Lilly | authority count: 4
- General significations/actions/events | law | authorities: Abu Ma'shar, Picatrix, Bonatti | authority count: 3
- General significations/actions/events | charity | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- General significations/actions/events | dream interpretation | authorities: Abu Ma'shar, Picatrix | authority count: 2
- General significations/actions/events | justice | authorities: Valens, Abu Ma'shar | authority count: 2
- General significations/actions/events | laughter | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- General significations/actions/events | life | authorities: Abu Ma'shar, Bonatti | authority count: 2
- General significations/actions/events | peacemaking | authorities: al-Biruni, Bonatti | authority count: 2
- General significations/actions/events | prosperity | authorities: Valens, Ptolemy | authority count: 2
- General significations/actions/events | religion | authorities: Abu Ma'shar, Bonatti | authority count: 2
- General significations/actions/events | truth | authorities: Abu Ma'shar, Bonatti | authority count: 2
- General significations/actions/events | wisdom | authorities: Abu Ma'shar, Picatrix | authority count: 2
- Manners/character | just | authorities: al-Biruni, Bonatti, Lilly | authority count: 3
- Manners/character | religious | authorities: al-Biruni, Abu Ma'shar, Lilly | authority count: 3
- Manners/character | generous | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- Manners/character | intelligent | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- People/social classes | kings | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- People/social classes | magnates | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- People/social classes | nobles | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- People/social classes | rich people | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- Body/sense/organ | left ear | authorities: al-Biruni, Picatrix, Bonatti | authority count: 3
- Body/sense/organ | liver | authorities: Valens, Picatrix, Bonatti | authority count: 3
- Body/sense/organ | arteries | authorities: Ptolemy, al-Biruni | authority count: 2
- Body/sense/organ | intestines | authorities: al-Biruni, Bonatti | authority count: 2
- Body/sense/organ | sperm | authorities: Valens, al-Biruni | authority count: 2
- Body/sense/organ | thighs | authorities: Valens, al-Biruni | authority count: 2
- Color | green | authorities: Picatrix, Bonatti | authority count: 2
- Taste | sweet | authorities: Valens, al-Biruni, Picatrix, Bonatti | authority count: 4
- Metal | tin | authorities: Valens, al-Biruni, Picatrix | authority count: 3
- Bird | peacock | authorities: al-Biruni, Picatrix | authority count: 2
- Day/hour/time | Thursday | authorities: al-Biruni, Lilly, Ramesey | authority count: 3
<a id="section-7-3"></a>
### 7.3. Mars

- Fundamental nature/quality | choleric | authorities: Abu Ma'shar, Bonatti, Lilly, Ramesey | authority count: 4
- Fundamental nature/quality | fiery | authorities: Abu Ma'shar, Bonatti, Lilly, Ramesey | authority count: 4
- Fundamental nature/quality | dry | authorities: Abu Ma'shar, Lilly, Ramesey | authority count: 3
- Fundamental nature/quality | hot | authorities: Abu Ma'shar, Lilly, Ramesey | authority count: 3
- Benefic/malefic status | malefic | authorities: Ptolemy, Bonatti | authority count: 2
- Gender/sex | masculine | authorities: Ptolemy, Bonatti, Lilly | authority count: 3
- Sect/day-night | nocturnal | authorities: Ptolemy, al-Biruni, Bonatti, Lilly | authority count: 4
- General significations/actions/events | war | authorities: Valens, Ptolemy, Abu Ma'shar, Picatrix | authority count: 4
- General significations/actions/events | anger | authorities: Valens, Abu Ma'shar, Picatrix | authority count: 3
- General significations/actions/events | capture | authorities: Valens, Ptolemy | authority count: 2
- General significations/actions/events | false oaths | authorities: Valens, Abu Ma'shar | authority count: 2
- General significations/actions/events | fighting | authorities: Valens, Abu Ma'shar | authority count: 2
- General significations/actions/events | lawsuits | authorities: Valens, Abu Ma'shar | authority count: 2
- General significations/actions/events | lies | authorities: Valens, Abu Ma'shar | authority count: 2
- General significations/actions/events | robbery | authorities: Ptolemy, Abu Ma'shar | authority count: 2
- General significations/actions/events | violence | authorities: Valens, Abu Ma'shar | authority count: 2
- Manners/character | bold | authorities: al-Biruni, Lilly | authority count: 2
- Manners/character | rash | authorities: al-Biruni, Lilly | authority count: 2
- People/social classes | leaders | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- Occupations/crafts | iron work | authorities: Abu Ma'shar, Bonatti | authority count: 2
- Body/sense/organ | gallbladder | authorities: al-Biruni, Picatrix | authority count: 2
- Body/sense/organ | genitals | authorities: Valens, Ptolemy | authority count: 2
- Body/sense/organ | right nostril | authorities: al-Biruni, Picatrix | authority count: 2
- Body/sense/organ | veins | authorities: Ptolemy, al-Biruni | authority count: 2
- Bodily substance/humor | yellow bile | authorities: al-Biruni, Picatrix | authority count: 2
- Disease/affliction | fever | authorities: Valens, al-Biruni | authority count: 2
- Color | red | authorities: Valens, Picatrix | authority count: 2
- Taste | bitter | authorities: al-Biruni, Abu Ma'shar, Picatrix, Bonatti | authority count: 4
- Metal | iron | authorities: Valens, al-Biruni | authority count: 2
- Place/building/terrain | fireplaces | authorities: al-Biruni, Picatrix | authority count: 2
- Day/hour/time | Tuesday | authorities: al-Biruni, Lilly, Ramesey | authority count: 3
<a id="section-7-4"></a>
### 7.4. Sun

- Fundamental nature/quality | hot | authorities: al-Biruni, Abu Ma'shar, Bonatti, Lilly, Ramesey | authority count: 5
- Fundamental nature/quality | dry | authorities: Abu Ma'shar, Bonatti, Lilly, Ramesey | authority count: 4
- Gender/sex | masculine | authorities: Ptolemy, al-Biruni, Bonatti, Lilly | authority count: 4
- Sect/day-night | diurnal | authorities: Ptolemy, al-Biruni, Lilly | authority count: 3
- General significations/actions/events | beauty | authorities: Valens, Abu Ma'shar, Bonatti | authority count: 3
- General significations/actions/events | intellect | authorities: Valens, Abu Ma'shar, Bonatti | authority count: 3
- General significations/actions/events | kingship | authorities: Valens, Bonatti | authority count: 2
- General significations/actions/events | light | authorities: Abu Ma'shar, Bonatti | authority count: 2
- People/social classes | generals | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- People/social classes | kings | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- People/social classes | nobles | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- Body/sense/organ | heart | authorities: Valens, Ptolemy, Picatrix, Bonatti | authority count: 4
- Body/sense/organ | brain | authorities: Ptolemy, al-Biruni | authority count: 2
- Body/sense/organ | head | authorities: Valens, al-Biruni | authority count: 2
- Body/sense/organ | right eye | authorities: Valens, al-Biruni | authority count: 2
- Body/sense/organ | sight | authorities: Ptolemy, al-Biruni | authority count: 2
- Metal | gold | authorities: Valens, al-Biruni, Picatrix, Bonatti, Lilly, Ramesey | authority count: 6
- Stone/gem | jacinth | authorities: al-Biruni, Picatrix | authority count: 2
- Day/hour/time | Sunday | authorities: al-Biruni, Bonatti, Lilly, Ramesey | authority count: 4
- Friends/enemies | enemy: Saturn | authorities: Lilly, Ramesey | authority count: 2
<a id="section-7-5"></a>
### 7.5. Venus

- Fundamental nature/quality | cold | authorities: Abu Ma'shar, Lilly, Ramesey | authority count: 3
- Fundamental nature/quality | moist | authorities: Abu Ma'shar, Lilly, Ramesey | authority count: 3
- Fundamental nature/quality | temperate | authorities: Ptolemy, Abu Ma'shar | authority count: 2
- Benefic/malefic status | benefic | authorities: Ptolemy, Bonatti | authority count: 2
- Gender/sex | feminine | authorities: Ptolemy, al-Biruni, Bonatti, Lilly | authority count: 4
- Sect/day-night | nocturnal | authorities: Ptolemy, al-Biruni, Bonatti, Lilly | authority count: 4
- General significations/actions/events | laughter | authorities: Valens, al-Biruni, Abu Ma'shar | authority count: 3
- General significations/actions/events | song | authorities: al-Biruni, Abu Ma'shar, Picatrix | authority count: 3
- General significations/actions/events | beauty | authorities: Valens, Abu Ma'shar | authority count: 2
- General significations/actions/events | chess | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- General significations/actions/events | friendship | authorities: Valens, Bonatti | authority count: 2
- General significations/actions/events | gold | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- General significations/actions/events | love | authorities: Valens, Bonatti | authority count: 2
- General significations/actions/events | ornaments | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- General significations/actions/events | silver | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- General significations/actions/events | wine | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- Family/relations | mother | authorities: Valens, Abu Ma'shar | authority count: 2
- Family/relations | wives | authorities: al-Biruni, Bonatti | authority count: 2
- Family/relations | women | authorities: Abu Ma'shar, Bonatti | authority count: 2
- Family/relations | younger sisters | authorities: Abu Ma'shar, Bonatti | authority count: 2
- Occupations/crafts | dyers | authorities: Valens, Ptolemy, Abu Ma'shar | authority count: 3
- Occupations/crafts | musicians | authorities: Valens, Abu Ma'shar | authority count: 2
- Occupations/crafts | painters | authorities: Valens, Ptolemy | authority count: 2
- Occupations/crafts | singers | authorities: Valens, Abu Ma'shar | authority count: 2
- Body/sense/organ | sense of smell | authorities: Valens, Ptolemy | authority count: 2
- Color | white | authorities: Valens, Lilly | authority count: 2
- Taste | sweet | authorities: al-Biruni, Lilly | authority count: 2
- Metal | brass | authorities: al-Biruni, Lilly | authority count: 2
- Day/hour/time | Friday | authorities: al-Biruni, Lilly, Ramesey | authority count: 3
<a id="section-7-6"></a>
### 7.6. Mercury

- Gender/sex | common/variable | authorities: Ptolemy, Lilly | authority count: 2
- General significations/actions/events | geometry | authorities: Abu Ma'shar, Picatrix | authority count: 2
- General significations/actions/events | learning | authorities: Abu Ma'shar, Picatrix | authority count: 2
- General significations/actions/events | philosophy | authorities: Abu Ma'shar, Picatrix | authority count: 2
- General significations/actions/events | theft | authorities: Ptolemy, al-Biruni | authority count: 2
- General significations/actions/events | wisdom | authorities: Abu Ma'shar, Picatrix | authority count: 2
- People/social classes | merchants | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- Family/relations | younger brothers | authorities: al-Biruni, Bonatti | authority count: 2
- Occupations/crafts | diviners | authorities: Valens, Ptolemy | authority count: 2
- Sciences/arts/learning | arithmetic | authorities: Abu Ma'shar, Bonatti | authority count: 2
- Sciences/arts/learning | geometry | authorities: Abu Ma'shar, Bonatti | authority count: 2
- Sciences/arts/learning | philosophy | authorities: Abu Ma'shar, Bonatti | authority count: 2
- Sciences/arts/learning | rhetoric | authorities: Abu Ma'shar, Bonatti | authority count: 2
- Body/sense/organ | tongue | authorities: Valens, Ptolemy, Picatrix | authority count: 3
- Body/sense/organ | arteries | authorities: Valens, al-Biruni | authority count: 2
- Color | blue | authorities: Valens, Picatrix | authority count: 2
- Metal | quicksilver | authorities: al-Biruni, Picatrix, Lilly | authority count: 3
- Animal/quadruped | fox | authorities: al-Biruni, Lilly | authority count: 2
- Animal/quadruped | Squirrel | authorities: Lilly, Ramesey | authority count: 2
- Animal/quadruped | The Hyaena | authorities: Lilly, Ramesey | authority count: 2
- Place/building/terrain | springs | authorities: al-Biruni, Picatrix | authority count: 2
- Day/hour/time | Wednesday | authorities: al-Biruni, Lilly, Ramesey | authority count: 3
<a id="section-7-7"></a>
### 7.7. Moon

- Fundamental nature/quality | cold | authorities: al-Biruni, Abu Ma'shar, Bonatti, Lilly, Ramesey | authority count: 5
- Fundamental nature/quality | moist | authorities: al-Biruni, Abu Ma'shar, Lilly, Ramesey | authority count: 4
- Fundamental nature/quality | phlegmatic | authorities: Abu Ma'shar, Lilly | authority count: 2
- Gender/sex | feminine | authorities: Ptolemy, al-Biruni, Bonatti, Lilly | authority count: 4
- Sect/day-night | nocturnal | authorities: Ptolemy, al-Biruni, Bonatti, Lilly | authority count: 4
- General significations/actions/events | beauty | authorities: Valens, Abu Ma'shar | authority count: 2
- General significations/actions/events | natural power | authorities: al-Biruni, Picatrix | authority count: 2
- General significations/actions/events | waters | authorities: Abu Ma'shar, Picatrix | authority count: 2
- Family/relations | maternal aunts | authorities: al-Biruni, Abu Ma'shar, Bonatti | authority count: 3
- Family/relations | mothers | authorities: al-Biruni, Abu Ma'shar | authority count: 2
- Body/sense/organ | left eye | authorities: Valens, al-Biruni, Picatrix | authority count: 3
- Body/sense/organ | stomach | authorities: Valens, Ptolemy, al-Biruni | authority count: 3
- Body/sense/organ | breasts | authorities: Valens, al-Biruni | authority count: 2
- Body/sense/organ | lungs | authorities: al-Biruni, Picatrix | authority count: 2
- Body/sense/organ | spleen | authorities: Valens, al-Biruni | authority count: 2
- Color | white | authorities: Picatrix, Lilly | authority count: 2
- Taste | salty | authorities: Valens, al-Biruni | authority count: 2
- Metal | silver | authorities: Valens, al-Biruni, Picatrix, Bonatti, Lilly | authority count: 5
- Herb/plant/crop | reeds | authorities: al-Biruni, Picatrix | authority count: 2
- Place/building/terrain | springs | authorities: Picatrix, Lilly | authority count: 2
- Day/hour/time | Monday | authorities: al-Biruni, Lilly, Ramesey | authority count: 3
<a id="section-7-8"></a>
### 7.8. North Node

- Gender/sex | masculine | authorities: Bonatti, Lilly | authority count: 2
<a id="section-7-9"></a>
### 7.9. South Node

- Gender/sex | feminine | authorities: Bonatti, Lilly | authority count: 2

<a id="section-8"></a>
## 8. Master Runtime Correspondence Rows

Line schema:

`Record ID | Body | Category | Authority | Correspondence | Locus | optional Work override | optional Discrepancy tag`

Every row is self-contained so reverse retrieval does not depend on a preceding header.

<a id="section-8-1"></a>
### 8.1. Saturn

Correspondences for Saturn. Related evidence: [recurrence](#section-7-1); [missing-evidence matrix](#section-9-1); [discrepancies](#section-6).

<a id="section-8-1-1"></a>
#### 8.1.1. Saturn - Fundamental nature/quality

CORR-00348 | Saturn | Fundamental nature/quality | Ptolemy | chiefly cold | Locus: Book I, ch. 4, Of the Power of the Planets
CORR-00349 | Saturn | Fundamental nature/quality | Ptolemy | drying; cold is predominant | Locus: Book I, ch. 4, Of the Power of the Planets
CORR-00401 | Saturn | Fundamental nature/quality | Ptolemy | first appearance to first station: moist phase | Locus: Book I, ch. 8
CORR-00402 | Saturn | Fundamental nature/quality | Ptolemy | first station to evening rising: warm phase | Locus: Book I, ch. 8
CORR-00403 | Saturn | Fundamental nature/quality | Ptolemy | evening rising to second station: dry phase | Locus: Book I, ch. 8
CORR-00404 | Saturn | Fundamental nature/quality | Ptolemy | second station to disappearance: cold phase | Locus: Book I, ch. 8
CORR-00575 | Saturn | Fundamental nature/quality | al-Biruni | extremely cold | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00576 | Saturn | Fundamental nature/quality | al-Biruni | extremely dry | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-01558 | Saturn | Fundamental nature/quality | Abu Ma'shar | cold | Locus: Great Introduction VII.9.1390-1423
CORR-01559 | Saturn | Fundamental nature/quality | Abu Ma'shar | dry | Locus: Great Introduction VII.9.1390-1423
CORR-01560 | Saturn | Fundamental nature/quality | Abu Ma'shar | melancholic | Locus: Great Introduction VII.9.1390-1423
CORR-01561 | Saturn | Fundamental nature/quality | Abu Ma'shar | dark | Locus: Great Introduction VII.9.1390-1423
CORR-01562 | Saturn | Fundamental nature/quality | Abu Ma'shar | heavy/harsh | Locus: Great Introduction VII.9.1390-1423
CORR-01563 | Saturn | Fundamental nature/quality | Abu Ma'shar | sometimes described as cold and moist in the same transmitted passage | Locus: Great Introduction VII.9.1390-1423
CORR-02416 | Saturn | Fundamental nature/quality | Bonatti | excessive cold | Locus: Zoller sec. 4.12.15
CORR-02417 | Saturn | Fundamental nature/quality | Bonatti | heavy | Locus: Zoller sec. 4.12.15
CORR-02418 | Saturn | Fundamental nature/quality | Bonatti | dry | Locus: Zoller sec. 4.12.15
CORR-04047 | Saturn | Fundamental nature/quality | Lilly | cold | Locus: Book I, planetary chapter for Saturn
CORR-04048 | Saturn | Fundamental nature/quality | Lilly | dry | Locus: Book I, planetary chapter for Saturn
CORR-04049 | Saturn | Fundamental nature/quality | Lilly | earthy | Locus: Book I, planetary chapter for Saturn
CORR-04050 | Saturn | Fundamental nature/quality | Lilly | melancholic | Locus: Book I, planetary chapter for Saturn
CORR-04119 | Saturn | Fundamental nature/quality | Ramesey | masculine | Locus: Introduction to Judgment, planetary chapter for Saturn
CORR-04120 | Saturn | Fundamental nature/quality | Ramesey | cold | Locus: Introduction to Judgment, planetary chapter for Saturn
CORR-04121 | Saturn | Fundamental nature/quality | Ramesey | dry | Locus: Introduction to Judgment, planetary chapter for Saturn
CORR-04122 | Saturn | Fundamental nature/quality | Ramesey | melancholic | Locus: Introduction to Judgment, planetary chapter for Saturn
CORR-04123 | Saturn | Fundamental nature/quality | Ramesey | author of solitariness | Locus: Introduction to Judgment, planetary chapter for Saturn
<a id="section-8-1-2"></a>
#### 8.1.2. Saturn - Benefic/malefic status

CORR-00360 | Saturn | Benefic/malefic status | Ptolemy | malefic | Locus: Book I, ch. 5
CORR-00577 | Saturn | Benefic/malefic status | al-Biruni | greater malefic | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-04053 | Saturn | Benefic/malefic status | Lilly | greater infortune / malefic | Locus: Book I, planetary chapter for Saturn
<a id="section-8-1-3"></a>
#### 8.1.3. Saturn - Gender/sex

CORR-00365 | Saturn | Gender/sex | Ptolemy | masculine | Locus: Book I, ch. 6
CORR-00375 | Saturn | Gender/sex | Ptolemy | eastern-quadrant placement masculinizes | Locus: Book I, ch. 6
CORR-00376 | Saturn | Gender/sex | Ptolemy | western-quadrant placement feminizes | Locus: Book I, ch. 6
CORR-00578 | Saturn | Gender/sex | al-Biruni | masculine | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02414 | Saturn | Gender/sex | Bonatti | masculine | Locus: Zoller sec. 4.12.15
CORR-04051 | Saturn | Gender/sex | Lilly | masculine | Locus: Book I, planetary chapter for Saturn
CORR-04129 | Saturn | Gender/sex | Ramesey | masculine | Locus: Introduction to Judgment, planetary chapter for Saturn
<a id="section-8-1-4"></a>
#### 8.1.4. Saturn - Sect/day-night

CORR-00122 | Saturn | Sect/day-night | Valens | day sect | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00389 | Saturn | Sect/day-night | Ptolemy | diurnal | Locus: Book I, ch. 7
CORR-00395 | Saturn | Sect/day-night | Ptolemy | daylight warmth moderates Saturnian cold | Locus: Book I, ch. 7
CORR-00579 | Saturn | Sect/day-night | al-Biruni | diurnal | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02415 | Saturn | Sect/day-night | Bonatti | diurnal | Locus: Zoller sec. 4.12.15
CORR-04052 | Saturn | Sect/day-night | Lilly | diurnal | Locus: Book I, planetary chapter for Saturn
<a id="section-8-1-5"></a>
#### 8.1.5. Saturn - Element/humor/temperament

CORR-01056 | Saturn | Element/humor/temperament | al-Biruni | earth | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01057 | Saturn | Element/humor/temperament | al-Biruni | black bile | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01058 | Saturn | Element/humor/temperament | al-Biruni | occasional crude phlegm | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-02419 | Saturn | Element/humor/temperament | Bonatti | melancholy | Locus: Zoller sec. 4.12.15
CORR-02420 | Saturn | Element/humor/temperament | Bonatti | melancholy mixed with phlegm | Locus: Zoller sec. 4.12.15
<a id="section-8-1-6"></a>
#### 8.1.6. Saturn - Properties/form

CORR-00643 | Saturn | Properties/form | al-Biruni | coldest | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00644 | Saturn | Properties/form | al-Biruni | hardest | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00645 | Saturn | Properties/form | al-Biruni | most stinking | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00646 | Saturn | Properties/form | al-Biruni | most powerful | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00647 | Saturn | Properties/form | al-Biruni | shortness | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00648 | Saturn | Properties/form | al-Biruni | dryness | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00649 | Saturn | Properties/form | al-Biruni | hardness | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00650 | Saturn | Properties/form | al-Biruni | heaviness | Locus: Zoller sec. 4.12.2 presenting al-Biruni
<a id="section-8-1-7"></a>
#### 8.1.7. Saturn - General significations/actions/events

CORR-00081 | Saturn | General significations/actions/events | Valens | Nemesis | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00418 | Saturn | General significations/actions/events | Ptolemy | destructive cold effects | Locus: Book II, ch. 8
CORR-00419 | Saturn | General significations/actions/events | Ptolemy | long illnesses | Locus: Book II, ch. 8
CORR-00420 | Saturn | General significations/actions/events | Ptolemy | wasting/consumptive conditions | Locus: Book II, ch. 8
CORR-00421 | Saturn | General significations/actions/events | Ptolemy | banishment | Locus: Book II, ch. 8
CORR-00422 | Saturn | General significations/actions/events | Ptolemy | poverty | Locus: Book II, ch. 8
CORR-00423 | Saturn | General significations/actions/events | Ptolemy | imprisonment | Locus: Book II, ch. 8
CORR-00424 | Saturn | General significations/actions/events | Ptolemy | mourning | Locus: Book II, ch. 8
CORR-00425 | Saturn | General significations/actions/events | Ptolemy | fear | Locus: Book II, ch. 8
CORR-00426 | Saturn | General significations/actions/events | Ptolemy | deaths of elderly people | Locus: Book II, ch. 8
CORR-00427 | Saturn | General significations/actions/events | Ptolemy | scarcity of useful animals | Locus: Book II, ch. 8
CORR-00954 | Saturn | General significations/actions/events | al-Biruni | dwellings | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00955 | Saturn | General significations/actions/events | al-Biruni | sleep | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00956 | Saturn | General significations/actions/events | al-Biruni | retentive power | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-01463 | Saturn | General significations/actions/events | al-Biruni | exile | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01464 | Saturn | General significations/actions/events | al-Biruni | poverty | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01465 | Saturn | General significations/actions/events | al-Biruni | wealth acquired by trickery | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01466 | Saturn | General significations/actions/events | al-Biruni | failure in business | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01467 | Saturn | General significations/actions/events | al-Biruni | vehemence | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01468 | Saturn | General significations/actions/events | al-Biruni | confusion | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01469 | Saturn | General significations/actions/events | al-Biruni | seeking solitude | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01470 | Saturn | General significations/actions/events | al-Biruni | enslaving by violence or treachery | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01471 | Saturn | General significations/actions/events | al-Biruni | fraud | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01472 | Saturn | General significations/actions/events | al-Biruni | weeping | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01473 | Saturn | General significations/actions/events | al-Biruni | wailing | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01474 | Saturn | General significations/actions/events | al-Biruni | lamentation | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01565 | Saturn | General significations/actions/events | Abu Ma'shar | works involving moisture | Locus: Great Introduction VII.9.1390-1423
CORR-01566 | Saturn | General significations/actions/events | Abu Ma'shar | cultivation of land | Locus: Great Introduction VII.9.1390-1423
CORR-01567 | Saturn | General significations/actions/events | Abu Ma'shar | settlement of lands | Locus: Great Introduction VII.9.1390-1423
CORR-01568 | Saturn | General significations/actions/events | Abu Ma'shar | buildings | Locus: Great Introduction VII.9.1390-1423
CORR-01569 | Saturn | General significations/actions/events | Abu Ma'shar | waters | Locus: Great Introduction VII.9.1390-1423
CORR-01570 | Saturn | General significations/actions/events | Abu Ma'shar | rivers | Locus: Great Introduction VII.9.1390-1423
CORR-01571 | Saturn | General significations/actions/events | Abu Ma'shar | measures | Locus: Great Introduction VII.9.1390-1423
CORR-01572 | Saturn | General significations/actions/events | Abu Ma'shar | quantities | Locus: Great Introduction VII.9.1390-1423
CORR-01573 | Saturn | General significations/actions/events | Abu Ma'shar | division of land | Locus: Great Introduction VII.9.1390-1423
CORR-01574 | Saturn | General significations/actions/events | Abu Ma'shar | assets | Locus: Great Introduction VII.9.1390-1423
CORR-01575 | Saturn | General significations/actions/events | Abu Ma'shar | manual crafts | Locus: Great Introduction VII.9.1390-1423
CORR-01576 | Saturn | General significations/actions/events | Abu Ma'shar | greed | Locus: Great Introduction VII.9.1390-1423
CORR-01577 | Saturn | General significations/actions/events | Abu Ma'shar | poverty | Locus: Great Introduction VII.9.1390-1423
CORR-01578 | Saturn | General significations/actions/events | Abu Ma'shar | sea travel | Locus: Great Introduction VII.9.1390-1423
CORR-01579 | Saturn | General significations/actions/events | Abu Ma'shar | distant foreign travel | Locus: Great Introduction VII.9.1390-1423
CORR-01580 | Saturn | General significations/actions/events | Abu Ma'shar | impediment | Locus: Great Introduction VII.9.1390-1423
CORR-01581 | Saturn | General significations/actions/events | Abu Ma'shar | delay | Locus: Great Introduction VII.9.1390-1423
CORR-01582 | Saturn | General significations/actions/events | Abu Ma'shar | solitude | Locus: Great Introduction VII.9.1390-1423
CORR-01583 | Saturn | General significations/actions/events | Abu Ma'shar | force | Locus: Great Introduction VII.9.1390-1423
CORR-01584 | Saturn | General significations/actions/events | Abu Ma'shar | injury | Locus: Great Introduction VII.9.1390-1423
CORR-01585 | Saturn | General significations/actions/events | Abu Ma'shar | fetters | Locus: Great Introduction VII.9.1390-1423
CORR-01586 | Saturn | General significations/actions/events | Abu Ma'shar | prison | Locus: Great Introduction VII.9.1390-1423
CORR-01587 | Saturn | General significations/actions/events | Abu Ma'shar | truth | Locus: Great Introduction VII.9.1390-1423
CORR-01588 | Saturn | General significations/actions/events | Abu Ma'shar | esteem | Locus: Great Introduction VII.9.1390-1423
CORR-01589 | Saturn | General significations/actions/events | Abu Ma'shar | prudence | Locus: Great Introduction VII.9.1390-1423
CORR-01590 | Saturn | General significations/actions/events | Abu Ma'shar | experience | Locus: Great Introduction VII.9.1390-1423
CORR-01591 | Saturn | General significations/actions/events | Abu Ma'shar | obstinacy | Locus: Great Introduction VII.9.1390-1423
CORR-01592 | Saturn | General significations/actions/events | Abu Ma'shar | deep counsel | Locus: Great Introduction VII.9.1390-1423
CORR-01593 | Saturn | General significations/actions/events | Abu Ma'shar | fear | Locus: Great Introduction VII.9.1390-1423
CORR-01594 | Saturn | General significations/actions/events | Abu Ma'shar | grief | Locus: Great Introduction VII.9.1390-1423
CORR-01595 | Saturn | General significations/actions/events | Abu Ma'shar | sorrow | Locus: Great Introduction VII.9.1390-1423
CORR-01596 | Saturn | General significations/actions/events | Abu Ma'shar | fraud | Locus: Great Introduction VII.9.1390-1423
CORR-01597 | Saturn | General significations/actions/events | Abu Ma'shar | loss | Locus: Great Introduction VII.9.1390-1423
CORR-01598 | Saturn | General significations/actions/events | Abu Ma'shar | inheritance from the dead | Locus: Great Introduction VII.9.1390-1423
CORR-01599 | Saturn | General significations/actions/events | Abu Ma'shar | mourning | Locus: Great Introduction VII.9.1390-1423
CORR-01600 | Saturn | General significations/actions/events | Abu Ma'shar | orphanhood | Locus: Great Introduction VII.9.1390-1423
CORR-01601 | Saturn | General significations/actions/events | Abu Ma'shar | old things | Locus: Great Introduction VII.9.1390-1423
CORR-01602 | Saturn | General significations/actions/events | Abu Ma'shar | secrets | Locus: Great Introduction VII.9.1390-1423
CORR-01603 | Saturn | General significations/actions/events | Abu Ma'shar | austerity | Locus: Great Introduction VII.9.1390-1423
CORR-01957 | Saturn | General significations/actions/events | Picatrix | retentive power | Locus: Book III, ch. 1
CORR-01958 | Saturn | General significations/actions/events | Picatrix | profound knowledge | Locus: Book III, ch. 1
CORR-01959 | Saturn | General significations/actions/events | Picatrix | law | Locus: Book III, ch. 1
CORR-01960 | Saturn | General significations/actions/events | Picatrix | causes and origins | Locus: Book III, ch. 1
CORR-01961 | Saturn | General significations/actions/events | Picatrix | magical words | Locus: Book III, ch. 1
CORR-01962 | Saturn | General significations/actions/events | Picatrix | occult properties | Locus: Book III, ch. 1
CORR-02424 | Saturn | General significations/actions/events | Bonatti | body/person of native | Locus: Zoller sec. 4.12.15
CORR-02425 | Saturn | General significations/actions/events | Bonatti | ancient things | Locus: Zoller sec. 4.12.15
CORR-02426 | Saturn | General significations/actions/events | Bonatti | heavy things | Locus: Zoller sec. 4.12.15
CORR-02427 | Saturn | General significations/actions/events | Bonatti | contraction and joining of fetal matter | Locus: Zoller sec. 4.12.15
CORR-02428 | Saturn | General significations/actions/events | Bonatti | inheritances from the dead | Locus: Zoller sec. 4.12.15
CORR-02429 | Saturn | General significations/actions/events | Bonatti | estates | Locus: Zoller sec. 4.12.15
CORR-02430 | Saturn | General significations/actions/events | Bonatti | long laborious journeys | Locus: Zoller sec. 4.12.15
CORR-02431 | Saturn | General significations/actions/events | Bonatti | long harsh imprisonment | Locus: Zoller sec. 4.12.15
CORR-02432 | Saturn | General significations/actions/events | Bonatti | pledges/security held in disputes | Locus: Zoller sec. 4.12.15
CORR-02433 | Saturn | General significations/actions/events | Bonatti | substance left by the dead | Locus: Zoller sec. 4.12.15
CORR-02434 | Saturn | General significations/actions/events | Bonatti | weight and slowness | Locus: Zoller sec. 4.12.15
CORR-02435 | Saturn | General significations/actions/events | Bonatti | labor | Locus: Zoller sec. 4.12.15
CORR-02436 | Saturn | General significations/actions/events | Bonatti | mental affliction | Locus: Zoller sec. 4.12.15
<a id="section-8-1-8"></a>
#### 8.1.8. Saturn - Manners/character

CORR-00067 | Saturn | Manners/character | Valens | petty | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00068 | Saturn | Manners/character | Valens | malignant | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00069 | Saturn | Manners/character | Valens | care-worn | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00070 | Saturn | Manners/character | Valens | self-depreciating | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00071 | Saturn | Manners/character | Valens | solitary | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00072 | Saturn | Manners/character | Valens | deceitful | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00073 | Saturn | Manners/character | Valens | secretive | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00074 | Saturn | Manners/character | Valens | strict | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00075 | Saturn | Manners/character | Valens | downcast | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00076 | Saturn | Manners/character | Valens | hypocritical | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00077 | Saturn | Manners/character | Valens | squalid | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00078 | Saturn | Manners/character | Valens | importunate | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00079 | Saturn | Manners/character | Valens | sad-looking | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00080 | Saturn | Manners/character | Valens | miserable | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-01291 | Saturn | Manners/character | al-Biruni | fearful | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01292 | Saturn | Manners/character | al-Biruni | timid | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01293 | Saturn | Manners/character | al-Biruni | anxious | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01294 | Saturn | Manners/character | al-Biruni | suspicious | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01295 | Saturn | Manners/character | al-Biruni | miserly | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01296 | Saturn | Manners/character | al-Biruni | malevolent plotter | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01297 | Saturn | Manners/character | al-Biruni | sullen | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01298 | Saturn | Manners/character | al-Biruni | proud | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01299 | Saturn | Manners/character | al-Biruni | melancholy | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01300 | Saturn | Manners/character | al-Biruni | truth-telling | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01301 | Saturn | Manners/character | al-Biruni | grave | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01302 | Saturn | Manners/character | al-Biruni | trusty | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01303 | Saturn | Manners/character | al-Biruni | unwilling to believe good of others | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01304 | Saturn | Manners/character | al-Biruni | engrossed in own affairs | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01305 | Saturn | Manners/character | al-Biruni | discordant | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01306 | Saturn | Manners/character | al-Biruni | ignorant or intelligent with ignorance concealed | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01604 | Saturn | Manners/character | Abu Ma'shar | clever | Locus: Great Introduction VII.9.1390-1423
CORR-01605 | Saturn | Manners/character | Abu Ma'shar | envious | Locus: Great Introduction VII.9.1390-1423
CORR-01606 | Saturn | Manners/character | Abu Ma'shar | seductive | Locus: Great Introduction VII.9.1390-1423
CORR-01607 | Saturn | Manners/character | Abu Ma'shar | bold in danger | Locus: Great Introduction VII.9.1390-1423
CORR-01608 | Saturn | Manners/character | Abu Ma'shar | hesitant | Locus: Great Introduction VII.9.1390-1423
CORR-01609 | Saturn | Manners/character | Abu Ma'shar | solitary | Locus: Great Introduction VII.9.1390-1423
CORR-01610 | Saturn | Manners/character | Abu Ma'shar | proud | Locus: Great Introduction VII.9.1390-1423
CORR-01611 | Saturn | Manners/character | Abu Ma'shar | magnanimous | Locus: Great Introduction VII.9.1390-1423
CORR-01612 | Saturn | Manners/character | Abu Ma'shar | boastful | Locus: Great Introduction VII.9.1390-1423
CORR-01613 | Saturn | Manners/character | Abu Ma'shar | angry but slow to anger | Locus: Great Introduction VII.9.1390-1423
CORR-01614 | Saturn | Manners/character | Abu Ma'shar | obstinate | Locus: Great Introduction VII.9.1390-1423
CORR-01615 | Saturn | Manners/character | Abu Ma'shar | deep-thinking | Locus: Great Introduction VII.9.1390-1423
CORR-01616 | Saturn | Manners/character | Abu Ma'shar | sparse in speech | Locus: Great Introduction VII.9.1390-1423
CORR-01617 | Saturn | Manners/character | Abu Ma'shar | secretive | Locus: Great Introduction VII.9.1390-1423
CORR-02437 | Saturn | Manners/character | Bonatti | true but rare affection | Locus: Zoller sec. 4.12.15
CORR-02438 | Saturn | Manners/character | Bonatti | extreme lasting hatred | Locus: Zoller sec. 4.12.15
CORR-02439 | Saturn | Manners/character | Bonatti | profound science when well disposed | Locus: Zoller sec. 4.12.15
CORR-02440 | Saturn | Manners/character | Bonatti | deep counsel | Locus: Zoller sec. 4.12.15
CORR-02441 | Saturn | Manners/character | Bonatti | patient when well disposed | Locus: Zoller sec. 4.12.15
CORR-02442 | Saturn | Manners/character | Bonatti | indiscreet when ill disposed | Locus: Zoller sec. 4.12.15
CORR-02443 | Saturn | Manners/character | Bonatti | sad | Locus: Zoller sec. 4.12.15
CORR-02444 | Saturn | Manners/character | Bonatti | miserable | Locus: Zoller sec. 4.12.15
CORR-02445 | Saturn | Manners/character | Bonatti | suspicious | Locus: Zoller sec. 4.12.15
CORR-02446 | Saturn | Manners/character | Bonatti | whispering/evil instigation | Locus: Zoller sec. 4.12.15
CORR-02690 | Saturn | Manners/character | Lilly | & Actions when well dignified Then he is profound in Imagination | Locus: Book I, ch. 8 - Manners
CORR-02691 | Saturn | Manners/character | Lilly | in his Acts severe | Locus: Book I, ch. 8 - Manners
CORR-02692 | Saturn | Manners/character | Lilly | in words reserved | Locus: Book I, ch. 8 - Manners
CORR-02693 | Saturn | Manners/character | Lilly | in speaking | Locus: Book I, ch. 8 - Manners
CORR-02694 | Saturn | Manners/character | Lilly | giving very spare | Locus: Book I, ch. 8 - Manners
CORR-02695 | Saturn | Manners/character | Lilly | in labour patient | Locus: Book I, ch. 8 - Manners
CORR-02696 | Saturn | Manners/character | Lilly | in arguing or disputing grave | Locus: Book I, ch. 8 - Manners
CORR-02697 | Saturn | Manners/character | Lilly | in obtaining the goods of this life studious | Locus: Book I, ch. 8 - Manners
CORR-02698 | Saturn | Manners/character | Lilly | solicitous | Locus: Book I, ch. 8 - Manners
CORR-02699 | Saturn | Manners/character | Lilly | in all manner of actions austere | Locus: Book I, ch. 8 - Manners
CORR-02700 | Saturn | Manners/character | Lilly | Then he is envious | Locus: Book I, ch. 8 - When ill
CORR-02701 | Saturn | Manners/character | Lilly | covetous | Locus: Book I, ch. 8 - When ill
CORR-02702 | Saturn | Manners/character | Lilly | jealous | Locus: Book I, ch. 8 - When ill
CORR-02703 | Saturn | Manners/character | Lilly | mistrustfull | Locus: Book I, ch. 8 - When ill
CORR-02704 | Saturn | Manners/character | Lilly | timorus | Locus: Book I, ch. 8 - When ill
CORR-02705 | Saturn | Manners/character | Lilly | sordid | Locus: Book I, ch. 8 - When ill
CORR-02706 | Saturn | Manners/character | Lilly | outwardly dissembling | Locus: Book I, ch. 8 - When ill
CORR-02707 | Saturn | Manners/character | Lilly | sluggish | Locus: Book I, ch. 8 - When ill
CORR-02708 | Saturn | Manners/character | Lilly | suspicious | Locus: Book I, ch. 8 - When ill
CORR-02709 | Saturn | Manners/character | Lilly | stubborn | Locus: Book I, ch. 8 - When ill
CORR-02710 | Saturn | Manners/character | Lilly | a contemner of women | Locus: Book I, ch. 8 - When ill
CORR-02711 | Saturn | Manners/character | Lilly | a close lyar | Locus: Book I, ch. 8 - When ill
CORR-02712 | Saturn | Manners/character | Lilly | malicious | Locus: Book I, ch. 8 - When ill
CORR-02713 | Saturn | Manners/character | Lilly | murmuring | Locus: Book I, ch. 8 - When ill
CORR-02714 | Saturn | Manners/character | Lilly | never contented | Locus: Book I, ch. 8 - When ill
CORR-02715 | Saturn | Manners/character | Lilly | ever repining | Locus: Book I, ch. 8 - When ill
<a id="section-8-1-9"></a>
#### 8.1.9. Saturn - People/social classes

CORR-00082 | Saturn | People/social classes | Valens | serfs | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00083 | Saturn | People/social classes | Valens | farmers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00084 | Saturn | People/social classes | Valens | renters of property | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00085 | Saturn | People/social classes | Valens | tax farmers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00086 | Saturn | People/social classes | Valens | persons exercising violence | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00087 | Saturn | People/social classes | Valens | supervisors | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00088 | Saturn | People/social classes | Valens | estate/property managers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-01407 | Saturn | People/social classes | al-Biruni | estate owners | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01408 | Saturn | People/social classes | al-Biruni | royal intendants | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01409 | Saturn | People/social classes | al-Biruni | religious persons of various sects | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01410 | Saturn | People/social classes | al-Biruni | devotees | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01411 | Saturn | People/social classes | al-Biruni | wicked people | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01412 | Saturn | People/social classes | al-Biruni | bores | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01413 | Saturn | People/social classes | al-Biruni | overworked persons | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01414 | Saturn | People/social classes | al-Biruni | eunuchs | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01415 | Saturn | People/social classes | al-Biruni | thieves | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01416 | Saturn | People/social classes | al-Biruni | dying persons | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01417 | Saturn | People/social classes | al-Biruni | magicians | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01418 | Saturn | People/social classes | al-Biruni | demons/ghouls in historical taxonomy | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01618 | Saturn | People/social classes | Abu Ma'shar | peasants | Locus: Great Introduction VII.9.1390-1423
CORR-01619 | Saturn | People/social classes | Abu Ma'shar | village people | Locus: Great Introduction VII.9.1390-1423
CORR-01620 | Saturn | People/social classes | Abu Ma'shar | poor people | Locus: Great Introduction VII.9.1390-1423
CORR-01621 | Saturn | People/social classes | Abu Ma'shar | kingdom managers | Locus: Great Introduction VII.9.1390-1423
CORR-01622 | Saturn | People/social classes | Abu Ma'shar | warriors | Locus: Great Introduction VII.9.1390-1423
CORR-01623 | Saturn | People/social classes | Abu Ma'shar | old men | Locus: Great Introduction VII.9.1390-1423
CORR-01624 | Saturn | People/social classes | Abu Ma'shar | weighty men | Locus: Great Introduction VII.9.1390-1423
CORR-01625 | Saturn | People/social classes | Abu Ma'shar | grandfathers | Locus: Great Introduction VII.9.1390-1423
CORR-01626 | Saturn | People/social classes | Abu Ma'shar | fathers | Locus: Great Introduction VII.9.1390-1423
CORR-01627 | Saturn | People/social classes | Abu Ma'shar | brothers | Locus: Great Introduction VII.9.1390-1423
CORR-01628 | Saturn | People/social classes | Abu Ma'shar | seniors | Locus: Great Introduction VII.9.1390-1423
CORR-01629 | Saturn | People/social classes | Abu Ma'shar | slaves | Locus: Great Introduction VII.9.1390-1423
CORR-01630 | Saturn | People/social classes | Abu Ma'shar | mule drivers | Locus: Great Introduction VII.9.1390-1423
CORR-01631 | Saturn | People/social classes | Abu Ma'shar | blamed men | Locus: Great Introduction VII.9.1390-1423
CORR-01632 | Saturn | People/social classes | Abu Ma'shar | robbers | Locus: Great Introduction VII.9.1390-1423
CORR-01633 | Saturn | People/social classes | Abu Ma'shar | grave robbers | Locus: Great Introduction VII.9.1390-1423
CORR-01634 | Saturn | People/social classes | Abu Ma'shar | leather workers | Locus: Great Introduction VII.9.1390-1423
CORR-01635 | Saturn | People/social classes | Abu Ma'shar | magicians | Locus: Great Introduction VII.9.1390-1423
CORR-01636 | Saturn | People/social classes | Abu Ma'shar | makers of discord | Locus: Great Introduction VII.9.1390-1423
CORR-01637 | Saturn | People/social classes | Abu Ma'shar | low-class persons | Locus: Great Introduction VII.9.1390-1423
CORR-01638 | Saturn | People/social classes | Abu Ma'shar | eunuchs | Locus: Great Introduction VII.9.1390-1423
CORR-01639 | Saturn | People/social classes | Abu Ma'shar | ascetics | Locus: Great Introduction VII.9.1390-1423
CORR-02476 | Saturn | People/social classes | Bonatti | slaves | Locus: Zoller sec. 4.12.15
CORR-02477 | Saturn | People/social classes | Bonatti | eunuchs | Locus: Zoller sec. 4.12.15
CORR-02478 | Saturn | People/social classes | Bonatti | vile/low-status persons | Locus: Zoller sec. 4.12.15
CORR-02479 | Saturn | People/social classes | Bonatti | sailors | Locus: Zoller sec. 4.12.15
CORR-02770 | Saturn | People/social classes | Lilly | of Men In general he signifies Husbandmen | Locus: Book I, ch. 8 - Quality
CORR-02771 | Saturn | People/social classes | Lilly | Clowns | Locus: Book I, ch. 8 - Quality
CORR-02772 | Saturn | People/social classes | Lilly | Beggars | Locus: Book I, ch. 8 - Quality
CORR-02773 | Saturn | People/social classes | Lilly | Day-labourers | Locus: Book I, ch. 8 - Quality
CORR-02774 | Saturn | People/social classes | Lilly | Old-men | Locus: Book I, ch. 8 - Quality
CORR-02775 | Saturn | People/social classes | Lilly | Fathers | Locus: Book I, ch. 8 - Quality
CORR-02776 | Saturn | People/social classes | Lilly | Grand-fathers | Locus: Book I, ch. 8 - Quality
CORR-02777 | Saturn | People/social classes | Lilly | Monks | Locus: Book I, ch. 8 - Quality
CORR-02778 | Saturn | People/social classes | Lilly | Jesuits | Locus: Book I, ch. 8 - Quality
CORR-02779 | Saturn | People/social classes | Lilly | Sectarists. profession Curriers | Locus: Book I, ch. 8 - Quality
CORR-02780 | Saturn | People/social classes | Lilly | Night-farmers | Locus: Book I, ch. 8 - Quality
CORR-02781 | Saturn | People/social classes | Lilly | Miners under ground | Locus: Book I, ch. 8 - Quality
CORR-02782 | Saturn | People/social classes | Lilly | Tinners | Locus: Book I, ch. 8 - Quality
CORR-02783 | Saturn | People/social classes | Lilly | Potters | Locus: Book I, ch. 8 - Quality
CORR-02784 | Saturn | People/social classes | Lilly | Broom-men | Locus: Book I, ch. 8 - Quality
CORR-02785 | Saturn | People/social classes | Lilly | Plummers | Locus: Book I, ch. 8 - Quality
CORR-02786 | Saturn | People/social classes | Lilly | Brick-makers | Locus: Book I, ch. 8 - Quality
CORR-02787 | Saturn | People/social classes | Lilly | Malsters | Locus: Book I, ch. 8 - Quality
CORR-02788 | Saturn | People/social classes | Lilly | chimney-sweepers | Locus: Book I, ch. 8 - Quality
CORR-02789 | Saturn | People/social classes | Lilly | Sextons of Churches | Locus: Book I, ch. 8 - Quality
CORR-02790 | Saturn | People/social classes | Lilly | Bearers of dead corps | Locus: Book I, ch. 8 - Quality
CORR-02791 | Saturn | People/social classes | Lilly | Scavengers | Locus: Book I, ch. 8 - Quality
CORR-02792 | Saturn | People/social classes | Lilly | Hostlers | Locus: Book I, ch. 8 - Quality
CORR-02793 | Saturn | People/social classes | Lilly | Colliers | Locus: Book I, ch. 8 - Quality
CORR-02794 | Saturn | People/social classes | Lilly | Carters | Locus: Book I, ch. 8 - Quality
CORR-02795 | Saturn | People/social classes | Lilly | Gardiners | Locus: Book I, ch. 8 - Quality
CORR-02796 | Saturn | People/social classes | Lilly | Ditchers | Locus: Book I, ch. 8 - Quality
CORR-02797 | Saturn | People/social classes | Lilly | Chandlers | Locus: Book I, ch. 8 - Quality
CORR-02798 | Saturn | People/social classes | Lilly | Diers of Black cloth | Locus: Book I, ch. 8 - Quality
CORR-02799 | Saturn | People/social classes | Lilly | an Herdsman | Locus: Book I, ch. 8 - Quality
CORR-02800 | Saturn | People/social classes | Lilly | Shepheard or Cow-keeper | Locus: Book I, ch. 8 - Quality
CORR-04185 | Saturn | People/social classes | Ramesey | in general | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04186 | Saturn | People/social classes | Ramesey | he signifyeth fathers | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04187 | Saturn | People/social classes | Ramesey | grand-fathers | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04188 | Saturn | People/social classes | Ramesey | old men | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04189 | Saturn | People/social classes | Ramesey | day-labourers | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04190 | Saturn | People/social classes | Ramesey | Beggers | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04191 | Saturn | People/social classes | Ramesey | Clowns | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04192 | Saturn | People/social classes | Ramesey | Husbandmen | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04193 | Saturn | People/social classes | Ramesey | Monks | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04194 | Saturn | People/social classes | Ramesey | Jesuits | Locus: An Introduction to the Judgment of the Stars, ch. 1
<a id="section-8-1-10"></a>
#### 8.1.10. Saturn - Family/relations

CORR-00114 | Saturn | Family/relations | Valens | bachelors | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00115 | Saturn | Family/relations | Valens | widows | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00116 | Saturn | Family/relations | Valens | childlessness | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-01201 | Saturn | Family/relations | al-Biruni | fathers | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01202 | Saturn | Family/relations | al-Biruni | grandfathers | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01203 | Saturn | Family/relations | al-Biruni | older brothers | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01204 | Saturn | Family/relations | al-Biruni | slaves | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-02421 | Saturn | Family/relations | Bonatti | fathers and ancestors by accidental signification | Locus: Zoller sec. 4.12.15
CORR-02422 | Saturn | Family/relations | Bonatti | older brothers | Locus: Zoller sec. 4.12.15
CORR-02423 | Saturn | Family/relations | Bonatti | grandparents | Locus: Zoller sec. 4.12.15
<a id="section-8-1-11"></a>
#### 8.1.11. Saturn - Occupations/crafts

CORR-00089 | Saturn | Occupations/crafts | Valens | nautical work | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00090 | Saturn | Occupations/crafts | Valens | waterside trades | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00091 | Saturn | Occupations/crafts | Valens | agriculture | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00092 | Saturn | Occupations/crafts | Valens | property rental | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00093 | Saturn | Occupations/crafts | Valens | tax farming | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00094 | Saturn | Occupations/crafts | Valens | estate supervision | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-01640 | Saturn | Occupations/crafts | Abu Ma'shar | agriculture | Locus: Great Introduction VII.9.1390-1423
CORR-01641 | Saturn | Occupations/crafts | Abu Ma'shar | land settlement | Locus: Great Introduction VII.9.1390-1423
CORR-01642 | Saturn | Occupations/crafts | Abu Ma'shar | building | Locus: Great Introduction VII.9.1390-1423
CORR-01643 | Saturn | Occupations/crafts | Abu Ma'shar | water | Locus: Great Introduction VII.9.1390-1423
CORR-01644 | Saturn | Occupations/crafts | Abu Ma'shar | river works | Locus: Great Introduction VII.9.1390-1423
CORR-01645 | Saturn | Occupations/crafts | Abu Ma'shar | land measurement | Locus: Great Introduction VII.9.1390-1423
CORR-01646 | Saturn | Occupations/crafts | Abu Ma'shar | land division | Locus: Great Introduction VII.9.1390-1423
CORR-01647 | Saturn | Occupations/crafts | Abu Ma'shar | manual crafts | Locus: Great Introduction VII.9.1390-1423
CORR-01648 | Saturn | Occupations/crafts | Abu Ma'shar | leather work | Locus: Great Introduction VII.9.1390-1423
CORR-01649 | Saturn | Occupations/crafts | Abu Ma'shar | grave digging | Locus: Great Introduction VII.9.1390-1423
CORR-01970 | Saturn | Occupations/crafts | Picatrix | agriculture | Locus: Book III, ch. 1
CORR-01971 | Saturn | Occupations/crafts | Picatrix | plowing | Locus: Book III, ch. 1
CORR-01972 | Saturn | Occupations/crafts | Picatrix | digging | Locus: Book III, ch. 1
CORR-01973 | Saturn | Occupations/crafts | Picatrix | mining/mineral extraction | Locus: Book III, ch. 1
CORR-01974 | Saturn | Occupations/crafts | Picatrix | building | Locus: Book III, ch. 1
CORR-02447 | Saturn | Occupations/crafts | Bonatti | ancient and laborious work | Locus: Zoller sec. 4.12.15
CORR-02448 | Saturn | Occupations/crafts | Bonatti | heavy/precious work | Locus: Zoller sec. 4.12.15
CORR-02449 | Saturn | Occupations/crafts | Bonatti | aquatic professions | Locus: Zoller sec. 4.12.15
CORR-02450 | Saturn | Occupations/crafts | Bonatti | mills | Locus: Zoller sec. 4.12.15
CORR-02451 | Saturn | Occupations/crafts | Bonatti | bridges | Locus: Zoller sec. 4.12.15
CORR-02452 | Saturn | Occupations/crafts | Bonatti | ships | Locus: Zoller sec. 4.12.15
CORR-02453 | Saturn | Occupations/crafts | Bonatti | water products | Locus: Zoller sec. 4.12.15
CORR-02454 | Saturn | Occupations/crafts | Bonatti | agriculture | Locus: Zoller sec. 4.12.15
CORR-02455 | Saturn | Occupations/crafts | Bonatti | fields | Locus: Zoller sec. 4.12.15
CORR-02456 | Saturn | Occupations/crafts | Bonatti | tree plantations | Locus: Zoller sec. 4.12.15
CORR-02457 | Saturn | Occupations/crafts | Bonatti | building houses | Locus: Zoller sec. 4.12.15
CORR-02458 | Saturn | Occupations/crafts | Bonatti | religious-house building | Locus: Zoller sec. 4.12.15
CORR-02459 | Saturn | Occupations/crafts | Bonatti | excavation | Locus: Zoller sec. 4.12.15
CORR-02460 | Saturn | Occupations/crafts | Bonatti | carrying stone/cement | Locus: Zoller sec. 4.12.15
CORR-02461 | Saturn | Occupations/crafts | Bonatti | underground wall work | Locus: Zoller sec. 4.12.15
CORR-02462 | Saturn | Occupations/crafts | Bonatti | brick making | Locus: Zoller sec. 4.12.15
CORR-02463 | Saturn | Occupations/crafts | Bonatti | sailing/navigation | Locus: Zoller sec. 4.12.15
CORR-02464 | Saturn | Occupations/crafts | Bonatti | skin/leather work | Locus: Zoller sec. 4.12.15
<a id="section-8-1-12"></a>
#### 8.1.12. Saturn - Religion/spiritual

CORR-01545 | Saturn | Religion/spiritual | al-Biruni | Jews | Locus: Zoller sec. 4.12.14 presenting al-Biruni
CORR-01546 | Saturn | Religion/spiritual | al-Biruni | black clothing | Locus: Zoller sec. 4.12.14 presenting al-Biruni
CORR-01650 | Saturn | Religion/spiritual | Abu Ma'shar | ascetics of religions | Locus: Great Introduction VII.9.1390-1423
CORR-01651 | Saturn | Religion/spiritual | Abu Ma'shar | magicians | Locus: Great Introduction VII.9.1390-1423
CORR-01968 | Saturn | Religion/spiritual | Picatrix | Judaism | Locus: Book III, ch. 1
CORR-04134 | Saturn | Religion/spiritual | Ramesey | angel Cassiel | Locus: Introduction to Judgment, planetary chapter for Saturn
<a id="section-8-1-13"></a>
#### 8.1.13. Saturn - Language

CORR-01963 | Saturn | Language | Picatrix | Hebrew | Locus: Book III, ch. 1
CORR-01964 | Saturn | Language | Picatrix | Chaldean | Locus: Book III, ch. 1
<a id="section-8-1-14"></a>
#### 8.1.14. Saturn - Body/sense/organ

CORR-00098 | Saturn | Body/sense/organ | Valens | legs | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00099 | Saturn | Body/sense/organ | Valens | knees | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00100 | Saturn | Body/sense/organ | Valens | tendons | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00101 | Saturn | Body/sense/organ | Valens | lymph | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00102 | Saturn | Body/sense/organ | Valens | phlegm | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00103 | Saturn | Body/sense/organ | Valens | bladder | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00104 | Saturn | Body/sense/organ | Valens | kidneys | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00105 | Saturn | Body/sense/organ | Valens | internal/hidden organs | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00499 | Saturn | Body/sense/organ | Ptolemy | right ear | Locus: Book III, ch. 12
CORR-00500 | Saturn | Body/sense/organ | Ptolemy | spleen | Locus: Book III, ch. 12
CORR-00501 | Saturn | Body/sense/organ | Ptolemy | bladder | Locus: Book III, ch. 12
CORR-00502 | Saturn | Body/sense/organ | Ptolemy | bones | Locus: Book III, ch. 12
CORR-00503 | Saturn | Body/sense/organ | Ptolemy | phlegmatic/cold bodily principle | Locus: Book III, ch. 12
CORR-01062 | Saturn | Body/sense/organ | al-Biruni | hair | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01063 | Saturn | Body/sense/organ | al-Biruni | nails | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01064 | Saturn | Body/sense/organ | al-Biruni | skin | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01065 | Saturn | Body/sense/organ | al-Biruni | feathers | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01066 | Saturn | Body/sense/organ | al-Biruni | wool | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01067 | Saturn | Body/sense/organ | al-Biruni | bones | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01068 | Saturn | Body/sense/organ | al-Biruni | marrow | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01069 | Saturn | Body/sense/organ | al-Biruni | horn | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01070 | Saturn | Body/sense/organ | al-Biruni | spleen | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01147 | Saturn | Body/sense/organ | al-Biruni | right ear | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01148 | Saturn | Body/sense/organ | al-Biruni | hearing | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01149 | Saturn | Body/sense/organ | al-Biruni | buttocks | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01150 | Saturn | Body/sense/organ | al-Biruni | anus/bowels | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01151 | Saturn | Body/sense/organ | al-Biruni | penis | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01152 | Saturn | Body/sense/organ | al-Biruni | back | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01153 | Saturn | Body/sense/organ | al-Biruni | knees | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01965 | Saturn | Body/sense/organ | Picatrix | right ear | Locus: Book III, ch. 1
CORR-01966 | Saturn | Body/sense/organ | Picatrix | spleen | Locus: Book III, ch. 1
CORR-04059 | Saturn | Body/sense/organ | Lilly | spleen | Locus: Book I, planetary chapter for Saturn
CORR-04128 | Saturn | Body/sense/organ | Ramesey | spleen | Locus: Introduction to Judgment, planetary chapter for Saturn
<a id="section-8-1-15"></a>
#### 8.1.15. Saturn - Bodily substance/humor

CORR-01059 | Saturn | Bodily substance/humor | al-Biruni | earth | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01060 | Saturn | Bodily substance/humor | al-Biruni | black bile | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01061 | Saturn | Bodily substance/humor | al-Biruni | occasional crude phlegm | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01967 | Saturn | Bodily substance/humor | Picatrix | melancholy | Locus: Book III, ch. 1
CORR-04058 | Saturn | Bodily substance/humor | Lilly | melancholy | Locus: Book I, planetary chapter for Saturn
CORR-04127 | Saturn | Bodily substance/humor | Ramesey | melancholy | Locus: Introduction to Judgment, planetary chapter for Saturn
<a id="section-8-1-16"></a>
#### 8.1.16. Saturn - Disease/affliction

CORR-00106 | Saturn | Disease/affliction | Valens | injuries from cold and moisture | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00107 | Saturn | Disease/affliction | Valens | dropsy | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00108 | Saturn | Disease/affliction | Valens | neuralgia | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00109 | Saturn | Disease/affliction | Valens | gout | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00110 | Saturn | Disease/affliction | Valens | cough | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00111 | Saturn | Disease/affliction | Valens | dysentery | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00112 | Saturn | Disease/affliction | Valens | hernia | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00113 | Saturn | Disease/affliction | Valens | spasms | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-01401 | Saturn | Disease/affliction | al-Biruni | sickness | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01402 | Saturn | Disease/affliction | al-Biruni | affliction | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01403 | Saturn | Disease/affliction | al-Biruni | poverty | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01404 | Saturn | Disease/affliction | al-Biruni | death | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01405 | Saturn | Disease/affliction | al-Biruni | internal-organ disease | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01406 | Saturn | Disease/affliction | al-Biruni | gout | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-02466 | Saturn | Disease/affliction | Bonatti | epilepsy/falling sickness | Locus: Zoller sec. 4.12.15
CORR-02467 | Saturn | Disease/affliction | Bonatti | phlegmatic illness | Locus: Zoller sec. 4.12.15
CORR-02468 | Saturn | Disease/affliction | Bonatti | melancholic illness | Locus: Zoller sec. 4.12.15
CORR-02469 | Saturn | Disease/affliction | Bonatti | hardened/chronic/earthy illnesses | Locus: Zoller sec. 4.12.15
CORR-02470 | Saturn | Disease/affliction | Bonatti | incurable illness | Locus: Zoller sec. 4.12.15
CORR-02471 | Saturn | Disease/affliction | Bonatti | leprosy | Locus: Zoller sec. 4.12.15
CORR-02472 | Saturn | Disease/affliction | Bonatti | white skin disorders in historical terminology | Locus: Zoller sec. 4.12.15
CORR-02473 | Saturn | Disease/affliction | Bonatti | nightmares/morphea in the text | Locus: Zoller sec. 4.12.15
CORR-02474 | Saturn | Disease/affliction | Bonatti | deep hard ulcers | Locus: Zoller sec. 4.12.15
CORR-02475 | Saturn | Disease/affliction | Bonatti | nerve disorders | Locus: Zoller sec. 4.12.15
CORR-02801 | Saturn | Disease/affliction | Lilly | All Impediments in the right Ears | Locus: Book I, ch. 8 - Sicknesses
CORR-02802 | Saturn | Disease/affliction | Lilly | Teeth | Locus: Book I, ch. 8 - Sicknesses
CORR-02803 | Saturn | Disease/affliction | Lilly | all quartan Agues proceeding of cold | Locus: Book I, ch. 8 - Sicknesses
CORR-02804 | Saturn | Disease/affliction | Lilly | dry | Locus: Book I, ch. 8 - Sicknesses
CORR-02805 | Saturn | Disease/affliction | Lilly | melancholly Distempers | Locus: Book I, ch. 8 - Sicknesses
CORR-02806 | Saturn | Disease/affliction | Lilly | Leprocies | Locus: Book I, ch. 8 - Sicknesses
CORR-02807 | Saturn | Disease/affliction | Lilly | Rheumes | Locus: Book I, ch. 8 - Sicknesses
CORR-02808 | Saturn | Disease/affliction | Lilly | Consumptions | Locus: Book I, ch. 8 - Sicknesses
CORR-02809 | Saturn | Disease/affliction | Lilly | black Jaundies | Locus: Book I, ch. 8 - Sicknesses
CORR-02810 | Saturn | Disease/affliction | Lilly | Palsies | Locus: Book I, ch. 8 - Sicknesses
CORR-02811 | Saturn | Disease/affliction | Lilly | Tremblings | Locus: Book I, ch. 8 - Sicknesses
CORR-02812 | Saturn | Disease/affliction | Lilly | vain Feares | Locus: Book I, ch. 8 - Sicknesses
CORR-02813 | Saturn | Disease/affliction | Lilly | Fantasies | Locus: Book I, ch. 8 - Sicknesses
CORR-02814 | Saturn | Disease/affliction | Lilly | Dropsie | Locus: Book I, ch. 8 - Sicknesses
CORR-02815 | Saturn | Disease/affliction | Lilly | the Hand | Locus: Book I, ch. 8 - Sicknesses
CORR-02816 | Saturn | Disease/affliction | Lilly | foot-gout | Locus: Book I, ch. 8 - Sicknesses
CORR-02817 | Saturn | Disease/affliction | Lilly | Apoplexies | Locus: Book I, ch. 8 - Sicknesses
CORR-02818 | Saturn | Disease/affliction | Lilly | Dog-hunger | Locus: Book I, ch. 8 - Sicknesses
CORR-02819 | Saturn | Disease/affliction | Lilly | too much flux of the Hemoroids | Locus: Book I, ch. 8 - Sicknesses
CORR-02820 | Saturn | Disease/affliction | Lilly | Ruptures if in Scorpio or Leo | Locus: Book I, ch. 8 - Sicknesses
CORR-02821 | Saturn | Disease/affliction | Lilly | in any ill aspect with Venus. Savours Sower | Locus: Book I, ch. 8 - Sicknesses
CORR-02822 | Saturn | Disease/affliction | Lilly | Bitter | Locus: Book I, ch. 8 - Sicknesses
CORR-02823 | Saturn | Disease/affliction | Lilly | Sharp | Locus: Book I, ch. 8 - Sicknesses
CORR-02824 | Saturn | Disease/affliction | Lilly | in mans body he principally ruleth the Spleen. Hearbs He governeth Beirsfoot | Locus: Book I, ch. 8 - Sicknesses
CORR-02825 | Saturn | Disease/affliction | Lilly | Starwort | Locus: Book I, ch. 8 - Sicknesses
CORR-02826 | Saturn | Disease/affliction | Lilly | Woolf-bane | Locus: Book I, ch. 8 - Sicknesses
CORR-02827 | Saturn | Disease/affliction | Lilly | Hemlock | Locus: Book I, ch. 8 - Sicknesses
CORR-02828 | Saturn | Disease/affliction | Lilly | Ferne | Locus: Book I, ch. 8 - Sicknesses
CORR-02829 | Saturn | Disease/affliction | Lilly | Hellebor the white | Locus: Book I, ch. 8 - Sicknesses
CORR-02830 | Saturn | Disease/affliction | Lilly | black | Locus: Book I, ch. 8 - Sicknesses
CORR-02831 | Saturn | Disease/affliction | Lilly | Henbane | Locus: Book I, ch. 8 - Sicknesses
CORR-02832 | Saturn | Disease/affliction | Lilly | Ceterach or Finger-ferne | Locus: Book I, ch. 8 - Sicknesses
CORR-02833 | Saturn | Disease/affliction | Lilly | Clotbur or Burdock | Locus: Book I, ch. 8 - Sicknesses
CORR-02834 | Saturn | Disease/affliction | Lilly | Parsnip | Locus: Book I, ch. 8 - Sicknesses
CORR-02835 | Saturn | Disease/affliction | Lilly | Dragon | Locus: Book I, ch. 8 - Sicknesses
CORR-02836 | Saturn | Disease/affliction | Lilly | Pulse | Locus: Book I, ch. 8 - Sicknesses
CORR-02837 | Saturn | Disease/affliction | Lilly | Vervine | Locus: Book I, ch. 8 - Sicknesses
CORR-02838 | Saturn | Disease/affliction | Lilly | Mandrake | Locus: Book I, ch. 8 - Sicknesses
CORR-02839 | Saturn | Disease/affliction | Lilly | Poppy | Locus: Book I, ch. 8 - Sicknesses
CORR-02840 | Saturn | Disease/affliction | Lilly | Mosse | Locus: Book I, ch. 8 - Sicknesses
CORR-02841 | Saturn | Disease/affliction | Lilly | Nightshade | Locus: Book I, ch. 8 - Sicknesses
CORR-02842 | Saturn | Disease/affliction | Lilly | Bythwind | Locus: Book I, ch. 8 - Sicknesses
CORR-02843 | Saturn | Disease/affliction | Lilly | Angelica | Locus: Book I, ch. 8 - Sicknesses
CORR-02844 | Saturn | Disease/affliction | Lilly | Sage | Locus: Book I, ch. 8 - Sicknesses
CORR-02845 | Saturn | Disease/affliction | Lilly | Box | Locus: Book I, ch. 8 - Sicknesses
CORR-02846 | Saturn | Disease/affliction | Lilly | Tutfan | Locus: Book I, ch. 8 - Sicknesses
CORR-02847 | Saturn | Disease/affliction | Lilly | Orage or golden Hearb | Locus: Book I, ch. 8 - Sicknesses
CORR-02848 | Saturn | Disease/affliction | Lilly | Spinach | Locus: Book I, ch. 8 - Sicknesses
CORR-02849 | Saturn | Disease/affliction | Lilly | Shepheards Purse | Locus: Book I, ch. 8 - Sicknesses
CORR-02850 | Saturn | Disease/affliction | Lilly | Cummin | Locus: Book I, ch. 8 - Sicknesses
CORR-02851 | Saturn | Disease/affliction | Lilly | Horitaile | Locus: Book I, ch. 8 - Sicknesses
CORR-02852 | Saturn | Disease/affliction | Lilly | Fumitory. plants | Locus: Book I, ch. 8 - Sicknesses
CORR-02853 | Saturn | Disease/affliction | Lilly | trees Tamarisk | Locus: Book I, ch. 8 - Sicknesses
CORR-02854 | Saturn | Disease/affliction | Lilly | Savine | Locus: Book I, ch. 8 - Sicknesses
CORR-02855 | Saturn | Disease/affliction | Lilly | Sene | Locus: Book I, ch. 8 - Sicknesses
CORR-02856 | Saturn | Disease/affliction | Lilly | Capers | Locus: Book I, ch. 8 - Sicknesses
CORR-02857 | Saturn | Disease/affliction | Lilly | Rue or Hearbgrice | Locus: Book I, ch. 8 - Sicknesses
CORR-02858 | Saturn | Disease/affliction | Lilly | Polipody | Locus: Book I, ch. 8 - Sicknesses
CORR-02859 | Saturn | Disease/affliction | Lilly | Willow or Sallow tree | Locus: Book I, ch. 8 - Sicknesses
CORR-02860 | Saturn | Disease/affliction | Lilly | Yew-tree | Locus: Book I, ch. 8 - Sicknesses
CORR-02861 | Saturn | Disease/affliction | Lilly | Cypress tree | Locus: Book I, ch. 8 - Sicknesses
CORR-02862 | Saturn | Disease/affliction | Lilly | Hemp | Locus: Book I, ch. 8 - Sicknesses
CORR-02863 | Saturn | Disease/affliction | Lilly | Pine-tree. Beasts | Locus: Book I, ch. 8 - Sicknesses
CORR-02864 | Saturn | Disease/affliction | Lilly | etc. The Asse | Locus: Book I, ch. 8 - Sicknesses
CORR-02865 | Saturn | Disease/affliction | Lilly | Cat Hare | Locus: Book I, ch. 8 - Sicknesses
CORR-02866 | Saturn | Disease/affliction | Lilly | Mouse | Locus: Book I, ch. 8 - Sicknesses
CORR-02867 | Saturn | Disease/affliction | Lilly | mole | Locus: Book I, ch. 8 - Sicknesses
CORR-02868 | Saturn | Disease/affliction | Lilly | Elephant | Locus: Book I, ch. 8 - Sicknesses
CORR-02869 | Saturn | Disease/affliction | Lilly | Beare | Locus: Book I, ch. 8 - Sicknesses
CORR-02870 | Saturn | Disease/affliction | Lilly | Dog | Locus: Book I, ch. 8 - Sicknesses
CORR-02871 | Saturn | Disease/affliction | Lilly | Wolf | Locus: Book I, ch. 8 - Sicknesses
CORR-02872 | Saturn | Disease/affliction | Lilly | Bastlisk | Locus: Book I, ch. 8 - Sicknesses
CORR-02873 | Saturn | Disease/affliction | Lilly | Crocodile | Locus: Book I, ch. 8 - Sicknesses
CORR-02874 | Saturn | Disease/affliction | Lilly | Scoprion | Locus: Book I, ch. 8 - Sicknesses
CORR-02875 | Saturn | Disease/affliction | Lilly | Toad | Locus: Book I, ch. 8 - Sicknesses
CORR-02876 | Saturn | Disease/affliction | Lilly | Serpent | Locus: Book I, ch. 8 - Sicknesses
CORR-02877 | Saturn | Disease/affliction | Lilly | Adder | Locus: Book I, ch. 8 - Sicknesses
CORR-02878 | Saturn | Disease/affliction | Lilly | Hog | Locus: Book I, ch. 8 - Sicknesses
CORR-02879 | Saturn | Disease/affliction | Lilly | all manner of creeping Creatures breeding of putrification | Locus: Book I, ch. 8 - Sicknesses
CORR-02880 | Saturn | Disease/affliction | Lilly | either in the earth | Locus: Book I, ch. 8 - Sicknesses
CORR-02881 | Saturn | Disease/affliction | Lilly | water or Ruines of houses. Fishes | Locus: Book I, ch. 8 - Sicknesses
CORR-02882 | Saturn | Disease/affliction | Lilly | Birds | Locus: Book I, ch. 8 - Sicknesses
CORR-02883 | Saturn | Disease/affliction | Lilly | etc. The Eele | Locus: Book I, ch. 8 - Sicknesses
CORR-02884 | Saturn | Disease/affliction | Lilly | Tortoise | Locus: Book I, ch. 8 - Sicknesses
CORR-02885 | Saturn | Disease/affliction | Lilly | Shel-fishes. The Bat or Blude-black | Locus: Book I, ch. 8 - Sicknesses
CORR-02886 | Saturn | Disease/affliction | Lilly | Crow | Locus: Book I, ch. 8 - Sicknesses
CORR-02887 | Saturn | Disease/affliction | Lilly | Lapwing | Locus: Book I, ch. 8 - Sicknesses
CORR-02888 | Saturn | Disease/affliction | Lilly | Owle | Locus: Book I, ch. 8 - Sicknesses
CORR-02889 | Saturn | Disease/affliction | Lilly | Gnat | Locus: Book I, ch. 8 - Sicknesses
CORR-02890 | Saturn | Disease/affliction | Lilly | Crane | Locus: Book I, ch. 8 - Sicknesses
CORR-02891 | Saturn | Disease/affliction | Lilly | Peacock | Locus: Book I, ch. 8 - Sicknesses
CORR-02892 | Saturn | Disease/affliction | Lilly | Grashopper | Locus: Book I, ch. 8 - Sicknesses
CORR-02893 | Saturn | Disease/affliction | Lilly | Thrush | Locus: Book I, ch. 8 - Sicknesses
CORR-02894 | Saturn | Disease/affliction | Lilly | Blackbird | Locus: Book I, ch. 8 - Sicknesses
CORR-02895 | Saturn | Disease/affliction | Lilly | Ostritch | Locus: Book I, ch. 8 - Sicknesses
CORR-02896 | Saturn | Disease/affliction | Lilly | Cuckoo | Locus: Book I, ch. 8 - Sicknesses
CORR-04237 | Saturn | Disease/affliction | Ramesey | the Gout | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04238 | Saturn | Disease/affliction | Ramesey | Scab | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04239 | Saturn | Disease/affliction | Ramesey | Palsie | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04240 | Saturn | Disease/affliction | Ramesey | Consumptions | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04241 | Saturn | Disease/affliction | Ramesey | Black-jaundies | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04242 | Saturn | Disease/affliction | Ramesey | Quartan Agues | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04243 | Saturn | Disease/affliction | Ramesey | the Iliack-passion | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04244 | Saturn | Disease/affliction | Ramesey | Dropsie | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04245 | Saturn | Disease/affliction | Ramesey | Chin-cough | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04246 | Saturn | Disease/affliction | Ramesey | Catarrs | Locus: An Introduction to the Judgment of the Stars, ch. 1
<a id="section-8-1-17"></a>
#### 8.1.17. Saturn - Age/life stage

CORR-00572 | Saturn | Age/life stage | Ptolemy | old age, remainder of life | Locus: Book IV, ch. 10
CORR-01154 | Saturn | Age/life stage | al-Biruni | old age | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-04063 | Saturn | Age/life stage | Lilly | decrepit old age | Locus: Book I, planetary chapter for Saturn
CORR-04133 | Saturn | Age/life stage | Ramesey | old age | Locus: Introduction to Judgment, planetary chapter for Saturn
<a id="section-8-1-18"></a>
#### 8.1.18. Saturn - Physiognomy

CORR-01205 | Saturn | Physiognomy | al-Biruni | ugly | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01206 | Saturn | Physiognomy | al-Biruni | tall | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01207 | Saturn | Physiognomy | al-Biruni | wizened | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01208 | Saturn | Physiognomy | al-Biruni | sour face | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01209 | Saturn | Physiognomy | al-Biruni | large head | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01210 | Saturn | Physiognomy | al-Biruni | joined eyebrows | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01211 | Saturn | Physiognomy | al-Biruni | small eyes | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01212 | Saturn | Physiognomy | al-Biruni | wide mouth | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01213 | Saturn | Physiognomy | al-Biruni | thick lips | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01214 | Saturn | Physiognomy | al-Biruni | downcast look | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01215 | Saturn | Physiognomy | al-Biruni | abundant black hair | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01216 | Saturn | Physiognomy | al-Biruni | short neck | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01217 | Saturn | Physiognomy | al-Biruni | coarse hands | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01218 | Saturn | Physiognomy | al-Biruni | short fingers | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01219 | Saturn | Physiognomy | al-Biruni | awkward figure | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01220 | Saturn | Physiognomy | al-Biruni | crooked legs | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01221 | Saturn | Physiognomy | al-Biruni | large feet | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-02716 | Saturn | Physiognomy | Lilly | Most part his Body more cold | Locus: Book I, ch. 8 - Corporature
CORR-02717 | Saturn | Physiognomy | Lilly | dry | Locus: Book I, ch. 8 - Corporature
CORR-02718 | Saturn | Physiognomy | Lilly | of a middle stature | Locus: Book I, ch. 8 - Corporature
CORR-02719 | Saturn | Physiognomy | Lilly | his complexion pale | Locus: Book I, ch. 8 - Corporature
CORR-02720 | Saturn | Physiognomy | Lilly | swartish or muddy | Locus: Book I, ch. 8 - Corporature
CORR-02721 | Saturn | Physiognomy | Lilly | his eyes little | Locus: Book I, ch. 8 - Corporature
CORR-02722 | Saturn | Physiognomy | Lilly | black | Locus: Book I, ch. 8 - Corporature
CORR-02723 | Saturn | Physiognomy | Lilly | looking downward | Locus: Book I, ch. 8 - Corporature
CORR-02724 | Saturn | Physiognomy | Lilly | a broad Forehead | Locus: Book I, ch. 8 - Corporature
CORR-02725 | Saturn | Physiognomy | Lilly | black or sad Hair | Locus: Book I, ch. 8 - Corporature
CORR-02726 | Saturn | Physiognomy | Lilly | it hard or rugged | Locus: Book I, ch. 8 - Corporature
CORR-02727 | Saturn | Physiognomy | Lilly | great Eares | Locus: Book I, ch. 8 - Corporature
CORR-02728 | Saturn | Physiognomy | Lilly | hanging | Locus: Book I, ch. 8 - Corporature
CORR-02729 | Saturn | Physiognomy | Lilly | lowring Eye-brows | Locus: Book I, ch. 8 - Corporature
CORR-02730 | Saturn | Physiognomy | Lilly | thick Lips | Locus: Book I, ch. 8 - Corporature
CORR-02731 | Saturn | Physiognomy | Lilly | Nose | Locus: Book I, ch. 8 - Corporature
CORR-02732 | Saturn | Physiognomy | Lilly | a rare or thin Beard | Locus: Book I, ch. 8 - Corporature
CORR-02733 | Saturn | Physiognomy | Lilly | a lumpish | Locus: Book I, ch. 8 - Corporature
CORR-02734 | Saturn | Physiognomy | Lilly | unpleasant Countenance | Locus: Book I, ch. 8 - Corporature
CORR-02735 | Saturn | Physiognomy | Lilly | either holding his Head forward or stooping | Locus: Book I, ch. 8 - Corporature
CORR-02736 | Saturn | Physiognomy | Lilly | his Shoulders broad | Locus: Book I, ch. 8 - Corporature
CORR-02737 | Saturn | Physiognomy | Lilly | large | Locus: Book I, ch. 8 - Corporature
CORR-02738 | Saturn | Physiognomy | Lilly | many times crooked | Locus: Book I, ch. 8 - Corporature
CORR-02739 | Saturn | Physiognomy | Lilly | his Belly somewhat short | Locus: Book I, ch. 8 - Corporature
CORR-02740 | Saturn | Physiognomy | Lilly | lank | Locus: Book I, ch. 8 - Corporature
CORR-02741 | Saturn | Physiognomy | Lilly | his Thighs spare | Locus: Book I, ch. 8 - Corporature
CORR-02742 | Saturn | Physiognomy | Lilly | lean | Locus: Book I, ch. 8 - Corporature
CORR-02743 | Saturn | Physiognomy | Lilly | not long | Locus: Book I, ch. 8 - Corporature
CORR-02744 | Saturn | Physiognomy | Lilly | his Knees | Locus: Book I, ch. 8 - Corporature
CORR-02745 | Saturn | Physiognomy | Lilly | Feet indecent | Locus: Book I, ch. 8 - Corporature
CORR-02746 | Saturn | Physiognomy | Lilly | many times shoveling or hitting one against another | Locus: Book I, ch. 8 - Corporature
CORR-02747 | Saturn | Physiognomy | Lilly | etc. Saturn oriental You must observe | Locus: Book I, ch. 8 - Corporature
CORR-02748 | Saturn | Physiognomy | Lilly | if Saturn be oriental of the Sun | Locus: Book I, ch. 8 - Corporature
CORR-02749 | Saturn | Physiognomy | Lilly | the stature is more short | Locus: Book I, ch. 8 - Corporature
CORR-02750 | Saturn | Physiognomy | Lilly | but decent | Locus: Book I, ch. 8 - Corporature
CORR-02751 | Saturn | Physiognomy | Lilly | well composed | Locus: Book I, ch. 8 - Corporature
CORR-02752 | Saturn | Physiognomy | Lilly | The man is more black | Locus: Book I, ch. 8 - Occidentall
CORR-02753 | Saturn | Physiognomy | Lilly | lean | Locus: Book I, ch. 8 - Occidentall
CORR-02754 | Saturn | Physiognomy | Lilly | fewer Hairs | Locus: Book I, ch. 8 - Occidentall
CORR-02755 | Saturn | Physiognomy | Lilly | again | Locus: Book I, ch. 8 - Occidentall
CORR-02756 | Saturn | Physiognomy | Lilly | if he want latitude | Locus: Book I, ch. 8 - Occidentall
CORR-02757 | Saturn | Physiognomy | Lilly | the body is more lean | Locus: Book I, ch. 8 - Occidentall
CORR-02758 | Saturn | Physiognomy | Lilly | if he have great latitude | Locus: Book I, ch. 8 - Occidentall
CORR-02759 | Saturn | Physiognomy | Lilly | the body is more fat or fleshy | Locus: Book I, ch. 8 - Occidentall
CORR-02760 | Saturn | Physiognomy | Lilly | if the latitude be Meridionall or South | Locus: Book I, ch. 8 - Occidentall
CORR-02761 | Saturn | Physiognomy | Lilly | more fleshy | Locus: Book I, ch. 8 - Occidentall
CORR-02762 | Saturn | Physiognomy | Lilly | but quick in motion. If the latitude be North | Locus: Book I, ch. 8 - Occidentall
CORR-02763 | Saturn | Physiognomy | Lilly | hairy | Locus: Book I, ch. 8 - Occidentall
CORR-02764 | Saturn | Physiognomy | Lilly | much flesh. Saturn in his 1st station | Locus: Book I, ch. 8 - Occidentall
CORR-02765 | Saturn | Physiognomy | Lilly | a little fat. In his 2nd station | Locus: Book I, ch. 8 - Occidentall
CORR-02766 | Saturn | Physiognomy | Lilly | fat | Locus: Book I, ch. 8 - Occidentall
CORR-02767 | Saturn | Physiognomy | Lilly | ill favoured Bodies | Locus: Book I, ch. 8 - Occidentall
CORR-02768 | Saturn | Physiognomy | Lilly | weak | Locus: Book I, ch. 8 - Occidentall
CORR-02769 | Saturn | Physiognomy | Lilly | this observe constantly in all the other planets | Locus: Book I, ch. 8 - Occidentall
<a id="section-8-1-19"></a>
#### 8.1.19. Saturn - Color

CORR-00123 | Saturn | Color | Valens | castor-like/dark color | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00413 | Saturn | Color | Ptolemy | black or livid | Locus: Book II, ch. 9, eclipse coloration
CORR-00584 | Saturn | Color | al-Biruni | jet-black | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00585 | Saturn | Color | al-Biruni | black mixed with yellow | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00586 | Saturn | Color | al-Biruni | lead-colored | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00587 | Saturn | Color | al-Biruni | pitch-dark | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02010 | Saturn | Color | Picatrix | black | Locus: Book III, ch. 1
CORR-02011 | Saturn | Color | Picatrix | tawny | Locus: Book III, ch. 1
CORR-02337 | Saturn | Color | Picatrix | burnt-wool color | Locus: Book III, ch. 3 | Discrepancy: D7
CORR-04054 | Saturn | Color | Lilly | pale | Locus: Book I, planetary chapter for Saturn
CORR-04055 | Saturn | Color | Lilly | wan | Locus: Book I, planetary chapter for Saturn
CORR-04056 | Saturn | Color | Lilly | leaden | Locus: Book I, planetary chapter for Saturn
CORR-04057 | Saturn | Color | Lilly | ashy | Locus: Book I, planetary chapter for Saturn
CORR-04124 | Saturn | Color | Ramesey | pale | Locus: Introduction to Judgment, planetary chapter for Saturn
CORR-04125 | Saturn | Color | Ramesey | wan | Locus: Introduction to Judgment, planetary chapter for Saturn
CORR-04126 | Saturn | Color | Ramesey | leaden | Locus: Introduction to Judgment, planetary chapter for Saturn
<a id="section-8-1-20"></a>
#### 8.1.20. Saturn - Taste

CORR-00124 | Saturn | Taste | Valens | astringent | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00580 | Saturn | Taste | al-Biruni | disagreeable | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00581 | Saturn | Taste | al-Biruni | astringent | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00582 | Saturn | Taste | al-Biruni | offensively acid | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-01975 | Saturn | Taste | Picatrix | bitter | Locus: Book III, ch. 1
CORR-02948 | Saturn | Taste | Lilly | Sower | Locus: Book I, ch. 8
CORR-02949 | Saturn | Taste | Lilly | Bitter | Locus: Book I, ch. 8
CORR-02950 | Saturn | Taste | Lilly | Sharp | Locus: Book I, ch. 8
CORR-02951 | Saturn | Taste | Lilly | in mans body he principally ruleth the Spleen | Locus: Book I, ch. 8
CORR-04195 | Saturn | Taste | Ramesey | bitter | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04196 | Saturn | Taste | Ramesey | sowre | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04197 | Saturn | Taste | Ramesey | sharp | Locus: An Introduction to the Judgment of the Stars, ch. 1
<a id="section-8-1-21"></a>
#### 8.1.21. Saturn - Odor

CORR-00583 | Saturn | Odor | al-Biruni | stinking | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-01564 | Saturn | Odor | Abu Ma'shar | stinking odor | Locus: Great Introduction VII.9.1390-1423
<a id="section-8-1-22"></a>
#### 8.1.22. Saturn - Clothing/fabric

CORR-01969 | Saturn | Clothing/fabric | Picatrix | black cloth | Locus: Book III, ch. 1
CORR-02338 | Saturn | Clothing/fabric | Picatrix | black wool | Locus: Book III, ch. 3
CORR-02465 | Saturn | Clothing/fabric | Bonatti | black clothing when fortunate | Locus: Zoller sec. 4.12.15
<a id="section-8-1-23"></a>
#### 8.1.23. Saturn - Metal

CORR-00095 | Saturn | Metal | Valens | lead | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00801 | Saturn | Metal | al-Biruni | lead | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-01983 | Saturn | Metal | Picatrix | lead | Locus: Book III, ch. 1
CORR-01984 | Saturn | Metal | Picatrix | iron | Locus: Book III, ch. 1
CORR-01985 | Saturn | Metal | Picatrix | black/musty metals | Locus: Book III, ch. 1
CORR-03007 | Saturn | Metal | Lilly | He ruleth over Lead | Locus: Book I, ch. 8
CORR-03008 | Saturn | Metal | Lilly | the Lead-stone | Locus: Book I, ch. 8
CORR-03009 | Saturn | Metal | Lilly | the Drosse of all Mettals | Locus: Book I, ch. 8
CORR-03010 | Saturn | Metal | Lilly | as also the Dust | Locus: Book I, ch. 8
CORR-03011 | Saturn | Metal | Lilly | Rubbidge of every thing | Locus: Book I, ch. 8
CORR-04198 | Saturn | Metal | Ramesey | he governeth Lead | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04199 | Saturn | Metal | Ramesey | the Load-stone the dross of all Mettals | Locus: An Introduction to the Judgment of the Stars, ch. 1
<a id="section-8-1-24"></a>
#### 8.1.24. Saturn - Mineral/ore

CORR-00096 | Saturn | Mineral/ore | Valens | wood | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00097 | Saturn | Mineral/ore | Valens | stone | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00802 | Saturn | Mineral/ore | al-Biruni | litharge | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00803 | Saturn | Mineral/ore | al-Biruni | iron slag | Locus: Zoller sec. 4.12.4 presenting al-Biruni
<a id="section-8-1-25"></a>
#### 8.1.25. Saturn - Stone/gem

CORR-00804 | Saturn | Stone/gem | al-Biruni | hard stones | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-01981 | Saturn | Stone/gem | Picatrix | onyx | Locus: Book III, ch. 1
CORR-01982 | Saturn | Stone/gem | Picatrix | black stones | Locus: Book III, ch. 1
CORR-03012 | Saturn | Stone/gem | Lilly | Saphire | Locus: Book I, ch. 8
CORR-03013 | Saturn | Stone/gem | Lilly | Lapis Lazuli | Locus: Book I, ch. 8
CORR-03014 | Saturn | Stone/gem | Lilly | all black | Locus: Book I, ch. 8
CORR-03015 | Saturn | Stone/gem | Lilly | ugly country stones not polishable | Locus: Book I, ch. 8
CORR-03016 | Saturn | Stone/gem | Lilly | of a sad ashy or black colour | Locus: Book I, ch. 8
<a id="section-8-1-26"></a>
#### 8.1.26. Saturn - Tree

CORR-01986 | Saturn | Tree | Picatrix | elder | Locus: Book III, ch. 1
CORR-01987 | Saturn | Tree | Picatrix | oak | Locus: Book III, ch. 1
CORR-01988 | Saturn | Tree | Picatrix | carob | Locus: Book III, ch. 1
CORR-01989 | Saturn | Tree | Picatrix | palm | Locus: Book III, ch. 1
CORR-01990 | Saturn | Tree | Picatrix | vine | Locus: Book III, ch. 1
CORR-02980 | Saturn | Tree | Lilly | Tamarisk | Locus: Book I, ch. 8
CORR-02981 | Saturn | Tree | Lilly | Savine | Locus: Book I, ch. 8
CORR-02982 | Saturn | Tree | Lilly | Sene | Locus: Book I, ch. 8
CORR-02983 | Saturn | Tree | Lilly | Capers | Locus: Book I, ch. 8
CORR-02984 | Saturn | Tree | Lilly | Rue or Hearbgrice | Locus: Book I, ch. 8
CORR-02985 | Saturn | Tree | Lilly | Polipody | Locus: Book I, ch. 8
CORR-02986 | Saturn | Tree | Lilly | Willow or Sallow tree | Locus: Book I, ch. 8
CORR-02987 | Saturn | Tree | Lilly | Yew-tree | Locus: Book I, ch. 8
CORR-02988 | Saturn | Tree | Lilly | Cypress tree | Locus: Book I, ch. 8
CORR-02989 | Saturn | Tree | Lilly | Hemp | Locus: Book I, ch. 8
CORR-02990 | Saturn | Tree | Lilly | Pine-tree | Locus: Book I, ch. 8
<a id="section-8-1-27"></a>
#### 8.1.27. Saturn - Herb/plant/crop

CORR-00891 | Saturn | Herb/plant/crop | al-Biruni | oak-gall tree | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00892 | Saturn | Herb/plant/crop | al-Biruni | citron/myrobalan tree | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00893 | Saturn | Herb/plant/crop | al-Biruni | olive | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00894 | Saturn | Herb/plant/crop | al-Biruni | willow | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00895 | Saturn | Herb/plant/crop | al-Biruni | turpentine tree | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00896 | Saturn | Herb/plant/crop | al-Biruni | castor-oil plant | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00897 | Saturn | Herb/plant/crop | al-Biruni | walnut | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00898 | Saturn | Herb/plant/crop | al-Biruni | almond | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00899 | Saturn | Herb/plant/crop | al-Biruni | sesame | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-01991 | Saturn | Herb/plant/crop | Picatrix | cumin | Locus: Book III, ch. 1
CORR-01992 | Saturn | Herb/plant/crop | Picatrix | rue | Locus: Book III, ch. 1
CORR-01993 | Saturn | Herb/plant/crop | Picatrix | onion | Locus: Book III, ch. 1
CORR-02952 | Saturn | Herb/plant/crop | Lilly | He governeth Beirsfoot | Locus: Book I, ch. 8
CORR-02953 | Saturn | Herb/plant/crop | Lilly | Starwort | Locus: Book I, ch. 8
CORR-02954 | Saturn | Herb/plant/crop | Lilly | Woolf-bane | Locus: Book I, ch. 8
CORR-02955 | Saturn | Herb/plant/crop | Lilly | Hemlock | Locus: Book I, ch. 8
CORR-02956 | Saturn | Herb/plant/crop | Lilly | Ferne | Locus: Book I, ch. 8
CORR-02957 | Saturn | Herb/plant/crop | Lilly | Hellebor the white | Locus: Book I, ch. 8
CORR-02958 | Saturn | Herb/plant/crop | Lilly | Henbane | Locus: Book I, ch. 8
CORR-02959 | Saturn | Herb/plant/crop | Lilly | Ceterach or Finger-ferne | Locus: Book I, ch. 8
CORR-02960 | Saturn | Herb/plant/crop | Lilly | Clotbur or Burdock | Locus: Book I, ch. 8
CORR-02961 | Saturn | Herb/plant/crop | Lilly | Parsnip | Locus: Book I, ch. 8
CORR-02962 | Saturn | Herb/plant/crop | Lilly | Dragon | Locus: Book I, ch. 8
CORR-02963 | Saturn | Herb/plant/crop | Lilly | Pulse | Locus: Book I, ch. 8
CORR-02964 | Saturn | Herb/plant/crop | Lilly | Vervine | Locus: Book I, ch. 8
CORR-02965 | Saturn | Herb/plant/crop | Lilly | Mandrake | Locus: Book I, ch. 8
CORR-02966 | Saturn | Herb/plant/crop | Lilly | Poppy | Locus: Book I, ch. 8
CORR-02967 | Saturn | Herb/plant/crop | Lilly | Mosse | Locus: Book I, ch. 8
CORR-02968 | Saturn | Herb/plant/crop | Lilly | Nightshade | Locus: Book I, ch. 8
CORR-02969 | Saturn | Herb/plant/crop | Lilly | Bythwind | Locus: Book I, ch. 8
CORR-02970 | Saturn | Herb/plant/crop | Lilly | Angelica | Locus: Book I, ch. 8
CORR-02971 | Saturn | Herb/plant/crop | Lilly | Sage | Locus: Book I, ch. 8
CORR-02972 | Saturn | Herb/plant/crop | Lilly | Box | Locus: Book I, ch. 8
CORR-02973 | Saturn | Herb/plant/crop | Lilly | Tutfan | Locus: Book I, ch. 8
CORR-02974 | Saturn | Herb/plant/crop | Lilly | Orage or golden Hearb | Locus: Book I, ch. 8
CORR-02975 | Saturn | Herb/plant/crop | Lilly | Spinach | Locus: Book I, ch. 8
CORR-02976 | Saturn | Herb/plant/crop | Lilly | Shepheards Purse | Locus: Book I, ch. 8
CORR-02977 | Saturn | Herb/plant/crop | Lilly | Cummin | Locus: Book I, ch. 8
CORR-02978 | Saturn | Herb/plant/crop | Lilly | Horitaile | Locus: Book I, ch. 8
CORR-02979 | Saturn | Herb/plant/crop | Lilly | Fumitory | Locus: Book I, ch. 8
<a id="section-8-1-28"></a>
#### 8.1.28. Saturn - Food/fruit/grain/drink

CORR-00805 | Saturn | Food/fruit/grain/drink | al-Biruni | pepper | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00806 | Saturn | Food/fruit/grain/drink | al-Biruni | belleric myrobalan | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00807 | Saturn | Food/fruit/grain/drink | al-Biruni | olives | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00808 | Saturn | Food/fruit/grain/drink | al-Biruni | medlars | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00809 | Saturn | Food/fruit/grain/drink | al-Biruni | bitter pomegranate | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00810 | Saturn | Food/fruit/grain/drink | al-Biruni | lentils | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00811 | Saturn | Food/fruit/grain/drink | al-Biruni | linseed | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00812 | Saturn | Food/fruit/grain/drink | al-Biruni | hempseed | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00951 | Saturn | Food/fruit/grain/drink | al-Biruni | cold/dry fourth-degree drugs | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00952 | Saturn | Food/fruit/grain/drink | al-Biruni | narcotic drugs | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00953 | Saturn | Food/fruit/grain/drink | al-Biruni | poisonous drugs | Locus: Zoller sec. 4.12.6 presenting al-Biruni
<a id="section-8-1-29"></a>
#### 8.1.29. Saturn - Incense/aromatic/spice

CORR-01994 | Saturn | Incense/aromatic/spice | Picatrix | cinnamon | Locus: Book III, ch. 1
CORR-01995 | Saturn | Incense/aromatic/spice | Picatrix | storax | Locus: Book III, ch. 1
CORR-01996 | Saturn | Incense/aromatic/spice | Picatrix | myrrh-like substances | Locus: Book III, ch. 1
CORR-01997 | Saturn | Incense/aromatic/spice | Picatrix | colocynth | Locus: Book III, ch. 1
CORR-02339 | Saturn | Incense/aromatic/spice | Picatrix | asafoetida | Locus: Book III, ch. 3
CORR-02340 | Saturn | Incense/aromatic/spice | Picatrix | gum/bdellium | Locus: Book III, ch. 3
CORR-02341 | Saturn | Incense/aromatic/spice | Picatrix | hemlock; foul suffumigation | Locus: Book III, ch. 3
<a id="section-8-1-30"></a>
#### 8.1.30. Saturn - Animal/quadruped

CORR-00986 | Saturn | Animal/quadruped | al-Biruni | black animals | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-00987 | Saturn | Animal/quadruped | al-Biruni | hole-dwelling animals | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-00988 | Saturn | Animal/quadruped | al-Biruni | ox | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-00989 | Saturn | Animal/quadruped | al-Biruni | goat | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-00990 | Saturn | Animal/quadruped | al-Biruni | horse | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-00991 | Saturn | Animal/quadruped | al-Biruni | sheep | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-00992 | Saturn | Animal/quadruped | al-Biruni | ermine | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-00993 | Saturn | Animal/quadruped | al-Biruni | sable | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-00994 | Saturn | Animal/quadruped | al-Biruni | weasel | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-00995 | Saturn | Animal/quadruped | al-Biruni | cat | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-00996 | Saturn | Animal/quadruped | al-Biruni | mouse | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-00997 | Saturn | Animal/quadruped | al-Biruni | jerboa | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01998 | Saturn | Animal/quadruped | Picatrix | black camels | Locus: Book III, ch. 1
CORR-01999 | Saturn | Animal/quadruped | Picatrix | pigs | Locus: Book III, ch. 1
CORR-02000 | Saturn | Animal/quadruped | Picatrix | monkeys | Locus: Book III, ch. 1
CORR-02001 | Saturn | Animal/quadruped | Picatrix | bears | Locus: Book III, ch. 1
CORR-02002 | Saturn | Animal/quadruped | Picatrix | dogs | Locus: Book III, ch. 1
CORR-02003 | Saturn | Animal/quadruped | Picatrix | cats | Locus: Book III, ch. 1
CORR-04203 | Saturn | Animal/quadruped | Ramesey | the Ass | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04204 | Saturn | Animal/quadruped | Ramesey | Cat | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04205 | Saturn | Animal/quadruped | Ramesey | Hare | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04206 | Saturn | Animal/quadruped | Ramesey | Mouse | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04207 | Saturn | Animal/quadruped | Ramesey | Mole | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04208 | Saturn | Animal/quadruped | Ramesey | Dog | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04209 | Saturn | Animal/quadruped | Ramesey | Wolf | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04210 | Saturn | Animal/quadruped | Ramesey | Bear | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04211 | Saturn | Animal/quadruped | Ramesey | Elephant | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04212 | Saturn | Animal/quadruped | Ramesey | Basilisk | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04213 | Saturn | Animal/quadruped | Ramesey | Crocodile | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04214 | Saturn | Animal/quadruped | Ramesey | Scorpion | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04215 | Saturn | Animal/quadruped | Ramesey | Serpent | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04216 | Saturn | Animal/quadruped | Ramesey | Adder | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04217 | Saturn | Animal/quadruped | Ramesey | Toad | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04218 | Saturn | Animal/quadruped | Ramesey | Hog | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04219 | Saturn | Animal/quadruped | Ramesey | all manner of creeping creatures breeding of putrefaction | Locus: An Introduction to the Judgment of the Stars, ch. 1
<a id="section-8-1-31"></a>
#### 8.1.31. Saturn - Bird

CORR-01051 | Saturn | Bird | al-Biruni | aquatic birds | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01052 | Saturn | Bird | al-Biruni | nocturnal birds | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01053 | Saturn | Bird | al-Biruni | ravens | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01054 | Saturn | Bird | al-Biruni | swallows | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01055 | Saturn | Bird | al-Biruni | flying creatures | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-02004 | Saturn | Bird | Picatrix | cranes | Locus: Book III, ch. 1
CORR-02005 | Saturn | Bird | Picatrix | ostriches | Locus: Book III, ch. 1
CORR-02006 | Saturn | Bird | Picatrix | crows | Locus: Book III, ch. 1
CORR-02007 | Saturn | Bird | Picatrix | long-necked/loud birds | Locus: Book III, ch. 1
<a id="section-8-1-32"></a>
#### 8.1.32. Saturn - Fish/aquatic

CORR-04200 | Saturn | Fish/aquatic | Ramesey | the Tortois | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04201 | Saturn | Fish/aquatic | Ramesey | Eel | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04202 | Saturn | Fish/aquatic | Ramesey | shel-fish | Locus: An Introduction to the Judgment of the Stars, ch. 1
<a id="section-8-1-33"></a>
#### 8.1.33. Saturn - Reptile/insect/vermin

CORR-01045 | Saturn | Reptile/insect/vermin | al-Biruni | large black snakes | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01046 | Saturn | Reptile/insect/vermin | al-Biruni | scorpions | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01047 | Saturn | Reptile/insect/vermin | al-Biruni | poisonous insects | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01048 | Saturn | Reptile/insect/vermin | al-Biruni | fleas | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01049 | Saturn | Reptile/insect/vermin | al-Biruni | beetles | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-02008 | Saturn | Reptile/insect/vermin | Picatrix | subterranean creatures | Locus: Book III, ch. 1
CORR-02009 | Saturn | Reptile/insect/vermin | Picatrix | tiny foul-smelling creatures | Locus: Book III, ch. 1
<a id="section-8-1-34"></a>
#### 8.1.34. Saturn - Place/building/terrain

CORR-00654 | Saturn | Place/building/terrain | al-Biruni | barren mountains | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00720 | Saturn | Place/building/terrain | al-Biruni | underground canals | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00721 | Saturn | Place/building/terrain | al-Biruni | vaults | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00722 | Saturn | Place/building/terrain | al-Biruni | wells | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00723 | Saturn | Place/building/terrain | al-Biruni | old buildings | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00724 | Saturn | Place/building/terrain | al-Biruni | desolate roads | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00725 | Saturn | Place/building/terrain | al-Biruni | wild-beast lairs | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00726 | Saturn | Place/building/terrain | al-Biruni | deserts | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00727 | Saturn | Place/building/terrain | al-Biruni | stables for horses, asses, and camels | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00728 | Saturn | Place/building/terrain | al-Biruni | elephant houses | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-01976 | Saturn | Place/building/terrain | Picatrix | black mountains | Locus: Book III, ch. 1
CORR-01977 | Saturn | Place/building/terrain | Picatrix | murky rivers | Locus: Book III, ch. 1
CORR-01978 | Saturn | Place/building/terrain | Picatrix | deep wells | Locus: Book III, ch. 1
CORR-01979 | Saturn | Place/building/terrain | Picatrix | ditches | Locus: Book III, ch. 1
CORR-01980 | Saturn | Place/building/terrain | Picatrix | deserts | Locus: Book III, ch. 1
CORR-02897 | Saturn | Place/building/terrain | Lilly | He delights in Deserts | Locus: Book I, ch. 8 - Places
CORR-02898 | Saturn | Place/building/terrain | Lilly | Woods | Locus: Book I, ch. 8 - Places
CORR-02899 | Saturn | Place/building/terrain | Lilly | obscure Vallies | Locus: Book I, ch. 8 - Places
CORR-02900 | Saturn | Place/building/terrain | Lilly | Caves | Locus: Book I, ch. 8 - Places
CORR-02901 | Saturn | Place/building/terrain | Lilly | Dens | Locus: Book I, ch. 8 - Places
CORR-02902 | Saturn | Place/building/terrain | Lilly | Holes | Locus: Book I, ch. 8 - Places
CORR-02903 | Saturn | Place/building/terrain | Lilly | Mountaines | Locus: Book I, ch. 8 - Places
CORR-02904 | Saturn | Place/building/terrain | Lilly | or where men have been buried | Locus: Book I, ch. 8 - Places
CORR-02905 | Saturn | Place/building/terrain | Lilly | Church-yards | Locus: Book I, ch. 8 - Places
CORR-02906 | Saturn | Place/building/terrain | Lilly | etc | Locus: Book I, ch. 8 - Places
CORR-02907 | Saturn | Place/building/terrain | Lilly | Ruinous Buildings | Locus: Book I, ch. 8 - Places
CORR-02908 | Saturn | Place/building/terrain | Lilly | Cole-mines | Locus: Book I, ch. 8 - Places
CORR-02909 | Saturn | Place/building/terrain | Lilly | Sinks | Locus: Book I, ch. 8 - Places
CORR-02910 | Saturn | Place/building/terrain | Lilly | Dirty or Stinking Muddy Places | Locus: Book I, ch. 8 - Places
CORR-02911 | Saturn | Place/building/terrain | Lilly | Wells | Locus: Book I, ch. 8 - Places
CORR-02912 | Saturn | Place/building/terrain | Lilly | houses of Offices | Locus: Book I, ch. 8 - Places
CORR-02913 | Saturn | Place/building/terrain | Lilly | etc. Minerals He ruleth over Lead | Locus: Book I, ch. 8 - Places
CORR-02914 | Saturn | Place/building/terrain | Lilly | the Lead-stone | Locus: Book I, ch. 8 - Places
CORR-02915 | Saturn | Place/building/terrain | Lilly | the Drosse of all Mettals | Locus: Book I, ch. 8 - Places
CORR-02916 | Saturn | Place/building/terrain | Lilly | as also the Dust | Locus: Book I, ch. 8 - Places
CORR-02917 | Saturn | Place/building/terrain | Lilly | Rubbidge of every thing. stones Saphire | Locus: Book I, ch. 8 - Places
CORR-02918 | Saturn | Place/building/terrain | Lilly | Lapis Lazuli | Locus: Book I, ch. 8 - Places
CORR-02919 | Saturn | Place/building/terrain | Lilly | all black | Locus: Book I, ch. 8 - Places
CORR-02920 | Saturn | Place/building/terrain | Lilly | ugly country stones not polishable | Locus: Book I, ch. 8 - Places
CORR-02921 | Saturn | Place/building/terrain | Lilly | of a sad ashy or black colour. Weather He causes Cloudy | Locus: Book I, ch. 8 - Places
CORR-02922 | Saturn | Place/building/terrain | Lilly | Dark | Locus: Book I, ch. 8 - Places
CORR-02923 | Saturn | Place/building/terrain | Lilly | obscure Ayre | Locus: Book I, ch. 8 - Places
CORR-02924 | Saturn | Place/building/terrain | Lilly | cold | Locus: Book I, ch. 8 - Places
CORR-02925 | Saturn | Place/building/terrain | Lilly | hurtfull | Locus: Book I, ch. 8 - Places
CORR-02926 | Saturn | Place/building/terrain | Lilly | thich | Locus: Book I, ch. 8 - Places
CORR-02927 | Saturn | Place/building/terrain | Lilly | black | Locus: Book I, ch. 8 - Places
CORR-02928 | Saturn | Place/building/terrain | Lilly | cadense Clouds | Locus: Book I, ch. 8 - Places
CORR-02929 | Saturn | Place/building/terrain | Lilly | but of this more particularly in a Treatise by it self. winds He delighteth in the East quarter of Heaven | Locus: Book I, ch. 8 - Places
CORR-02930 | Saturn | Place/building/terrain | Lilly | causes Eastern winds | Locus: Book I, ch. 8 - Places
CORR-02931 | Saturn | Place/building/terrain | Lilly | at the time of gathering any plant belonging to him | Locus: Book I, ch. 8 - Places
CORR-02932 | Saturn | Place/building/terrain | Lilly | the ancients did observe to turn their faces towards the East in his hour | Locus: Book I, ch. 8 - Places
CORR-02933 | Saturn | Place/building/terrain | Lilly | he | Locus: Book I, ch. 8 - Places
CORR-02934 | Saturn | Place/building/terrain | Lilly | if possible | Locus: Book I, ch. 8 - Places
CORR-02935 | Saturn | Place/building/terrain | Lilly | in an angle | Locus: Book I, ch. 8 - Places
CORR-02936 | Saturn | Place/building/terrain | Lilly | either in the ascendant | Locus: Book I, ch. 8 - Places
CORR-02937 | Saturn | Place/building/terrain | Lilly | or 10th | Locus: Book I, ch. 8 - Places
CORR-02938 | Saturn | Place/building/terrain | Lilly | or 11th house | Locus: Book I, ch. 8 - Places
CORR-02939 | Saturn | Place/building/terrain | Lilly | the Moon applying by a trine or sextile to him. Orbe His Orbe is 9 degrees before | Locus: Book I, ch. 8 - Places
CORR-02940 | Saturn | Place/building/terrain | Lilly | after | Locus: Book I, ch. 8 - Places
CORR-02941 | Saturn | Place/building/terrain | Lilly | that is | Locus: Book I, ch. 8 - Places
CORR-02942 | Saturn | Place/building/terrain | Lilly | his influence begins to work | Locus: Book I, ch. 8 - Places
CORR-02943 | Saturn | Place/building/terrain | Lilly | when either he applies | Locus: Book I, ch. 8 - Places
CORR-02944 | Saturn | Place/building/terrain | Lilly | or any planet applies to him | Locus: Book I, ch. 8 - Places
CORR-02945 | Saturn | Place/building/terrain | Lilly | is within 9 degrees of his aspect | Locus: Book I, ch. 8 - Places
CORR-02946 | Saturn | Place/building/terrain | Lilly | from that aspect. Yeers In Generation he ruleth the 1st | Locus: Book I, ch. 8 - Places
CORR-02947 | Saturn | Place/building/terrain | Lilly | 8th month after Conception. The greatest years he signifies - 465 | Locus: Book I, ch. 8 - Places
CORR-02991 | Saturn | Place/building/terrain | Lilly | He delights in Deserts | Locus: Book I, ch. 8
CORR-02992 | Saturn | Place/building/terrain | Lilly | Woods | Locus: Book I, ch. 8
CORR-02993 | Saturn | Place/building/terrain | Lilly | obscure Vallies | Locus: Book I, ch. 8
CORR-02994 | Saturn | Place/building/terrain | Lilly | Caves | Locus: Book I, ch. 8
CORR-02995 | Saturn | Place/building/terrain | Lilly | Dens | Locus: Book I, ch. 8
CORR-02996 | Saturn | Place/building/terrain | Lilly | Holes | Locus: Book I, ch. 8
CORR-02997 | Saturn | Place/building/terrain | Lilly | Mountaines | Locus: Book I, ch. 8
CORR-02998 | Saturn | Place/building/terrain | Lilly | or where men have been buried | Locus: Book I, ch. 8
CORR-02999 | Saturn | Place/building/terrain | Lilly | Church-yards | Locus: Book I, ch. 8
CORR-03000 | Saturn | Place/building/terrain | Lilly | etc | Locus: Book I, ch. 8
CORR-03001 | Saturn | Place/building/terrain | Lilly | Ruinous Buildings | Locus: Book I, ch. 8
CORR-03002 | Saturn | Place/building/terrain | Lilly | Cole-mines | Locus: Book I, ch. 8
CORR-03003 | Saturn | Place/building/terrain | Lilly | Sinks | Locus: Book I, ch. 8
CORR-03004 | Saturn | Place/building/terrain | Lilly | Dirty or Stinking Muddy Places | Locus: Book I, ch. 8
CORR-03005 | Saturn | Place/building/terrain | Lilly | Wells | Locus: Book I, ch. 8
CORR-03006 | Saturn | Place/building/terrain | Lilly | houses of Offices | Locus: Book I, ch. 8
<a id="section-8-1-35"></a>
#### 8.1.35. Saturn - Country/region/climate

CORR-00653 | Saturn | Country/region/climate | al-Biruni | first climate | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00729 | Saturn | Country/region/climate | al-Biruni | India | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00730 | Saturn | Country/region/climate | al-Biruni | Zanzibar | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00731 | Saturn | Country/region/climate | al-Biruni | Abyssinia | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00732 | Saturn | Country/region/climate | al-Biruni | Egypt | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00733 | Saturn | Country/region/climate | al-Biruni | Ethiopia toward the southwest | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00734 | Saturn | Country/region/climate | al-Biruni | Yemen | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00735 | Saturn | Country/region/climate | al-Biruni | Arabia | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00736 | Saturn | Country/region/climate | al-Biruni | Nabatea | Locus: Zoller sec. 4.12.3 presenting al-Biruni
<a id="section-8-1-36"></a>
#### 8.1.36. Saturn - Weather/wind

CORR-00428 | Saturn | Weather/wind | Ptolemy | severe cold | Locus: Book II, ch. 8
CORR-00429 | Saturn | Weather/wind | Ptolemy | freezing | Locus: Book II, ch. 8
CORR-00430 | Saturn | Weather/wind | Ptolemy | mist | Locus: Book II, ch. 8
CORR-00431 | Saturn | Weather/wind | Ptolemy | corrupted air | Locus: Book II, ch. 8
CORR-00432 | Saturn | Weather/wind | Ptolemy | cloudiness/gloom | Locus: Book II, ch. 8
CORR-00433 | Saturn | Weather/wind | Ptolemy | snowstorms | Locus: Book II, ch. 8
CORR-04220 | Saturn | Weather/wind | Ramesey | weather is to be known from his several positions | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04221 | Saturn | Weather/wind | Ramesey | aspects with other Planets | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04222 | Saturn | Weather/wind | Ramesey | Fortitudes | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04223 | Saturn | Weather/wind | Ramesey | Debilities | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04224 | Saturn | Weather/wind | Ramesey | etc. Of the which more hereafter | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04225 | Saturn | Weather/wind | Ramesey | according as I have leisure. He delighteth in the East quarter of Heaven | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04226 | Saturn | Weather/wind | Ramesey | causeth Eastern winds. In gathering of his herbs | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04227 | Saturn | Weather/wind | Ramesey | turn thy face towards the East | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04228 | Saturn | Weather/wind | Ramesey | in his hour when he is in an Angle | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04229 | Saturn | Weather/wind | Ramesey | well fortified essentially | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04230 | Saturn | Weather/wind | Ramesey | no wise accidentally impedited | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04231 | Saturn | Weather/wind | Ramesey | let Luna apply by a Sextile or Trine to him. Observe this method in the rest of the Planets | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04232 | Saturn | Weather/wind | Ramesey | mutatis mutandis. Of the signs | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04233 | Saturn | Weather/wind | Ramesey | he ruleth Capricorn by night | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04234 | Saturn | Weather/wind | Ramesey | Aquarius by day | Locus: An Introduction to the Judgment of the Stars, ch. 1
CORR-04235 | Saturn | Weather/wind | Ramesey | the aiery triplicity by day. Old Age. His | Locus: An Introduction to the Judgment of the Stars, ch. 1
<a id="section-8-1-37"></a>
#### 8.1.37. Saturn - Direction

CORR-04131 | Saturn | Direction | Ramesey | east | Locus: Introduction to Judgment, planetary chapter for Saturn
CORR-04132 | Saturn | Direction | Ramesey | eastern winds | Locus: Introduction to Judgment, planetary chapter for Saturn
<a id="section-8-1-38"></a>
#### 8.1.38. Saturn - Day/hour/time

CORR-00651 | Saturn | Day/hour/time | al-Biruni | Saturday | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00652 | Saturn | Day/hour/time | al-Biruni | Wednesday night | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-04060 | Saturn | Day/hour/time | Lilly | Saturday | Locus: Book I, planetary chapter for Saturn
CORR-04130 | Saturn | Day/hour/time | Ramesey | Saturday | Locus: Introduction to Judgment, planetary chapter for Saturn
<a id="section-8-1-39"></a>
#### 8.1.39. Saturn - Talismanic image/iconography

CORR-02406 | Saturn | Talismanic image/iconography | Picatrix | Picatrix: crow-faced man with camel feet, enthroned, holding spear and dart | Locus: Book II, ch. 10
CORR-02407 | Saturn | Talismanic image/iconography | Picatrix | Apollonius: old man erect on a high throne | Locus: Book II, ch. 10
CORR-02408 | Saturn | Talismanic image/iconography | Picatrix | Mercurius: standing man holding a fish overhead with a lizard below | Locus: Book II, ch. 10
CORR-02409 | Saturn | Talismanic image/iconography | Picatrix | other sages: man on a dragon with scythe and spear, black/tawny clothing | Locus: Book II, ch. 10
<a id="section-8-1-40"></a>
#### 8.1.40. Saturn - Injury/death mode

CORR-00117 | Saturn | Injury/death mode | Valens | death by water | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00118 | Saturn | Injury/death mode | Valens | death by strangulation | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00119 | Saturn | Injury/death mode | Valens | death in imprisonment | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00120 | Saturn | Injury/death mode | Valens | death through dysentery | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00121 | Saturn | Injury/death mode | Valens | falling on the face | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
<a id="section-8-1-41"></a>
#### 8.1.41. Saturn - Friends/enemies

CORR-04061 | Saturn | Friends/enemies | Lilly | friends: Jupiter, Sun, Mercury | Locus: Book I, planetary chapter for Saturn
CORR-04062 | Saturn | Friends/enemies | Lilly | enemies: Mars, Venus | Locus: Book I, planetary chapter for Saturn
CORR-04135 | Saturn | Friends/enemies | Ramesey | friends: Jupiter, Sun, Mercury | Locus: Introduction to Judgment, planetary chapter for Saturn
CORR-04136 | Saturn | Friends/enemies | Ramesey | enemies: Mars, Venus, Moon | Locus: Introduction to Judgment, planetary chapter for Saturn
<a id="section-8-1-42"></a>
#### 8.1.42. Saturn - Orb/timing/lifespan

CORR-04236 | Saturn | Orb/timing/lifespan | Ramesey | orb: 9 | Locus: An Introduction to the Judgment of the Stars, ch. 1
<a id="section-8-2"></a>
### 8.2. Jupiter

Correspondences for Jupiter. Related evidence: [recurrence](#section-7-2); [missing-evidence matrix](#section-9-2); [discrepancies](#section-6).

<a id="section-8-2-1"></a>
#### 8.2.1. Jupiter - Fundamental nature/quality

CORR-00352 | Jupiter | Fundamental nature/quality | Ptolemy | temperately warm | Locus: Book I, ch. 4, Of the Power of the Planets
CORR-00353 | Jupiter | Fundamental nature/quality | Ptolemy | moist; warmth predominates | Locus: Book I, ch. 4, Of the Power of the Planets
CORR-00405 | Jupiter | Fundamental nature/quality | Ptolemy | first appearance to first station: moist phase | Locus: Book I, ch. 8
CORR-00406 | Jupiter | Fundamental nature/quality | Ptolemy | first station to evening rising: warm phase | Locus: Book I, ch. 8
CORR-00407 | Jupiter | Fundamental nature/quality | Ptolemy | evening rising to second station: dry phase | Locus: Book I, ch. 8
CORR-00408 | Jupiter | Fundamental nature/quality | Ptolemy | second station to disappearance: cold phase | Locus: Book I, ch. 8
CORR-00588 | Jupiter | Fundamental nature/quality | al-Biruni | moderately warm | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00589 | Jupiter | Fundamental nature/quality | al-Biruni | moderately moist | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-01652 | Jupiter | Fundamental nature/quality | Abu Ma'shar | hot/warm | Locus: Great Introduction VII.9.1425-1454
CORR-01653 | Jupiter | Fundamental nature/quality | Abu Ma'shar | moist | Locus: Great Introduction VII.9.1425-1454
CORR-01654 | Jupiter | Fundamental nature/quality | Abu Ma'shar | airy | Locus: Great Introduction VII.9.1425-1454
CORR-01655 | Jupiter | Fundamental nature/quality | Abu Ma'shar | temperate | Locus: Great Introduction VII.9.1425-1454
CORR-02483 | Jupiter | Fundamental nature/quality | Bonatti | temperate heat | Locus: Zoller sec. 4.12.16
CORR-02484 | Jupiter | Fundamental nature/quality | Bonatti | temperate humidity | Locus: Zoller sec. 4.12.16
CORR-02485 | Jupiter | Fundamental nature/quality | Bonatti | airy | Locus: Zoller sec. 4.12.16
CORR-02486 | Jupiter | Fundamental nature/quality | Bonatti | sanguine | Locus: Zoller sec. 4.12.16
CORR-03017 | Jupiter | Fundamental nature/quality | Lilly | He is a diurnal, masculine planet, Temperately Hot and Moyst, Aiery, Sanguine, the greater fortune, author of Temperance, Modesty, Sobriety, Justice. | Locus: Book I, ch. 9 - Nature
CORR-04064 | Jupiter | Fundamental nature/quality | Lilly | temperately hot | Locus: Book I, planetary chapter for Jupiter
CORR-04065 | Jupiter | Fundamental nature/quality | Lilly | moist | Locus: Book I, planetary chapter for Jupiter
CORR-04066 | Jupiter | Fundamental nature/quality | Lilly | airy | Locus: Book I, planetary chapter for Jupiter
CORR-04067 | Jupiter | Fundamental nature/quality | Lilly | sanguine | Locus: Book I, planetary chapter for Jupiter
CORR-04137 | Jupiter | Fundamental nature/quality | Ramesey | masculine | Locus: Introduction to Judgment, planetary chapter for Jupiter
CORR-04138 | Jupiter | Fundamental nature/quality | Ramesey | diurnal | Locus: Introduction to Judgment, planetary chapter for Jupiter
CORR-04139 | Jupiter | Fundamental nature/quality | Ramesey | temperately hot | Locus: Introduction to Judgment, planetary chapter for Jupiter
CORR-04140 | Jupiter | Fundamental nature/quality | Ramesey | moist | Locus: Introduction to Judgment, planetary chapter for Jupiter
CORR-04141 | Jupiter | Fundamental nature/quality | Ramesey | airy | Locus: Introduction to Judgment, planetary chapter for Jupiter
CORR-04142 | Jupiter | Fundamental nature/quality | Ramesey | sanguine | Locus: Introduction to Judgment, planetary chapter for Jupiter
<a id="section-8-2-2"></a>
#### 8.2.2. Jupiter - Benefic/malefic status

CORR-00357 | Jupiter | Benefic/malefic status | Ptolemy | benefic | Locus: Book I, ch. 5
CORR-00590 | Jupiter | Benefic/malefic status | al-Biruni | greater benefic | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02480 | Jupiter | Benefic/malefic status | Bonatti | fortune / benefic | Locus: Zoller sec. 4.12.16
CORR-04070 | Jupiter | Benefic/malefic status | Lilly | greater fortune / benefic | Locus: Book I, planetary chapter for Jupiter
CORR-04143 | Jupiter | Benefic/malefic status | Ramesey | greater fortune / benefic | Locus: Introduction to Judgment, planetary chapter for Jupiter
<a id="section-8-2-3"></a>
#### 8.2.3. Jupiter - Gender/sex

CORR-00366 | Jupiter | Gender/sex | Ptolemy | masculine | Locus: Book I, ch. 6
CORR-00377 | Jupiter | Gender/sex | Ptolemy | eastern-quadrant placement masculinizes | Locus: Book I, ch. 6
CORR-00378 | Jupiter | Gender/sex | Ptolemy | western-quadrant placement feminizes | Locus: Book I, ch. 6
CORR-00591 | Jupiter | Gender/sex | al-Biruni | masculine | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02481 | Jupiter | Gender/sex | Bonatti | masculine | Locus: Zoller sec. 4.12.16
CORR-04068 | Jupiter | Gender/sex | Lilly | masculine | Locus: Book I, planetary chapter for Jupiter
<a id="section-8-2-4"></a>
#### 8.2.4. Jupiter - Sect/day-night

CORR-00161 | Jupiter | Sect/day-night | Valens | day sect | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00388 | Jupiter | Sect/day-night | Ptolemy | diurnal | Locus: Book I, ch. 7
CORR-00592 | Jupiter | Sect/day-night | al-Biruni | diurnal | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02482 | Jupiter | Sect/day-night | Bonatti | diurnal | Locus: Zoller sec. 4.12.16
CORR-04069 | Jupiter | Sect/day-night | Lilly | diurnal | Locus: Book I, planetary chapter for Jupiter
<a id="section-8-2-5"></a>
#### 8.2.5. Jupiter - Element/humor/temperament

CORR-01080 | Jupiter | Element/humor/temperament | al-Biruni | air | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01081 | Jupiter | Element/humor/temperament | al-Biruni | blood | Locus: Zoller sec. 4.12.8 presenting al-Biruni
<a id="section-8-2-6"></a>
#### 8.2.6. Jupiter - Properties/form

CORR-00655 | Jupiter | Properties/form | al-Biruni | moderate | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00656 | Jupiter | Properties/form | al-Biruni | complete | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00657 | Jupiter | Properties/form | al-Biruni | pleasant | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00658 | Jupiter | Properties/form | al-Biruni | best/easiest | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00659 | Jupiter | Properties/form | al-Biruni | moderation | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00660 | Jupiter | Properties/form | al-Biruni | solidity | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00661 | Jupiter | Properties/form | al-Biruni | smoothness | Locus: Zoller sec. 4.12.2 presenting al-Biruni
<a id="section-8-2-7"></a>
#### 8.2.7. Jupiter - General significations/actions/events

CORR-00125 | Jupiter | General significations/actions/events | Valens | childbearing | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00126 | Jupiter | General significations/actions/events | Valens | generation | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00127 | Jupiter | General significations/actions/events | Valens | desire | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00128 | Jupiter | General significations/actions/events | Valens | love | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00129 | Jupiter | General significations/actions/events | Valens | political ties | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00130 | Jupiter | General significations/actions/events | Valens | acquaintance | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00131 | Jupiter | General significations/actions/events | Valens | friendships with great men | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00132 | Jupiter | General significations/actions/events | Valens | prosperity | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00133 | Jupiter | General significations/actions/events | Valens | salaries | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00134 | Jupiter | General significations/actions/events | Valens | great gifts | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00135 | Jupiter | General significations/actions/events | Valens | abundance of crops | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00136 | Jupiter | General significations/actions/events | Valens | justice | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00137 | Jupiter | General significations/actions/events | Valens | offices | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00138 | Jupiter | General significations/actions/events | Valens | officeholding | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00139 | Jupiter | General significations/actions/events | Valens | rank | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00140 | Jupiter | General significations/actions/events | Valens | authority over temples | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00141 | Jupiter | General significations/actions/events | Valens | arbitrations | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00142 | Jupiter | General significations/actions/events | Valens | trusts | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00143 | Jupiter | General significations/actions/events | Valens | inheritance | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00144 | Jupiter | General significations/actions/events | Valens | brotherhood | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00145 | Jupiter | General significations/actions/events | Valens | fellowship | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00146 | Jupiter | General significations/actions/events | Valens | beneficence | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00147 | Jupiter | General significations/actions/events | Valens | secure possession of goods | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00148 | Jupiter | General significations/actions/events | Valens | relief from troubles | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00149 | Jupiter | General significations/actions/events | Valens | release from bonds | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00150 | Jupiter | General significations/actions/events | Valens | freedom | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00151 | Jupiter | General significations/actions/events | Valens | deposits in trust | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00152 | Jupiter | General significations/actions/events | Valens | money | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00153 | Jupiter | General significations/actions/events | Valens | stewardships | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00434 | Jupiter | General significations/actions/events | Ptolemy | prosperity | Locus: Book II, ch. 8
CORR-00435 | Jupiter | General significations/actions/events | Ptolemy | abundance | Locus: Book II, ch. 8
CORR-00436 | Jupiter | General significations/actions/events | Ptolemy | peace | Locus: Book II, ch. 8
CORR-00437 | Jupiter | General significations/actions/events | Ptolemy | health | Locus: Book II, ch. 8
CORR-00438 | Jupiter | General significations/actions/events | Ptolemy | benefits and gifts | Locus: Book II, ch. 8
CORR-00439 | Jupiter | General significations/actions/events | Ptolemy | increase of greatness | Locus: Book II, ch. 8
CORR-00960 | Jupiter | General significations/actions/events | al-Biruni | clothing | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00961 | Jupiter | General significations/actions/events | al-Biruni | vital faculty | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00962 | Jupiter | General significations/actions/events | al-Biruni | growing faculty | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00963 | Jupiter | General significations/actions/events | al-Biruni | nutritive faculty | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00964 | Jupiter | General significations/actions/events | al-Biruni | air in the heart | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-01475 | Jupiter | General significations/actions/events | al-Biruni | friendliness | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01476 | Jupiter | General significations/actions/events | al-Biruni | peacemaking | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01477 | Jupiter | General significations/actions/events | al-Biruni | charity | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01478 | Jupiter | General significations/actions/events | al-Biruni | devotion to religion | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01479 | Jupiter | General significations/actions/events | al-Biruni | good works | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01480 | Jupiter | General significations/actions/events | al-Biruni | responsibility | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01481 | Jupiter | General significations/actions/events | al-Biruni | uxoriousness | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01482 | Jupiter | General significations/actions/events | al-Biruni | laughter | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01483 | Jupiter | General significations/actions/events | al-Biruni | eloquence | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01484 | Jupiter | General significations/actions/events | al-Biruni | eagerness for wealth | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01485 | Jupiter | General significations/actions/events | al-Biruni | affability | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01486 | Jupiter | General significations/actions/events | al-Biruni | levity | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01487 | Jupiter | General significations/actions/events | al-Biruni | recklessness | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01656 | Jupiter | General significations/actions/events | Abu Ma'shar | nutritive soul | Locus: Great Introduction VII.9.1425-1454
CORR-01657 | Jupiter | General significations/actions/events | Abu Ma'shar | life | Locus: Great Introduction VII.9.1425-1454
CORR-01658 | Jupiter | General significations/actions/events | Abu Ma'shar | children | Locus: Great Introduction VII.9.1425-1454
CORR-01659 | Jupiter | General significations/actions/events | Abu Ma'shar | grandchildren | Locus: Great Introduction VII.9.1425-1454
CORR-01660 | Jupiter | General significations/actions/events | Abu Ma'shar | beauty | Locus: Great Introduction VII.9.1425-1454
CORR-01661 | Jupiter | General significations/actions/events | Abu Ma'shar | law | Locus: Great Introduction VII.9.1425-1454
CORR-01662 | Jupiter | General significations/actions/events | Abu Ma'shar | justice | Locus: Great Introduction VII.9.1425-1454
CORR-01663 | Jupiter | General significations/actions/events | Abu Ma'shar | wisdom | Locus: Great Introduction VII.9.1425-1454
CORR-01664 | Jupiter | General significations/actions/events | Abu Ma'shar | intellect | Locus: Great Introduction VII.9.1425-1454
CORR-01665 | Jupiter | General significations/actions/events | Abu Ma'shar | dream interpretation | Locus: Great Introduction VII.9.1425-1454
CORR-01666 | Jupiter | General significations/actions/events | Abu Ma'shar | truth | Locus: Great Introduction VII.9.1425-1454
CORR-01667 | Jupiter | General significations/actions/events | Abu Ma'shar | divine reverence | Locus: Great Introduction VII.9.1425-1454
CORR-01668 | Jupiter | General significations/actions/events | Abu Ma'shar | faith | Locus: Great Introduction VII.9.1425-1454
CORR-01669 | Jupiter | General significations/actions/events | Abu Ma'shar | religion | Locus: Great Introduction VII.9.1425-1454
CORR-01670 | Jupiter | General significations/actions/events | Abu Ma'shar | charity | Locus: Great Introduction VII.9.1425-1454
CORR-01671 | Jupiter | General significations/actions/events | Abu Ma'shar | piety | Locus: Great Introduction VII.9.1425-1454
CORR-01672 | Jupiter | General significations/actions/events | Abu Ma'shar | blessedness | Locus: Great Introduction VII.9.1425-1454
CORR-01673 | Jupiter | General significations/actions/events | Abu Ma'shar | victory | Locus: Great Introduction VII.9.1425-1454
CORR-01674 | Jupiter | General significations/actions/events | Abu Ma'shar | kingdom | Locus: Great Introduction VII.9.1425-1454
CORR-01675 | Jupiter | General significations/actions/events | Abu Ma'shar | good fortune | Locus: Great Introduction VII.9.1425-1454
CORR-01676 | Jupiter | General significations/actions/events | Abu Ma'shar | hope | Locus: Great Introduction VII.9.1425-1454
CORR-01677 | Jupiter | General significations/actions/events | Abu Ma'shar | assets | Locus: Great Introduction VII.9.1425-1454
CORR-01678 | Jupiter | General significations/actions/events | Abu Ma'shar | wealth | Locus: Great Introduction VII.9.1425-1454
CORR-01679 | Jupiter | General significations/actions/events | Abu Ma'shar | security | Locus: Great Introduction VII.9.1425-1454
CORR-01680 | Jupiter | General significations/actions/events | Abu Ma'shar | authority | Locus: Great Introduction VII.9.1425-1454
CORR-01681 | Jupiter | General significations/actions/events | Abu Ma'shar | assistance | Locus: Great Introduction VII.9.1425-1454
CORR-01682 | Jupiter | General significations/actions/events | Abu Ma'shar | building | Locus: Great Introduction VII.9.1425-1454
CORR-01683 | Jupiter | General significations/actions/events | Abu Ma'shar | luxury | Locus: Great Introduction VII.9.1425-1454
CORR-01684 | Jupiter | General significations/actions/events | Abu Ma'shar | residences | Locus: Great Introduction VII.9.1425-1454
CORR-01685 | Jupiter | General significations/actions/events | Abu Ma'shar | compassion | Locus: Great Introduction VII.9.1425-1454
CORR-01686 | Jupiter | General significations/actions/events | Abu Ma'shar | knowledge | Locus: Great Introduction VII.9.1425-1454
CORR-01687 | Jupiter | General significations/actions/events | Abu Ma'shar | promises | Locus: Great Introduction VII.9.1425-1454
CORR-01688 | Jupiter | General significations/actions/events | Abu Ma'shar | joking | Locus: Great Introduction VII.9.1425-1454
CORR-01689 | Jupiter | General significations/actions/events | Abu Ma'shar | decoration | Locus: Great Introduction VII.9.1425-1454
CORR-01690 | Jupiter | General significations/actions/events | Abu Ma'shar | joy | Locus: Great Introduction VII.9.1425-1454
CORR-01691 | Jupiter | General significations/actions/events | Abu Ma'shar | laughter | Locus: Great Introduction VII.9.1425-1454
CORR-01692 | Jupiter | General significations/actions/events | Abu Ma'shar | speech | Locus: Great Introduction VII.9.1425-1454
CORR-01693 | Jupiter | General significations/actions/events | Abu Ma'shar | sexual intercourse | Locus: Great Introduction VII.9.1425-1454
CORR-01694 | Jupiter | General significations/actions/events | Abu Ma'shar | reconciliation | Locus: Great Introduction VII.9.1425-1454
CORR-01695 | Jupiter | General significations/actions/events | Abu Ma'shar | moral command | Locus: Great Introduction VII.9.1425-1454
CORR-02012 | Jupiter | General significations/actions/events | Picatrix | growing power | Locus: Book III, ch. 1
CORR-02013 | Jupiter | General significations/actions/events | Picatrix | law | Locus: Book III, ch. 1
CORR-02014 | Jupiter | General significations/actions/events | Picatrix | legality | Locus: Book III, ch. 1
CORR-02015 | Jupiter | General significations/actions/events | Picatrix | jurisprudence | Locus: Book III, ch. 1
CORR-02016 | Jupiter | General significations/actions/events | Picatrix | requests/reparations/restraints | Locus: Book III, ch. 1
CORR-02017 | Jupiter | General significations/actions/events | Picatrix | protection against mortal illness | Locus: Book III, ch. 1
CORR-02018 | Jupiter | General significations/actions/events | Picatrix | wisdom | Locus: Book III, ch. 1
CORR-02019 | Jupiter | General significations/actions/events | Picatrix | philosophy | Locus: Book III, ch. 1
CORR-02020 | Jupiter | General significations/actions/events | Picatrix | dream interpretation | Locus: Book III, ch. 1
CORR-02487 | Jupiter | General significations/actions/events | Bonatti | substance/wealth | Locus: Zoller sec. 4.12.16
CORR-02488 | Jupiter | General significations/actions/events | Bonatti | spirit | Locus: Zoller sec. 4.12.16
CORR-02489 | Jupiter | General significations/actions/events | Bonatti | life | Locus: Zoller sec. 4.12.16
CORR-02490 | Jupiter | General significations/actions/events | Bonatti | law | Locus: Zoller sec. 4.12.16
CORR-02491 | Jupiter | General significations/actions/events | Bonatti | just judgment | Locus: Zoller sec. 4.12.16
CORR-02492 | Jupiter | General significations/actions/events | Bonatti | peacemaking | Locus: Zoller sec. 4.12.16
CORR-02493 | Jupiter | General significations/actions/events | Bonatti | abundance of substance | Locus: Zoller sec. 4.12.16
CORR-02494 | Jupiter | General significations/actions/events | Bonatti | soul | Locus: Zoller sec. 4.12.16
CORR-02495 | Jupiter | General significations/actions/events | Bonatti | happiness | Locus: Zoller sec. 4.12.16
CORR-02496 | Jupiter | General significations/actions/events | Bonatti | religion | Locus: Zoller sec. 4.12.16
CORR-02497 | Jupiter | General significations/actions/events | Bonatti | truth | Locus: Zoller sec. 4.12.16
CORR-02498 | Jupiter | General significations/actions/events | Bonatti | patience | Locus: Zoller sec. 4.12.16
CORR-02499 | Jupiter | General significations/actions/events | Bonatti | good/honest precepts | Locus: Zoller sec. 4.12.16
CORR-02500 | Jupiter | General significations/actions/events | Bonatti | sensual love | Locus: Zoller sec. 4.12.16
<a id="section-8-2-8"></a>
#### 8.2.8. Jupiter - Manners/character

CORR-01307 | Jupiter | Manners/character | al-Biruni | good disposition | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01308 | Jupiter | Manners/character | al-Biruni | inspiring | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01309 | Jupiter | Manners/character | al-Biruni | intelligent | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01310 | Jupiter | Manners/character | al-Biruni | patient | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01311 | Jupiter | Manners/character | al-Biruni | high-minded | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01312 | Jupiter | Manners/character | al-Biruni | devout | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01313 | Jupiter | Manners/character | al-Biruni | chaste | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01314 | Jupiter | Manners/character | al-Biruni | just | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01315 | Jupiter | Manners/character | al-Biruni | truth-telling | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01316 | Jupiter | Manners/character | al-Biruni | learned | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01317 | Jupiter | Manners/character | al-Biruni | generous | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01318 | Jupiter | Manners/character | al-Biruni | noble | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01319 | Jupiter | Manners/character | al-Biruni | cautious in friendship | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01320 | Jupiter | Manners/character | al-Biruni | egoistic | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01321 | Jupiter | Manners/character | al-Biruni | friend of good government | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01322 | Jupiter | Manners/character | al-Biruni | eager for education | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01323 | Jupiter | Manners/character | al-Biruni | honorable | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01324 | Jupiter | Manners/character | al-Biruni | trusty | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01325 | Jupiter | Manners/character | al-Biruni | responsible custodian | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01326 | Jupiter | Manners/character | al-Biruni | religious | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01704 | Jupiter | Manners/character | Abu Ma'shar | firm | Locus: Great Introduction VII.9.1425-1454
CORR-01705 | Jupiter | Manners/character | Abu Ma'shar | wise | Locus: Great Introduction VII.9.1425-1454
CORR-01706 | Jupiter | Manners/character | Abu Ma'shar | intelligent | Locus: Great Introduction VII.9.1425-1454
CORR-01707 | Jupiter | Manners/character | Abu Ma'shar | truthful | Locus: Great Introduction VII.9.1425-1454
CORR-01708 | Jupiter | Manners/character | Abu Ma'shar | religious | Locus: Great Introduction VII.9.1425-1454
CORR-01709 | Jupiter | Manners/character | Abu Ma'shar | pious | Locus: Great Introduction VII.9.1425-1454
CORR-01710 | Jupiter | Manners/character | Abu Ma'shar | compassionate | Locus: Great Introduction VII.9.1425-1454
CORR-01711 | Jupiter | Manners/character | Abu Ma'shar | generous | Locus: Great Introduction VII.9.1425-1454
CORR-01712 | Jupiter | Manners/character | Abu Ma'shar | joyful | Locus: Great Introduction VII.9.1425-1454
CORR-02506 | Jupiter | Manners/character | Bonatti | wisdom | Locus: Zoller sec. 4.12.16
CORR-02507 | Jupiter | Manners/character | Bonatti | intellect | Locus: Zoller sec. 4.12.16
CORR-02508 | Jupiter | Manners/character | Bonatti | good use of judgment | Locus: Zoller sec. 4.12.16
CORR-02509 | Jupiter | Manners/character | Bonatti | benign | Locus: Zoller sec. 4.12.16
CORR-02510 | Jupiter | Manners/character | Bonatti | just | Locus: Zoller sec. 4.12.16
CORR-02511 | Jupiter | Manners/character | Bonatti | honors elders | Locus: Zoller sec. 4.12.16
CORR-02512 | Jupiter | Manners/character | Bonatti | clear-headed counselor | Locus: Zoller sec. 4.12.16
CORR-02513 | Jupiter | Manners/character | Bonatti | helps indigent | Locus: Zoller sec. 4.12.16
CORR-02514 | Jupiter | Manners/character | Bonatti | good reputation | Locus: Zoller sec. 4.12.16
CORR-02515 | Jupiter | Manners/character | Bonatti | loves friends | Locus: Zoller sec. 4.12.16
CORR-02516 | Jupiter | Manners/character | Bonatti | good intellect | Locus: Zoller sec. 4.12.16
CORR-02517 | Jupiter | Manners/character | Bonatti | largess | Locus: Zoller sec. 4.12.16
CORR-02518 | Jupiter | Manners/character | Bonatti | modesty | Locus: Zoller sec. 4.12.16
CORR-02519 | Jupiter | Manners/character | Bonatti | justice | Locus: Zoller sec. 4.12.16
CORR-03018 | Jupiter | Manners/character | Lilly | & Actions when well placed Then is he Magnanimous | Locus: Book I, ch. 9 - Manners
CORR-03019 | Jupiter | Manners/character | Lilly | Faithfull | Locus: Book I, ch. 9 - Manners
CORR-03020 | Jupiter | Manners/character | Lilly | Bashfull | Locus: Book I, ch. 9 - Manners
CORR-03021 | Jupiter | Manners/character | Lilly | Aspiring in an honourable way at high matters | Locus: Book I, ch. 9 - Manners
CORR-03022 | Jupiter | Manners/character | Lilly | in all his actions a Lover of fair Dealing | Locus: Book I, ch. 9 - Manners
CORR-03023 | Jupiter | Manners/character | Lilly | desiring to benefit all men | Locus: Book I, ch. 9 - Manners
CORR-03024 | Jupiter | Manners/character | Lilly | doing Glorious things | Locus: Book I, ch. 9 - Manners
CORR-03025 | Jupiter | Manners/character | Lilly | Honourable | Locus: Book I, ch. 9 - Manners
CORR-03026 | Jupiter | Manners/character | Lilly | Religious | Locus: Book I, ch. 9 - Manners
CORR-03027 | Jupiter | Manners/character | Lilly | of sweet | Locus: Book I, ch. 9 - Manners
CORR-03028 | Jupiter | Manners/character | Lilly | affable Conversation | Locus: Book I, ch. 9 - Manners
CORR-03029 | Jupiter | Manners/character | Lilly | wonderfully indulgent to his wife | Locus: Book I, ch. 9 - Manners
CORR-03030 | Jupiter | Manners/character | Lilly | children | Locus: Book I, ch. 9 - Manners
CORR-03031 | Jupiter | Manners/character | Lilly | reverencing Aged men | Locus: Book I, ch. 9 - Manners
CORR-03032 | Jupiter | Manners/character | Lilly | a great Reliever of the Poor | Locus: Book I, ch. 9 - Manners
CORR-03033 | Jupiter | Manners/character | Lilly | full of Charity | Locus: Book I, ch. 9 - Manners
CORR-03034 | Jupiter | Manners/character | Lilly | Godlinesse | Locus: Book I, ch. 9 - Manners
CORR-03035 | Jupiter | Manners/character | Lilly | Liberal | Locus: Book I, ch. 9 - Manners
CORR-03036 | Jupiter | Manners/character | Lilly | hating all Sordid actions | Locus: Book I, ch. 9 - Manners
CORR-03037 | Jupiter | Manners/character | Lilly | Just | Locus: Book I, ch. 9 - Manners
CORR-03038 | Jupiter | Manners/character | Lilly | wife | Locus: Book I, ch. 9 - Manners
CORR-03039 | Jupiter | Manners/character | Lilly | Prudent | Locus: Book I, ch. 9 - Manners
CORR-03040 | Jupiter | Manners/character | Lilly | Thankfull | Locus: Book I, ch. 9 - Manners
CORR-03041 | Jupiter | Manners/character | Lilly | Vertuous | Locus: Book I, ch. 9 - Manners
CORR-03042 | Jupiter | Manners/character | Lilly | so that when you find Jupiter the significator of any man in a question | Locus: Book I, ch. 9 - Manners
CORR-03043 | Jupiter | Manners/character | Lilly | or lord of his ascendant in a nativity | Locus: Book I, ch. 9 - Manners
CORR-03044 | Jupiter | Manners/character | Lilly | well dignified | Locus: Book I, ch. 9 - Manners
CORR-03045 | Jupiter | Manners/character | Lilly | you may judge him qualified as abovesaid | Locus: Book I, ch. 9 - Manners
CORR-03046 | Jupiter | Manners/character | Lilly | When Jupiter is unfortunate | Locus: Book I, ch. 9 - When ill
CORR-03047 | Jupiter | Manners/character | Lilly | then he wastes his Patrimony | Locus: Book I, ch. 9 - When ill
CORR-03048 | Jupiter | Manners/character | Lilly | suffers every one to cozen him | Locus: Book I, ch. 9 - When ill
CORR-03049 | Jupiter | Manners/character | Lilly | is Hypocritically Religious | Locus: Book I, ch. 9 - When ill
CORR-03050 | Jupiter | Manners/character | Lilly | Tenacious | Locus: Book I, ch. 9 - When ill
CORR-03051 | Jupiter | Manners/character | Lilly | stiffe in maintaining false Tenents in Religion | Locus: Book I, ch. 9 - When ill
CORR-03052 | Jupiter | Manners/character | Lilly | he is Ignorant | Locus: Book I, ch. 9 - When ill
CORR-03053 | Jupiter | Manners/character | Lilly | Carelesse | Locus: Book I, ch. 9 - When ill
CORR-03054 | Jupiter | Manners/character | Lilly | nothing Delightfull in the love of his friends | Locus: Book I, ch. 9 - When ill
CORR-03055 | Jupiter | Manners/character | Lilly | of a grosse | Locus: Book I, ch. 9 - When ill
CORR-03056 | Jupiter | Manners/character | Lilly | dull Capacity | Locus: Book I, ch. 9 - When ill
CORR-03057 | Jupiter | Manners/character | Lilly | Schismaticall | Locus: Book I, ch. 9 - When ill
CORR-03058 | Jupiter | Manners/character | Lilly | abating himself in all Companies | Locus: Book I, ch. 9 - When ill
CORR-03059 | Jupiter | Manners/character | Lilly | crooching | Locus: Book I, ch. 9 - When ill
CORR-03060 | Jupiter | Manners/character | Lilly | stooping where no necessity is. Corporat He signifies an upright | Locus: Book I, ch. 9 - When ill
CORR-03061 | Jupiter | Manners/character | Lilly | straight | Locus: Book I, ch. 9 - When ill
CORR-03062 | Jupiter | Manners/character | Lilly | tall stature | Locus: Book I, ch. 9 - When ill
CORR-03063 | Jupiter | Manners/character | Lilly | brown | Locus: Book I, ch. 9 - When ill
CORR-03064 | Jupiter | Manners/character | Lilly | ruddy | Locus: Book I, ch. 9 - When ill
CORR-03065 | Jupiter | Manners/character | Lilly | lovely Complexion | Locus: Book I, ch. 9 - When ill
CORR-03066 | Jupiter | Manners/character | Lilly | of an ovall or long Visage | Locus: Book I, ch. 9 - When ill
CORR-03067 | Jupiter | Manners/character | Lilly | it full [chi | Locus: Book I, ch. 9 - When ill
CORR-03068 | Jupiter | Manners/character | Lilly | tall] | Locus: Book I, ch. 9 - When ill
CORR-03069 | Jupiter | Manners/character | Lilly | fleshy | Locus: Book I, ch. 9 - When ill
CORR-03070 | Jupiter | Manners/character | Lilly | high Forehead | Locus: Book I, ch. 9 - When ill
CORR-03071 | Jupiter | Manners/character | Lilly | large gray eyes | Locus: Book I, ch. 9 - When ill
CORR-03072 | Jupiter | Manners/character | Lilly | his Hair soft | Locus: Book I, ch. 9 - When ill
CORR-03073 | Jupiter | Manners/character | Lilly | a kind of aburn brown | Locus: Book I, ch. 9 - When ill
CORR-03074 | Jupiter | Manners/character | Lilly | much Beard | Locus: Book I, ch. 9 - When ill
CORR-03075 | Jupiter | Manners/character | Lilly | a large | Locus: Book I, ch. 9 - When ill
CORR-03076 | Jupiter | Manners/character | Lilly | deep Belly | Locus: Book I, ch. 9 - When ill
CORR-03077 | Jupiter | Manners/character | Lilly | strong proportioned Thighs | Locus: Book I, ch. 9 - When ill
CORR-03078 | Jupiter | Manners/character | Lilly | Legs | Locus: Book I, ch. 9 - When ill
CORR-03079 | Jupiter | Manners/character | Lilly | his feet long | Locus: Book I, ch. 9 - When ill
CORR-03080 | Jupiter | Manners/character | Lilly | being the most indecent parts of his whole Body | Locus: Book I, ch. 9 - When ill
CORR-03081 | Jupiter | Manners/character | Lilly | in his Speech he is Sober | Locus: Book I, ch. 9 - When ill
CORR-03082 | Jupiter | Manners/character | Lilly | of grave Discourse. oriental The skin more cleer | Locus: Book I, ch. 9 - When ill
CORR-03083 | Jupiter | Manners/character | Lilly | his complexion Honey-colour | Locus: Book I, ch. 9 - When ill
CORR-03084 | Jupiter | Manners/character | Lilly | or between a white | Locus: Book I, ch. 9 - When ill
CORR-03085 | Jupiter | Manners/character | Lilly | red | Locus: Book I, ch. 9 - When ill
CORR-03086 | Jupiter | Manners/character | Lilly | sanguine | Locus: Book I, ch. 9 - When ill
<a id="section-8-2-9"></a>
#### 8.2.9. Jupiter - People/social classes

CORR-01424 | Jupiter | People/social classes | al-Biruni | kings | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01425 | Jupiter | People/social classes | al-Biruni | viziers | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01426 | Jupiter | People/social classes | al-Biruni | nobles | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01427 | Jupiter | People/social classes | al-Biruni | magnates | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01428 | Jupiter | People/social classes | al-Biruni | lawyers | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01429 | Jupiter | People/social classes | al-Biruni | merchants | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01430 | Jupiter | People/social classes | al-Biruni | rich people | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01431 | Jupiter | People/social classes | al-Biruni | sycophants of the rich | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01696 | Jupiter | People/social classes | Abu Ma'shar | wise people | Locus: Great Introduction VII.9.1425-1454
CORR-01697 | Jupiter | People/social classes | Abu Ma'shar | doctors of law | Locus: Great Introduction VII.9.1425-1454
CORR-01698 | Jupiter | People/social classes | Abu Ma'shar | just judges | Locus: Great Introduction VII.9.1425-1454
CORR-01699 | Jupiter | People/social classes | Abu Ma'shar | kings | Locus: Great Introduction VII.9.1425-1454
CORR-01700 | Jupiter | People/social classes | Abu Ma'shar | rich people | Locus: Great Introduction VII.9.1425-1454
CORR-01701 | Jupiter | People/social classes | Abu Ma'shar | nobles | Locus: Great Introduction VII.9.1425-1454
CORR-01702 | Jupiter | People/social classes | Abu Ma'shar | magnates | Locus: Great Introduction VII.9.1425-1454
CORR-01703 | Jupiter | People/social classes | Abu Ma'shar | powerful men | Locus: Great Introduction VII.9.1425-1454
<a id="section-8-2-10"></a>
#### 8.2.10. Jupiter - Family/relations

CORR-01222 | Jupiter | Family/relations | al-Biruni | children | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01223 | Jupiter | Family/relations | al-Biruni | grandchildren | Locus: Zoller sec. 4.12.10 presenting al-Biruni
<a id="section-8-2-11"></a>
#### 8.2.11. Jupiter - Occupations/crafts

CORR-02027 | Jupiter | Occupations/crafts | Picatrix | ruling | Locus: Book III, ch. 1
CORR-02028 | Jupiter | Occupations/crafts | Picatrix | jurisprudence | Locus: Book III, ch. 1
CORR-02029 | Jupiter | Occupations/crafts | Picatrix | selling pristine merchandise | Locus: Book III, ch. 1
CORR-02502 | Jupiter | Occupations/crafts | Bonatti | law | Locus: Zoller sec. 4.12.16
CORR-02503 | Jupiter | Occupations/crafts | Bonatti | just judgment | Locus: Zoller sec. 4.12.16
CORR-02504 | Jupiter | Occupations/crafts | Bonatti | mediation and peacemaking | Locus: Zoller sec. 4.12.16
<a id="section-8-2-12"></a>
#### 8.2.12. Jupiter - Sciences/arts/learning

CORR-02520 | Jupiter | Sciences/arts/learning | Bonatti | with Saturn: magic/nigromancy, incantations, exorcisms | Locus: Zoller sec. 4.12.16
CORR-02521 | Jupiter | Sciences/arts/learning | Bonatti | with Mars: medicine and surgery | Locus: Zoller sec. 4.12.16
CORR-02522 | Jupiter | Sciences/arts/learning | Bonatti | with Sun: religion/sects and disputation | Locus: Zoller sec. 4.12.16
CORR-02523 | Jupiter | Sciences/arts/learning | Bonatti | with Venus: music and delightful sciences | Locus: Zoller sec. 4.12.16
CORR-02524 | Jupiter | Sciences/arts/learning | Bonatti | with Mercury: arithmetic, writing, philosophy, astronomy, quadrivium | Locus: Zoller sec. 4.12.16
CORR-02525 | Jupiter | Sciences/arts/learning | Bonatti | with Moon: measurement of waters and lands | Locus: Zoller sec. 4.12.16
<a id="section-8-2-13"></a>
#### 8.2.13. Jupiter - Religion/spiritual

CORR-01547 | Jupiter | Religion/spiritual | al-Biruni | Christians | Locus: Zoller sec. 4.12.14 presenting al-Biruni
CORR-01548 | Jupiter | Religion/spiritual | al-Biruni | white clothing | Locus: Zoller sec. 4.12.14 presenting al-Biruni
CORR-02025 | Jupiter | Religion/spiritual | Picatrix | faith of the One | Locus: Book III, ch. 1
CORR-04145 | Jupiter | Religion/spiritual | Ramesey | angel Zadkiel | Locus: Introduction to Judgment, planetary chapter for Jupiter
<a id="section-8-2-14"></a>
#### 8.2.14. Jupiter - Language

CORR-02021 | Jupiter | Language | Picatrix | Greek | Locus: Book III, ch. 1
<a id="section-8-2-15"></a>
#### 8.2.15. Jupiter - Body/sense/organ

CORR-00154 | Jupiter | Body/sense/organ | Valens | thighs | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00155 | Jupiter | Body/sense/organ | Valens | feet | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00156 | Jupiter | Body/sense/organ | Valens | sperm | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00157 | Jupiter | Body/sense/organ | Valens | uterus | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00158 | Jupiter | Body/sense/organ | Valens | liver | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00159 | Jupiter | Body/sense/organ | Valens | right side of body | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00504 | Jupiter | Body/sense/organ | Ptolemy | sense of touch | Locus: Book III, ch. 12
CORR-00505 | Jupiter | Body/sense/organ | Ptolemy | lungs | Locus: Book III, ch. 12
CORR-00506 | Jupiter | Body/sense/organ | Ptolemy | arteries | Locus: Book III, ch. 12
CORR-00507 | Jupiter | Body/sense/organ | Ptolemy | semen | Locus: Book III, ch. 12
CORR-01084 | Jupiter | Body/sense/organ | al-Biruni | arteries | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01085 | Jupiter | Body/sense/organ | al-Biruni | sperm | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01086 | Jupiter | Body/sense/organ | al-Biruni | bone marrow | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01087 | Jupiter | Body/sense/organ | al-Biruni | heart with the Sun | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01155 | Jupiter | Body/sense/organ | al-Biruni | left ear | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01156 | Jupiter | Body/sense/organ | al-Biruni | hearing | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01157 | Jupiter | Body/sense/organ | al-Biruni | touch | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01158 | Jupiter | Body/sense/organ | al-Biruni | thighs | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01159 | Jupiter | Body/sense/organ | al-Biruni | intestines | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01160 | Jupiter | Body/sense/organ | al-Biruni | womb | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01161 | Jupiter | Body/sense/organ | al-Biruni | throat | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-02022 | Jupiter | Body/sense/organ | Picatrix | left ear | Locus: Book III, ch. 1
CORR-02023 | Jupiter | Body/sense/organ | Picatrix | liver | Locus: Book III, ch. 1
CORR-02526 | Jupiter | Body/sense/organ | Bonatti | liver | Locus: Zoller sec. 4.12.16
CORR-02527 | Jupiter | Body/sense/organ | Bonatti | stomach | Locus: Zoller sec. 4.12.16
CORR-02528 | Jupiter | Body/sense/organ | Bonatti | left ear | Locus: Zoller sec. 4.12.16
CORR-02529 | Jupiter | Body/sense/organ | Bonatti | arms | Locus: Zoller sec. 4.12.16
CORR-02530 | Jupiter | Body/sense/organ | Bonatti | lower abdomen | Locus: Zoller sec. 4.12.16
CORR-02531 | Jupiter | Body/sense/organ | Bonatti | pubic region | Locus: Zoller sec. 4.12.16
CORR-02532 | Jupiter | Body/sense/organ | Bonatti | intestines | Locus: Zoller sec. 4.12.16
<a id="section-8-2-16"></a>
#### 8.2.16. Jupiter - Bodily substance/humor

CORR-01082 | Jupiter | Bodily substance/humor | al-Biruni | air | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01083 | Jupiter | Bodily substance/humor | al-Biruni | blood | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-02024 | Jupiter | Bodily substance/humor | Picatrix | regulation of humors | Locus: Book III, ch. 1
<a id="section-8-2-17"></a>
#### 8.2.17. Jupiter - Disease/affliction

CORR-01419 | Jupiter | Disease/affliction | al-Biruni | sickness | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01420 | Jupiter | Disease/affliction | al-Biruni | fatigue | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01421 | Jupiter | Disease/affliction | al-Biruni | fever | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01422 | Jupiter | Disease/affliction | al-Biruni | death in childbirth | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01423 | Jupiter | Disease/affliction | al-Biruni | Caesarean section | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-02505 | Jupiter | Disease/affliction | Bonatti | diseases from moderately increased blood | Locus: Zoller sec. 4.12.16
<a id="section-8-2-18"></a>
#### 8.2.18. Jupiter - Age/life stage

CORR-00571 | Jupiter | Age/life stage | Ptolemy | later adulthood, approximately 12 years | Locus: Book IV, ch. 10
CORR-01162 | Jupiter | Age/life stage | al-Biruni | middle age | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-02501 | Jupiter | Age/life stage | Bonatti | youth into mature adulthood; approximately 14/21 to 40/45 in the presented passage | Locus: Zoller sec. 4.12.16
<a id="section-8-2-19"></a>
#### 8.2.19. Jupiter - Physiognomy

CORR-01224 | Jupiter | Physiognomy | al-Biruni | fine figure | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01225 | Jupiter | Physiognomy | al-Biruni | round face | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01226 | Jupiter | Physiognomy | al-Biruni | thick prominent nose | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01227 | Jupiter | Physiognomy | al-Biruni | large eyes | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01228 | Jupiter | Physiognomy | al-Biruni | frank look | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01229 | Jupiter | Physiognomy | al-Biruni | small beard | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01230 | Jupiter | Physiognomy | al-Biruni | abundant curly reddish hair | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-03088 | Jupiter | Physiognomy | Lilly | A pure | Locus: Book I, ch. 9 - Occidentall
CORR-03089 | Jupiter | Physiognomy | Lilly | lovely Complexion | Locus: Book I, ch. 9 - Occidentall
CORR-03090 | Jupiter | Physiognomy | Lilly | the stature more short | Locus: Book I, ch. 9 - Occidentall
CORR-03091 | Jupiter | Physiognomy | Lilly | the Hair a light Brown | Locus: Book I, ch. 9 - Occidentall
CORR-03092 | Jupiter | Physiognomy | Lilly | or near a dark Flaxen | Locus: Book I, ch. 9 - Occidentall
CORR-03093 | Jupiter | Physiognomy | Lilly | smooth | Locus: Book I, ch. 9 - Occidentall
CORR-03094 | Jupiter | Physiognomy | Lilly | bald about the Temple or Forehead. men & their quality in general He signifies Judges | Locus: Book I, ch. 9 - Occidentall
CORR-03095 | Jupiter | Physiognomy | Lilly | Senators | Locus: Book I, ch. 9 - Occidentall
CORR-03096 | Jupiter | Physiognomy | Lilly | Councellours | Locus: Book I, ch. 9 - Occidentall
CORR-03097 | Jupiter | Physiognomy | Lilly | Ecclesiasticall men | Locus: Book I, ch. 9 - Occidentall
CORR-03098 | Jupiter | Physiognomy | Lilly | Bishops | Locus: Book I, ch. 9 - Occidentall
CORR-03099 | Jupiter | Physiognomy | Lilly | Priests | Locus: Book I, ch. 9 - Occidentall
CORR-03100 | Jupiter | Physiognomy | Lilly | ministers | Locus: Book I, ch. 9 - Occidentall
CORR-03101 | Jupiter | Physiognomy | Lilly | Cardinals | Locus: Book I, ch. 9 - Occidentall
CORR-03102 | Jupiter | Physiognomy | Lilly | Chancellours | Locus: Book I, ch. 9 - Occidentall
CORR-03103 | Jupiter | Physiognomy | Lilly | Doctors of the Civill Law | Locus: Book I, ch. 9 - Occidentall
CORR-03104 | Jupiter | Physiognomy | Lilly | young Schollers | Locus: Book I, ch. 9 - Occidentall
CORR-03105 | Jupiter | Physiognomy | Lilly | Students in an University or College | Locus: Book I, ch. 9 - Occidentall
CORR-03106 | Jupiter | Physiognomy | Lilly | Lawyers. Clothiers | Locus: Book I, ch. 9 - Occidentall
CORR-03107 | Jupiter | Physiognomy | Lilly | Wollen-Drapers | Locus: Book I, ch. 9 - Occidentall
<a id="section-8-2-20"></a>
#### 8.2.20. Jupiter - Color

CORR-00162 | Jupiter | Color | Valens | grey tending toward white | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00414 | Jupiter | Color | Ptolemy | white | Locus: Book II, ch. 9, eclipse coloration
CORR-00596 | Jupiter | Color | al-Biruni | dust-colored | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00597 | Jupiter | Color | al-Biruni | white mixed with yellow and brown | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00598 | Jupiter | Color | al-Biruni | shining/glittering | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02063 | Jupiter | Color | Picatrix | red fading toward white | Locus: Book III, ch. 1
CORR-02342 | Jupiter | Color | Picatrix | green | Locus: Book III, ch. 3 | Discrepancy: D7
CORR-02533 | Jupiter | Color | Bonatti | ashen | Locus: Zoller sec. 4.12.16
CORR-02534 | Jupiter | Color | Bonatti | green | Locus: Zoller sec. 4.12.16
CORR-03087 | Jupiter | Color | Lilly | great eyes, the body more fleshy, usually some mole or scar in the right foot. | Locus: Book I, ch. 9 - Colour
CORR-04071 | Jupiter | Color | Lilly | bright clear azure | Locus: Book I, planetary chapter for Jupiter
<a id="section-8-2-21"></a>
#### 8.2.21. Jupiter - Taste

CORR-00163 | Jupiter | Taste | Valens | sweet | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00593 | Jupiter | Taste | al-Biruni | sweet | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00594 | Jupiter | Taste | al-Biruni | bittersweet | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00595 | Jupiter | Taste | al-Biruni | delicious | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02030 | Jupiter | Taste | Picatrix | sweet | Locus: Book III, ch. 1
CORR-02535 | Jupiter | Taste | Bonatti | sweet | Locus: Zoller sec. 4.12.16
CORR-03108 | Jupiter | Taste | Lilly | He governeth the Sweet or well sented Odours | Locus: Book I, ch. 9
CORR-03109 | Jupiter | Taste | Lilly | or that Odour which in smell is no way extream or offensive. #### Colours sea-green or Blew | Locus: Book I, ch. 9
CORR-03110 | Jupiter | Taste | Lilly | Purple | Locus: Book I, ch. 9
CORR-03111 | Jupiter | Taste | Lilly | Ash-colour | Locus: Book I, ch. 9
CORR-03112 | Jupiter | Taste | Lilly | a mixt Yellow | Locus: Book I, ch. 9
CORR-03113 | Jupiter | Taste | Lilly | Green | Locus: Book I, ch. 9
<a id="section-8-2-22"></a>
#### 8.2.22. Jupiter - Clothing/fabric

CORR-02026 | Jupiter | Clothing/fabric | Picatrix | expensive white garments | Locus: Book III, ch. 1
CORR-02343 | Jupiter | Clothing/fabric | Picatrix | green silk | Locus: Book III, ch. 3
<a id="section-8-2-23"></a>
#### 8.2.23. Jupiter - Metal

CORR-00160 | Jupiter | Metal | Valens | tin | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00813 | Jupiter | Metal | al-Biruni | tin | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00814 | Jupiter | Metal | al-Biruni | white lead | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00815 | Jupiter | Metal | al-Biruni | fine brass | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02036 | Jupiter | Metal | Picatrix | tin | Locus: Book III, ch. 1
<a id="section-8-2-24"></a>
#### 8.2.24. Jupiter - Mineral/ore

CORR-00816 | Jupiter | Mineral/ore | al-Biruni | marcasite | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00817 | Jupiter | Mineral/ore | al-Biruni | tutty | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00818 | Jupiter | Mineral/ore | al-Biruni | sulphur | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00819 | Jupiter | Mineral/ore | al-Biruni | red arsenic | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02037 | Jupiter | Mineral/ore | Picatrix | calamine | Locus: Book III, ch. 1
<a id="section-8-2-25"></a>
#### 8.2.25. Jupiter - Stone/gem

CORR-00820 | Jupiter | Stone/gem | al-Biruni | white and yellow stones | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00821 | Jupiter | Stone/gem | al-Biruni | stones found in ox-gall | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00822 | Jupiter | Stone/gem | al-Biruni | diamond | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00823 | Jupiter | Stone/gem | al-Biruni | jewels worn by people | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02033 | Jupiter | Stone/gem | Picatrix | emerald | Locus: Book III, ch. 1
CORR-02034 | Jupiter | Stone/gem | Picatrix | white/yellow crystalline stones | Locus: Book III, ch. 1
CORR-02035 | Jupiter | Stone/gem | Picatrix | shining precious white stones | Locus: Book III, ch. 1
<a id="section-8-2-26"></a>
#### 8.2.26. Jupiter - Tree

CORR-02038 | Jupiter | Tree | Picatrix | walnut | Locus: Book III, ch. 1
CORR-02039 | Jupiter | Tree | Picatrix | hazelnut | Locus: Book III, ch. 1
CORR-02040 | Jupiter | Tree | Picatrix | pine | Locus: Book III, ch. 1
CORR-02041 | Jupiter | Tree | Picatrix | pistachio | Locus: Book III, ch. 1
CORR-02042 | Jupiter | Tree | Picatrix | fruit-bearing trees | Locus: Book III, ch. 1
CORR-02043 | Jupiter | Tree | Picatrix | shell-fruited trees | Locus: Book III, ch. 1
<a id="section-8-2-27"></a>
#### 8.2.27. Jupiter - Herb/plant/crop

CORR-00900 | Jupiter | Herb/plant/crop | al-Biruni | peach | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00901 | Jupiter | Herb/plant/crop | al-Biruni | fig | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00902 | Jupiter | Herb/plant/crop | al-Biruni | apricot | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00903 | Jupiter | Herb/plant/crop | al-Biruni | pear | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00904 | Jupiter | Herb/plant/crop | al-Biruni | lote fruit | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00905 | Jupiter | Herb/plant/crop | al-Biruni | roses | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00906 | Jupiter | Herb/plant/crop | al-Biruni | sweet-smelling flowers | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00907 | Jupiter | Herb/plant/crop | al-Biruni | tall fragrant herbs | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00908 | Jupiter | Herb/plant/crop | al-Biruni | plants with windborne seeds | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-02044 | Jupiter | Herb/plant/crop | Picatrix | white mint | Locus: Book III, ch. 1
CORR-02045 | Jupiter | Herb/plant/crop | Picatrix | fruitful/fragrant herbs | Locus: Book III, ch. 1
CORR-04247 | Jupiter | Herb/plant/crop | Ramesey | as are helpfull to obstructions of the Liver | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04248 | Jupiter | Herb/plant/crop | Ramesey | etc. The Almond-tree | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04249 | Jupiter | Herb/plant/crop | Ramesey | Hazel | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04250 | Jupiter | Herb/plant/crop | Ramesey | Fig-tree | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04251 | Jupiter | Herb/plant/crop | Ramesey | Olive-tree | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04252 | Jupiter | Herb/plant/crop | Ramesey | Oak | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04253 | Jupiter | Herb/plant/crop | Ramesey | Cherry-tree | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04254 | Jupiter | Herb/plant/crop | Ramesey | Ash | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04255 | Jupiter | Herb/plant/crop | Ramesey | Goosberry tree | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04256 | Jupiter | Herb/plant/crop | Ramesey | Pine-tree | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04257 | Jupiter | Herb/plant/crop | Ramesey | Coral-tree | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04258 | Jupiter | Herb/plant/crop | Ramesey | Pear-tree | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04259 | Jupiter | Herb/plant/crop | Ramesey | Birch-tree | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04260 | Jupiter | Herb/plant/crop | Ramesey | Ivy | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04261 | Jupiter | Herb/plant/crop | Ramesey | Vine | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04262 | Jupiter | Herb/plant/crop | Ramesey | Mulberry-tree | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04263 | Jupiter | Herb/plant/crop | Ramesey | etc. Of Birds | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04264 | Jupiter | Herb/plant/crop | Ramesey | he ruleth the Eagle | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04265 | Jupiter | Herb/plant/crop | Ramesey | Peacock | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04266 | Jupiter | Herb/plant/crop | Ramesey | Phesant | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04267 | Jupiter | Herb/plant/crop | Ramesey | Partridge | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04268 | Jupiter | Herb/plant/crop | Ramesey | Stock-dove | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04269 | Jupiter | Herb/plant/crop | Ramesey | Snipe | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04270 | Jupiter | Herb/plant/crop | Ramesey | Stork | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04271 | Jupiter | Herb/plant/crop | Ramesey | Lark | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04272 | Jupiter | Herb/plant/crop | Ramesey | Bees etc. The Topaz | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04273 | Jupiter | Herb/plant/crop | Ramesey | Amithest | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04274 | Jupiter | Herb/plant/crop | Ramesey | Marble | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04275 | Jupiter | Herb/plant/crop | Ramesey | Emrald | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04276 | Jupiter | Herb/plant/crop | Ramesey | Chrystal | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04277 | Jupiter | Herb/plant/crop | Ramesey | Saphir | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04278 | Jupiter | Herb/plant/crop | Ramesey | Hyacinth | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04279 | Jupiter | Herb/plant/crop | Ramesey | Bezoar | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04280 | Jupiter | Herb/plant/crop | Ramesey | Freestone etc. Tin | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04281 | Jupiter | Herb/plant/crop | Ramesey | Pewter etc. The Whale | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04282 | Jupiter | Herb/plant/crop | Ramesey | Serpent | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04283 | Jupiter | Herb/plant/crop | Ramesey | Dolphin etc. The Sheep | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04284 | Jupiter | Herb/plant/crop | Ramesey | Unicorn | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04285 | Jupiter | Herb/plant/crop | Ramesey | Doe | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04286 | Jupiter | Herb/plant/crop | Ramesey | Hart | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04287 | Jupiter | Herb/plant/crop | Ramesey | Stag | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04288 | Jupiter | Herb/plant/crop | Ramesey | Ox | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04289 | Jupiter | Herb/plant/crop | Ramesey | Elephant | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04290 | Jupiter | Herb/plant/crop | Ramesey | all such | Locus: An Introduction to the Judgment of the Stars, ch. 2
<a id="section-8-2-28"></a>
#### 8.2.28. Jupiter - Food/fruit/grain/drink

CORR-00824 | Jupiter | Food/fruit/grain/drink | al-Biruni | wild pomegranate | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00825 | Jupiter | Food/fruit/grain/drink | al-Biruni | apple | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00826 | Jupiter | Food/fruit/grain/drink | al-Biruni | wheat | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00827 | Jupiter | Food/fruit/grain/drink | al-Biruni | barley | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00828 | Jupiter | Food/fruit/grain/drink | al-Biruni | rice | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00829 | Jupiter | Food/fruit/grain/drink | al-Biruni | durra | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00830 | Jupiter | Food/fruit/grain/drink | al-Biruni | chickpeas | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00831 | Jupiter | Food/fruit/grain/drink | al-Biruni | sesame | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00957 | Jupiter | Food/fruit/grain/drink | al-Biruni | moderately hot/moist profitable foods | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00958 | Jupiter | Food/fruit/grain/drink | al-Biruni | agreeable foods | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00959 | Jupiter | Food/fruit/grain/drink | al-Biruni | fruits | Locus: Zoller sec. 4.12.6 presenting al-Biruni
<a id="section-8-2-29"></a>
#### 8.2.29. Jupiter - Incense/aromatic/spice

CORR-02046 | Jupiter | Incense/aromatic/spice | Picatrix | saffron | Locus: Book III, ch. 1
CORR-02047 | Jupiter | Incense/aromatic/spice | Picatrix | yellow sandalwood | Locus: Book III, ch. 1
CORR-02048 | Jupiter | Incense/aromatic/spice | Picatrix | musk | Locus: Book III, ch. 1
CORR-02049 | Jupiter | Incense/aromatic/spice | Picatrix | camphor | Locus: Book III, ch. 1
CORR-02050 | Jupiter | Incense/aromatic/spice | Picatrix | amber | Locus: Book III, ch. 1
CORR-02051 | Jupiter | Incense/aromatic/spice | Picatrix | mace | Locus: Book III, ch. 1
CORR-02344 | Jupiter | Incense/aromatic/spice | Picatrix | amber | Locus: Book III, ch. 3
CORR-02345 | Jupiter | Incense/aromatic/spice | Picatrix | aloes; pleasant balanced suffumigation | Locus: Book III, ch. 3
<a id="section-8-2-30"></a>
#### 8.2.30. Jupiter - Animal/quadruped

CORR-00998 | Jupiter | Animal/quadruped | al-Biruni | human being | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-00999 | Jupiter | Animal/quadruped | al-Biruni | domestic animals | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01000 | Jupiter | Animal/quadruped | al-Biruni | cloven-hoofed animals | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01001 | Jupiter | Animal/quadruped | al-Biruni | sheep | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01002 | Jupiter | Animal/quadruped | al-Biruni | ox | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01003 | Jupiter | Animal/quadruped | al-Biruni | deer | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01004 | Jupiter | Animal/quadruped | al-Biruni | speckled/beautiful animals | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01005 | Jupiter | Animal/quadruped | al-Biruni | edible animals | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01006 | Jupiter | Animal/quadruped | al-Biruni | trained animals | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01007 | Jupiter | Animal/quadruped | al-Biruni | lion | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01008 | Jupiter | Animal/quadruped | al-Biruni | cheetah | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01009 | Jupiter | Animal/quadruped | al-Biruni | leopard | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-02052 | Jupiter | Animal/quadruped | Picatrix | clean beautiful sacrificial animals | Locus: Book III, ch. 1
CORR-02053 | Jupiter | Animal/quadruped | Picatrix | camels | Locus: Book III, ch. 1
CORR-02054 | Jupiter | Animal/quadruped | Picatrix | beavers | Locus: Book III, ch. 1
CORR-02055 | Jupiter | Animal/quadruped | Picatrix | stags | Locus: Book III, ch. 1
CORR-02056 | Jupiter | Animal/quadruped | Picatrix | gazelles | Locus: Book III, ch. 1
CORR-03114 | Jupiter | Animal/quadruped | Lilly | The sheep | Locus: Book I, ch. 9
CORR-03115 | Jupiter | Animal/quadruped | Lilly | the Heart or Stag | Locus: Book I, ch. 9
CORR-03116 | Jupiter | Animal/quadruped | Lilly | the Doe | Locus: Book I, ch. 9
CORR-03117 | Jupiter | Animal/quadruped | Lilly | the Oxe | Locus: Book I, ch. 9
CORR-03118 | Jupiter | Animal/quadruped | Lilly | Elephant | Locus: Book I, ch. 9
CORR-03119 | Jupiter | Animal/quadruped | Lilly | Dragon | Locus: Book I, ch. 9
CORR-03120 | Jupiter | Animal/quadruped | Lilly | Tyger | Locus: Book I, ch. 9
CORR-03121 | Jupiter | Animal/quadruped | Lilly | Unicorne | Locus: Book I, ch. 9
CORR-03122 | Jupiter | Animal/quadruped | Lilly | those Beasts which are Mild | Locus: Book I, ch. 9
CORR-03123 | Jupiter | Animal/quadruped | Lilly | Gentle | Locus: Book I, ch. 9
CORR-03124 | Jupiter | Animal/quadruped | Lilly | yet of great benefit to Mankind | Locus: Book I, ch. 9
CORR-03125 | Jupiter | Animal/quadruped | Lilly | are appropriate to him. Birds The Stork | Locus: Book I, ch. 9
CORR-03126 | Jupiter | Animal/quadruped | Lilly | the Snipe | Locus: Book I, ch. 9
CORR-03127 | Jupiter | Animal/quadruped | Lilly | the Lark | Locus: Book I, ch. 9
CORR-03128 | Jupiter | Animal/quadruped | Lilly | the Eagle | Locus: Book I, ch. 9
CORR-03129 | Jupiter | Animal/quadruped | Lilly | the stock-dove | Locus: Book I, ch. 9
CORR-03130 | Jupiter | Animal/quadruped | Lilly | the Partridge | Locus: Book I, ch. 9
CORR-03131 | Jupiter | Animal/quadruped | Lilly | Bees | Locus: Book I, ch. 9
CORR-03132 | Jupiter | Animal/quadruped | Lilly | Pheasant | Locus: Book I, ch. 9
CORR-03133 | Jupiter | Animal/quadruped | Lilly | Peacock | Locus: Book I, ch. 9
CORR-03134 | Jupiter | Animal/quadruped | Lilly | the Hen | Locus: Book I, ch. 9
CORR-04291 | Jupiter | Animal/quadruped | Ramesey | as are beneficial | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04292 | Jupiter | Animal/quadruped | Ramesey | usefull to mankinde. Churches | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04293 | Jupiter | Animal/quadruped | Ramesey | neat | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04294 | Jupiter | Animal/quadruped | Ramesey | curious | Locus: An Introduction to the Judgment of the Stars, ch. 2
<a id="section-8-2-31"></a>
#### 8.2.31. Jupiter - Bird

CORR-01071 | Jupiter | Bird | al-Biruni | straight-beaked birds | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01072 | Jupiter | Bird | al-Biruni | grain-eating birds | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01073 | Jupiter | Bird | al-Biruni | nonblack birds | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01074 | Jupiter | Bird | al-Biruni | pigeon | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01075 | Jupiter | Bird | al-Biruni | francolin | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01076 | Jupiter | Bird | al-Biruni | peacock | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01077 | Jupiter | Bird | al-Biruni | domestic fowl | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01078 | Jupiter | Bird | al-Biruni | hoopoe | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01079 | Jupiter | Bird | al-Biruni | lark | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-02057 | Jupiter | Bird | Picatrix | peacock | Locus: Book III, ch. 1
CORR-02058 | Jupiter | Bird | Picatrix | cock | Locus: Book III, ch. 1
CORR-02059 | Jupiter | Bird | Picatrix | mountain dove | Locus: Book III, ch. 1
CORR-02060 | Jupiter | Bird | Picatrix | quail | Locus: Book III, ch. 1
<a id="section-8-2-32"></a>
#### 8.2.32. Jupiter - Reptile/insect/vermin

CORR-02061 | Jupiter | Reptile/insect/vermin | Picatrix | silkworms | Locus: Book III, ch. 1
CORR-02062 | Jupiter | Reptile/insect/vermin | Picatrix | useful insects | Locus: Book III, ch. 1
<a id="section-8-2-33"></a>
#### 8.2.33. Jupiter - Place/building/terrain

CORR-00665 | Jupiter | Place/building/terrain | al-Biruni | easily worked soil | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00737 | Jupiter | Place/building/terrain | al-Biruni | royal palaces | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00738 | Jupiter | Place/building/terrain | al-Biruni | noble mansions | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00739 | Jupiter | Place/building/terrain | al-Biruni | mosques | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00740 | Jupiter | Place/building/terrain | al-Biruni | pulpits | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00741 | Jupiter | Place/building/terrain | al-Biruni | Christian churches | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00742 | Jupiter | Place/building/terrain | al-Biruni | synagogues | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00743 | Jupiter | Place/building/terrain | al-Biruni | places of science/books | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00744 | Jupiter | Place/building/terrain | al-Biruni | teachers' houses | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00745 | Jupiter | Place/building/terrain | al-Biruni | leadworkers' hamlets | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-02031 | Jupiter | Place/building/terrain | Picatrix | prayer sites | Locus: Book III, ch. 1
CORR-02032 | Jupiter | Place/building/terrain | Picatrix | distinguished holy places | Locus: Book III, ch. 1
<a id="section-8-2-34"></a>
#### 8.2.34. Jupiter - Country/region/climate

CORR-00664 | Jupiter | Country/region/climate | al-Biruni | second climate | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00746 | Jupiter | Country/region/climate | al-Biruni | Babylon | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00747 | Jupiter | Country/region/climate | al-Biruni | Fars | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00748 | Jupiter | Country/region/climate | al-Biruni | Khurasan | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00749 | Jupiter | Country/region/climate | al-Biruni | country of the Teviks/Turks in the transmitted text | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00750 | Jupiter | Country/region/climate | al-Biruni | Berber lands of Africa to the west | Locus: Zoller sec. 4.12.3 presenting al-Biruni
<a id="section-8-2-35"></a>
#### 8.2.35. Jupiter - Weather/wind

CORR-00440 | Jupiter | Weather/wind | Ptolemy | temperate healthful weather | Locus: Book II, ch. 8
CORR-00441 | Jupiter | Weather/wind | Ptolemy | fertile moisture | Locus: Book II, ch. 8
CORR-00442 | Jupiter | Weather/wind | Ptolemy | good sailing | Locus: Book II, ch. 8
CORR-00443 | Jupiter | Weather/wind | Ptolemy | full rivers | Locus: Book II, ch. 8
CORR-00444 | Jupiter | Weather/wind | Ptolemy | fertile crops | Locus: Book II, ch. 8
CORR-04295 | Jupiter | Weather/wind | Ramesey | weather | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04296 | Jupiter | Weather/wind | Ramesey | serenity | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04297 | Jupiter | Weather/wind | Ramesey | temperate ayr etc. He ruleth the North | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04298 | Jupiter | Weather/wind | Ramesey | North-east winds. He ruleth of the Celestial signs | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04299 | Jupiter | Weather/wind | Ramesey | Sagittary | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04300 | Jupiter | Weather/wind | Ramesey | Pisces | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04301 | Jupiter | Weather/wind | Ramesey | Sagittary by day | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04302 | Jupiter | Weather/wind | Ramesey | Pisces by night | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04303 | Jupiter | Weather/wind | Ramesey | the meaning thereof is | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04304 | Jupiter | Weather/wind | Ramesey | that if Jupiter be significators in the Revolution of any year | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04305 | Jupiter | Weather/wind | Ramesey | being by day | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04306 | Jupiter | Weather/wind | Ramesey | in Sagittary | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04307 | Jupiter | Weather/wind | Ramesey | he is so much the more fortified | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04308 | Jupiter | Weather/wind | Ramesey | in Pisces in a Nocturnal Revolution etc. He ruleth the fiery triplicity by night | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04309 | Jupiter | Weather/wind | Ramesey | so that if Jupiter be in the 20. D of Aries | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04310 | Jupiter | Weather/wind | Ramesey | or the 10. Deg. Of Leo in any Diurnal Revolution | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04311 | Jupiter | Weather/wind | Ramesey | he shall be accounted peregrine | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04312 | Jupiter | Weather/wind | Ramesey | as not having any dignity there | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04313 | Jupiter | Weather/wind | Ramesey | not being in his house | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04314 | Jupiter | Weather/wind | Ramesey | exaltation | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04315 | Jupiter | Weather/wind | Ramesey | term | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04316 | Jupiter | Weather/wind | Ramesey | triplicity or face | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04317 | Jupiter | Weather/wind | Ramesey | in a Nocturnal Revolution he had not been peregrine | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04318 | Jupiter | Weather/wind | Ramesey | Virgo | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04319 | Jupiter | Weather/wind | Ramesey | for that it is opposite to the sign of his exaltation | Locus: An Introduction to the Judgment of the Stars, ch. 2
CORR-04320 | Jupiter | Weather/wind | Ramesey | discretion. His | Locus: An Introduction to the Judgment of the Stars, ch. 2
<a id="section-8-2-36"></a>
#### 8.2.36. Jupiter - Day/hour/time

CORR-00662 | Jupiter | Day/hour/time | al-Biruni | Thursday | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00663 | Jupiter | Day/hour/time | al-Biruni | Monday night | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-04072 | Jupiter | Day/hour/time | Lilly | Thursday | Locus: Book I, planetary chapter for Jupiter
CORR-04144 | Jupiter | Day/hour/time | Ramesey | Thursday | Locus: Introduction to Judgment, planetary chapter for Jupiter
<a id="section-8-2-37"></a>
#### 8.2.37. Jupiter - Talismanic image/iconography

CORR-02410 | Jupiter | Talismanic image/iconography | Picatrix | Apollonius: man seated on an eagle, wrapped in cloth | Locus: Book II, ch. 10
CORR-02411 | Jupiter | Talismanic image/iconography | Picatrix | Picatrix: lion-faced, bird-footed man over a seven-headed dragon with a dart | Locus: Book II, ch. 10
CORR-02412 | Jupiter | Talismanic image/iconography | Picatrix | Mercurius: cloth-wrapped man riding a dragon with lance/dart | Locus: Book II, ch. 10
CORR-02413 | Jupiter | Talismanic image/iconography | Picatrix | other sages: man riding an eagle, holding cloth and nuts, yellow clothing | Locus: Book II, ch. 10
<a id="section-8-2-38"></a>
#### 8.2.38. Jupiter - Friends/enemies

CORR-04146 | Jupiter | Friends/enemies | Ramesey | friends: Saturn, Sun, Venus, Mercury, Moon | Locus: Introduction to Judgment, planetary chapter for Jupiter
CORR-04147 | Jupiter | Friends/enemies | Ramesey | enemy: Mars | Locus: Introduction to Judgment, planetary chapter for Jupiter
<a id="section-8-2-39"></a>
#### 8.2.39. Jupiter - Orb/timing/lifespan

CORR-02536 | Jupiter | Orb/timing/lifespan | Bonatti | orb: 9 degrees | Locus: Zoller sec. 4.12.16
CORR-04321 | Jupiter | Orb/timing/lifespan | Ramesey | orb: 9 | Locus: An Introduction to the Judgment of the Stars, ch. 2
<a id="section-8-3"></a>
### 8.3. Mars

Correspondences for Mars. Related evidence: [recurrence](#section-7-3); [missing-evidence matrix](#section-9-3); [discrepancies](#section-6).

<a id="section-8-3-1"></a>
#### 8.3.1. Mars - Fundamental nature/quality

CORR-00350 | Mars | Fundamental nature/quality | Ptolemy | drying | Locus: Book I, ch. 4, Of the Power of the Planets
CORR-00351 | Mars | Fundamental nature/quality | Ptolemy | strongly heating | Locus: Book I, ch. 4, Of the Power of the Planets
CORR-00409 | Mars | Fundamental nature/quality | Ptolemy | first appearance to first station: moist phase | Locus: Book I, ch. 8
CORR-00410 | Mars | Fundamental nature/quality | Ptolemy | first station to evening rising: warm phase | Locus: Book I, ch. 8
CORR-00411 | Mars | Fundamental nature/quality | Ptolemy | evening rising to second station: dry phase | Locus: Book I, ch. 8
CORR-00412 | Mars | Fundamental nature/quality | Ptolemy | second station to disappearance: cold phase | Locus: Book I, ch. 8
CORR-00599 | Mars | Fundamental nature/quality | al-Biruni | extremely hot | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00600 | Mars | Fundamental nature/quality | al-Biruni | extremely dry | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-01713 | Mars | Fundamental nature/quality | Abu Ma'shar | fiery | Locus: Great Introduction VII.9.1456-1488
CORR-01714 | Mars | Fundamental nature/quality | Abu Ma'shar | hot | Locus: Great Introduction VII.9.1456-1488
CORR-01715 | Mars | Fundamental nature/quality | Abu Ma'shar | dry | Locus: Great Introduction VII.9.1456-1488
CORR-01716 | Mars | Fundamental nature/quality | Abu Ma'shar | choleric | Locus: Great Introduction VII.9.1456-1488
CORR-02540 | Mars | Fundamental nature/quality | Bonatti | excessive heat | Locus: Zoller sec. 4.12.17
CORR-02541 | Mars | Fundamental nature/quality | Bonatti | excessive dryness | Locus: Zoller sec. 4.12.17
CORR-02542 | Mars | Fundamental nature/quality | Bonatti | fiery | Locus: Zoller sec. 4.12.17
CORR-02543 | Mars | Fundamental nature/quality | Bonatti | choleric | Locus: Zoller sec. 4.12.17
CORR-04073 | Mars | Fundamental nature/quality | Lilly | hot | Locus: Book I, planetary chapter for Mars
CORR-04074 | Mars | Fundamental nature/quality | Lilly | dry | Locus: Book I, planetary chapter for Mars
CORR-04075 | Mars | Fundamental nature/quality | Lilly | fiery | Locus: Book I, planetary chapter for Mars
CORR-04076 | Mars | Fundamental nature/quality | Lilly | choleric | Locus: Book I, planetary chapter for Mars
CORR-04148 | Mars | Fundamental nature/quality | Ramesey | masculine | Locus: Introduction to Judgment, planetary chapter for Mars
CORR-04149 | Mars | Fundamental nature/quality | Ramesey | nocturnal | Locus: Introduction to Judgment, planetary chapter for Mars
CORR-04150 | Mars | Fundamental nature/quality | Ramesey | hot | Locus: Introduction to Judgment, planetary chapter for Mars
CORR-04151 | Mars | Fundamental nature/quality | Ramesey | dry | Locus: Introduction to Judgment, planetary chapter for Mars
CORR-04152 | Mars | Fundamental nature/quality | Ramesey | fiery | Locus: Introduction to Judgment, planetary chapter for Mars
CORR-04153 | Mars | Fundamental nature/quality | Ramesey | choleric | Locus: Introduction to Judgment, planetary chapter for Mars
<a id="section-8-3-2"></a>
#### 8.3.2. Mars - Benefic/malefic status

CORR-00361 | Mars | Benefic/malefic status | Ptolemy | malefic | Locus: Book I, ch. 5
CORR-00601 | Mars | Benefic/malefic status | al-Biruni | lesser malefic | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02539 | Mars | Benefic/malefic status | Bonatti | malefic | Locus: Zoller sec. 4.12.17
CORR-04079 | Mars | Benefic/malefic status | Lilly | lesser infortune / malefic | Locus: Book I, planetary chapter for Mars
CORR-04154 | Mars | Benefic/malefic status | Ramesey | malefic / infortune | Locus: Introduction to Judgment, planetary chapter for Mars
<a id="section-8-3-3"></a>
#### 8.3.3. Mars - Gender/sex

CORR-00367 | Mars | Gender/sex | Ptolemy | masculine | Locus: Book I, ch. 6
CORR-00379 | Mars | Gender/sex | Ptolemy | eastern-quadrant placement masculinizes | Locus: Book I, ch. 6
CORR-00380 | Mars | Gender/sex | Ptolemy | western-quadrant placement feminizes | Locus: Book I, ch. 6
CORR-00602 | Mars | Gender/sex | al-Biruni | masculine; some authorities say feminine | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02537 | Mars | Gender/sex | Bonatti | masculine | Locus: Zoller sec. 4.12.17
CORR-04077 | Mars | Gender/sex | Lilly | masculine | Locus: Book I, planetary chapter for Mars
<a id="section-8-3-4"></a>
#### 8.3.4. Mars - Sect/day-night

CORR-00236 | Mars | Sect/day-night | Valens | night sect | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00392 | Mars | Sect/day-night | Ptolemy | nocturnal | Locus: Book I, ch. 7
CORR-00396 | Mars | Sect/day-night | Ptolemy | night coolness moderates Martial heat | Locus: Book I, ch. 7
CORR-00603 | Mars | Sect/day-night | al-Biruni | nocturnal | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02538 | Mars | Sect/day-night | Bonatti | nocturnal | Locus: Zoller sec. 4.12.17
CORR-04078 | Mars | Sect/day-night | Lilly | nocturnal | Locus: Book I, planetary chapter for Mars
<a id="section-8-3-5"></a>
#### 8.3.5. Mars - Element/humor/temperament

CORR-01094 | Mars | Element/humor/temperament | al-Biruni | upper part of fire | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01095 | Mars | Element/humor/temperament | al-Biruni | yellow bile | Locus: Zoller sec. 4.12.8 presenting al-Biruni
<a id="section-8-3-6"></a>
#### 8.3.6. Mars - Properties/form

CORR-00230 | Mars | Properties/form | Valens | hard things | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00231 | Mars | Properties/form | Valens | abrupt things | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00666 | Mars | Properties/form | al-Biruni | hot | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00667 | Mars | Properties/form | al-Biruni | hard | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00668 | Mars | Properties/form | al-Biruni | sharp | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00669 | Mars | Properties/form | al-Biruni | red | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00670 | Mars | Properties/form | al-Biruni | length | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00671 | Mars | Properties/form | al-Biruni | dryness | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00672 | Mars | Properties/form | al-Biruni | coarseness | Locus: Zoller sec. 4.12.2 presenting al-Biruni
<a id="section-8-3-7"></a>
#### 8.3.7. Mars - General significations/actions/events

CORR-00164 | Mars | General significations/actions/events | Valens | force | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00165 | Mars | General significations/actions/events | Valens | war | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00166 | Mars | General significations/actions/events | Valens | plunder | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00167 | Mars | General significations/actions/events | Valens | screams | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00168 | Mars | General significations/actions/events | Valens | violence | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00169 | Mars | General significations/actions/events | Valens | sexual excess/adultery | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00170 | Mars | General significations/actions/events | Valens | loss of property | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00171 | Mars | General significations/actions/events | Valens | banishment | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00172 | Mars | General significations/actions/events | Valens | exile | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00173 | Mars | General significations/actions/events | Valens | alienation from parents | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00174 | Mars | General significations/actions/events | Valens | capture | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00175 | Mars | General significations/actions/events | Valens | death of wives | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00176 | Mars | General significations/actions/events | Valens | abortions | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00177 | Mars | General significations/actions/events | Valens | love affairs | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00178 | Mars | General significations/actions/events | Valens | marriages | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00179 | Mars | General significations/actions/events | Valens | loss of goods | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00180 | Mars | General significations/actions/events | Valens | lies | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00181 | Mars | General significations/actions/events | Valens | vain hopes | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00182 | Mars | General significations/actions/events | Valens | armed robbery | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00183 | Mars | General significations/actions/events | Valens | banditry | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00184 | Mars | General significations/actions/events | Valens | looting | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00185 | Mars | General significations/actions/events | Valens | quarrels | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00186 | Mars | General significations/actions/events | Valens | anger | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00187 | Mars | General significations/actions/events | Valens | fighting | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00188 | Mars | General significations/actions/events | Valens | verbal abuse | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00189 | Mars | General significations/actions/events | Valens | hatred | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00190 | Mars | General significations/actions/events | Valens | lawsuits | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00191 | Mars | General significations/actions/events | Valens | violent murder | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00192 | Mars | General significations/actions/events | Valens | slashings | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00193 | Mars | General significations/actions/events | Valens | bloodshed | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00194 | Mars | General significations/actions/events | Valens | chains | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00195 | Mars | General significations/actions/events | Valens | torture | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00196 | Mars | General significations/actions/events | Valens | false oaths | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00197 | Mars | General significations/actions/events | Valens | wandering | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00198 | Mars | General significations/actions/events | Valens | difficult embassies | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00199 | Mars | General significations/actions/events | Valens | actions involving fire or iron | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00200 | Mars | General significations/actions/events | Valens | command | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00201 | Mars | General significations/actions/events | Valens | campaigns | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00202 | Mars | General significations/actions/events | Valens | leadership | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00203 | Mars | General significations/actions/events | Valens | governorships | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00204 | Mars | General significations/actions/events | Valens | hunting | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00205 | Mars | General significations/actions/events | Valens | wild game | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00206 | Mars | General significations/actions/events | Valens | falls from heights | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00207 | Mars | General significations/actions/events | Valens | falls from animals | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00445 | Mars | General significations/actions/events | Ptolemy | war | Locus: Book II, ch. 8
CORR-00446 | Mars | General significations/actions/events | Ptolemy | civil strife | Locus: Book II, ch. 8
CORR-00447 | Mars | General significations/actions/events | Ptolemy | capture | Locus: Book II, ch. 8
CORR-00448 | Mars | General significations/actions/events | Ptolemy | slavery | Locus: Book II, ch. 8
CORR-00449 | Mars | General significations/actions/events | Ptolemy | uprisings | Locus: Book II, ch. 8
CORR-00450 | Mars | General significations/actions/events | Ptolemy | anger of rulers | Locus: Book II, ch. 8
CORR-00451 | Mars | General significations/actions/events | Ptolemy | violent death | Locus: Book II, ch. 8
CORR-00452 | Mars | General significations/actions/events | Ptolemy | robbery | Locus: Book II, ch. 8
CORR-00453 | Mars | General significations/actions/events | Ptolemy | lawlessness | Locus: Book II, ch. 8
CORR-00966 | Mars | General significations/actions/events | al-Biruni | business | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00967 | Mars | General significations/actions/events | al-Biruni | passion | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-01488 | Mars | General significations/actions/events | al-Biruni | marriage | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01489 | Mars | General significations/actions/events | al-Biruni | travel | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01490 | Mars | General significations/actions/events | al-Biruni | litigation | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01491 | Mars | General significations/actions/events | al-Biruni | business ruin | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01492 | Mars | General significations/actions/events | al-Biruni | false testimony | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01493 | Mars | General significations/actions/events | al-Biruni | lust | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01494 | Mars | General significations/actions/events | al-Biruni | bad companionship | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01495 | Mars | General significations/actions/events | al-Biruni | solitude | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01496 | Mars | General significations/actions/events | al-Biruni | spite | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01497 | Mars | General significations/actions/events | al-Biruni | trickery | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01718 | Mars | General significations/actions/events | Abu Ma'shar | youth | Locus: Great Introduction VII.9.1456-1488
CORR-01719 | Mars | General significations/actions/events | Abu Ma'shar | strength | Locus: Great Introduction VII.9.1456-1488
CORR-01720 | Mars | General significations/actions/events | Abu Ma'shar | sharp mind | Locus: Great Introduction VII.9.1456-1488
CORR-01721 | Mars | General significations/actions/events | Abu Ma'shar | fire | Locus: Great Introduction VII.9.1456-1488
CORR-01722 | Mars | General significations/actions/events | Abu Ma'shar | burning | Locus: Great Introduction VII.9.1456-1488
CORR-01723 | Mars | General significations/actions/events | Abu Ma'shar | sudden events | Locus: Great Introduction VII.9.1456-1488
CORR-01724 | Mars | General significations/actions/events | Abu Ma'shar | war | Locus: Great Introduction VII.9.1456-1488
CORR-01725 | Mars | General significations/actions/events | Abu Ma'shar | injustice | Locus: Great Introduction VII.9.1456-1488
CORR-01726 | Mars | General significations/actions/events | Abu Ma'shar | subjugation | Locus: Great Introduction VII.9.1456-1488
CORR-01727 | Mars | General significations/actions/events | Abu Ma'shar | killing | Locus: Great Introduction VII.9.1456-1488
CORR-01728 | Mars | General significations/actions/events | Abu Ma'shar | fighting | Locus: Great Introduction VII.9.1456-1488
CORR-01729 | Mars | General significations/actions/events | Abu Ma'shar | courage | Locus: Great Introduction VII.9.1456-1488
CORR-01730 | Mars | General significations/actions/events | Abu Ma'shar | glory | Locus: Great Introduction VII.9.1456-1488
CORR-01731 | Mars | General significations/actions/events | Abu Ma'shar | weapons | Locus: Great Introduction VII.9.1456-1488
CORR-01732 | Mars | General significations/actions/events | Abu Ma'shar | robbery | Locus: Great Introduction VII.9.1456-1488
CORR-01733 | Mars | General significations/actions/events | Abu Ma'shar | burglary | Locus: Great Introduction VII.9.1456-1488
CORR-01734 | Mars | General significations/actions/events | Abu Ma'shar | anger | Locus: Great Introduction VII.9.1456-1488
CORR-01735 | Mars | General significations/actions/events | Abu Ma'shar | lawsuits | Locus: Great Introduction VII.9.1456-1488
CORR-01736 | Mars | General significations/actions/events | Abu Ma'shar | violence | Locus: Great Introduction VII.9.1456-1488
CORR-01737 | Mars | General significations/actions/events | Abu Ma'shar | harshness | Locus: Great Introduction VII.9.1456-1488
CORR-01738 | Mars | General significations/actions/events | Abu Ma'shar | lies | Locus: Great Introduction VII.9.1456-1488
CORR-01739 | Mars | General significations/actions/events | Abu Ma'shar | slander | Locus: Great Introduction VII.9.1456-1488
CORR-01740 | Mars | General significations/actions/events | Abu Ma'shar | false oaths | Locus: Great Introduction VII.9.1456-1488
CORR-01741 | Mars | General significations/actions/events | Abu Ma'shar | prison | Locus: Great Introduction VII.9.1456-1488
CORR-01742 | Mars | General significations/actions/events | Abu Ma'shar | captivity | Locus: Great Introduction VII.9.1456-1488
CORR-01743 | Mars | General significations/actions/events | Abu Ma'shar | fornication | Locus: Great Introduction VII.9.1456-1488
CORR-01744 | Mars | General significations/actions/events | Abu Ma'shar | menstruation | Locus: Great Introduction VII.9.1456-1488
CORR-01745 | Mars | General significations/actions/events | Abu Ma'shar | divorce | Locus: Great Introduction VII.9.1456-1488
CORR-01746 | Mars | General significations/actions/events | Abu Ma'shar | abortion | Locus: Great Introduction VII.9.1456-1488
CORR-02064 | Mars | General significations/actions/events | Picatrix | attractive power | Locus: Book III, ch. 1
CORR-02065 | Mars | General significations/actions/events | Picatrix | natural science | Locus: Book III, ch. 1
CORR-02066 | Mars | General significations/actions/events | Picatrix | surgery | Locus: Book III, ch. 1
CORR-02067 | Mars | General significations/actions/events | Picatrix | taming wild beasts | Locus: Book III, ch. 1
CORR-02068 | Mars | General significations/actions/events | Picatrix | tooth extraction | Locus: Book III, ch. 1
CORR-02069 | Mars | General significations/actions/events | Picatrix | bloodletting | Locus: Book III, ch. 1
CORR-02070 | Mars | General significations/actions/events | Picatrix | circumcision | Locus: Book III, ch. 1
CORR-02071 | Mars | General significations/actions/events | Picatrix | anger | Locus: Book III, ch. 1
CORR-02072 | Mars | General significations/actions/events | Picatrix | war | Locus: Book III, ch. 1
CORR-02546 | Mars | General significations/actions/events | Bonatti | blood/reddening in fetal development | Locus: Zoller sec. 4.12.17
CORR-02547 | Mars | General significations/actions/events | Bonatti | pilgrimage/long journeys with dangers | Locus: Zoller sec. 4.12.17
CORR-02548 | Mars | General significations/actions/events | Bonatti | robbery and harmful journey events | Locus: Zoller sec. 4.12.17
<a id="section-8-3-8"></a>
#### 8.3.8. Mars - Manners/character

CORR-01327 | Mars | Manners/character | al-Biruni | confused opinions | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01328 | Mars | Manners/character | al-Biruni | ignorant | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01329 | Mars | Manners/character | al-Biruni | rash | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01330 | Mars | Manners/character | al-Biruni | evil conduct | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01331 | Mars | Manners/character | al-Biruni | licentious | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01332 | Mars | Manners/character | al-Biruni | bold | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01333 | Mars | Manners/character | al-Biruni | quarrelsome | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01334 | Mars | Manners/character | al-Biruni | unsteady | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01335 | Mars | Manners/character | al-Biruni | untrustworthy | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01336 | Mars | Manners/character | al-Biruni | violent | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01337 | Mars | Manners/character | al-Biruni | shameless | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01338 | Mars | Manners/character | al-Biruni | unchaste | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01339 | Mars | Manners/character | al-Biruni | quickly repentant | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01340 | Mars | Manners/character | al-Biruni | deceiving | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01341 | Mars | Manners/character | al-Biruni | cheerful | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01342 | Mars | Manners/character | al-Biruni | bright | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01343 | Mars | Manners/character | al-Biruni | friendly | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01344 | Mars | Manners/character | al-Biruni | pleasant-faced | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-03135 | Mars | Manners/character | Lilly | when well dignified In feats of war | Locus: Book I, ch. 10 - Manners
CORR-03136 | Mars | Manners/character | Lilly | Courage invincible | Locus: Book I, ch. 10 - Manners
CORR-03137 | Mars | Manners/character | Lilly | scourning any should exceed him | Locus: Book I, ch. 10 - Manners
CORR-03138 | Mars | Manners/character | Lilly | subject to no reason | Locus: Book I, ch. 10 - Manners
CORR-03139 | Mars | Manners/character | Lilly | Bold | Locus: Book I, ch. 10 - Manners
CORR-03140 | Mars | Manners/character | Lilly | Confident | Locus: Book I, ch. 10 - Manners
CORR-03141 | Mars | Manners/character | Lilly | Immoveable | Locus: Book I, ch. 10 - Manners
CORR-03142 | Mars | Manners/character | Lilly | Contentious | Locus: Book I, ch. 10 - Manners
CORR-03143 | Mars | Manners/character | Lilly | challenging all Honour to themselves | Locus: Book I, ch. 10 - Manners
CORR-03144 | Mars | Manners/character | Lilly | Valiant | Locus: Book I, ch. 10 - Manners
CORR-03145 | Mars | Manners/character | Lilly | lovers of war | Locus: Book I, ch. 10 - Manners
CORR-03146 | Mars | Manners/character | Lilly | things pertaining thereunto | Locus: Book I, ch. 10 - Manners
CORR-03147 | Mars | Manners/character | Lilly | hazarding himself to all Perils | Locus: Book I, ch. 10 - Manners
CORR-03148 | Mars | Manners/character | Lilly | willingly will obey no body | Locus: Book I, ch. 10 - Manners
CORR-03149 | Mars | Manners/character | Lilly | nor submit to any | Locus: Book I, ch. 10 - Manners
CORR-03150 | Mars | Manners/character | Lilly | a large reporter of his own Acts | Locus: Book I, ch. 10 - Manners
CORR-03151 | Mars | Manners/character | Lilly | one that fights all things in comparison of Victory | Locus: Book I, ch. 10 - Manners
CORR-03152 | Mars | Manners/character | Lilly | yet of prudent behaviour in his own affaires | Locus: Book I, ch. 10 - Manners
CORR-03153 | Mars | Manners/character | Lilly | placed Then he is Pratler without modesty or honesty | Locus: Book I, ch. 10 - When ill
CORR-03154 | Mars | Manners/character | Lilly | a lover of Slaughter | Locus: Book I, ch. 10 - When ill
CORR-03155 | Mars | Manners/character | Lilly | Quarrels | Locus: Book I, ch. 10 - When ill
CORR-03156 | Mars | Manners/character | Lilly | Murder | Locus: Book I, ch. 10 - When ill
CORR-03157 | Mars | Manners/character | Lilly | Theevery | Locus: Book I, ch. 10 - When ill
CORR-03158 | Mars | Manners/character | Lilly | a promoter of Sedition | Locus: Book I, ch. 10 - When ill
CORR-03159 | Mars | Manners/character | Lilly | Frays | Locus: Book I, ch. 10 - When ill
CORR-03160 | Mars | Manners/character | Lilly | Commotions | Locus: Book I, ch. 10 - When ill
CORR-03161 | Mars | Manners/character | Lilly | Highway-Theef | Locus: Book I, ch. 10 - When ill
CORR-03162 | Mars | Manners/character | Lilly | as wavering as the Wind | Locus: Book I, ch. 10 - When ill
CORR-03163 | Mars | Manners/character | Lilly | a Traytor | Locus: Book I, ch. 10 - When ill
CORR-03164 | Mars | Manners/character | Lilly | of turbulent Spirit | Locus: Book I, ch. 10 - When ill
CORR-03165 | Mars | Manners/character | Lilly | Perjurer | Locus: Book I, ch. 10 - When ill
CORR-03166 | Mars | Manners/character | Lilly | Obscene | Locus: Book I, ch. 10 - When ill
CORR-03167 | Mars | Manners/character | Lilly | Rash | Locus: Book I, ch. 10 - When ill
CORR-03168 | Mars | Manners/character | Lilly | Inhumane | Locus: Book I, ch. 10 - When ill
CORR-03169 | Mars | Manners/character | Lilly | neither fearing God or caring for man | Locus: Book I, ch. 10 - When ill
CORR-03170 | Mars | Manners/character | Lilly | Unthankful | Locus: Book I, ch. 10 - When ill
CORR-03171 | Mars | Manners/character | Lilly | Trecherous | Locus: Book I, ch. 10 - When ill
CORR-03172 | Mars | Manners/character | Lilly | Oppressors | Locus: Book I, ch. 10 - When ill
CORR-03173 | Mars | Manners/character | Lilly | Ravenous | Locus: Book I, ch. 10 - When ill
CORR-03174 | Mars | Manners/character | Lilly | Cheater | Locus: Book I, ch. 10 - When ill
CORR-03175 | Mars | Manners/character | Lilly | Furious | Locus: Book I, ch. 10 - When ill
CORR-03176 | Mars | Manners/character | Lilly | Violent. Corporature Generally Martialuts have this form | Locus: Book I, ch. 10 - When ill
CORR-03177 | Mars | Manners/character | Lilly | they are but middle stature | Locus: Book I, ch. 10 - When ill
CORR-03178 | Mars | Manners/character | Lilly | their Bodies strong | Locus: Book I, ch. 10 - When ill
CORR-03179 | Mars | Manners/character | Lilly | their Bones big | Locus: Book I, ch. 10 - When ill
CORR-03180 | Mars | Manners/character | Lilly | rather leane then fat | Locus: Book I, ch. 10 - When ill
CORR-03181 | Mars | Manners/character | Lilly | their Complexion of a brown | Locus: Book I, ch. 10 - When ill
CORR-03182 | Mars | Manners/character | Lilly | ruddy colour | Locus: Book I, ch. 10 - When ill
CORR-03183 | Mars | Manners/character | Lilly | or flaxen | Locus: Book I, ch. 10 - When ill
CORR-03184 | Mars | Manners/character | Lilly | many times crisping or curling | Locus: Book I, ch. 10 - When ill
CORR-03185 | Mars | Manners/character | Lilly | sharp hazle eyes | Locus: Book I, ch. 10 - When ill
CORR-03186 | Mars | Manners/character | Lilly | they piercing | Locus: Book I, ch. 10 - When ill
CORR-03187 | Mars | Manners/character | Lilly | a bold confident countence | Locus: Book I, ch. 10 - When ill
CORR-03188 | Mars | Manners/character | Lilly | the man active | Locus: Book I, ch. 10 - When ill
CORR-03189 | Mars | Manners/character | Lilly | fearlesse. oriental When Mars is oriental | Locus: Book I, ch. 10 - When ill
CORR-03190 | Mars | Manners/character | Lilly | he signifies Valiant men | Locus: Book I, ch. 10 - When ill
CORR-03191 | Mars | Manners/character | Lilly | some white mixed with the rednesse | Locus: Book I, ch. 10 - When ill
CORR-03192 | Mars | Manners/character | Lilly | a decent talnesse of Body | Locus: Book I, ch. 10 - When ill
CORR-03193 | Mars | Manners/character | Lilly | hairy of his Body. Occidentall Very ruddy Complexion'd | Locus: Book I, ch. 10 - When ill
CORR-03194 | Mars | Manners/character | Lilly | but mean in stature | Locus: Book I, ch. 10 - When ill
CORR-03195 | Mars | Manners/character | Lilly | little Head | Locus: Book I, ch. 10 - When ill
CORR-03196 | Mars | Manners/character | Lilly | a smooth Body | Locus: Book I, ch. 10 - When ill
CORR-03197 | Mars | Manners/character | Lilly | not hairy | Locus: Book I, ch. 10 - When ill
CORR-03198 | Mars | Manners/character | Lilly | yellow Hair | Locus: Book I, ch. 10 - When ill
CORR-03199 | Mars | Manners/character | Lilly | stiffe | Locus: Book I, ch. 10 - When ill
CORR-03200 | Mars | Manners/character | Lilly | the natural humours generally more dry. princes Ruling by Tyranny | Locus: Book I, ch. 10 - When ill
CORR-03201 | Mars | Manners/character | Lilly | Opression | Locus: Book I, ch. 10 - When ill
CORR-03202 | Mars | Manners/character | Lilly | or Tyrants | Locus: Book I, ch. 10 - When ill
CORR-03203 | Mars | Manners/character | Lilly | Usurpers | Locus: Book I, ch. 10 - When ill
CORR-03204 | Mars | Manners/character | Lilly | new Conquerours. Qualities of men | Locus: Book I, ch. 10 - When ill
CORR-03205 | Mars | Manners/character | Lilly | profession Generals of Armies | Locus: Book I, ch. 10 - When ill
CORR-03206 | Mars | Manners/character | Lilly | Colonels | Locus: Book I, ch. 10 - When ill
CORR-03207 | Mars | Manners/character | Lilly | Captaines | Locus: Book I, ch. 10 - When ill
CORR-03208 | Mars | Manners/character | Lilly | or any Souldiers having command in Armies | Locus: Book I, ch. 10 - When ill
CORR-03209 | Mars | Manners/character | Lilly | all manner of Souldiers | Locus: Book I, ch. 10 - When ill
CORR-03210 | Mars | Manners/character | Lilly | Physitians | Locus: Book I, ch. 10 - When ill
CORR-03211 | Mars | Manners/character | Lilly | Apothecaries | Locus: Book I, ch. 10 - When ill
CORR-03212 | Mars | Manners/character | Lilly | Chirurgions | Locus: Book I, ch. 10 - When ill
CORR-03213 | Mars | Manners/character | Lilly | Alchimists | Locus: Book I, ch. 10 - When ill
CORR-03214 | Mars | Manners/character | Lilly | Gunners | Locus: Book I, ch. 10 - When ill
CORR-03215 | Mars | Manners/character | Lilly | Butchers | Locus: Book I, ch. 10 - When ill
CORR-03216 | Mars | Manners/character | Lilly | Marshals | Locus: Book I, ch. 10 - When ill
CORR-03217 | Mars | Manners/character | Lilly | Sergeants | Locus: Book I, ch. 10 - When ill
CORR-03218 | Mars | Manners/character | Lilly | bailiffs | Locus: Book I, ch. 10 - When ill
CORR-03219 | Mars | Manners/character | Lilly | Hang-men | Locus: Book I, ch. 10 - When ill
CORR-03220 | Mars | Manners/character | Lilly | Theeves | Locus: Book I, ch. 10 - When ill
CORR-03221 | Mars | Manners/character | Lilly | Smiths | Locus: Book I, ch. 10 - When ill
CORR-03222 | Mars | Manners/character | Lilly | Bakers | Locus: Book I, ch. 10 - When ill
CORR-03223 | Mars | Manners/character | Lilly | Armourers | Locus: Book I, ch. 10 - When ill
CORR-03224 | Mars | Manners/character | Lilly | Watch-makers | Locus: Book I, ch. 10 - When ill
CORR-03225 | Mars | Manners/character | Lilly | Botchers | Locus: Book I, ch. 10 - When ill
CORR-03226 | Mars | Manners/character | Lilly | Tailors | Locus: Book I, ch. 10 - When ill
CORR-03227 | Mars | Manners/character | Lilly | Cutlers of Swords | Locus: Book I, ch. 10 - When ill
CORR-03228 | Mars | Manners/character | Lilly | Knives | Locus: Book I, ch. 10 - When ill
CORR-03229 | Mars | Manners/character | Lilly | Barbers | Locus: Book I, ch. 10 - When ill
CORR-03230 | Mars | Manners/character | Lilly | Dyers | Locus: Book I, ch. 10 - When ill
CORR-03231 | Mars | Manners/character | Lilly | Cooks | Locus: Book I, ch. 10 - When ill
CORR-03232 | Mars | Manners/character | Lilly | Carpenters | Locus: Book I, ch. 10 - When ill
CORR-03233 | Mars | Manners/character | Lilly | Gamesters | Locus: Book I, ch. 10 - When ill
CORR-03234 | Mars | Manners/character | Lilly | Bear-wards | Locus: Book I, ch. 10 - When ill
CORR-03235 | Mars | Manners/character | Lilly | Tanners | Locus: Book I, ch. 10 - When ill
CORR-03236 | Mars | Manners/character | Lilly | carriers | Locus: Book I, ch. 10 - When ill
<a id="section-8-3-9"></a>
#### 8.3.9. Mars - People/social classes

CORR-01433 | Mars | People/social classes | al-Biruni | leaders | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01434 | Mars | People/social classes | al-Biruni | cavalry | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01435 | Mars | People/social classes | al-Biruni | troops | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01436 | Mars | People/social classes | al-Biruni | opponents | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01437 | Mars | People/social classes | al-Biruni | public disputants | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01747 | Mars | People/social classes | Abu Ma'shar | powerful kings | Locus: Great Introduction VII.9.1456-1488
CORR-01748 | Mars | People/social classes | Abu Ma'shar | leaders | Locus: Great Introduction VII.9.1456-1488
CORR-01749 | Mars | People/social classes | Abu Ma'shar | army | Locus: Great Introduction VII.9.1456-1488
CORR-01750 | Mars | People/social classes | Abu Ma'shar | middle brothers | Locus: Great Introduction VII.9.1456-1488
CORR-01751 | Mars | People/social classes | Abu Ma'shar | animal managers | Locus: Great Introduction VII.9.1456-1488
CORR-01752 | Mars | People/social classes | Abu Ma'shar | veterinarians | Locus: Great Introduction VII.9.1456-1488
CORR-01753 | Mars | People/social classes | Abu Ma'shar | shepherds | Locus: Great Introduction VII.9.1456-1488
CORR-01754 | Mars | People/social classes | Abu Ma'shar | wound healers | Locus: Great Introduction VII.9.1456-1488
CORR-01755 | Mars | People/social classes | Abu Ma'shar | iron workers | Locus: Great Introduction VII.9.1456-1488
CORR-01756 | Mars | People/social classes | Abu Ma'shar | circumcisers | Locus: Great Introduction VII.9.1456-1488
CORR-01757 | Mars | People/social classes | Abu Ma'shar | grave diggers | Locus: Great Introduction VII.9.1456-1488
CORR-01758 | Mars | People/social classes | Abu Ma'shar | plunderers of the dead | Locus: Great Introduction VII.9.1456-1488
<a id="section-8-3-10"></a>
#### 8.3.10. Mars - Family/relations

CORR-01231 | Mars | Family/relations | al-Biruni | middle-aged brothers | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-02545 | Mars | Family/relations | Bonatti | brothers | Locus: Zoller sec. 4.12.17
<a id="section-8-3-11"></a>
#### 8.3.11. Mars - Occupations/crafts

CORR-00208 | Mars | Occupations/crafts | Valens | craftwork with fire or iron | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00209 | Mars | Occupations/crafts | Valens | masonry | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00210 | Mars | Occupations/crafts | Valens | military command | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00211 | Mars | Occupations/crafts | Valens | infantry service | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00212 | Mars | Occupations/crafts | Valens | governorship | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00213 | Mars | Occupations/crafts | Valens | hunting | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00555 | Mars | Occupations/crafts | Ptolemy | smiths | Locus: Book IV, ch. 4
CORR-00556 | Mars | Occupations/crafts | Ptolemy | workers with fire | Locus: Book IV, ch. 4
CORR-00557 | Mars | Occupations/crafts | Ptolemy | metal founders | Locus: Book IV, ch. 4
CORR-00558 | Mars | Occupations/crafts | Ptolemy | cauterizers | Locus: Book IV, ch. 4
CORR-00559 | Mars | Occupations/crafts | Ptolemy | shipbuilders | Locus: Book IV, ch. 4
CORR-00560 | Mars | Occupations/crafts | Ptolemy | carpenters | Locus: Book IV, ch. 4
CORR-00561 | Mars | Occupations/crafts | Ptolemy | farmers | Locus: Book IV, ch. 4
CORR-00562 | Mars | Occupations/crafts | Ptolemy | quarry workers | Locus: Book IV, ch. 4
CORR-00563 | Mars | Occupations/crafts | Ptolemy | stone dressers | Locus: Book IV, ch. 4
CORR-00564 | Mars | Occupations/crafts | Ptolemy | jewelers | Locus: Book IV, ch. 4
CORR-00565 | Mars | Occupations/crafts | Ptolemy | woodcutters | Locus: Book IV, ch. 4
CORR-01759 | Mars | Occupations/crafts | Abu Ma'shar | military work | Locus: Great Introduction VII.9.1456-1488
CORR-01760 | Mars | Occupations/crafts | Abu Ma'shar | iron work | Locus: Great Introduction VII.9.1456-1488
CORR-01761 | Mars | Occupations/crafts | Abu Ma'shar | veterinary work | Locus: Great Introduction VII.9.1456-1488
CORR-01762 | Mars | Occupations/crafts | Abu Ma'shar | surgery/wound treatment | Locus: Great Introduction VII.9.1456-1488
CORR-01763 | Mars | Occupations/crafts | Abu Ma'shar | circumcision | Locus: Great Introduction VII.9.1456-1488
CORR-01764 | Mars | Occupations/crafts | Abu Ma'shar | grave digging | Locus: Great Introduction VII.9.1456-1488
CORR-02082 | Mars | Occupations/crafts | Picatrix | ironworking by fire | Locus: Book III, ch. 1
CORR-02083 | Mars | Occupations/crafts | Picatrix | warfare | Locus: Book III, ch. 1
CORR-02084 | Mars | Occupations/crafts | Picatrix | banditry | Locus: Book III, ch. 1
CORR-02550 | Mars | Occupations/crafts | Bonatti | iron work | Locus: Zoller sec. 4.12.17-18
CORR-02551 | Mars | Occupations/crafts | Bonatti | fire work | Locus: Zoller sec. 4.12.17-18
CORR-02552 | Mars | Occupations/crafts | Bonatti | smithing | Locus: Zoller sec. 4.12.17-18
CORR-02553 | Mars | Occupations/crafts | Bonatti | furnace work | Locus: Zoller sec. 4.12.17-18
CORR-02554 | Mars | Occupations/crafts | Bonatti | baking | Locus: Zoller sec. 4.12.17-18
CORR-02555 | Mars | Occupations/crafts | Bonatti | executioner | Locus: Zoller sec. 4.12.17-18
CORR-02556 | Mars | Occupations/crafts | Bonatti | barber | Locus: Zoller sec. 4.12.17-18
CORR-02557 | Mars | Occupations/crafts | Bonatti | agricultural iron-tool making | Locus: Zoller sec. 4.12.17-18
CORR-02558 | Mars | Occupations/crafts | Bonatti | copper/brass work when joined Jupiter | Locus: Zoller sec. 4.12.17-18
CORR-02559 | Mars | Occupations/crafts | Bonatti | lead work when joined Jupiter | Locus: Zoller sec. 4.12.17-18
CORR-02560 | Mars | Occupations/crafts | Bonatti | gold coin/medal work when joined Sun | Locus: Zoller sec. 4.12.17-18
CORR-02561 | Mars | Occupations/crafts | Bonatti | jewelry when joined Venus | Locus: Zoller sec. 4.12.17-18
<a id="section-8-3-12"></a>
#### 8.3.12. Mars - Religion/spiritual

CORR-01549 | Mars | Religion/spiritual | al-Biruni | idolaters | Locus: Zoller sec. 4.12.14 presenting al-Biruni
CORR-01550 | Mars | Religion/spiritual | al-Biruni | red clothing | Locus: Zoller sec. 4.12.14 presenting al-Biruni
CORR-02078 | Mars | Religion/spiritual | Picatrix | heresies / religion-changing in the translated medieval classification | Locus: Book III, ch. 1
<a id="section-8-3-13"></a>
#### 8.3.13. Mars - Language

CORR-02073 | Mars | Language | Picatrix | Persian | Locus: Book III, ch. 1
<a id="section-8-3-14"></a>
#### 8.3.14. Mars - Body/sense/organ

CORR-00220 | Mars | Body/sense/organ | Valens | head | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00221 | Mars | Body/sense/organ | Valens | seat/buttocks | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00222 | Mars | Body/sense/organ | Valens | genitals | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00223 | Mars | Body/sense/organ | Valens | blood | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00224 | Mars | Body/sense/organ | Valens | spermatic ducts | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00225 | Mars | Body/sense/organ | Valens | bile | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00226 | Mars | Body/sense/organ | Valens | excretory passages | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00227 | Mars | Body/sense/organ | Valens | rear parts | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00228 | Mars | Body/sense/organ | Valens | back | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00229 | Mars | Body/sense/organ | Valens | underside | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00508 | Mars | Body/sense/organ | Ptolemy | left ear | Locus: Book III, ch. 12
CORR-00509 | Mars | Body/sense/organ | Ptolemy | kidneys | Locus: Book III, ch. 12
CORR-00510 | Mars | Body/sense/organ | Ptolemy | veins | Locus: Book III, ch. 12
CORR-00511 | Mars | Body/sense/organ | Ptolemy | genitals | Locus: Book III, ch. 12
CORR-01098 | Mars | Body/sense/organ | al-Biruni | veins | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01099 | Mars | Body/sense/organ | al-Biruni | hinder regions | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01100 | Mars | Body/sense/organ | al-Biruni | liver with Venus | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01163 | Mars | Body/sense/organ | al-Biruni | right nostril | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01164 | Mars | Body/sense/organ | al-Biruni | smell | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01165 | Mars | Body/sense/organ | al-Biruni | touch | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01166 | Mars | Body/sense/organ | al-Biruni | legs | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01167 | Mars | Body/sense/organ | al-Biruni | pubic region | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01168 | Mars | Body/sense/organ | al-Biruni | gallbladder | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01169 | Mars | Body/sense/organ | al-Biruni | kidney | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-02074 | Mars | Body/sense/organ | Picatrix | right nostril | Locus: Book III, ch. 1
CORR-02075 | Mars | Body/sense/organ | Picatrix | gallbladder | Locus: Book III, ch. 1
<a id="section-8-3-15"></a>
#### 8.3.15. Mars - Bodily substance/humor

CORR-01096 | Mars | Bodily substance/humor | al-Biruni | upper part of fire | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01097 | Mars | Bodily substance/humor | al-Biruni | yellow bile | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-02076 | Mars | Bodily substance/humor | Picatrix | yellow bile | Locus: Book III, ch. 1
CORR-02077 | Mars | Bodily substance/humor | Picatrix | heat | Locus: Book III, ch. 1
<a id="section-8-3-16"></a>
#### 8.3.16. Mars - Disease/affliction

CORR-00214 | Mars | Disease/affliction | Valens | fever | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00215 | Mars | Disease/affliction | Valens | ulceration | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00216 | Mars | Disease/affliction | Valens | boils | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00217 | Mars | Disease/affliction | Valens | burns | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00218 | Mars | Disease/affliction | Valens | weak vision | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00219 | Mars | Disease/affliction | Valens | strokes | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00454 | Mars | Disease/affliction | Ptolemy | fevers | Locus: Book II, ch. 8
CORR-00455 | Mars | Disease/affliction | Ptolemy | inflammatory epidemic conditions | Locus: Book II, ch. 8
CORR-00456 | Mars | Disease/affliction | Ptolemy | sudden violent bodily harms | Locus: Book II, ch. 8
CORR-01432 | Mars | Disease/affliction | al-Biruni | fever | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-04335 | Mars | Disease/affliction | Ramesey | proceeding from the Gall | Locus: An Introduction to the Judgment of the Stars, ch. 3
CORR-04336 | Mars | Disease/affliction | Ramesey | Putrefaction of blood | Locus: An Introduction to the Judgment of the Stars, ch. 3
<a id="section-8-3-17"></a>
#### 8.3.17. Mars - Age/life stage

CORR-00570 | Mars | Age/life stage | Ptolemy | mature adulthood, approximately 15 years | Locus: Book IV, ch. 10
CORR-01170 | Mars | Age/life stage | al-Biruni | youth | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-02549 | Mars | Age/life stage | Bonatti | youth, approximately ages 22-45 in the presented passage | Locus: Zoller sec. 4.12.17
<a id="section-8-3-18"></a>
#### 8.3.18. Mars - Physiognomy

CORR-01232 | Mars | Physiognomy | al-Biruni | tall | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01233 | Mars | Physiognomy | al-Biruni | large head | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01234 | Mars | Physiognomy | al-Biruni | small eyes | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01235 | Mars | Physiognomy | al-Biruni | small ears | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01236 | Mars | Physiognomy | al-Biruni | fine forehead | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01237 | Mars | Physiognomy | al-Biruni | sharp grey eyes | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01238 | Mars | Physiognomy | al-Biruni | good nose | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01239 | Mars | Physiognomy | al-Biruni | thin lips | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01240 | Mars | Physiognomy | al-Biruni | lank reddish hair | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01241 | Mars | Physiognomy | al-Biruni | long fingers | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01242 | Mars | Physiognomy | al-Biruni | long steps | Locus: Zoller sec. 4.12.10 presenting al-Biruni
<a id="section-8-3-19"></a>
#### 8.3.19. Mars - Color

CORR-00237 | Mars | Color | Valens | red | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00415 | Mars | Color | Ptolemy | reddish | Locus: Book II, ch. 9, eclipse coloration
CORR-00605 | Mars | Color | al-Biruni | dark red | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02117 | Mars | Color | Picatrix | bright red | Locus: Book III, ch. 1
CORR-02346 | Mars | Color | Picatrix | red | Locus: Book III, ch. 3 | Discrepancy: D7
CORR-04080 | Mars | Color | Lilly | red / fiery | Locus: Book I, planetary chapter for Mars
<a id="section-8-3-20"></a>
#### 8.3.20. Mars - Taste

CORR-00238 | Mars | Taste | Valens | acid | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00604 | Mars | Taste | al-Biruni | bitter | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-01717 | Mars | Taste | Abu Ma'shar | bitter | Locus: Great Introduction VII.9.1456-1488
CORR-02085 | Mars | Taste | Picatrix | hot | Locus: Book III, ch. 1
CORR-02086 | Mars | Taste | Picatrix | dry | Locus: Book III, ch. 1
CORR-02087 | Mars | Taste | Picatrix | bitter | Locus: Book III, ch. 1
CORR-02544 | Mars | Taste | Bonatti | bitter | Locus: Zoller sec. 4.12.17
<a id="section-8-3-21"></a>
#### 8.3.21. Mars - Clothing/fabric

CORR-00233 | Mars | Clothing/fabric | Valens | clothing decoration | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-02079 | Mars | Clothing/fabric | Picatrix | linen | Locus: Book III, ch. 1
CORR-02080 | Mars | Clothing/fabric | Picatrix | rabbit pelts | Locus: Book III, ch. 1
CORR-02081 | Mars | Clothing/fabric | Picatrix | dog pelts | Locus: Book III, ch. 1
CORR-02347 | Mars | Clothing/fabric | Picatrix | fire-colored silk | Locus: Book III, ch. 3
<a id="section-8-3-22"></a>
#### 8.3.22. Mars - Metal

CORR-00232 | Mars | Metal | Valens | iron | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00832 | Mars | Metal | al-Biruni | iron | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00833 | Mars | Metal | al-Biruni | copper | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02101 | Mars | Metal | Picatrix | red bronze | Locus: Book III, ch. 1
CORR-02368 | Mars | Metal | Picatrix | red bronze | Locus: Book II, ch. 10 | Discrepancy: D8
<a id="section-8-3-23"></a>
#### 8.3.23. Mars - Mineral/ore

CORR-00834 | Mars | Mineral/ore | al-Biruni | magnetic iron | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00835 | Mars | Mineral/ore | al-Biruni | cinnabar | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00836 | Mars | Mineral/ore | al-Biruni | rouges | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00837 | Mars | Mineral/ore | al-Biruni | mosaic materials | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02097 | Mars | Mineral/ore | Picatrix | arsenical pigments | Locus: Book III, ch. 1
CORR-02098 | Mars | Mineral/ore | Picatrix | sulfur | Locus: Book III, ch. 1
CORR-02099 | Mars | Mineral/ore | Picatrix | naphtha | Locus: Book III, ch. 1
CORR-02100 | Mars | Mineral/ore | Picatrix | glass | Locus: Book III, ch. 1
CORR-02369 | Mars | Mineral/ore | Picatrix | sulfur | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02370 | Mars | Mineral/ore | Picatrix | glass in part | Locus: Book II, ch. 10 | Discrepancy: D8
<a id="section-8-3-24"></a>
#### 8.3.24. Mars - Stone/gem

CORR-02095 | Mars | Stone/gem | Picatrix | carnelian | Locus: Book III, ch. 1
CORR-02096 | Mars | Stone/gem | Picatrix | dark/red stones | Locus: Book III, ch. 1
CORR-02371 | Mars | Stone/gem | Picatrix | premonada | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02372 | Mars | Stone/gem | Picatrix | bloodstone | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02373 | Mars | Stone/gem | Picatrix | carnelian in part | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02374 | Mars | Stone/gem | Picatrix | onyx in part | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02375 | Mars | Stone/gem | Picatrix | red/speckled stones | Locus: Book II, ch. 10 | Discrepancy: D8
<a id="section-8-3-25"></a>
#### 8.3.25. Mars - Herb/plant/crop

CORR-00909 | Mars | Herb/plant/crop | al-Biruni | bitter pomegranate | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00910 | Mars | Herb/plant/crop | al-Biruni | wild pear | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00911 | Mars | Herb/plant/crop | al-Biruni | bramble | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00912 | Mars | Herb/plant/crop | al-Biruni | mustard | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00913 | Mars | Herb/plant/crop | al-Biruni | leek | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00914 | Mars | Herb/plant/crop | al-Biruni | onion | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00915 | Mars | Herb/plant/crop | al-Biruni | garlic | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00916 | Mars | Herb/plant/crop | al-Biruni | rue | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00917 | Mars | Herb/plant/crop | al-Biruni | rocket | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00918 | Mars | Herb/plant/crop | al-Biruni | wild rue | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00919 | Mars | Herb/plant/crop | al-Biruni | radish | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00920 | Mars | Herb/plant/crop | al-Biruni | eggplant | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00921 | Mars | Herb/plant/crop | al-Biruni | bitter, pungent, thorny trees | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-02102 | Mars | Herb/plant/crop | Picatrix | pepper | Locus: Book III, ch. 1
CORR-02103 | Mars | Herb/plant/crop | Picatrix | pine | Locus: Book III, ch. 1
CORR-02104 | Mars | Herb/plant/crop | Picatrix | scammony | Locus: Book III, ch. 1
CORR-02105 | Mars | Herb/plant/crop | Picatrix | cumin | Locus: Book III, ch. 1
CORR-02106 | Mars | Herb/plant/crop | Picatrix | caraway | Locus: Book III, ch. 1
CORR-02107 | Mars | Herb/plant/crop | Picatrix | laurel | Locus: Book III, ch. 1
CORR-02108 | Mars | Herb/plant/crop | Picatrix | euphorbia | Locus: Book III, ch. 1
CORR-02109 | Mars | Herb/plant/crop | Picatrix | hemlock | Locus: Book III, ch. 1
CORR-02110 | Mars | Herb/plant/crop | Picatrix | burnable trees | Locus: Book III, ch. 1
CORR-04322 | Mars | Herb/plant/crop | Ramesey | as are hot | Locus: An Introduction to the Judgment of the Stars, ch. 3
CORR-04323 | Mars | Herb/plant/crop | Ramesey | dry | Locus: An Introduction to the Judgment of the Stars, ch. 3
CORR-04324 | Mars | Herb/plant/crop | Ramesey | such as have sharp-pointed leaves | Locus: An Introduction to the Judgment of the Stars, ch. 3
CORR-04325 | Mars | Herb/plant/crop | Ramesey | are red | Locus: An Introduction to the Judgment of the Stars, ch. 3
CORR-04326 | Mars | Herb/plant/crop | Ramesey | they usually grow on dry | Locus: An Introduction to the Judgment of the Stars, ch. 3
<a id="section-8-3-26"></a>
#### 8.3.26. Mars - Food/fruit/grain/drink

CORR-00234 | Mars | Food/fruit/grain/drink | Valens | wine | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00235 | Mars | Food/fruit/grain/drink | Valens | beans | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00838 | Mars | Food/fruit/grain/drink | al-Biruni | bitter almond | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00839 | Mars | Food/fruit/grain/drink | al-Biruni | turpentine seed | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00965 | Mars | Food/fruit/grain/drink | al-Biruni | very hot/pungent nonpoisonous drugs | Locus: Zoller sec. 4.12.6 presenting al-Biruni
<a id="section-8-3-27"></a>
#### 8.3.27. Mars - Incense/aromatic/spice

CORR-02111 | Mars | Incense/aromatic/spice | Picatrix | red sandalwood | Locus: Book III, ch. 1
CORR-02348 | Mars | Incense/aromatic/spice | Picatrix | pepper | Locus: Book III, ch. 3
CORR-02349 | Mars | Incense/aromatic/spice | Picatrix | ginger; hot suffumigation | Locus: Book III, ch. 3
<a id="section-8-3-28"></a>
#### 8.3.28. Mars - Animal/quadruped

CORR-01010 | Mars | Animal/quadruped | al-Biruni | lion | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01011 | Mars | Animal/quadruped | al-Biruni | leopard | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01012 | Mars | Animal/quadruped | al-Biruni | wolf | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01013 | Mars | Animal/quadruped | al-Biruni | wild pig | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01014 | Mars | Animal/quadruped | al-Biruni | dog | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01015 | Mars | Animal/quadruped | al-Biruni | destructive/mad beasts | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-02112 | Mars | Animal/quadruped | Picatrix | red camels | Locus: Book III, ch. 1
CORR-02113 | Mars | Animal/quadruped | Picatrix | large-toothed dangerous wild animals | Locus: Book III, ch. 1
CORR-04327 | Mars | Animal/quadruped | Ramesey | as are ravenous | Locus: An Introduction to the Judgment of the Stars, ch. 3
CORR-04328 | Mars | Animal/quadruped | Ramesey | bold. Thunder | Locus: An Introduction to the Judgment of the Stars, ch. 3
CORR-04329 | Mars | Animal/quadruped | Ramesey | lightning | Locus: An Introduction to the Judgment of the Stars, ch. 3
CORR-04330 | Mars | Animal/quadruped | Ramesey | fiery-meteors | Locus: An Introduction to the Judgment of the Stars, ch. 3
CORR-04331 | Mars | Animal/quadruped | Ramesey | pestilential ayr | Locus: An Introduction to the Judgment of the Stars, ch. 3
CORR-04332 | Mars | Animal/quadruped | Ramesey | in it strange apparitions | Locus: An Introduction to the Judgment of the Stars, ch. 3
CORR-04333 | Mars | Animal/quadruped | Ramesey | etc. All | Locus: An Introduction to the Judgment of the Stars, ch. 3
<a id="section-8-3-29"></a>
#### 8.3.29. Mars - Bird

CORR-01088 | Mars | Bird | al-Biruni | flesh-eating curved-bill birds | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01089 | Mars | Bird | al-Biruni | nocturnal birds | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01090 | Mars | Bird | al-Biruni | water hens | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01091 | Mars | Bird | al-Biruni | bats | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01092 | Mars | Bird | al-Biruni | red birds | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01093 | Mars | Bird | al-Biruni | wasps | Locus: Zoller sec. 4.12.8 presenting al-Biruni
<a id="section-8-3-30"></a>
#### 8.3.30. Mars - Reptile/insect/vermin

CORR-01050 | Mars | Reptile/insect/vermin | al-Biruni | venomous serpents | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-02114 | Mars | Reptile/insect/vermin | Picatrix | vipers | Locus: Book III, ch. 1
CORR-02115 | Mars | Reptile/insect/vermin | Picatrix | scorpions | Locus: Book III, ch. 1
CORR-02116 | Mars | Reptile/insect/vermin | Picatrix | mice | Locus: Book III, ch. 1
<a id="section-8-3-31"></a>
#### 8.3.31. Mars - Place/building/terrain

CORR-00676 | Mars | Place/building/terrain | al-Biruni | waste, hard, stony land | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00751 | Mars | Place/building/terrain | al-Biruni | fire temples | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00752 | Mars | Place/building/terrain | al-Biruni | fireplaces | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00753 | Mars | Place/building/terrain | al-Biruni | firewood places | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00754 | Mars | Place/building/terrain | al-Biruni | roadside fires | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00755 | Mars | Place/building/terrain | al-Biruni | potters' vessels/workplaces | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-02088 | Mars | Place/building/terrain | Picatrix | camps | Locus: Book III, ch. 1
CORR-02089 | Mars | Place/building/terrain | Picatrix | forts | Locus: Book III, ch. 1
CORR-02090 | Mars | Place/building/terrain | Picatrix | battlefields | Locus: Book III, ch. 1
CORR-02091 | Mars | Place/building/terrain | Picatrix | fireplaces | Locus: Book III, ch. 1
CORR-02092 | Mars | Place/building/terrain | Picatrix | slaughter places | Locus: Book III, ch. 1
CORR-02093 | Mars | Place/building/terrain | Picatrix | wild-beast haunts | Locus: Book III, ch. 1
CORR-02094 | Mars | Place/building/terrain | Picatrix | places of judgment | Locus: Book III, ch. 1
<a id="section-8-3-32"></a>
#### 8.3.32. Mars - Country/region/climate

CORR-00675 | Mars | Country/region/climate | al-Biruni | third climate | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00756 | Mars | Country/region/climate | al-Biruni | Syria | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00757 | Mars | Country/region/climate | al-Biruni | Greece | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00758 | Mars | Country/region/climate | al-Biruni | Slavonia | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00759 | Mars | Country/region/climate | al-Biruni | northwestern countries | Locus: Zoller sec. 4.12.3 presenting al-Biruni
<a id="section-8-3-33"></a>
#### 8.3.33. Mars - Weather/wind

CORR-00457 | Mars | Weather/wind | Ptolemy | drought | Locus: Book II, ch. 8
CORR-00458 | Mars | Weather/wind | Ptolemy | hot winds | Locus: Book II, ch. 8
CORR-00459 | Mars | Weather/wind | Ptolemy | lightning | Locus: Book II, ch. 8
CORR-00460 | Mars | Weather/wind | Ptolemy | fire | Locus: Book II, ch. 8
CORR-00461 | Mars | Weather/wind | Ptolemy | destructive heat | Locus: Book II, ch. 8
<a id="section-8-3-34"></a>
#### 8.3.34. Mars - Day/hour/time

CORR-00673 | Mars | Day/hour/time | al-Biruni | Tuesday | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00674 | Mars | Day/hour/time | al-Biruni | Saturday night | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-04081 | Mars | Day/hour/time | Lilly | Tuesday | Locus: Book I, planetary chapter for Mars
CORR-04155 | Mars | Day/hour/time | Ramesey | Tuesday | Locus: Introduction to Judgment, planetary chapter for Mars
<a id="section-8-3-35"></a>
#### 8.3.35. Mars - Friends/enemies

CORR-04156 | Mars | Friends/enemies | Ramesey | friends: Saturn, Jupiter, Sun, Venus, Mercury | Locus: Introduction to Judgment, planetary chapter for Mars
<a id="section-8-3-36"></a>
#### 8.3.36. Mars - Orb/timing/lifespan

CORR-02562 | Mars | Orb/timing/lifespan | Bonatti | orb: 8 degrees | Locus: Zoller sec. 4.12.17
CORR-04334 | Mars | Orb/timing/lifespan | Ramesey | orb: seven degrees before and after any Aspect | Locus: An Introduction to the Judgment of the Stars, ch. 3
<a id="section-8-4"></a>
### 8.4. Sun

Correspondences for Sun. Related evidence: [recurrence](#section-7-4); [missing-evidence matrix](#section-9-4); [discrepancies](#section-6).

<a id="section-8-4-1"></a>
#### 8.4.1. Sun - Fundamental nature/quality

CORR-00344 | Sun | Fundamental nature/quality | Ptolemy | heating | Locus: Book I, ch. 4, Of the Power of the Planets
CORR-00345 | Sun | Fundamental nature/quality | Ptolemy | moderately drying | Locus: Book I, ch. 4, Of the Power of the Planets
CORR-00606 | Sun | Fundamental nature/quality | al-Biruni | hot | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00607 | Sun | Fundamental nature/quality | al-Biruni | dry; heat predominates | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-01765 | Sun | Fundamental nature/quality | Abu Ma'shar | hot | Locus: Great Introduction VII.9.1490-1508
CORR-01766 | Sun | Fundamental nature/quality | Abu Ma'shar | dry | Locus: Great Introduction VII.9.1490-1508
CORR-02564 | Sun | Fundamental nature/quality | Bonatti | hot | Locus: Zoller sec. 4.12.19
CORR-02565 | Sun | Fundamental nature/quality | Bonatti | dry | Locus: Zoller sec. 4.12.19
CORR-04082 | Sun | Fundamental nature/quality | Lilly | hot | Locus: Book I, planetary chapter for Sun
CORR-04083 | Sun | Fundamental nature/quality | Lilly | dry | Locus: Book I, planetary chapter for Sun
CORR-04157 | Sun | Fundamental nature/quality | Ramesey | hot | Locus: Introduction to Judgment, planetary chapter for Sun
CORR-04158 | Sun | Fundamental nature/quality | Ramesey | dry | Locus: Introduction to Judgment, planetary chapter for Sun
CORR-04159 | Sun | Fundamental nature/quality | Ramesey | masculine | Locus: Introduction to Judgment, planetary chapter for Sun
CORR-04160 | Sun | Fundamental nature/quality | Ramesey | diurnal | Locus: Introduction to Judgment, planetary chapter for Sun
<a id="section-8-4-2"></a>
#### 8.4.2. Sun - Benefic/malefic status

CORR-00362 | Sun | Benefic/malefic status | Ptolemy | common/mixed rather than simply benefic or malefic | Locus: Book I, ch. 5
CORR-00608 | Sun | Benefic/malefic status | al-Biruni | malefic when near; benefic at a distance | Locus: Zoller sec. 4.12.1 presenting al-Biruni
<a id="section-8-4-3"></a>
#### 8.4.3. Sun - Gender/sex

CORR-00364 | Sun | Gender/sex | Ptolemy | masculine | Locus: Book I, ch. 6
CORR-00373 | Sun | Gender/sex | Ptolemy | eastern-quadrant placement masculinizes | Locus: Book I, ch. 6
CORR-00374 | Sun | Gender/sex | Ptolemy | western-quadrant placement feminizes | Locus: Book I, ch. 6
CORR-00609 | Sun | Gender/sex | al-Biruni | masculine | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02563 | Sun | Gender/sex | Bonatti | masculine | Locus: Zoller sec. 4.12.19
CORR-04084 | Sun | Gender/sex | Lilly | masculine | Locus: Book I, planetary chapter for Sun
<a id="section-8-4-4"></a>
#### 8.4.4. Sun - Sect/day-night

CORR-00028 | Sun | Sect/day-night | Valens | day sect | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00387 | Sun | Sect/day-night | Ptolemy | diurnal | Locus: Book I, ch. 7
CORR-00610 | Sun | Sect/day-night | al-Biruni | diurnal | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-04085 | Sun | Sect/day-night | Lilly | diurnal | Locus: Book I, planetary chapter for Sun
<a id="section-8-4-5"></a>
#### 8.4.5. Sun - Element/humor/temperament

CORR-01106 | Sun | Element/humor/temperament | al-Biruni | lower part of fire | Locus: Zoller sec. 4.12.8 presenting al-Biruni
<a id="section-8-4-6"></a>
#### 8.4.6. Sun - Properties/form

CORR-00677 | Sun | Properties/form | al-Biruni | expert | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00678 | Sun | Properties/form | al-Biruni | noble | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00679 | Sun | Properties/form | al-Biruni | well-known | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00680 | Sun | Properties/form | al-Biruni | generous | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00681 | Sun | Properties/form | al-Biruni | revolution | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00682 | Sun | Properties/form | al-Biruni | mines | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00683 | Sun | Properties/form | al-Biruni | worn-outness | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00684 | Sun | Properties/form | al-Biruni | empty/vacant places | Locus: Zoller sec. 4.12.2 presenting al-Biruni
<a id="section-8-4-7"></a>
#### 8.4.7. Sun - General significations/actions/events

CORR-00001 | Sun | General significations/actions/events | Valens | kingship | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00002 | Sun | General significations/actions/events | Valens | rule by authority | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00003 | Sun | General significations/actions/events | Valens | intellect | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00004 | Sun | General significations/actions/events | Valens | intelligence | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00005 | Sun | General significations/actions/events | Valens | beauty | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00006 | Sun | General significations/actions/events | Valens | motion | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00007 | Sun | General significations/actions/events | Valens | loftiness of fortune | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00008 | Sun | General significations/actions/events | Valens | divine ordinance | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00009 | Sun | General significations/actions/events | Valens | judgment | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00010 | Sun | General significations/actions/events | Valens | public reputation | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00011 | Sun | General significations/actions/events | Valens | action | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00012 | Sun | General significations/actions/events | Valens | authority over the masses | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00013 | Sun | General significations/actions/events | Valens | fatherhood | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00014 | Sun | General significations/actions/events | Valens | mastery | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00015 | Sun | General significations/actions/events | Valens | friendship | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00016 | Sun | General significations/actions/events | Valens | noble personages | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00017 | Sun | General significations/actions/events | Valens | honors through images, statues, or garlands | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00018 | Sun | General significations/actions/events | Valens | high priesthood | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00019 | Sun | General significations/actions/events | Valens | rule over one's country | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00020 | Sun | General significations/actions/events | Valens | rule over other places | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00970 | Sun | General significations/actions/events | al-Biruni | eating | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00971 | Sun | General significations/actions/events | al-Biruni | drinking | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00972 | Sun | General significations/actions/events | al-Biruni | youthful vigor | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-01498 | Sun | General significations/actions/events | al-Biruni | longing for power/government | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01499 | Sun | General significations/actions/events | al-Biruni | desire for wealth | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01500 | Sun | General significations/actions/events | al-Biruni | management of worldly affairs | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01501 | Sun | General significations/actions/events | al-Biruni | imposing will on the ignorant | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01502 | Sun | General significations/actions/events | al-Biruni | reproving evildoers | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01503 | Sun | General significations/actions/events | al-Biruni | harshness toward opponents | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01767 | Sun | General significations/actions/events | Abu Ma'shar | life-giving soul | Locus: Great Introduction VII.9.1490-1508
CORR-01768 | Sun | General significations/actions/events | Abu Ma'shar | light | Locus: Great Introduction VII.9.1490-1508
CORR-01769 | Sun | General significations/actions/events | Abu Ma'shar | splendor | Locus: Great Introduction VII.9.1490-1508
CORR-01770 | Sun | General significations/actions/events | Abu Ma'shar | reason | Locus: Great Introduction VII.9.1490-1508
CORR-01771 | Sun | General significations/actions/events | Abu Ma'shar | intellect | Locus: Great Introduction VII.9.1490-1508
CORR-01772 | Sun | General significations/actions/events | Abu Ma'shar | kingdom | Locus: Great Introduction VII.9.1490-1508
CORR-01773 | Sun | General significations/actions/events | Abu Ma'shar | strength | Locus: Great Introduction VII.9.1490-1508
CORR-01774 | Sun | General significations/actions/events | Abu Ma'shar | victory | Locus: Great Introduction VII.9.1490-1508
CORR-01775 | Sun | General significations/actions/events | Abu Ma'shar | fame | Locus: Great Introduction VII.9.1490-1508
CORR-01776 | Sun | General significations/actions/events | Abu Ma'shar | beauty | Locus: Great Introduction VII.9.1490-1508
CORR-01777 | Sun | General significations/actions/events | Abu Ma'shar | greatness | Locus: Great Introduction VII.9.1490-1508
CORR-01778 | Sun | General significations/actions/events | Abu Ma'shar | desire for kingdom | Locus: Great Introduction VII.9.1490-1508
CORR-01779 | Sun | General significations/actions/events | Abu Ma'shar | assets | Locus: Great Introduction VII.9.1490-1508
CORR-01780 | Sun | General significations/actions/events | Abu Ma'shar | gold | Locus: Great Introduction VII.9.1490-1508
CORR-01781 | Sun | General significations/actions/events | Abu Ma'shar | religion | Locus: Great Introduction VII.9.1490-1508
CORR-01782 | Sun | General significations/actions/events | Abu Ma'shar | afterlife | Locus: Great Introduction VII.9.1490-1508
CORR-01783 | Sun | General significations/actions/events | Abu Ma'shar | revenge | Locus: Great Introduction VII.9.1490-1508
CORR-01784 | Sun | General significations/actions/events | Abu Ma'shar | punishment of rebels | Locus: Great Introduction VII.9.1490-1508
CORR-02118 | Sun | General significations/actions/events | Picatrix | light of the world | Locus: Book III, ch. 1
CORR-02119 | Sun | General significations/actions/events | Picatrix | generative power | Locus: Book III, ch. 1
CORR-02120 | Sun | General significations/actions/events | Picatrix | philosophy | Locus: Book III, ch. 1
CORR-02121 | Sun | General significations/actions/events | Picatrix | divination | Locus: Book III, ch. 1
CORR-02122 | Sun | General significations/actions/events | Picatrix | jurisprudence | Locus: Book III, ch. 1
CORR-02566 | Sun | General significations/actions/events | Bonatti | spirit | Locus: Zoller sec. 4.12.19
CORR-02567 | Sun | General significations/actions/events | Bonatti | vitality | Locus: Zoller sec. 4.12.19
CORR-02568 | Sun | General significations/actions/events | Bonatti | light | Locus: Zoller sec. 4.12.19
CORR-02569 | Sun | General significations/actions/events | Bonatti | beauty | Locus: Zoller sec. 4.12.19
CORR-02570 | Sun | General significations/actions/events | Bonatti | intellect | Locus: Zoller sec. 4.12.19
CORR-02571 | Sun | General significations/actions/events | Bonatti | faith | Locus: Zoller sec. 4.12.19
CORR-02572 | Sun | General significations/actions/events | Bonatti | sovereignty | Locus: Zoller sec. 4.12.19
CORR-02573 | Sun | General significations/actions/events | Bonatti | lay dignity | Locus: Zoller sec. 4.12.19
CORR-02574 | Sun | General significations/actions/events | Bonatti | kingship | Locus: Zoller sec. 4.12.19
CORR-02575 | Sun | General significations/actions/events | Bonatti | government | Locus: Zoller sec. 4.12.19
CORR-02576 | Sun | General significations/actions/events | Bonatti | glory | Locus: Zoller sec. 4.12.19
CORR-02577 | Sun | General significations/actions/events | Bonatti | wealth | Locus: Zoller sec. 4.12.19
<a id="section-8-4-8"></a>
#### 8.4.8. Sun - Manners/character

CORR-01345 | Sun | Manners/character | al-Biruni | intelligent | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01346 | Sun | Manners/character | al-Biruni | knowledgeable | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01347 | Sun | Manners/character | al-Biruni | patient | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01348 | Sun | Manners/character | al-Biruni | chaste | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01349 | Sun | Manners/character | al-Biruni | sensual | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01350 | Sun | Manners/character | al-Biruni | eager for knowledge | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01351 | Sun | Manners/character | al-Biruni | eager for power | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01352 | Sun | Manners/character | al-Biruni | eager for victory | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01353 | Sun | Manners/character | al-Biruni | seeks good name by helping others | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01354 | Sun | Manners/character | al-Biruni | friendly | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01355 | Sun | Manners/character | al-Biruni | hot-tempered but quickly recovers | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-02579 | Sun | Manners/character | Bonatti | sublimity | Locus: Zoller sec. 4.12.19
CORR-02580 | Sun | Manners/character | Bonatti | honesty | Locus: Zoller sec. 4.12.19
CORR-02581 | Sun | Manners/character | Bonatti | generosity | Locus: Zoller sec. 4.12.19
CORR-02582 | Sun | Manners/character | Bonatti | glory | Locus: Zoller sec. 4.12.19
CORR-02583 | Sun | Manners/character | Bonatti | breadth of vision | Locus: Zoller sec. 4.12.19
CORR-03238 | Sun | Manners/character | Lilly | when well dignified Very faithfull | Locus: Book I, ch. 11 - Manners
CORR-03239 | Sun | Manners/character | Lilly | keeping their promises with all puncutuality | Locus: Book I, ch. 11 - Manners
CORR-03240 | Sun | Manners/character | Lilly | a kind of itching desire to Rule | Locus: Book I, ch. 11 - Manners
CORR-03241 | Sun | Manners/character | Lilly | Sway where he comes | Locus: Book I, ch. 11 - Manners
CORR-03242 | Sun | Manners/character | Lilly | Prudent | Locus: Book I, ch. 11 - Manners
CORR-03243 | Sun | Manners/character | Lilly | of incomparable judgment | Locus: Book I, ch. 11 - Manners
CORR-03244 | Sun | Manners/character | Lilly | of great Majesty | Locus: Book I, ch. 11 - Manners
CORR-03245 | Sun | Manners/character | Lilly | Statelinesse | Locus: Book I, ch. 11 - Manners
CORR-03246 | Sun | Manners/character | Lilly | Industrious to acquire Honour | Locus: Book I, ch. 11 - Manners
CORR-03247 | Sun | Manners/character | Lilly | a large Patrimony | Locus: Book I, ch. 11 - Manners
CORR-03248 | Sun | Manners/character | Lilly | yet as willingly departing therewith again | Locus: Book I, ch. 11 - Manners
CORR-03249 | Sun | Manners/character | Lilly | the Solar man usually speaks deliberately | Locus: Book I, ch. 11 - Manners
CORR-03250 | Sun | Manners/character | Lilly | but not many words | Locus: Book I, ch. 11 - Manners
CORR-03251 | Sun | Manners/character | Lilly | those with great confidence | Locus: Book I, ch. 11 - Manners
CORR-03252 | Sun | Manners/character | Lilly | command of his own affection | Locus: Book I, ch. 11 - Manners
CORR-03253 | Sun | Manners/character | Lilly | full of Thought | Locus: Book I, ch. 11 - Manners
CORR-03254 | Sun | Manners/character | Lilly | Secret | Locus: Book I, ch. 11 - Manners
CORR-03255 | Sun | Manners/character | Lilly | Trusty | Locus: Book I, ch. 11 - Manners
CORR-03256 | Sun | Manners/character | Lilly | speaks deliberately | Locus: Book I, ch. 11 - Manners
CORR-03257 | Sun | Manners/character | Lilly | nothwithstanding his great Heart | Locus: Book I, ch. 11 - Manners
CORR-03258 | Sun | Manners/character | Lilly | yet is he Affable | Locus: Book I, ch. 11 - Manners
CORR-03259 | Sun | Manners/character | Lilly | Tractable | Locus: Book I, ch. 11 - Manners
CORR-03260 | Sun | Manners/character | Lilly | very human to all people | Locus: Book I, ch. 11 - Manners
CORR-03261 | Sun | Manners/character | Lilly | one loving Sumptuousnesse | Locus: Book I, ch. 11 - Manners
CORR-03262 | Sun | Manners/character | Lilly | Magnificence | Locus: Book I, ch. 11 - Manners
CORR-03263 | Sun | Manners/character | Lilly | whatever is honourable | Locus: Book I, ch. 11 - Manners
CORR-03264 | Sun | Manners/character | Lilly | no sordid thoughts can enter his heart | Locus: Book I, ch. 11 - Manners
CORR-03265 | Sun | Manners/character | Lilly | etc | Locus: Book I, ch. 11 - Manners
CORR-03266 | Sun | Manners/character | Lilly | dignified Then the Solar man is Arrogant | Locus: Book I, ch. 11 - When ill
CORR-03267 | Sun | Manners/character | Lilly | Proud | Locus: Book I, ch. 11 - When ill
CORR-03268 | Sun | Manners/character | Lilly | disdaining all men | Locus: Book I, ch. 11 - When ill
CORR-03269 | Sun | Manners/character | Lilly | cracking of his Pedegree | Locus: Book I, ch. 11 - When ill
CORR-03270 | Sun | Manners/character | Lilly | he is Pur-blind in Sight | Locus: Book I, ch. 11 - When ill
CORR-03271 | Sun | Manners/character | Lilly | judgment | Locus: Book I, ch. 11 - When ill
CORR-03272 | Sun | Manners/character | Lilly | restlesse | Locus: Book I, ch. 11 - When ill
CORR-03273 | Sun | Manners/character | Lilly | troublesome | Locus: Book I, ch. 11 - When ill
CORR-03274 | Sun | Manners/character | Lilly | domineerning | Locus: Book I, ch. 11 - When ill
CORR-03275 | Sun | Manners/character | Lilly | a mere vapour | Locus: Book I, ch. 11 - When ill
CORR-03276 | Sun | Manners/character | Lilly | expensive | Locus: Book I, ch. 11 - When ill
CORR-03277 | Sun | Manners/character | Lilly | foolish | Locus: Book I, ch. 11 - When ill
CORR-03278 | Sun | Manners/character | Lilly | endued with no gravity in words | Locus: Book I, ch. 11 - When ill
CORR-03279 | Sun | Manners/character | Lilly | or sobernesse in Actions | Locus: Book I, ch. 11 - When ill
CORR-03280 | Sun | Manners/character | Lilly | a Spend-thrift | Locus: Book I, ch. 11 - When ill
CORR-03281 | Sun | Manners/character | Lilly | wasting his Patrimony | Locus: Book I, ch. 11 - When ill
CORR-03282 | Sun | Manners/character | Lilly | hanging after an other mens charity | Locus: Book I, ch. 11 - When ill
CORR-03283 | Sun | Manners/character | Lilly | yet thinks all men are bound to him | Locus: Book I, ch. 11 - When ill
CORR-03284 | Sun | Manners/character | Lilly | because a gentleman born | Locus: Book I, ch. 11 - When ill
<a id="section-8-4-9"></a>
#### 8.4.9. Sun - People/social classes

CORR-01438 | Sun | People/social classes | al-Biruni | kings | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01439 | Sun | People/social classes | al-Biruni | nobles | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01440 | Sun | People/social classes | al-Biruni | chiefs | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01441 | Sun | People/social classes | al-Biruni | generals | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01442 | Sun | People/social classes | al-Biruni | officials | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01443 | Sun | People/social classes | al-Biruni | magistrates | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01444 | Sun | People/social classes | al-Biruni | physicians | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01445 | Sun | People/social classes | al-Biruni | societies | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01785 | Sun | People/social classes | Abu Ma'shar | kings | Locus: Great Introduction VII.9.1490-1508
CORR-01786 | Sun | People/social classes | Abu Ma'shar | princes | Locus: Great Introduction VII.9.1490-1508
CORR-01787 | Sun | People/social classes | Abu Ma'shar | generals | Locus: Great Introduction VII.9.1490-1508
CORR-01788 | Sun | People/social classes | Abu Ma'shar | nobles | Locus: Great Introduction VII.9.1490-1508
CORR-01789 | Sun | People/social classes | Abu Ma'shar | judges | Locus: Great Introduction VII.9.1490-1508
CORR-01790 | Sun | People/social classes | Abu Ma'shar | wise people | Locus: Great Introduction VII.9.1490-1508
CORR-01791 | Sun | People/social classes | Abu Ma'shar | fathers | Locus: Great Introduction VII.9.1490-1508
CORR-01792 | Sun | People/social classes | Abu Ma'shar | middle brothers | Locus: Great Introduction VII.9.1490-1508
CORR-01793 | Sun | People/social classes | Abu Ma'shar | crowds | Locus: Great Introduction VII.9.1490-1508
<a id="section-8-4-10"></a>
#### 8.4.10. Sun - Family/relations

CORR-01243 | Sun | Family/relations | al-Biruni | fathers | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01244 | Sun | Family/relations | al-Biruni | brothers | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01245 | Sun | Family/relations | al-Biruni | slaves | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-02578 | Sun | Family/relations | Bonatti | father, especially in a diurnal nativity | Locus: Zoller sec. 4.12.19
<a id="section-8-4-11"></a>
#### 8.4.11. Sun - Religion/spiritual

CORR-01551 | Sun | Religion/spiritual | al-Biruni | Magians | Locus: Zoller sec. 4.12.14 presenting al-Biruni
CORR-01552 | Sun | Religion/spiritual | al-Biruni | Mithraists | Locus: Zoller sec. 4.12.14 presenting al-Biruni
CORR-02129 | Sun | Religion/spiritual | Picatrix | gentile / planetary-spirit worship in the translated medieval classification | Locus: Book III, ch. 1
CORR-04163 | Sun | Religion/spiritual | Ramesey | angel Michael | Locus: Introduction to Judgment, planetary chapter for Sun
<a id="section-8-4-12"></a>
#### 8.4.12. Sun - Language

CORR-02123 | Sun | Language | Picatrix | Gallic | Locus: Book III, ch. 1
CORR-02124 | Sun | Language | Picatrix | shares Greek with Mercury | Locus: Book III, ch. 1
<a id="section-8-4-13"></a>
#### 8.4.13. Sun - Body/sense/organ

CORR-00021 | Sun | Body/sense/organ | Valens | head | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00022 | Sun | Body/sense/organ | Valens | right eye | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00023 | Sun | Body/sense/organ | Valens | heart | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00024 | Sun | Body/sense/organ | Valens | nerves / perceptive faculties | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00512 | Sun | Body/sense/organ | Ptolemy | sight | Locus: Book III, ch. 12
CORR-00513 | Sun | Body/sense/organ | Ptolemy | brain | Locus: Book III, ch. 12
CORR-00514 | Sun | Body/sense/organ | Ptolemy | heart | Locus: Book III, ch. 12
CORR-00515 | Sun | Body/sense/organ | Ptolemy | sinews | Locus: Book III, ch. 12
CORR-00516 | Sun | Body/sense/organ | Ptolemy | right side of body | Locus: Book III, ch. 12
CORR-01108 | Sun | Body/sense/organ | al-Biruni | brain | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01109 | Sun | Body/sense/organ | al-Biruni | nerves | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01110 | Sun | Body/sense/organ | al-Biruni | hypochondria | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01111 | Sun | Body/sense/organ | al-Biruni | fat | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01112 | Sun | Body/sense/organ | al-Biruni | stomach | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01171 | Sun | Body/sense/organ | al-Biruni | right eye | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01172 | Sun | Body/sense/organ | al-Biruni | sight | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01173 | Sun | Body/sense/organ | al-Biruni | head | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01174 | Sun | Body/sense/organ | al-Biruni | chest | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01175 | Sun | Body/sense/organ | al-Biruni | sides | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01176 | Sun | Body/sense/organ | al-Biruni | teeth | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01177 | Sun | Body/sense/organ | al-Biruni | mouth | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-02125 | Sun | Body/sense/organ | Picatrix | eyes | Locus: Book III, ch. 1
CORR-02126 | Sun | Body/sense/organ | Picatrix | heart | Locus: Book III, ch. 1
CORR-02586 | Sun | Body/sense/organ | Bonatti | face | Locus: Zoller sec. 4.12.19
CORR-02587 | Sun | Body/sense/organ | Bonatti | eye according to sex/sect conventions | Locus: Zoller sec. 4.12.19
CORR-02588 | Sun | Body/sense/organ | Bonatti | heart | Locus: Zoller sec. 4.12.19
CORR-02589 | Sun | Body/sense/organ | Bonatti | marrow | Locus: Zoller sec. 4.12.19
CORR-02590 | Sun | Body/sense/organ | Bonatti | head/thigh associations in the transmitted list | Locus: Zoller sec. 4.12.19
<a id="section-8-4-14"></a>
#### 8.4.14. Sun - Bodily substance/humor

CORR-01107 | Sun | Bodily substance/humor | al-Biruni | lower part of fire | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01794 | Sun | Bodily substance/humor | Abu Ma'shar | yellow bile | Locus: Great Introduction VII.9.1490-1508
CORR-02127 | Sun | Bodily substance/humor | Picatrix | bodily heat | Locus: Book III, ch. 1
CORR-02128 | Sun | Bodily substance/humor | Picatrix | life principle | Locus: Book III, ch. 1
<a id="section-8-4-15"></a>
#### 8.4.15. Sun - Disease/affliction

CORR-02591 | Sun | Disease/affliction | Bonatti | hot/dry disorders | Locus: Zoller sec. 4.12.19
CORR-02592 | Sun | Disease/affliction | Bonatti | eye complaints | Locus: Zoller sec. 4.12.19
CORR-02593 | Sun | Disease/affliction | Bonatti | mouth complaints | Locus: Zoller sec. 4.12.19
CORR-04391 | Sun | Disease/affliction | Ramesey | infirmities of the mouth | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04392 | Sun | Disease/affliction | Ramesey | brain | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04393 | Sun | Disease/affliction | Ramesey | Catharrs | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04394 | Sun | Disease/affliction | Ramesey | rotten Feavers | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04395 | Sun | Disease/affliction | Ramesey | etc. The Sun is never Stationary. He moveth always direct in the Ecliptick | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04396 | Sun | Disease/affliction | Ramesey | is never | Locus: An Introduction to the Judgment of the Stars, ch. 4
<a id="section-8-4-16"></a>
#### 8.4.16. Sun - Age/life stage

CORR-00569 | Sun | Age/life stage | Ptolemy | young adulthood, approximately 19 years | Locus: Book IV, ch. 10
CORR-01178 | Sun | Age/life stage | al-Biruni | full manhood | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01795 | Sun | Age/life stage | Abu Ma'shar | middle age / mature life | Locus: Great Introduction VII.9.1490-1508
<a id="section-8-4-17"></a>
#### 8.4.17. Sun - Physiognomy

CORR-01246 | Sun | Physiognomy | al-Biruni | large head | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01247 | Sun | Physiognomy | al-Biruni | white-yellow complexion | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01248 | Sun | Physiognomy | al-Biruni | long hair | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01249 | Sun | Physiognomy | al-Biruni | yellowish white of eye | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01250 | Sun | Physiognomy | al-Biruni | stammering | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01251 | Sun | Physiognomy | al-Biruni | large folded paunch | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-03285 | Sun | Physiognomy | Lilly | Usually the Sun presents a man of a good | Locus: Book I, ch. 11 - Corporature
CORR-03286 | Sun | Physiognomy | Lilly | large | Locus: Book I, ch. 11 - Corporature
CORR-03287 | Sun | Physiognomy | Lilly | strong Corporature | Locus: Book I, ch. 11 - Corporature
CORR-03288 | Sun | Physiognomy | Lilly | a yellow | Locus: Book I, ch. 11 - Corporature
CORR-03289 | Sun | Physiognomy | Lilly | saffron Complexion | Locus: Book I, ch. 11 - Corporature
CORR-03290 | Sun | Physiognomy | Lilly | a round | Locus: Book I, ch. 11 - Corporature
CORR-03291 | Sun | Physiognomy | Lilly | large Forehead | Locus: Book I, ch. 11 - Corporature
CORR-03292 | Sun | Physiognomy | Lilly | goggle eyes or large | Locus: Book I, ch. 11 - Corporature
CORR-03293 | Sun | Physiognomy | Lilly | sharp | Locus: Book I, ch. 11 - Corporature
CORR-03294 | Sun | Physiognomy | Lilly | piercing | Locus: Book I, ch. 11 - Corporature
CORR-03295 | Sun | Physiognomy | Lilly | a Body strong | Locus: Book I, ch. 11 - Corporature
CORR-03296 | Sun | Physiognomy | Lilly | well composed | Locus: Book I, ch. 11 - Corporature
CORR-03297 | Sun | Physiognomy | Lilly | not so beautifull as lovely | Locus: Book I, ch. 11 - Corporature
CORR-03298 | Sun | Physiognomy | Lilly | full of health | Locus: Book I, ch. 11 - Corporature
CORR-03299 | Sun | Physiognomy | Lilly | their hair yellowish | Locus: Book I, ch. 11 - Corporature
CORR-03300 | Sun | Physiognomy | Lilly | therefore quickly bald | Locus: Book I, ch. 11 - Corporature
CORR-03301 | Sun | Physiognomy | Lilly | much Hair on their Beard | Locus: Book I, ch. 11 - Corporature
CORR-03302 | Sun | Physiognomy | Lilly | usually an high ruddy Complexion | Locus: Book I, ch. 11 - Corporature
CORR-03303 | Sun | Physiognomy | Lilly | their bodies fleshy | Locus: Book I, ch. 11 - Corporature
CORR-03304 | Sun | Physiognomy | Lilly | in conditions they are very bountifull honest | Locus: Book I, ch. 11 - Corporature
CORR-03305 | Sun | Physiognomy | Lilly | sincere | Locus: Book I, ch. 11 - Corporature
CORR-03306 | Sun | Physiognomy | Lilly | wel-minded | Locus: Book I, ch. 11 - Corporature
CORR-03307 | Sun | Physiognomy | Lilly | of great | Locus: Book I, ch. 11 - Corporature
CORR-03308 | Sun | Physiognomy | Lilly | large Heart | Locus: Book I, ch. 11 - Corporature
CORR-03309 | Sun | Physiognomy | Lilly | High-minded | Locus: Book I, ch. 11 - Corporature
CORR-03310 | Sun | Physiognomy | Lilly | of healthfull Constitution | Locus: Book I, ch. 11 - Corporature
CORR-03311 | Sun | Physiognomy | Lilly | very human | Locus: Book I, ch. 11 - Corporature
CORR-03312 | Sun | Physiognomy | Lilly | yet sufficiently Spirited | Locus: Book I, ch. 11 - Corporature
CORR-03313 | Sun | Physiognomy | Lilly | not Loquacious. In the Sun | Locus: Book I, ch. 11 - Corporature
CORR-03314 | Sun | Physiognomy | Lilly | we can only say he is oriental in the figure | Locus: Book I, ch. 11 - Corporature
CORR-03315 | Sun | Physiognomy | Lilly | or in the oriental quarter of the figure | Locus: Book I, ch. 11 - Corporature
CORR-03316 | Sun | Physiognomy | Lilly | or Occidentiall | Locus: Book I, ch. 11 - Corporature
CORR-03317 | Sun | Physiognomy | Lilly | etc | Locus: Book I, ch. 11 - Corporature
CORR-03318 | Sun | Physiognomy | Lilly | all other planets are either oriental | Locus: Book I, ch. 11 - Corporature
CORR-03319 | Sun | Physiognomy | Lilly | when they rise | Locus: Book I, ch. 11 - Corporature
CORR-03320 | Sun | Physiognomy | Lilly | appear before him in the morning. Occidentall | Locus: Book I, ch. 11 - Corporature
CORR-03321 | Sun | Physiognomy | Lilly | when they are seen above the earth after he is set. Quality of men | Locus: Book I, ch. 11 - Corporature
CORR-03322 | Sun | Physiognomy | Lilly | their professions He signifies kings | Locus: Book I, ch. 11 - Corporature
CORR-03323 | Sun | Physiognomy | Lilly | princes | Locus: Book I, ch. 11 - Corporature
CORR-03324 | Sun | Physiognomy | Lilly | Emperours | Locus: Book I, ch. 11 - Corporature
CORR-03325 | Sun | Physiognomy | Lilly | Dukes | Locus: Book I, ch. 11 - Corporature
CORR-03326 | Sun | Physiognomy | Lilly | Marquesses | Locus: Book I, ch. 11 - Corporature
CORR-03327 | Sun | Physiognomy | Lilly | Earles | Locus: Book I, ch. 11 - Corporature
CORR-03328 | Sun | Physiognomy | Lilly | Barons | Locus: Book I, ch. 11 - Corporature
CORR-03329 | Sun | Physiognomy | Lilly | Lieutenants | Locus: Book I, ch. 11 - Corporature
CORR-03330 | Sun | Physiognomy | Lilly | Deputy-Lieutenants of countries | Locus: Book I, ch. 11 - Corporature
CORR-03331 | Sun | Physiognomy | Lilly | Magistrates | Locus: Book I, ch. 11 - Corporature
CORR-03332 | Sun | Physiognomy | Lilly | Gentlemen in general | Locus: Book I, ch. 11 - Corporature
CORR-03333 | Sun | Physiognomy | Lilly | Courtiers | Locus: Book I, ch. 11 - Corporature
CORR-03334 | Sun | Physiognomy | Lilly | desirers of Honour | Locus: Book I, ch. 11 - Corporature
CORR-03335 | Sun | Physiognomy | Lilly | Preferment | Locus: Book I, ch. 11 - Corporature
CORR-03336 | Sun | Physiognomy | Lilly | Justices of Peace | Locus: Book I, ch. 11 - Corporature
CORR-03337 | Sun | Physiognomy | Lilly | Majors | Locus: Book I, ch. 11 - Corporature
CORR-03338 | Sun | Physiognomy | Lilly | High-Sheriffs | Locus: Book I, ch. 11 - Corporature
CORR-03339 | Sun | Physiognomy | Lilly | High-Constables | Locus: Book I, ch. 11 - Corporature
CORR-03340 | Sun | Physiognomy | Lilly | great Huntsmen | Locus: Book I, ch. 11 - Corporature
CORR-03341 | Sun | Physiognomy | Lilly | Deputy-Lieutenants | Locus: Book I, ch. 11 - Corporature
CORR-03342 | Sun | Physiognomy | Lilly | stewards of Noble-mens houses | Locus: Book I, ch. 11 - Corporature
CORR-03343 | Sun | Physiognomy | Lilly | the principal Magistrate of any City | Locus: Book I, ch. 11 - Corporature
CORR-03344 | Sun | Physiognomy | Lilly | town | Locus: Book I, ch. 11 - Corporature
CORR-03345 | Sun | Physiognomy | Lilly | Castle or country-Villiage | Locus: Book I, ch. 11 - Corporature
CORR-03346 | Sun | Physiognomy | Lilly | yea | Locus: Book I, ch. 11 - Corporature
CORR-03347 | Sun | Physiognomy | Lilly | though a petty Constable | Locus: Book I, ch. 11 - Corporature
CORR-03348 | Sun | Physiognomy | Lilly | where no better | Locus: Book I, ch. 11 - Corporature
CORR-03349 | Sun | Physiognomy | Lilly | or greater officer is | Locus: Book I, ch. 11 - Corporature
CORR-03350 | Sun | Physiognomy | Lilly | Goldsmiths | Locus: Book I, ch. 11 - Corporature
CORR-03351 | Sun | Physiognomy | Lilly | Brasiers | Locus: Book I, ch. 11 - Corporature
CORR-03352 | Sun | Physiognomy | Lilly | Pewterers | Locus: Book I, ch. 11 - Corporature
CORR-03353 | Sun | Physiognomy | Lilly | Coppersmiths | Locus: Book I, ch. 11 - Corporature
CORR-03354 | Sun | Physiognomy | Lilly | Minters of money. Sicknesse Pimples in the face | Locus: Book I, ch. 11 - Corporature
CORR-03355 | Sun | Physiognomy | Lilly | Palpitation or Trembling | Locus: Book I, ch. 11 - Corporature
CORR-03356 | Sun | Physiognomy | Lilly | or any | Locus: Book I, ch. 11 - Corporature
<a id="section-8-4-18"></a>
#### 8.4.18. Sun - Color

CORR-00029 | Sun | Color | Valens | yellowish | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00612 | Sun | Color | al-Biruni | shining reddish-yellow | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00613 | Sun | Color | al-Biruni | may take color of lord of hour | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02162 | Sun | Color | Picatrix | ruby red | Locus: Book III, ch. 1
CORR-02163 | Sun | Color | Picatrix | golden yellow | Locus: Book III, ch. 1
CORR-02350 | Sun | Color | Picatrix | yellow/orpiment color | Locus: Book III, ch. 3 | Discrepancy: D7
CORR-03237 | Sun | Color | Lilly | being so continuallly visible to all mortal men; He passeth through all the 12 signs of the Zodiac in 1 year, or 365 days and certain hours. | Locus: Book I, ch. 11 - Colour
CORR-04086 | Sun | Color | Lilly | yellow | Locus: Book I, planetary chapter for Sun
CORR-04087 | Sun | Color | Lilly | golden | Locus: Book I, planetary chapter for Sun
CORR-04088 | Sun | Color | Lilly | scarlet/red | Locus: Book I, planetary chapter for Sun
<a id="section-8-4-19"></a>
#### 8.4.19. Sun - Taste

CORR-00030 | Sun | Taste | Valens | bitter | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00611 | Sun | Taste | al-Biruni | penetrating/pungent | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02131 | Sun | Taste | Picatrix | thick | Locus: Book III, ch. 1
CORR-02132 | Sun | Taste | Picatrix | sweet | Locus: Book III, ch. 1
CORR-02594 | Sun | Taste | Bonatti | sharp | Locus: Zoller sec. 4.12.19
CORR-04337 | Sun | Taste | Ramesey | Yellow | Locus: An Introduction to the Judgment of the Stars, ch. 4
<a id="section-8-4-20"></a>
#### 8.4.20. Sun - Clothing/fabric

CORR-02130 | Sun | Clothing/fabric | Picatrix | noble cloth woven with gold | Locus: Book III, ch. 1
CORR-02351 | Sun | Clothing/fabric | Picatrix | golden-yellow silk | Locus: Book III, ch. 3
<a id="section-8-4-21"></a>
#### 8.4.21. Sun - Metal

CORR-00025 | Sun | Metal | Valens | gold | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00840 | Sun | Metal | al-Biruni | gold | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00841 | Sun | Metal | al-Biruni | royal coinage | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02138 | Sun | Metal | Picatrix | gold | Locus: Book III, ch. 1
CORR-02584 | Sun | Metal | Bonatti | gold | Locus: Zoller sec. 4.12.19
CORR-02585 | Sun | Metal | Bonatti | raw gold | Locus: Zoller sec. 4.12.19
CORR-04089 | Sun | Metal | Lilly | gold | Locus: Book I, planetary chapter for Sun
CORR-04161 | Sun | Metal | Ramesey | gold | Locus: Introduction to Judgment, planetary chapter for Sun
CORR-04358 | Sun | Metal | Ramesey | the Sun ruled gold. The Sea-Calf | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04359 | Sun | Metal | Ramesey | whose Nature is to resist lightning | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04360 | Sun | Metal | Ramesey | Shel-fish | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04361 | Sun | Metal | Ramesey | the Star-fish for her parching heat | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04362 | Sun | Metal | Ramesey | the | Locus: An Introduction to the Judgment of the Stars, ch. 4
<a id="section-8-4-22"></a>
#### 8.4.22. Sun - Mineral/ore

CORR-00842 | Sun | Mineral/ore | al-Biruni | yellow sulphur | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00843 | Sun | Mineral/ore | al-Biruni | orpiment | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00844 | Sun | Mineral/ore | al-Biruni | realgar | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00845 | Sun | Mineral/ore | al-Biruni | pitch | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00846 | Sun | Mineral/ore | al-Biruni | Pharaonic glass | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02376 | Sun | Mineral/ore | Picatrix | Egyptian glass | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02377 | Sun | Mineral/ore | Picatrix | arsenic | Locus: Book II, ch. 10 | Discrepancy: D8
<a id="section-8-4-23"></a>
#### 8.4.23. Sun - Stone/gem

CORR-00847 | Sun | Stone/gem | al-Biruni | jacinth | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00848 | Sun | Stone/gem | al-Biruni | lapis lazuli | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00849 | Sun | Stone/gem | al-Biruni | marble | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02136 | Sun | Stone/gem | Picatrix | ruby | Locus: Book III, ch. 1
CORR-02137 | Sun | Stone/gem | Picatrix | jacinth | Locus: Book III, ch. 1
CORR-02378 | Sun | Stone/gem | Picatrix | garnet | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02379 | Sun | Stone/gem | Picatrix | diamond | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02380 | Sun | Stone/gem | Picatrix | red pearls | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02381 | Sun | Stone/gem | Picatrix | shining clear stones | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02382 | Sun | Stone/gem | Picatrix | hematite in part | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02383 | Sun | Stone/gem | Picatrix | azumbedich in part | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02384 | Sun | Stone/gem | Picatrix | Balas ruby in part | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02385 | Sun | Stone/gem | Picatrix | yellow marcasite in part | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-04338 | Sun | Stone/gem | Ramesey | indeed of the whole scope of these my writings | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04339 | Sun | Stone/gem | Ramesey | yet they must pardon me if I will not conclude as the vulgar | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04340 | Sun | Stone/gem | Ramesey | illiterate in such mysteries do | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04341 | Sun | Stone/gem | Ramesey | for I have learned this modest lesson Not to condemn what I am ignorant of | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04342 | Sun | Stone/gem | Ramesey | for of all things there can be none so ridiculous as for a man to dislike | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04343 | Sun | Stone/gem | Ramesey | contradict | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04344 | Sun | Stone/gem | Ramesey | gainsay or condemn what he is ignorant of: if thou hast no belief in these matters | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04345 | Sun | Stone/gem | Ramesey | yet mayst thou benefit thy self thereby | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04346 | Sun | Stone/gem | Ramesey | it is but thy pains in trying the conclusions | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04347 | Sun | Stone/gem | Ramesey | if they fail | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04348 | Sun | Stone/gem | Ramesey | then mayst thou on good ground condemn them | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04349 | Sun | Stone/gem | Ramesey | if they hit | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04350 | Sun | Stone/gem | Ramesey | thou reapest hereby a double benefit | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04351 | Sun | Stone/gem | Ramesey | knowledge | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04352 | Sun | Stone/gem | Ramesey | experience | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04353 | Sun | Stone/gem | Ramesey | wherefore by the way I thought good to hint at this | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04354 | Sun | Stone/gem | Ramesey | that thou mayest not persist in thy ill conceit of this Heavenly Art of the Judgment of the stars | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04355 | Sun | Stone/gem | Ramesey | or Astrology | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04356 | Sun | Stone/gem | Ramesey | since thou mayst let it alone till thou beest urged by any Artist to have any esteem thereof | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04357 | Sun | Stone/gem | Ramesey | though never so slight: but to our business in hand. Of Mettals or | Locus: An Introduction to the Judgment of the Stars, ch. 4
<a id="section-8-4-24"></a>
#### 8.4.24. Sun - Tree

CORR-02139 | Sun | Tree | Picatrix | palms | Locus: Book III, ch. 1
<a id="section-8-4-25"></a>
#### 8.4.25. Sun - Herb/plant/crop

CORR-00922 | Sun | Herb/plant/crop | al-Biruni | date palm | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00923 | Sun | Herb/plant/crop | al-Biruni | mulberry | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00924 | Sun | Herb/plant/crop | al-Biruni | vine | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00925 | Sun | Herb/plant/crop | al-Biruni | tall oily-fruited trees | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00926 | Sun | Herb/plant/crop | al-Biruni | dodder | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00927 | Sun | Herb/plant/crop | al-Biruni | sugar cane | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00928 | Sun | Herb/plant/crop | al-Biruni | manna | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-02140 | Sun | Herb/plant/crop | Picatrix | saffron | Locus: Book III, ch. 1
CORR-02141 | Sun | Herb/plant/crop | Picatrix | rose | Locus: Book III, ch. 1
CORR-02142 | Sun | Herb/plant/crop | Picatrix | wheat with Saturn | Locus: Book III, ch. 1
CORR-02143 | Sun | Herb/plant/crop | Picatrix | grain with Saturn | Locus: Book III, ch. 1
CORR-02144 | Sun | Herb/plant/crop | Picatrix | olives with Saturn | Locus: Book III, ch. 1
<a id="section-8-4-26"></a>
#### 8.4.26. Sun - Food/fruit/grain/drink

CORR-00026 | Sun | Food/fruit/grain/drink | Valens | wheat | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00027 | Sun | Food/fruit/grain/drink | Valens | barley | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00968 | Sun | Food/fruit/grain/drink | al-Biruni | very warm salutary/common substances | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00969 | Sun | Food/fruit/grain/drink | al-Biruni | foods | Locus: Zoller sec. 4.12.6 presenting al-Biruni
<a id="section-8-4-27"></a>
#### 8.4.27. Sun - Incense/aromatic/spice

CORR-02145 | Sun | Incense/aromatic/spice | Picatrix | aloeswood | Locus: Book III, ch. 1
CORR-02146 | Sun | Incense/aromatic/spice | Picatrix | sandalwood | Locus: Book III, ch. 1
CORR-02147 | Sun | Incense/aromatic/spice | Picatrix | lac resin | Locus: Book III, ch. 1
CORR-02148 | Sun | Incense/aromatic/spice | Picatrix | finest aloes | Locus: Book III, ch. 1
CORR-02352 | Sun | Incense/aromatic/spice | Picatrix | musk | Locus: Book III, ch. 3
CORR-02353 | Sun | Incense/aromatic/spice | Picatrix | amber; balanced pleasant suffumigation | Locus: Book III, ch. 3
<a id="section-8-4-28"></a>
#### 8.4.28. Sun - Animal/quadruped

CORR-01016 | Sun | Animal/quadruped | al-Biruni | sheep | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01017 | Sun | Animal/quadruped | al-Biruni | mountain goat | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01018 | Sun | Animal/quadruped | al-Biruni | deer | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01019 | Sun | Animal/quadruped | al-Biruni | Arabian horse | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01020 | Sun | Animal/quadruped | al-Biruni | lion | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01021 | Sun | Animal/quadruped | al-Biruni | crocodile | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01022 | Sun | Animal/quadruped | al-Biruni | nocturnal concealed animals | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-02149 | Sun | Animal/quadruped | Picatrix | human beings | Locus: Book III, ch. 1
CORR-02150 | Sun | Animal/quadruped | Picatrix | bulls | Locus: Book III, ch. 1
CORR-02151 | Sun | Animal/quadruped | Picatrix | horses | Locus: Book III, ch. 1
CORR-02152 | Sun | Animal/quadruped | Picatrix | camels | Locus: Book III, ch. 1
CORR-02153 | Sun | Animal/quadruped | Picatrix | rams | Locus: Book III, ch. 1
CORR-02154 | Sun | Animal/quadruped | Picatrix | cows | Locus: Book III, ch. 1
CORR-02155 | Sun | Animal/quadruped | Picatrix | large powerful animals | Locus: Book III, ch. 1
CORR-02156 | Sun | Animal/quadruped | Picatrix | bears with Mars | Locus: Book III, ch. 1
CORR-04368 | Sun | Animal/quadruped | Ramesey | pag. 10.) For after the aforesaid Conjunction | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04369 | Sun | Animal/quadruped | Ramesey | the Male Baboon will neither look up nor eat | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04370 | Sun | Animal/quadruped | Ramesey | but goes still dejected | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04371 | Sun | Animal/quadruped | Ramesey | as it were lamenting the ravishment of the Moon | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04372 | Sun | Animal/quadruped | Ramesey | with this disdainfull passion | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04373 | Sun | Animal/quadruped | Ramesey | in like manner the Female at that time sendeth forth blood out of her womb of Conception | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04374 | Sun | Animal/quadruped | Ramesey | for which cause the Egyptians signifie by a Baboon the Moon | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04375 | Sun | Animal/quadruped | Ramesey | her rising by his standing upright | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04376 | Sun | Animal/quadruped | Ramesey | holding his hands up toward heaven. He causeth | Locus: An Introduction to the Judgment of the Stars, ch. 4
<a id="section-8-4-29"></a>
#### 8.4.29. Sun - Bird

CORR-01101 | Sun | Bird | al-Biruni | eagle | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01102 | Sun | Bird | al-Biruni | ringdove | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01103 | Sun | Bird | al-Biruni | turtledove | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01104 | Sun | Bird | al-Biruni | cock | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01105 | Sun | Bird | al-Biruni | falcon | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-02157 | Sun | Bird | Picatrix | hawks | Locus: Book III, ch. 1
CORR-02158 | Sun | Bird | Picatrix | falcons | Locus: Book III, ch. 1
CORR-02159 | Sun | Bird | Picatrix | eagles | Locus: Book III, ch. 1
CORR-02160 | Sun | Bird | Picatrix | peacocks with Mars | Locus: Book III, ch. 1
<a id="section-8-4-30"></a>
#### 8.4.30. Sun - Fish/aquatic

CORR-04363 | Sun | Fish/aquatic | Ramesey | called Strombi that follow their King | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04364 | Sun | Fish/aquatic | Ramesey | Margari which have a King also | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04365 | Sun | Fish/aquatic | Ramesey | these Margari being dryed | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04366 | Sun | Fish/aquatic | Ramesey | are fixed into a stone of a golden colour | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04367 | Sun | Fish/aquatic | Ramesey | as witnesseth Cornelius Agrippa. All such | Locus: An Introduction to the Judgment of the Stars, ch. 4
<a id="section-8-4-31"></a>
#### 8.4.31. Sun - Reptile/insect/vermin

CORR-02161 | Sun | Reptile/insect/vermin | Picatrix | large snakes | Locus: Book III, ch. 1
<a id="section-8-4-32"></a>
#### 8.4.32. Sun - Place/building/terrain

CORR-00688 | Sun | Place/building/terrain | al-Biruni | mountains rich in minerals | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00760 | Sun | Place/building/terrain | al-Biruni | royal palaces | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00761 | Sun | Place/building/terrain | al-Biruni | sultans' palaces | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-02133 | Sun | Place/building/terrain | Picatrix | regal cities | Locus: Book III, ch. 1
CORR-02134 | Sun | Place/building/terrain | Picatrix | royal residences | Locus: Book III, ch. 1
CORR-02135 | Sun | Place/building/terrain | Picatrix | elevated valuable places | Locus: Book III, ch. 1
<a id="section-8-4-33"></a>
#### 8.4.33. Sun - Country/region/climate

CORR-00687 | Sun | Country/region/climate | al-Biruni | fourth climate | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00762 | Sun | Country/region/climate | al-Biruni | Hijaz | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00763 | Sun | Country/region/climate | al-Biruni | Jerusalem | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00764 | Sun | Country/region/climate | al-Biruni | Mount Lebanon | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00765 | Sun | Country/region/climate | al-Biruni | Armenia | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00766 | Sun | Country/region/climate | al-Biruni | Alan | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00767 | Sun | Country/region/climate | al-Biruni | Dailam | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00768 | Sun | Country/region/climate | al-Biruni | Khurasan toward China | Locus: Zoller sec. 4.12.3 presenting al-Biruni
<a id="section-8-4-34"></a>
#### 8.4.34. Sun - Weather/wind

CORR-04377 | Sun | Weather/wind | Ramesey | Weather according to the Season | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04378 | Sun | Weather/wind | Ramesey | etc. Of the which more hereafter. Princes Palaces | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04379 | Sun | Weather/wind | Ramesey | Courts | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04380 | Sun | Weather/wind | Ramesey | Houses | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04381 | Sun | Weather/wind | Ramesey | all magnificent Buildings | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04382 | Sun | Weather/wind | Ramesey | Halls | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04383 | Sun | Weather/wind | Ramesey | Dining-rooms | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04384 | Sun | Weather/wind | Ramesey | Parlers | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04385 | Sun | Weather/wind | Ramesey | etc. He loveth | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04386 | Sun | Weather/wind | Ramesey | delighteth in the East part of the World | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04387 | Sun | Weather/wind | Ramesey | Eastern Winds. Of the Celestial signs | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04388 | Sun | Weather/wind | Ramesey | he ruleth for his house only Leo. He ruleth by day the fiery Triplicity | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04389 | Sun | Weather/wind | Ramesey | viz. Aries | Locus: An Introduction to the Judgment of the Stars, ch. 4
CORR-04390 | Sun | Weather/wind | Ramesey | Leo | Locus: An Introduction to the Judgment of the Stars, ch. 4
<a id="section-8-4-35"></a>
#### 8.4.35. Sun - Day/hour/time

CORR-00685 | Sun | Day/hour/time | al-Biruni | Sunday | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00686 | Sun | Day/hour/time | al-Biruni | Thursday night | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-02595 | Sun | Day/hour/time | Bonatti | Sunday | Locus: Zoller sec. 4.12.19
CORR-04090 | Sun | Day/hour/time | Lilly | Sunday | Locus: Book I, planetary chapter for Sun
CORR-04162 | Sun | Day/hour/time | Ramesey | Sunday | Locus: Introduction to Judgment, planetary chapter for Sun
<a id="section-8-4-36"></a>
#### 8.4.36. Sun - Friends/enemies

CORR-04091 | Sun | Friends/enemies | Lilly | friend to all planets except Saturn | Locus: Book I, planetary chapter for Sun
CORR-04092 | Sun | Friends/enemies | Lilly | enemy: Saturn | Locus: Book I, planetary chapter for Sun
CORR-04164 | Sun | Friends/enemies | Ramesey | friends: Jupiter, Mars, Venus, Mercury, Moon | Locus: Introduction to Judgment, planetary chapter for Sun
CORR-04165 | Sun | Friends/enemies | Ramesey | enemy: Saturn | Locus: Introduction to Judgment, planetary chapter for Sun
<a id="section-8-4-37"></a>
#### 8.4.37. Sun - Orb/timing/lifespan

CORR-02596 | Sun | Orb/timing/lifespan | Bonatti | orb: 15 degrees | Locus: Zoller sec. 4.12.19
<a id="section-8-5"></a>
### 8.5. Venus

Correspondences for Venus. Related evidence: [recurrence](#section-7-5); [missing-evidence matrix](#section-9-5); [discrepancies](#section-6).

<a id="section-8-5-1"></a>
#### 8.5.1. Venus - Fundamental nature/quality

CORR-00354 | Venus | Fundamental nature/quality | Ptolemy | temperate | Locus: Book I, ch. 4, Of the Power of the Planets | Discrepancy: D2
CORR-00355 | Venus | Fundamental nature/quality | Ptolemy | moisture predominates over solar warmth | Locus: Book I, ch. 4, Of the Power of the Planets | Discrepancy: D2
CORR-00614 | Venus | Fundamental nature/quality | al-Biruni | moderately cold | Locus: Zoller sec. 4.12.1 presenting al-Biruni | Discrepancy: D4
CORR-00615 | Venus | Fundamental nature/quality | al-Biruni | moist; moisture predominates | Locus: Zoller sec. 4.12.1 presenting al-Biruni | Discrepancy: D4
CORR-01796 | Venus | Fundamental nature/quality | Abu Ma'shar | cold | Locus: Great Introduction VII.9.1510-1539
CORR-01797 | Venus | Fundamental nature/quality | Abu Ma'shar | moist | Locus: Great Introduction VII.9.1510-1539
CORR-01798 | Venus | Fundamental nature/quality | Abu Ma'shar | phlegmatic | Locus: Great Introduction VII.9.1510-1539
CORR-01799 | Venus | Fundamental nature/quality | Abu Ma'shar | temperate | Locus: Great Introduction VII.9.1510-1539
CORR-01800 | Venus | Fundamental nature/quality | Abu Ma'shar | fortunate | Locus: Great Introduction VII.9.1510-1539
CORR-04093 | Venus | Fundamental nature/quality | Lilly | cold | Locus: Book I, planetary chapter for Venus
CORR-04094 | Venus | Fundamental nature/quality | Lilly | moist | Locus: Book I, planetary chapter for Venus
CORR-04095 | Venus | Fundamental nature/quality | Lilly | temperate in the Renaissance elemental scheme | Locus: Book I, planetary chapter for Venus
CORR-04166 | Venus | Fundamental nature/quality | Ramesey | feminine | Locus: Introduction to Judgment, planetary chapter for Venus
CORR-04167 | Venus | Fundamental nature/quality | Ramesey | nocturnal | Locus: Introduction to Judgment, planetary chapter for Venus
CORR-04168 | Venus | Fundamental nature/quality | Ramesey | cold | Locus: Introduction to Judgment, planetary chapter for Venus
CORR-04169 | Venus | Fundamental nature/quality | Ramesey | moist | Locus: Introduction to Judgment, planetary chapter for Venus
<a id="section-8-5-2"></a>
#### 8.5.2. Venus - Benefic/malefic status

CORR-00358 | Venus | Benefic/malefic status | Ptolemy | benefic | Locus: Book I, ch. 5
CORR-00616 | Venus | Benefic/malefic status | al-Biruni | lesser benefic | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02597 | Venus | Benefic/malefic status | Bonatti | benefic | Locus: Zoller sec. 4.12.21
CORR-04098 | Venus | Benefic/malefic status | Lilly | lesser fortune / benefic | Locus: Book I, planetary chapter for Venus
CORR-04170 | Venus | Benefic/malefic status | Ramesey | benefic / fortune | Locus: Introduction to Judgment, planetary chapter for Venus
<a id="section-8-5-3"></a>
#### 8.5.3. Venus - Gender/sex

CORR-00369 | Venus | Gender/sex | Ptolemy | feminine | Locus: Book I, ch. 6
CORR-00381 | Venus | Gender/sex | Ptolemy | eastern-quadrant placement masculinizes | Locus: Book I, ch. 6
CORR-00382 | Venus | Gender/sex | Ptolemy | western-quadrant placement feminizes | Locus: Book I, ch. 6
CORR-00617 | Venus | Gender/sex | al-Biruni | feminine | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02598 | Venus | Gender/sex | Bonatti | feminine | Locus: Zoller sec. 4.12.21
CORR-04096 | Venus | Gender/sex | Lilly | feminine | Locus: Book I, planetary chapter for Venus
<a id="section-8-5-4"></a>
#### 8.5.4. Venus - Sect/day-night

CORR-00302 | Venus | Sect/day-night | Valens | night sect | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00391 | Venus | Sect/day-night | Ptolemy | nocturnal | Locus: Book I, ch. 7
CORR-00618 | Venus | Sect/day-night | al-Biruni | nocturnal | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02599 | Venus | Sect/day-night | Bonatti | nocturnal | Locus: Zoller sec. 4.12.21
CORR-04097 | Venus | Sect/day-night | Lilly | nocturnal | Locus: Book I, planetary chapter for Venus
<a id="section-8-5-5"></a>
#### 8.5.5. Venus - Element/humor/temperament

CORR-01120 | Venus | Element/humor/temperament | al-Biruni | flesh | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01121 | Venus | Element/humor/temperament | al-Biruni | fat | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01122 | Venus | Element/humor/temperament | al-Biruni | spinal marrow | Locus: Zoller sec. 4.12.8 presenting al-Biruni
<a id="section-8-5-6"></a>
#### 8.5.6. Venus - Properties/form

CORR-00689 | Venus | Properties/form | al-Biruni | pungent | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00690 | Venus | Properties/form | al-Biruni | agreeable | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00691 | Venus | Properties/form | al-Biruni | delicious | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00692 | Venus | Properties/form | al-Biruni | beautiful | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00693 | Venus | Properties/form | al-Biruni | soft | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00694 | Venus | Properties/form | al-Biruni | ripe | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00695 | Venus | Properties/form | al-Biruni | squareness | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00696 | Venus | Properties/form | al-Biruni | dispersion | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00697 | Venus | Properties/form | al-Biruni | smoothness | Locus: Zoller sec. 4.12.2 presenting al-Biruni
<a id="section-8-5-7"></a>
#### 8.5.7. Venus - General significations/actions/events

CORR-00239 | Venus | General significations/actions/events | Valens | desire | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00240 | Venus | General significations/actions/events | Valens | love | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00241 | Venus | General significations/actions/events | Valens | nurture | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00242 | Venus | General significations/actions/events | Valens | cheerfulness | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00243 | Venus | General significations/actions/events | Valens | friendship | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00244 | Venus | General significations/actions/events | Valens | companionship | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00245 | Venus | General significations/actions/events | Valens | acquisition of property | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00246 | Venus | General significations/actions/events | Valens | purchase of ornaments | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00247 | Venus | General significations/actions/events | Valens | favorable agreements | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00248 | Venus | General significations/actions/events | Valens | marriages | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00249 | Venus | General significations/actions/events | Valens | pure/clean trades | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00250 | Venus | General significations/actions/events | Valens | fine voice | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00251 | Venus | General significations/actions/events | Valens | music | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00252 | Venus | General significations/actions/events | Valens | sweet singing | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00253 | Venus | General significations/actions/events | Valens | beauty | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00254 | Venus | General significations/actions/events | Valens | painting | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00255 | Venus | General significations/actions/events | Valens | color mixing | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00256 | Venus | General significations/actions/events | Valens | embroidery | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00257 | Venus | General significations/actions/events | Valens | dyeing | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00258 | Venus | General significations/actions/events | Valens | unguent making | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00259 | Venus | General significations/actions/events | Valens | craftsmanship | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00260 | Venus | General significations/actions/events | Valens | trade | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00261 | Venus | General significations/actions/events | Valens | cleanliness | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00262 | Venus | General significations/actions/events | Valens | toys | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00263 | Venus | General significations/actions/events | Valens | weights and measures | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00264 | Venus | General significations/actions/events | Valens | markets | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00265 | Venus | General significations/actions/events | Valens | factories | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00266 | Venus | General significations/actions/events | Valens | giving and receiving gifts | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00267 | Venus | General significations/actions/events | Valens | laughter | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00268 | Venus | General significations/actions/events | Valens | good cheer | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00269 | Venus | General significations/actions/events | Valens | ornamentation | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00270 | Venus | General significations/actions/events | Valens | hunting in moist places | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00271 | Venus | General significations/actions/events | Valens | benefits from royal women | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00272 | Venus | General significations/actions/events | Valens | high rank | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00462 | Venus | General significations/actions/events | Ptolemy | fame | Locus: Book II, ch. 8
CORR-00463 | Venus | General significations/actions/events | Ptolemy | honor | Locus: Book II, ch. 8
CORR-00464 | Venus | General significations/actions/events | Ptolemy | happiness | Locus: Book II, ch. 8
CORR-00465 | Venus | General significations/actions/events | Ptolemy | abundance | Locus: Book II, ch. 8
CORR-00466 | Venus | General significations/actions/events | Ptolemy | happy marriage | Locus: Book II, ch. 8
CORR-00467 | Venus | General significations/actions/events | Ptolemy | many children | Locus: Book II, ch. 8
CORR-00468 | Venus | General significations/actions/events | Ptolemy | increase in property | Locus: Book II, ch. 8
CORR-00469 | Venus | General significations/actions/events | Ptolemy | bodily health | Locus: Book II, ch. 8
CORR-00470 | Venus | General significations/actions/events | Ptolemy | alliances and friendship | Locus: Book II, ch. 8
CORR-00975 | Venus | General significations/actions/events | al-Biruni | coitus | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00976 | Venus | General significations/actions/events | al-Biruni | sensuality | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-01504 | Venus | General significations/actions/events | al-Biruni | laziness | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01505 | Venus | General significations/actions/events | al-Biruni | laughter | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01506 | Venus | General significations/actions/events | al-Biruni | jesting | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01507 | Venus | General significations/actions/events | al-Biruni | dancing | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01508 | Venus | General significations/actions/events | al-Biruni | wine | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01509 | Venus | General significations/actions/events | al-Biruni | chess | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01510 | Venus | General significations/actions/events | al-Biruni | draughts | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01511 | Venus | General significations/actions/events | al-Biruni | cheating | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01512 | Venus | General significations/actions/events | al-Biruni | pleasure-seeking | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01513 | Venus | General significations/actions/events | al-Biruni | non-quarrelsome behavior | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01514 | Venus | General significations/actions/events | al-Biruni | sexual excess | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01515 | Venus | General significations/actions/events | al-Biruni | good speech | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01516 | Venus | General significations/actions/events | al-Biruni | ornaments | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01517 | Venus | General significations/actions/events | al-Biruni | perfume | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01518 | Venus | General significations/actions/events | al-Biruni | song | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01519 | Venus | General significations/actions/events | al-Biruni | gold | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01520 | Venus | General significations/actions/events | al-Biruni | silver | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01521 | Venus | General significations/actions/events | al-Biruni | fine clothes | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01804 | Venus | General significations/actions/events | Abu Ma'shar | beauty | Locus: Great Introduction VII.9.1510-1539
CORR-01805 | Venus | General significations/actions/events | Abu Ma'shar | clothes | Locus: Great Introduction VII.9.1510-1539
CORR-01806 | Venus | General significations/actions/events | Abu Ma'shar | ornaments | Locus: Great Introduction VII.9.1510-1539
CORR-01807 | Venus | General significations/actions/events | Abu Ma'shar | gold | Locus: Great Introduction VII.9.1510-1539
CORR-01808 | Venus | General significations/actions/events | Abu Ma'shar | silver | Locus: Great Introduction VII.9.1510-1539
CORR-01809 | Venus | General significations/actions/events | Abu Ma'shar | friends | Locus: Great Introduction VII.9.1510-1539
CORR-01810 | Venus | General significations/actions/events | Abu Ma'shar | admiration | Locus: Great Introduction VII.9.1510-1539
CORR-01811 | Venus | General significations/actions/events | Abu Ma'shar | elation | Locus: Great Introduction VII.9.1510-1539
CORR-01812 | Venus | General significations/actions/events | Abu Ma'shar | singing | Locus: Great Introduction VII.9.1510-1539
CORR-01813 | Venus | General significations/actions/events | Abu Ma'shar | amusement | Locus: Great Introduction VII.9.1510-1539
CORR-01814 | Venus | General significations/actions/events | Abu Ma'shar | laughter | Locus: Great Introduction VII.9.1510-1539
CORR-01815 | Venus | General significations/actions/events | Abu Ma'shar | decoration | Locus: Great Introduction VII.9.1510-1539
CORR-01816 | Venus | General significations/actions/events | Abu Ma'shar | joy | Locus: Great Introduction VII.9.1510-1539
CORR-01817 | Venus | General significations/actions/events | Abu Ma'shar | dance | Locus: Great Introduction VII.9.1510-1539
CORR-01818 | Venus | General significations/actions/events | Abu Ma'shar | pipes | Locus: Great Introduction VII.9.1510-1539
CORR-01819 | Venus | General significations/actions/events | Abu Ma'shar | lute | Locus: Great Introduction VII.9.1510-1539
CORR-01820 | Venus | General significations/actions/events | Abu Ma'shar | nuptials | Locus: Great Introduction VII.9.1510-1539
CORR-01821 | Venus | General significations/actions/events | Abu Ma'shar | fragrance | Locus: Great Introduction VII.9.1510-1539
CORR-01822 | Venus | General significations/actions/events | Abu Ma'shar | song | Locus: Great Introduction VII.9.1510-1539
CORR-01823 | Venus | General significations/actions/events | Abu Ma'shar | dice | Locus: Great Introduction VII.9.1510-1539
CORR-01824 | Venus | General significations/actions/events | Abu Ma'shar | chess | Locus: Great Introduction VII.9.1510-1539
CORR-01825 | Venus | General significations/actions/events | Abu Ma'shar | leisure | Locus: Great Introduction VII.9.1510-1539
CORR-01826 | Venus | General significations/actions/events | Abu Ma'shar | intoxication | Locus: Great Introduction VII.9.1510-1539
CORR-01827 | Venus | General significations/actions/events | Abu Ma'shar | buffoonery | Locus: Great Introduction VII.9.1510-1539
CORR-01828 | Venus | General significations/actions/events | Abu Ma'shar | fornication | Locus: Great Introduction VII.9.1510-1539
CORR-01829 | Venus | General significations/actions/events | Abu Ma'shar | wine | Locus: Great Introduction VII.9.1510-1539
CORR-01830 | Venus | General significations/actions/events | Abu Ma'shar | honey | Locus: Great Introduction VII.9.1510-1539
CORR-01831 | Venus | General significations/actions/events | Abu Ma'shar | intoxicants | Locus: Great Introduction VII.9.1510-1539
CORR-01832 | Venus | General significations/actions/events | Abu Ma'shar | sexual intercourse | Locus: Great Introduction VII.9.1510-1539
CORR-01833 | Venus | General significations/actions/events | Abu Ma'shar | love of children | Locus: Great Introduction VII.9.1510-1539
CORR-01834 | Venus | General significations/actions/events | Abu Ma'shar | love of people | Locus: Great Introduction VII.9.1510-1539
CORR-01835 | Venus | General significations/actions/events | Abu Ma'shar | generosity | Locus: Great Introduction VII.9.1510-1539
CORR-01836 | Venus | General significations/actions/events | Abu Ma'shar | graciousness | Locus: Great Introduction VII.9.1510-1539
CORR-01837 | Venus | General significations/actions/events | Abu Ma'shar | fleshly pleasure | Locus: Great Introduction VII.9.1510-1539
CORR-01838 | Venus | General significations/actions/events | Abu Ma'shar | weddings | Locus: Great Introduction VII.9.1510-1539
CORR-01839 | Venus | General significations/actions/events | Abu Ma'shar | crowns | Locus: Great Introduction VII.9.1510-1539
CORR-01840 | Venus | General significations/actions/events | Abu Ma'shar | images | Locus: Great Introduction VII.9.1510-1539
CORR-01841 | Venus | General significations/actions/events | Abu Ma'shar | colors | Locus: Great Introduction VII.9.1510-1539
CORR-01842 | Venus | General significations/actions/events | Abu Ma'shar | justice | Locus: Great Introduction VII.9.1510-1539
CORR-01843 | Venus | General significations/actions/events | Abu Ma'shar | fairness | Locus: Great Introduction VII.9.1510-1539
CORR-01844 | Venus | General significations/actions/events | Abu Ma'shar | scales | Locus: Great Introduction VII.9.1510-1539
CORR-01845 | Venus | General significations/actions/events | Abu Ma'shar | measures | Locus: Great Introduction VII.9.1510-1539
CORR-01846 | Venus | General significations/actions/events | Abu Ma'shar | shops | Locus: Great Introduction VII.9.1510-1539
CORR-01847 | Venus | General significations/actions/events | Abu Ma'shar | commerce in pleasant things | Locus: Great Introduction VII.9.1510-1539
CORR-02164 | Venus | General significations/actions/events | Picatrix | power of taste | Locus: Book III, ch. 1
CORR-02165 | Venus | General significations/actions/events | Picatrix | grammar | Locus: Book III, ch. 1
CORR-02166 | Venus | General significations/actions/events | Picatrix | poetic meter | Locus: Book III, ch. 1
CORR-02167 | Venus | General significations/actions/events | Picatrix | sound | Locus: Book III, ch. 1
CORR-02168 | Venus | General significations/actions/events | Picatrix | song | Locus: Book III, ch. 1
CORR-02600 | Venus | General significations/actions/events | Bonatti | pleasure | Locus: Zoller sec. 4.12.21
CORR-02601 | Venus | General significations/actions/events | Bonatti | delight | Locus: Zoller sec. 4.12.21
CORR-02602 | Venus | General significations/actions/events | Bonatti | rejoicing | Locus: Zoller sec. 4.12.21
CORR-02603 | Venus | General significations/actions/events | Bonatti | friendship | Locus: Zoller sec. 4.12.21
CORR-02604 | Venus | General significations/actions/events | Bonatti | sweetness | Locus: Zoller sec. 4.12.21
CORR-02605 | Venus | General significations/actions/events | Bonatti | love | Locus: Zoller sec. 4.12.21
CORR-02606 | Venus | General significations/actions/events | Bonatti | festivities | Locus: Zoller sec. 4.12.21
<a id="section-8-5-8"></a>
#### 8.5.8. Venus - Manners/character

CORR-01356 | Venus | Manners/character | al-Biruni | good disposition | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01357 | Venus | Manners/character | al-Biruni | handsome/good-looking | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01358 | Venus | Manners/character | al-Biruni | good-natured | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01359 | Venus | Manners/character | al-Biruni | inclined to love | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01360 | Venus | Manners/character | al-Biruni | inclined to sensuality | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01361 | Venus | Manners/character | al-Biruni | friendly | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01362 | Venus | Manners/character | al-Biruni | generous | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01363 | Venus | Manners/character | al-Biruni | tender toward children | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01364 | Venus | Manners/character | al-Biruni | friends | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01365 | Venus | Manners/character | al-Biruni | proud | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01366 | Venus | Manners/character | al-Biruni | joyful | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01367 | Venus | Manners/character | al-Biruni | patient | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-03357 | Venus | Manners/character | Lilly | & quality when well placed She signifies a quiet man | Locus: Book I, ch. 12 - Manners
CORR-03358 | Venus | Manners/character | Lilly | not given to Law | Locus: Book I, ch. 12 - Manners
CORR-03359 | Venus | Manners/character | Lilly | Quarrel or Wrangling | Locus: Book I, ch. 12 - Manners
CORR-03360 | Venus | Manners/character | Lilly | not Vitious | Locus: Book I, ch. 12 - Manners
CORR-03361 | Venus | Manners/character | Lilly | Pleasant | Locus: Book I, ch. 12 - Manners
CORR-03362 | Venus | Manners/character | Lilly | Neat | Locus: Book I, ch. 12 - Manners
CORR-03363 | Venus | Manners/character | Lilly | Spruce | Locus: Book I, ch. 12 - Manners
CORR-03364 | Venus | Manners/character | Lilly | Loving Mirth in his words | Locus: Book I, ch. 12 - Manners
CORR-03365 | Venus | Manners/character | Lilly | actions | Locus: Book I, ch. 12 - Manners
CORR-03366 | Venus | Manners/character | Lilly | cleanly in Apparel | Locus: Book I, ch. 12 - Manners
CORR-03367 | Venus | Manners/character | Lilly | rather Drinking much then Gluttonous | Locus: Book I, ch. 12 - Manners
CORR-03368 | Venus | Manners/character | Lilly | prone to Venery | Locus: Book I, ch. 12 - Manners
CORR-03369 | Venus | Manners/character | Lilly | oft entangles in Love-matters | Locus: Book I, ch. 12 - Manners
CORR-03370 | Venus | Manners/character | Lilly | Zealous in their affections | Locus: Book I, ch. 12 - Manners
CORR-03371 | Venus | Manners/character | Lilly | Musical | Locus: Book I, ch. 12 - Manners
CORR-03372 | Venus | Manners/character | Lilly | delighting in Baths | Locus: Book I, ch. 12 - Manners
CORR-03373 | Venus | Manners/character | Lilly | all honest merry Meetings | Locus: Book I, ch. 12 - Manners
CORR-03374 | Venus | Manners/character | Lilly | or Maskes | Locus: Book I, ch. 12 - Manners
CORR-03375 | Venus | Manners/character | Lilly | Stage-playes | Locus: Book I, ch. 12 - Manners
CORR-03376 | Venus | Manners/character | Lilly | easy of Belief | Locus: Book I, ch. 12 - Manners
CORR-03377 | Venus | Manners/character | Lilly | not given to Labour | Locus: Book I, ch. 12 - Manners
CORR-03378 | Venus | Manners/character | Lilly | or take any pains | Locus: Book I, ch. 12 - Manners
CORR-03379 | Venus | Manners/character | Lilly | a Company-keeper | Locus: Book I, ch. 12 - Manners
CORR-03380 | Venus | Manners/character | Lilly | Cheerful | Locus: Book I, ch. 12 - Manners
CORR-03381 | Venus | Manners/character | Lilly | nothing Mistrustful | Locus: Book I, ch. 12 - Manners
CORR-03382 | Venus | Manners/character | Lilly | a right vertuous man or woman | Locus: Book I, ch. 12 - Manners
CORR-03383 | Venus | Manners/character | Lilly | oft had in some Jealousie | Locus: Book I, ch. 12 - Manners
CORR-03384 | Venus | Manners/character | Lilly | yet no cause for it | Locus: Book I, ch. 12 - Manners
CORR-03385 | Venus | Manners/character | Lilly | Then he is Riotous | Locus: Book I, ch. 12 - When ill
CORR-03386 | Venus | Manners/character | Lilly | Expensive | Locus: Book I, ch. 12 - When ill
CORR-03387 | Venus | Manners/character | Lilly | wholly given to Loosenesse | Locus: Book I, ch. 12 - When ill
CORR-03388 | Venus | Manners/character | Lilly | Lewd companies of women | Locus: Book I, ch. 12 - When ill
CORR-03389 | Venus | Manners/character | Lilly | nothing regarding his Reputation | Locus: Book I, ch. 12 - When ill
CORR-03390 | Venus | Manners/character | Lilly | coveting unlawful Beds | Locus: Book I, ch. 12 - When ill
CORR-03391 | Venus | Manners/character | Lilly | Incestuous | Locus: Book I, ch. 12 - When ill
CORR-03392 | Venus | Manners/character | Lilly | an Adulterer | Locus: Book I, ch. 12 - When ill
CORR-03393 | Venus | Manners/character | Lilly | Fennatical | Locus: Book I, ch. 12 - When ill
CORR-03394 | Venus | Manners/character | Lilly | a mere Skip-jack | Locus: Book I, ch. 12 - When ill
CORR-03395 | Venus | Manners/character | Lilly | of no Faith | Locus: Book I, ch. 12 - When ill
CORR-03396 | Venus | Manners/character | Lilly | no Repute | Locus: Book I, ch. 12 - When ill
CORR-03397 | Venus | Manners/character | Lilly | no Credit | Locus: Book I, ch. 12 - When ill
CORR-03398 | Venus | Manners/character | Lilly | spending his Means in ale-houses | Locus: Book I, ch. 12 - When ill
CORR-03399 | Venus | Manners/character | Lilly | Taverns | Locus: Book I, ch. 12 - When ill
CORR-03400 | Venus | Manners/character | Lilly | amongst Scandalous | Locus: Book I, ch. 12 - When ill
CORR-03401 | Venus | Manners/character | Lilly | Loose people | Locus: Book I, ch. 12 - When ill
CORR-03402 | Venus | Manners/character | Lilly | a meen Lazy companion | Locus: Book I, ch. 12 - When ill
CORR-03403 | Venus | Manners/character | Lilly | nothing careful of the the things of this Life | Locus: Book I, ch. 12 - When ill
CORR-03404 | Venus | Manners/character | Lilly | or any thing Religious | Locus: Book I, ch. 12 - When ill
CORR-03405 | Venus | Manners/character | Lilly | a mere Atheist | Locus: Book I, ch. 12 - When ill
CORR-03406 | Venus | Manners/character | Lilly | natural man | Locus: Book I, ch. 12 - When ill
<a id="section-8-5-9"></a>
#### 8.5.9. Venus - People/social classes

CORR-00274 | Venus | People/social classes | Valens | priests | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00275 | Venus | People/social classes | Valens | school superintendents | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00276 | Venus | People/social classes | Valens | high office holders | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00277 | Venus | People/social classes | Valens | royal women | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-01446 | Venus | People/social classes | al-Biruni | nobles | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01447 | Venus | People/social classes | al-Biruni | plutocrats | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01448 | Venus | People/social classes | al-Biruni | queens | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01449 | Venus | People/social classes | al-Biruni | courtesans | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01450 | Venus | People/social classes | al-Biruni | adulterers and their children | Locus: Zoller sec. 4.12.12 presenting al-Biruni
<a id="section-8-5-10"></a>
#### 8.5.10. Venus - Family/relations

CORR-00273 | Venus | Family/relations | Valens | mother | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-01252 | Venus | Family/relations | al-Biruni | wives | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01253 | Venus | Family/relations | al-Biruni | mothers | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01254 | Venus | Family/relations | al-Biruni | sisters | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01255 | Venus | Family/relations | al-Biruni | uterine relatives | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01256 | Venus | Family/relations | al-Biruni | delicate child | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01801 | Venus | Family/relations | Abu Ma'shar | women | Locus: Great Introduction VII.9.1510-1539
CORR-01802 | Venus | Family/relations | Abu Ma'shar | mother | Locus: Great Introduction VII.9.1510-1539
CORR-01803 | Venus | Family/relations | Abu Ma'shar | younger sisters | Locus: Great Introduction VII.9.1510-1539
CORR-02607 | Venus | Family/relations | Bonatti | women | Locus: Zoller sec. 4.12.21
CORR-02608 | Venus | Family/relations | Bonatti | wives | Locus: Zoller sec. 4.12.21
CORR-02609 | Venus | Family/relations | Bonatti | mother under diurnal conventions | Locus: Zoller sec. 4.12.21
CORR-02610 | Venus | Family/relations | Bonatti | younger sisters | Locus: Zoller sec. 4.12.21
CORR-02611 | Venus | Family/relations | Bonatti | children | Locus: Zoller sec. 4.12.21
<a id="section-8-5-11"></a>
#### 8.5.11. Venus - Occupations/crafts

CORR-00278 | Venus | Occupations/crafts | Valens | musicians | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00279 | Venus | Occupations/crafts | Valens | singers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00280 | Venus | Occupations/crafts | Valens | painters | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00281 | Venus | Occupations/crafts | Valens | embroiderers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00282 | Venus | Occupations/crafts | Valens | dyers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00283 | Venus | Occupations/crafts | Valens | unguent/perfume makers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00284 | Venus | Occupations/crafts | Valens | emerald workers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00285 | Venus | Occupations/crafts | Valens | precious-stone workers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00286 | Venus | Occupations/crafts | Valens | ivory workers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00287 | Venus | Occupations/crafts | Valens | gold spinners | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00288 | Venus | Occupations/crafts | Valens | gold workers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00289 | Venus | Occupations/crafts | Valens | barbers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00290 | Venus | Occupations/crafts | Valens | supervisors of weights and measures | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00291 | Venus | Occupations/crafts | Valens | traders | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00541 | Venus | Occupations/crafts | Ptolemy | perfumers | Locus: Book IV, ch. 4
CORR-00542 | Venus | Occupations/crafts | Ptolemy | flower workers | Locus: Book IV, ch. 4
CORR-00543 | Venus | Occupations/crafts | Ptolemy | unguent sellers | Locus: Book IV, ch. 4
CORR-00544 | Venus | Occupations/crafts | Ptolemy | wine merchants | Locus: Book IV, ch. 4
CORR-00545 | Venus | Occupations/crafts | Ptolemy | dealers in colors/dyes | Locus: Book IV, ch. 4
CORR-00546 | Venus | Occupations/crafts | Ptolemy | spice dealers | Locus: Book IV, ch. 4
CORR-00547 | Venus | Occupations/crafts | Ptolemy | adornment workers | Locus: Book IV, ch. 4
CORR-00548 | Venus | Occupations/crafts | Ptolemy | chaplet makers | Locus: Book IV, ch. 4
CORR-00549 | Venus | Occupations/crafts | Ptolemy | innkeepers | Locus: Book IV, ch. 4
CORR-00550 | Venus | Occupations/crafts | Ptolemy | druggists | Locus: Book IV, ch. 4
CORR-00551 | Venus | Occupations/crafts | Ptolemy | weavers | Locus: Book IV, ch. 4
CORR-00552 | Venus | Occupations/crafts | Ptolemy | painters | Locus: Book IV, ch. 4
CORR-00553 | Venus | Occupations/crafts | Ptolemy | dyers | Locus: Book IV, ch. 4
CORR-00554 | Venus | Occupations/crafts | Ptolemy | clothing sellers | Locus: Book IV, ch. 4
CORR-01848 | Venus | Occupations/crafts | Abu Ma'shar | musicians | Locus: Great Introduction VII.9.1510-1539
CORR-01849 | Venus | Occupations/crafts | Abu Ma'shar | singers | Locus: Great Introduction VII.9.1510-1539
CORR-01850 | Venus | Occupations/crafts | Abu Ma'shar | decorators | Locus: Great Introduction VII.9.1510-1539
CORR-01851 | Venus | Occupations/crafts | Abu Ma'shar | dyers | Locus: Great Introduction VII.9.1510-1539
CORR-01852 | Venus | Occupations/crafts | Abu Ma'shar | seamstresses | Locus: Great Introduction VII.9.1510-1539
CORR-01853 | Venus | Occupations/crafts | Abu Ma'shar | makers of images | Locus: Great Introduction VII.9.1510-1539
CORR-01854 | Venus | Occupations/crafts | Abu Ma'shar | workers in pleasant merchandise | Locus: Great Introduction VII.9.1510-1539
CORR-02177 | Venus | Occupations/crafts | Picatrix | painting | Locus: Book III, ch. 1
CORR-02178 | Venus | Occupations/crafts | Picatrix | illustration | Locus: Book III, ch. 1
CORR-02179 | Venus | Occupations/crafts | Picatrix | perfumery | Locus: Book III, ch. 1
CORR-02180 | Venus | Occupations/crafts | Picatrix | playing musical instruments | Locus: Book III, ch. 1
CORR-02181 | Venus | Occupations/crafts | Picatrix | singing | Locus: Book III, ch. 1
CORR-02182 | Venus | Occupations/crafts | Picatrix | dancing | Locus: Book III, ch. 1
CORR-02183 | Venus | Occupations/crafts | Picatrix | producing musical harmony | Locus: Book III, ch. 1
CORR-02612 | Venus | Occupations/crafts | Bonatti | music | Locus: Zoller sec. 4.12.21
CORR-02613 | Venus | Occupations/crafts | Bonatti | musical instruments | Locus: Zoller sec. 4.12.21
<a id="section-8-5-12"></a>
#### 8.5.12. Venus - Religion/spiritual

CORR-01553 | Venus | Religion/spiritual | al-Biruni | Islam | Locus: Zoller sec. 4.12.14 presenting al-Biruni
CORR-02175 | Venus | Religion/spiritual | Picatrix | faith of the Saracens in the medieval translation | Locus: Book III, ch. 1
<a id="section-8-5-13"></a>
#### 8.5.13. Venus - Language

CORR-02169 | Venus | Language | Picatrix | Arabic | Locus: Book III, ch. 1
<a id="section-8-5-14"></a>
#### 8.5.14. Venus - Body/sense/organ

CORR-00292 | Venus | Body/sense/organ | Valens | neck | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00293 | Venus | Body/sense/organ | Valens | face | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00294 | Venus | Body/sense/organ | Valens | lips | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00295 | Venus | Body/sense/organ | Valens | sense of smell | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00296 | Venus | Body/sense/organ | Valens | front of the body | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00297 | Venus | Body/sense/organ | Valens | sexual organs | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00298 | Venus | Body/sense/organ | Valens | lungs | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00517 | Venus | Body/sense/organ | Ptolemy | sense of smell | Locus: Book III, ch. 12
CORR-00518 | Venus | Body/sense/organ | Ptolemy | liver | Locus: Book III, ch. 12
CORR-00519 | Venus | Body/sense/organ | Ptolemy | flesh | Locus: Book III, ch. 12
CORR-01126 | Venus | Body/sense/organ | al-Biruni | kidneys | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01179 | Venus | Body/sense/organ | al-Biruni | left nostril | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01180 | Venus | Body/sense/organ | al-Biruni | smell | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01181 | Venus | Body/sense/organ | al-Biruni | inhaling organs | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01182 | Venus | Body/sense/organ | al-Biruni | womb | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01183 | Venus | Body/sense/organ | al-Biruni | genitals | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01184 | Venus | Body/sense/organ | al-Biruni | hands | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01185 | Venus | Body/sense/organ | al-Biruni | fingers | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-02170 | Venus | Body/sense/organ | Picatrix | right nostril | Locus: Book III, ch. 1
CORR-02171 | Venus | Body/sense/organ | Picatrix | vagina | Locus: Book III, ch. 1
CORR-02172 | Venus | Body/sense/organ | Picatrix | stomach | Locus: Book III, ch. 1
CORR-02614 | Venus | Body/sense/organ | Bonatti | genital/reproductive matters | Locus: Zoller sec. 4.12.21
<a id="section-8-5-15"></a>
#### 8.5.15. Venus - Bodily substance/humor

CORR-01123 | Venus | Bodily substance/humor | al-Biruni | flesh | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01124 | Venus | Bodily substance/humor | al-Biruni | fat | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01125 | Venus | Bodily substance/humor | al-Biruni | spinal marrow | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-02173 | Venus | Bodily substance/humor | Picatrix | projection/emission of seed | Locus: Book III, ch. 1
CORR-02174 | Venus | Bodily substance/humor | Picatrix | appetite | Locus: Book III, ch. 1
<a id="section-8-5-16"></a>
#### 8.5.16. Venus - Disease/affliction

CORR-02615 | Venus | Disease/affliction | Bonatti | cold/moist ailments | Locus: Zoller sec. 4.12.21
CORR-02616 | Venus | Disease/affliction | Bonatti | genital disorders | Locus: Zoller sec. 4.12.21
CORR-04499 | Venus | Disease/affliction | Ramesey | such as happen in the members of generation | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04500 | Venus | Disease/affliction | Ramesey | veins | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04501 | Venus | Disease/affliction | Ramesey | Bladder | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04502 | Venus | Disease/affliction | Ramesey | back | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04503 | Venus | Disease/affliction | Ramesey | belly | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04504 | Venus | Disease/affliction | Ramesey | navel | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04505 | Venus | Disease/affliction | Ramesey | matrix | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04506 | Venus | Disease/affliction | Ramesey | the Running of the reins | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04507 | Venus | Disease/affliction | Ramesey | Gonorrea | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04508 | Venus | Disease/affliction | Ramesey | Pox | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04509 | Venus | Disease/affliction | Ramesey | both French | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04510 | Venus | Disease/affliction | Ramesey | Neapolitan | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04511 | Venus | Disease/affliction | Ramesey | Priapism | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04512 | Venus | Disease/affliction | Ramesey | Surfets | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04513 | Venus | Disease/affliction | Ramesey | the Pissing Disease | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04514 | Venus | Disease/affliction | Ramesey | weakness in the reins | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04515 | Venus | Disease/affliction | Ramesey | members of generation | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04516 | Venus | Disease/affliction | Ramesey | all strains by over much excess of Lust. She is two days Stationary before Retrogradation | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04517 | Venus | Disease/affliction | Ramesey | two days before Direction. She is 42. Days | Locus: An Introduction to the Judgment of the Stars, ch. 5
<a id="section-8-5-17"></a>
#### 8.5.17. Venus - Age/life stage

CORR-00568 | Venus | Age/life stage | Ptolemy | youth/adolescence, approximately next 8 years | Locus: Book IV, ch. 10
CORR-01186 | Venus | Age/life stage | al-Biruni | youth | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01187 | Venus | Age/life stage | al-Biruni | adolescence | Locus: Zoller sec. 4.12.9 presenting al-Biruni
<a id="section-8-5-18"></a>
#### 8.5.18. Venus - Physiognomy

CORR-01257 | Venus | Physiognomy | al-Biruni | fine round face | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01258 | Venus | Physiognomy | al-Biruni | reddish-white complexion | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01259 | Venus | Physiognomy | al-Biruni | double chin | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01260 | Venus | Physiognomy | al-Biruni | fat cheeks | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01261 | Venus | Physiognomy | al-Biruni | fine eyes with large dark iris | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01262 | Venus | Physiognomy | al-Biruni | small teeth | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01263 | Venus | Physiognomy | al-Biruni | handsome neck | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01264 | Venus | Physiognomy | al-Biruni | medium-tall | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01265 | Venus | Physiognomy | al-Biruni | short fingers | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01266 | Venus | Physiognomy | al-Biruni | thick calves | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-03407 | Venus | Physiognomy | Lilly | A man of fair | Locus: Book I, ch. 12 - Corporature
CORR-03408 | Venus | Physiognomy | Lilly | but not tall stature | Locus: Book I, ch. 12 - Corporature
CORR-03409 | Venus | Physiognomy | Lilly | his Complexion | Locus: Book I, ch. 12 - Corporature
CORR-03410 | Venus | Physiognomy | Lilly | being white | Locus: Book I, ch. 12 - Corporature
CORR-03411 | Venus | Physiognomy | Lilly | tending to a little darknesse | Locus: Book I, ch. 12 - Corporature
CORR-03412 | Venus | Physiognomy | Lilly | which makes him more Lovely | Locus: Book I, ch. 12 - Corporature
CORR-03413 | Venus | Physiognomy | Lilly | very fair Lovely eyes | Locus: Book I, ch. 12 - Corporature
CORR-03414 | Venus | Physiognomy | Lilly | a little black | Locus: Book I, ch. 12 - Corporature
CORR-03415 | Venus | Physiognomy | Lilly | a round face | Locus: Book I, ch. 12 - Corporature
CORR-03416 | Venus | Physiognomy | Lilly | not large | Locus: Book I, ch. 12 - Corporature
CORR-03417 | Venus | Physiognomy | Lilly | fair Hair | Locus: Book I, ch. 12 - Corporature
CORR-03418 | Venus | Physiognomy | Lilly | smooth | Locus: Book I, ch. 12 - Corporature
CORR-03419 | Venus | Physiognomy | Lilly | plenty of it | Locus: Book I, ch. 12 - Corporature
CORR-03420 | Venus | Physiognomy | Lilly | it usually of a light brown colour | Locus: Book I, ch. 12 - Corporature
CORR-03421 | Venus | Physiognomy | Lilly | a lovely Mouth | Locus: Book I, ch. 12 - Corporature
CORR-03422 | Venus | Physiognomy | Lilly | cherry Lips | Locus: Book I, ch. 12 - Corporature
CORR-03423 | Venus | Physiognomy | Lilly | the face pretty fleshy | Locus: Book I, ch. 12 - Corporature
CORR-03424 | Venus | Physiognomy | Lilly | a rolling wandering Eye | Locus: Book I, ch. 12 - Corporature
CORR-03425 | Venus | Physiognomy | Lilly | a Body very delightful | Locus: Book I, ch. 12 - Corporature
CORR-03426 | Venus | Physiognomy | Lilly | Lovely | Locus: Book I, ch. 12 - Corporature
CORR-03427 | Venus | Physiognomy | Lilly | exceeding well shaped | Locus: Book I, ch. 12 - Corporature
CORR-03428 | Venus | Physiognomy | Lilly | one desirous of Trimming | Locus: Book I, ch. 12 - Corporature
CORR-03429 | Venus | Physiognomy | Lilly | making himself neat | Locus: Book I, ch. 12 - Corporature
CORR-03430 | Venus | Physiognomy | Lilly | compleat both in cloaths | Locus: Book I, ch. 12 - Corporature
CORR-03431 | Venus | Physiognomy | Lilly | Body | Locus: Book I, ch. 12 - Corporature
CORR-03432 | Venus | Physiognomy | Lilly | a love dimple in his Cheeks | Locus: Book I, ch. 12 - Corporature
CORR-03433 | Venus | Physiognomy | Lilly | a stedfast Eye | Locus: Book I, ch. 12 - Corporature
CORR-03434 | Venus | Physiognomy | Lilly | ful amarous enticements. oriental When oriental the Body inclines to talnesse | Locus: Book I, ch. 12 - Corporature
CORR-03435 | Venus | Physiognomy | Lilly | or a kind of upright straightnesse in Person | Locus: Book I, ch. 12 - Corporature
CORR-03436 | Venus | Physiognomy | Lilly | not corpulent or very tal | Locus: Book I, ch. 12 - Corporature
CORR-03437 | Venus | Physiognomy | Lilly | but neatly composed. A right Venerian person | Locus: Book I, ch. 12 - Corporature
CORR-03438 | Venus | Physiognomy | Lilly | is such as we say | Locus: Book I, ch. 12 - Corporature
CORR-03439 | Venus | Physiognomy | Lilly | is a pretty | Locus: Book I, ch. 12 - Corporature
CORR-03440 | Venus | Physiognomy | Lilly | compleat | Locus: Book I, ch. 12 - Corporature
CORR-03441 | Venus | Physiognomy | Lilly | handsome man or woman | Locus: Book I, ch. 12 - Corporature
CORR-03442 | Venus | Physiognomy | Lilly | When she is | Locus: Book I, ch. 12 - Occidental
CORR-03443 | Venus | Physiognomy | Lilly | the man is of more short stature | Locus: Book I, ch. 12 - Occidental
CORR-03444 | Venus | Physiognomy | Lilly | yet very decent | Locus: Book I, ch. 12 - Occidental
CORR-03445 | Venus | Physiognomy | Lilly | comely in Shape | Locus: Book I, ch. 12 - Occidental
CORR-03446 | Venus | Physiognomy | Lilly | Form | Locus: Book I, ch. 12 - Occidental
CORR-03447 | Venus | Physiognomy | Lilly | well liked of all. Qualities of men & professions Musitions | Locus: Book I, ch. 12 - Occidental
CORR-03448 | Venus | Physiognomy | Lilly | Gamesters | Locus: Book I, ch. 12 - Occidental
CORR-03449 | Venus | Physiognomy | Lilly | Silk-men | Locus: Book I, ch. 12 - Occidental
CORR-03450 | Venus | Physiognomy | Lilly | Mercers | Locus: Book I, ch. 12 - Occidental
CORR-03451 | Venus | Physiognomy | Lilly | linnen-Drapers | Locus: Book I, ch. 12 - Occidental
CORR-03452 | Venus | Physiognomy | Lilly | Painters | Locus: Book I, ch. 12 - Occidental
CORR-03453 | Venus | Physiognomy | Lilly | Jewellers | Locus: Book I, ch. 12 - Occidental
CORR-03454 | Venus | Physiognomy | Lilly | Players | Locus: Book I, ch. 12 - Occidental
CORR-03455 | Venus | Physiognomy | Lilly | Lapidaries | Locus: Book I, ch. 12 - Occidental
CORR-03456 | Venus | Physiognomy | Lilly | Embroiderers | Locus: Book I, ch. 12 - Occidental
CORR-03457 | Venus | Physiognomy | Lilly | women-tailors | Locus: Book I, ch. 12 - Occidental
CORR-03458 | Venus | Physiognomy | Lilly | wives | Locus: Book I, ch. 12 - Occidental
CORR-03459 | Venus | Physiognomy | Lilly | mothers | Locus: Book I, ch. 12 - Occidental
CORR-03460 | Venus | Physiognomy | Lilly | Virgins | Locus: Book I, ch. 12 - Occidental
CORR-03461 | Venus | Physiognomy | Lilly | Choristers | Locus: Book I, ch. 12 - Occidental
CORR-03462 | Venus | Physiognomy | Lilly | Fidlers | Locus: Book I, ch. 12 - Occidental
CORR-03463 | Venus | Physiognomy | Lilly | Pipers | Locus: Book I, ch. 12 - Occidental
CORR-03464 | Venus | Physiognomy | Lilly | when joined with Moon | Locus: Book I, ch. 12 - Occidental
CORR-03465 | Venus | Physiognomy | Lilly | Singers | Locus: Book I, ch. 12 - Occidental
CORR-03466 | Venus | Physiognomy | Lilly | Perfumers | Locus: Book I, ch. 12 - Occidental
CORR-03467 | Venus | Physiognomy | Lilly | Semsters | Locus: Book I, ch. 12 - Occidental
CORR-03468 | Venus | Physiognomy | Lilly | Picture-drawers | Locus: Book I, ch. 12 - Occidental
CORR-03469 | Venus | Physiognomy | Lilly | Gravers | Locus: Book I, ch. 12 - Occidental
CORR-03470 | Venus | Physiognomy | Lilly | Upholdsters | Locus: Book I, ch. 12 - Occidental
CORR-03471 | Venus | Physiognomy | Lilly | Limners | Locus: Book I, ch. 12 - Occidental
CORR-03472 | Venus | Physiognomy | Lilly | Glovers | Locus: Book I, ch. 12 - Occidental
CORR-03473 | Venus | Physiognomy | Lilly | all such as fell those commodities which adorn women either | Locus: Book I, ch. 12 - Occidental
CORR-03474 | Venus | Physiognomy | Lilly | in Body or in face Sicknesse | Locus: Book I, ch. 12 - Occidental
<a id="section-8-5-19"></a>
#### 8.5.19. Venus - Color

CORR-00303 | Venus | Color | Valens | white | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00416 | Venus | Color | Ptolemy | yellow | Locus: Book II, ch. 9, eclipse coloration
CORR-00621 | Venus | Color | al-Biruni | pure white tending to straw | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00622 | Venus | Color | al-Biruni | shining | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00623 | Venus | Color | al-Biruni | greenish according to some | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02212 | Venus | Color | Picatrix | sky blue | Locus: Book III, ch. 1
CORR-02213 | Venus | Color | Picatrix | gold tending slightly green | Locus: Book III, ch. 1
CORR-02354 | Venus | Color | Picatrix | saffron color | Locus: Book III, ch. 3 | Discrepancy: D7
CORR-04099 | Venus | Color | Lilly | white | Locus: Book I, planetary chapter for Venus
CORR-04100 | Venus | Color | Lilly | pale/greenish pleasant colors | Locus: Book I, planetary chapter for Venus
<a id="section-8-5-20"></a>
#### 8.5.20. Venus - Taste

CORR-00304 | Venus | Taste | Valens | very oily/greasy | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00619 | Venus | Taste | al-Biruni | fat/oily | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00620 | Venus | Taste | al-Biruni | sweet | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02184 | Venus | Taste | Picatrix | deliciously sweet | Locus: Book III, ch. 1
CORR-03520 | Venus | Taste | Lilly | and #### Colours In colours she signifies White | Locus: Book I, ch. 12
CORR-03521 | Venus | Taste | Lilly | or milky Skie-colour mixed with brown | Locus: Book I, ch. 12
CORR-03522 | Venus | Taste | Lilly | or a little Green. In Savours she delightes in that which is pleasant | Locus: Book I, ch. 12
CORR-03523 | Venus | Taste | Lilly | toothsome | Locus: Book I, ch. 12
CORR-03524 | Venus | Taste | Lilly | usually in moist | Locus: Book I, ch. 12
CORR-03525 | Venus | Taste | Lilly | sweet | Locus: Book I, ch. 12
CORR-03526 | Venus | Taste | Lilly | or what is very delectable | Locus: Book I, ch. 12
CORR-03527 | Venus | Taste | Lilly | in smels what is unctious | Locus: Book I, ch. 12
CORR-03528 | Venus | Taste | Lilly | Aromatical | Locus: Book I, ch. 12
CORR-03529 | Venus | Taste | Lilly | incites to wantonnesse. Herbs | Locus: Book I, ch. 12
CORR-03530 | Venus | Taste | Lilly | plants Myrtle always green | Locus: Book I, ch. 12
CORR-03531 | Venus | Taste | Lilly | all | Locus: Book I, ch. 12
<a id="section-8-5-21"></a>
#### 8.5.21. Venus - Clothing/fabric

CORR-02176 | Venus | Clothing/fabric | Picatrix | decorated cloth | Locus: Book III, ch. 1
CORR-02355 | Venus | Clothing/fabric | Picatrix | pink silk | Locus: Book III, ch. 3
<a id="section-8-5-22"></a>
#### 8.5.22. Venus - Metal

CORR-00850 | Venus | Metal | al-Biruni | silver | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00851 | Venus | Metal | al-Biruni | gold | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00852 | Venus | Metal | al-Biruni | brass | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02386 | Venus | Metal | Picatrix | red bronze | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02387 | Venus | Metal | Picatrix | silver in part | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-03578 | Venus | Metal | Lilly | Copper | Locus: Book I, ch. 12
CORR-03579 | Venus | Metal | Lilly | especially the Corinthian | Locus: Book I, ch. 12
CORR-03580 | Venus | Metal | Lilly | White | Locus: Book I, ch. 12
CORR-03581 | Venus | Metal | Lilly | brass | Locus: Book I, ch. 12
CORR-03582 | Venus | Metal | Lilly | all Lattenware | Locus: Book I, ch. 12
<a id="section-8-5-23"></a>
#### 8.5.23. Venus - Mineral/ore

CORR-00853 | Venus | Mineral/ore | al-Biruni | magnesia | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00854 | Venus | Mineral/ore | al-Biruni | antimony | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02192 | Venus | Mineral/ore | Picatrix | litharge | Locus: Book III, ch. 1
CORR-02388 | Venus | Mineral/ore | Picatrix | glass in part | Locus: Book II, ch. 10 | Discrepancy: D8
<a id="section-8-5-24"></a>
#### 8.5.24. Venus - Stone/gem

CORR-00299 | Venus | Stone/gem | Valens | precious stones | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00300 | Venus | Stone/gem | Valens | ornamental jewelry | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00855 | Venus | Stone/gem | al-Biruni | pearls | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00856 | Venus | Stone/gem | al-Biruni | emeralds | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00857 | Venus | Stone/gem | al-Biruni | shells | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00858 | Venus | Stone/gem | al-Biruni | jewels set in precious metals | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02190 | Venus | Stone/gem | Picatrix | pearl | Locus: Book III, ch. 1
CORR-02191 | Venus | Stone/gem | Picatrix | lapis lazuli | Locus: Book III, ch. 1
CORR-02389 | Venus | Stone/gem | Picatrix | azure | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02390 | Venus | Stone/gem | Picatrix | coral | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02391 | Venus | Stone/gem | Picatrix | malachite | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02392 | Venus | Stone/gem | Picatrix | beryl in part | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02393 | Venus | Stone/gem | Picatrix | magnesium in part | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-03583 | Venus | Stone/gem | Lilly | Cornelian | Locus: Book I, ch. 12
CORR-03584 | Venus | Stone/gem | Lilly | the sky-coloured Saphyre | Locus: Book I, ch. 12
CORR-03585 | Venus | Stone/gem | Lilly | white | Locus: Book I, ch. 12
CORR-03586 | Venus | Stone/gem | Lilly | red Coral | Locus: Book I, ch. 12
CORR-03587 | Venus | Stone/gem | Lilly | Margalite | Locus: Book I, ch. 12
CORR-03588 | Venus | Stone/gem | Lilly | Alabaster | Locus: Book I, ch. 12
CORR-03589 | Venus | Stone/gem | Lilly | Lapis Luzuli because it expels Melancholy | Locus: Book I, ch. 12
CORR-03590 | Venus | Stone/gem | Lilly | the Beril | Locus: Book I, ch. 12
CORR-03591 | Venus | Stone/gem | Lilly | Chrisolite. Winde and | Locus: Book I, ch. 12
<a id="section-8-5-25"></a>
#### 8.5.25. Venus - Herb/plant/crop

CORR-00929 | Venus | Herb/plant/crop | al-Biruni | cypress | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00930 | Venus | Herb/plant/crop | al-Biruni | teak | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00931 | Venus | Herb/plant/crop | al-Biruni | apple | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00932 | Venus | Herb/plant/crop | al-Biruni | quince | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00933 | Venus | Herb/plant/crop | al-Biruni | sweet/oily berries | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00934 | Venus | Herb/plant/crop | al-Biruni | fragrant colored herbs | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00935 | Venus | Herb/plant/crop | al-Biruni | spring flowers | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00936 | Venus | Herb/plant/crop | al-Biruni | cotton | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-02193 | Venus | Herb/plant/crop | Picatrix | crocus | Locus: Book III, ch. 1
CORR-02194 | Venus | Herb/plant/crop | Picatrix | arhenda | Locus: Book III, ch. 1
CORR-02195 | Venus | Herb/plant/crop | Picatrix | roses | Locus: Book III, ch. 1
CORR-02196 | Venus | Herb/plant/crop | Picatrix | pleasant fragrant flowers | Locus: Book III, ch. 1
CORR-04397 | Venus | Herb/plant/crop | Ramesey | plants as are odoriferous | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04398 | Venus | Herb/plant/crop | Ramesey | pleasant | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04399 | Venus | Herb/plant/crop | Ramesey | sweet | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04400 | Venus | Herb/plant/crop | Ramesey | delectable | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04401 | Venus | Herb/plant/crop | Ramesey | such as invite to Venery | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04402 | Venus | Herb/plant/crop | Ramesey | viz. The Satyrian | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04403 | Venus | Herb/plant/crop | Ramesey | Daffidel | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04404 | Venus | Herb/plant/crop | Ramesey | Cucko-Pintle | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04405 | Venus | Herb/plant/crop | Ramesey | Maiden-hair | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04406 | Venus | Herb/plant/crop | Ramesey | the Violet | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04407 | Venus | Herb/plant/crop | Ramesey | Valerian | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04408 | Venus | Herb/plant/crop | Ramesey | Vervin | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04409 | Venus | Herb/plant/crop | Ramesey | Time | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04410 | Venus | Herb/plant/crop | Ramesey | the Rose | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04411 | Venus | Herb/plant/crop | Ramesey | Lilly | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04412 | Venus | Herb/plant/crop | Ramesey | etc. All such Spices as are fragrant | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04413 | Venus | Herb/plant/crop | Ramesey | etc. The Fig-tree. Pomegranate | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04414 | Venus | Herb/plant/crop | Ramesey | the Cypres | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04415 | Venus | Herb/plant/crop | Ramesey | sweet Apple-tree | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04416 | Venus | Herb/plant/crop | Ramesey | Pear-tree | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04417 | Venus | Herb/plant/crop | Ramesey | the Mirtle-tree | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04418 | Venus | Herb/plant/crop | Ramesey | Walnut | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04419 | Venus | Herb/plant/crop | Ramesey | Almond-tree | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04420 | Venus | Herb/plant/crop | Ramesey | Peach | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04421 | Venus | Herb/plant/crop | Ramesey | Apricoks | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04422 | Venus | Herb/plant/crop | Ramesey | the Raison-tree or Vine | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04423 | Venus | Herb/plant/crop | Ramesey | Turpentine-tree | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04424 | Venus | Herb/plant/crop | Ramesey | the wild Ash-tree | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04425 | Venus | Herb/plant/crop | Ramesey | etc. And of Perfumes | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04426 | Venus | Herb/plant/crop | Ramesey | Amber-greese | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04427 | Venus | Herb/plant/crop | Ramesey | Musk | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04428 | Venus | Herb/plant/crop | Ramesey | Civet | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04429 | Venus | Herb/plant/crop | Ramesey | the Gum Ladanum | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04430 | Venus | Herb/plant/crop | Ramesey | all such sweet Perfumes | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04431 | Venus | Herb/plant/crop | Ramesey | Frankinsense | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04432 | Venus | Herb/plant/crop | Ramesey | etc. The Swan | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04433 | Venus | Herb/plant/crop | Ramesey | Water-wag-tail | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04434 | Venus | Herb/plant/crop | Ramesey | Swallow | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04435 | Venus | Herb/plant/crop | Ramesey | Pelican | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04436 | Venus | Herb/plant/crop | Ramesey | Nightingal | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04437 | Venus | Herb/plant/crop | Ramesey | Pigeon | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04438 | Venus | Herb/plant/crop | Ramesey | Sparrow | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04439 | Venus | Herb/plant/crop | Ramesey | Turtle-Dove | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04440 | Venus | Herb/plant/crop | Ramesey | Stock-Dove | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04441 | Venus | Herb/plant/crop | Ramesey | Crow | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04442 | Venus | Herb/plant/crop | Ramesey | the Burgander | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04443 | Venus | Herb/plant/crop | Ramesey | the Eagle | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04444 | Venus | Herb/plant/crop | Ramesey | because as the Egyptians report | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04445 | Venus | Herb/plant/crop | Ramesey | it will come to the Male after she hath been trod thirteen times in a day | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04446 | Venus | Herb/plant/crop | Ramesey | the Partridge | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04447 | Venus | Herb/plant/crop | Ramesey | Thrush | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04448 | Venus | Herb/plant/crop | Ramesey | Black-bird | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04449 | Venus | Herb/plant/crop | Ramesey | Pye | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04450 | Venus | Herb/plant/crop | Ramesey | Wren | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04451 | Venus | Herb/plant/crop | Ramesey | etc. The Beril | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04452 | Venus | Herb/plant/crop | Ramesey | Chrysolite | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04453 | Venus | Herb/plant/crop | Ramesey | Emrauld | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04454 | Venus | Herb/plant/crop | Ramesey | Saphyr | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04455 | Venus | Herb/plant/crop | Ramesey | Green Jasper | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04456 | Venus | Herb/plant/crop | Ramesey | Corneola | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04457 | Venus | Herb/plant/crop | Ramesey | Aetites | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04458 | Venus | Herb/plant/crop | Ramesey | the Lazul | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04459 | Venus | Herb/plant/crop | Ramesey | Coral | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04460 | Venus | Herb/plant/crop | Ramesey | Alabaster | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04461 | Venus | Herb/plant/crop | Ramesey | Marble. Copper | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04462 | Venus | Herb/plant/crop | Ramesey | Brass | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04463 | Venus | Herb/plant/crop | Ramesey | sometimes Silver | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04464 | Venus | Herb/plant/crop | Ramesey | etc. The Pylchard | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04465 | Venus | Herb/plant/crop | Ramesey | Gilthead | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04466 | Venus | Herb/plant/crop | Ramesey | the Whiting | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04467 | Venus | Herb/plant/crop | Ramesey | Crab | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04468 | Venus | Herb/plant/crop | Ramesey | Tithymallus | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04469 | Venus | Herb/plant/crop | Ramesey | Dolphin. All such Animals as are of a strong love | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04470 | Venus | Herb/plant/crop | Ramesey | delicious or luxurious | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04471 | Venus | Herb/plant/crop | Ramesey | the Dog | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04472 | Venus | Herb/plant/crop | Ramesey | Cony | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04473 | Venus | Herb/plant/crop | Ramesey | Sheep | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04474 | Venus | Herb/plant/crop | Ramesey | Goat | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04475 | Venus | Herb/plant/crop | Ramesey | Bull | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04476 | Venus | Herb/plant/crop | Ramesey | Calf | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04477 | Venus | Herb/plant/crop | Ramesey | Panther | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04478 | Venus | Herb/plant/crop | Ramesey | Hart | Locus: An Introduction to the Judgment of the Stars, ch. 5
<a id="section-8-5-26"></a>
#### 8.5.26. Venus - Food/fruit/grain/drink

CORR-00301 | Venus | Food/fruit/grain/drink | Valens | olive | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00859 | Venus | Food/fruit/grain/drink | al-Biruni | figs | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00860 | Venus | Food/fruit/grain/drink | al-Biruni | grapes | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00861 | Venus | Food/fruit/grain/drink | al-Biruni | dates | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00862 | Venus | Food/fruit/grain/drink | al-Biruni | origanum | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00863 | Venus | Food/fruit/grain/drink | al-Biruni | fenugreek | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00973 | Venus | Food/fruit/grain/drink | al-Biruni | moderately cold/moist pleasant foods | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00974 | Venus | Food/fruit/grain/drink | al-Biruni | savory herbs | Locus: Zoller sec. 4.12.6 presenting al-Biruni
<a id="section-8-5-27"></a>
#### 8.5.27. Venus - Incense/aromatic/spice

CORR-02197 | Venus | Incense/aromatic/spice | Picatrix | balsam | Locus: Book III, ch. 1
CORR-02198 | Venus | Incense/aromatic/spice | Picatrix | fragrant mint | Locus: Book III, ch. 1
CORR-02199 | Venus | Incense/aromatic/spice | Picatrix | nutmeg | Locus: Book III, ch. 1
CORR-02200 | Venus | Incense/aromatic/spice | Picatrix | amber | Locus: Book III, ch. 1
CORR-02356 | Venus | Incense/aromatic/spice | Picatrix | rose | Locus: Book III, ch. 3
CORR-02357 | Venus | Incense/aromatic/spice | Picatrix | violet | Locus: Book III, ch. 3
CORR-02358 | Venus | Incense/aromatic/spice | Picatrix | green myrtle | Locus: Book III, ch. 3
<a id="section-8-5-28"></a>
#### 8.5.28. Venus - Animal/quadruped

CORR-01023 | Venus | Animal/quadruped | al-Biruni | gazelle | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01024 | Venus | Animal/quadruped | al-Biruni | wild ass | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01025 | Venus | Animal/quadruped | al-Biruni | mountain goat | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01026 | Venus | Animal/quadruped | al-Biruni | large fish | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01027 | Venus | Animal/quadruped | al-Biruni | white/yellow-hoofed wild animals | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-02201 | Venus | Animal/quadruped | Picatrix | women in the text's category system | Locus: Book III, ch. 1
CORR-02202 | Venus | Animal/quadruped | Picatrix | camels | Locus: Book III, ch. 1
CORR-02203 | Venus | Animal/quadruped | Picatrix | gazelles | Locus: Book III, ch. 1
CORR-02204 | Venus | Animal/quadruped | Picatrix | sheep | Locus: Book III, ch. 1
CORR-02205 | Venus | Animal/quadruped | Picatrix | deer | Locus: Book III, ch. 1
CORR-02206 | Venus | Animal/quadruped | Picatrix | rabbits | Locus: Book III, ch. 1
CORR-02207 | Venus | Animal/quadruped | Picatrix | beautiful balanced animals | Locus: Book III, ch. 1
CORR-03532 | Venus | Animal/quadruped | Lilly | The Hart | Locus: Book I, ch. 12
CORR-03533 | Venus | Animal/quadruped | Lilly | the Panther | Locus: Book I, ch. 12
CORR-03534 | Venus | Animal/quadruped | Lilly | smal cattle | Locus: Book I, ch. 12
CORR-03535 | Venus | Animal/quadruped | Lilly | Coney | Locus: Book I, ch. 12
CORR-03536 | Venus | Animal/quadruped | Lilly | the Calf | Locus: Book I, ch. 12
CORR-03537 | Venus | Animal/quadruped | Lilly | the Goat. Birds Stockdove | Locus: Book I, ch. 12
CORR-03538 | Venus | Animal/quadruped | Lilly | Wagtayle | Locus: Book I, ch. 12
CORR-03539 | Venus | Animal/quadruped | Lilly | the Sparrow | Locus: Book I, ch. 12
CORR-03540 | Venus | Animal/quadruped | Lilly | Hen | Locus: Book I, ch. 12
CORR-03541 | Venus | Animal/quadruped | Lilly | the Nightingale | Locus: Book I, ch. 12
CORR-03542 | Venus | Animal/quadruped | Lilly | the Thrush | Locus: Book I, ch. 12
CORR-03543 | Venus | Animal/quadruped | Lilly | Pellican | Locus: Book I, ch. 12
CORR-03544 | Venus | Animal/quadruped | Lilly | Partridge | Locus: Book I, ch. 12
CORR-03545 | Venus | Animal/quadruped | Lilly | Ficedula | Locus: Book I, ch. 12
CORR-03546 | Venus | Animal/quadruped | Lilly | a little Bird Feeding on Grapes | Locus: Book I, ch. 12
CORR-03547 | Venus | Animal/quadruped | Lilly | the Wren | Locus: Book I, ch. 12
CORR-03548 | Venus | Animal/quadruped | Lilly | Eagles | Locus: Book I, ch. 12
CORR-03549 | Venus | Animal/quadruped | Lilly | the Swan | Locus: Book I, ch. 12
CORR-03550 | Venus | Animal/quadruped | Lilly | the Swallow | Locus: Book I, ch. 12
CORR-03551 | Venus | Animal/quadruped | Lilly | the Owse or Black Bird | Locus: Book I, ch. 12
CORR-03552 | Venus | Animal/quadruped | Lilly | the Pye | Locus: Book I, ch. 12
<a id="section-8-5-29"></a>
#### 8.5.29. Venus - Bird

CORR-01113 | Venus | Bird | al-Biruni | ringdove | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01114 | Venus | Bird | al-Biruni | wild pigeon | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01115 | Venus | Bird | al-Biruni | sparrow | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01116 | Venus | Bird | al-Biruni | bulbul | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01117 | Venus | Bird | al-Biruni | nightingale | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01118 | Venus | Bird | al-Biruni | locusts | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01119 | Venus | Bird | al-Biruni | inedible birds | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-02208 | Venus | Bird | Picatrix | partridges | Locus: Book III, ch. 1
CORR-02209 | Venus | Bird | Picatrix | calandra/larks | Locus: Book III, ch. 1
CORR-02210 | Venus | Bird | Picatrix | beautiful singing birds | Locus: Book III, ch. 1
CORR-03554 | Venus | Bird | Lilly | Stockdove | Locus: Book I, ch. 12
CORR-03555 | Venus | Bird | Lilly | Wagtayle | Locus: Book I, ch. 12
CORR-03556 | Venus | Bird | Lilly | the Sparrow | Locus: Book I, ch. 12
CORR-03557 | Venus | Bird | Lilly | Hen | Locus: Book I, ch. 12
CORR-03558 | Venus | Bird | Lilly | the Nightingale | Locus: Book I, ch. 12
CORR-03559 | Venus | Bird | Lilly | the Thrush | Locus: Book I, ch. 12
CORR-03560 | Venus | Bird | Lilly | Pellican | Locus: Book I, ch. 12
CORR-03561 | Venus | Bird | Lilly | Partridge | Locus: Book I, ch. 12
CORR-03562 | Venus | Bird | Lilly | Ficedula | Locus: Book I, ch. 12
CORR-03563 | Venus | Bird | Lilly | a little Bird Feeding on Grapes | Locus: Book I, ch. 12
CORR-03564 | Venus | Bird | Lilly | the Wren | Locus: Book I, ch. 12
CORR-03565 | Venus | Bird | Lilly | Eagles | Locus: Book I, ch. 12
CORR-03566 | Venus | Bird | Lilly | the Swan | Locus: Book I, ch. 12
CORR-03567 | Venus | Bird | Lilly | the Swallow | Locus: Book I, ch. 12
CORR-03568 | Venus | Bird | Lilly | the Owse or Black Bird | Locus: Book I, ch. 12
CORR-03569 | Venus | Bird | Lilly | the Pye. Fishes The Dolphin. #### | Locus: Book I, ch. 12
<a id="section-8-5-30"></a>
#### 8.5.30. Venus - Fish/aquatic

CORR-03553 | Venus | Fish/aquatic | Lilly | The Dolphin. #### | Locus: Book I, ch. 12
<a id="section-8-5-31"></a>
#### 8.5.31. Venus - Reptile/insect/vermin

CORR-02211 | Venus | Reptile/insect/vermin | Picatrix | decorated/beautiful insects | Locus: Book III, ch. 1
<a id="section-8-5-32"></a>
#### 8.5.32. Venus - Place/building/terrain

CORR-00701 | Venus | Place/building/terrain | al-Biruni | soils with abundant water | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00769 | Venus | Place/building/terrain | al-Biruni | lofty houses | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00770 | Venus | Place/building/terrain | al-Biruni | large water vessels/roads in the transmitted wording | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00771 | Venus | Place/building/terrain | al-Biruni | places of worship | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-02185 | Venus | Place/building/terrain | Picatrix | places of pleasure/relaxation | Locus: Book III, ch. 1
CORR-02186 | Venus | Place/building/terrain | Picatrix | dance sites | Locus: Book III, ch. 1
CORR-02187 | Venus | Place/building/terrain | Picatrix | music sites | Locus: Book III, ch. 1
CORR-02188 | Venus | Place/building/terrain | Picatrix | places of beautiful women | Locus: Book III, ch. 1
CORR-02189 | Venus | Place/building/terrain | Picatrix | eating/drinking places | Locus: Book III, ch. 1
CORR-03475 | Venus | Place/building/terrain | Lilly | Gardens | Locus: Book I, ch. 12 - Places
CORR-03476 | Venus | Place/building/terrain | Lilly | Fountains | Locus: Book I, ch. 12 - Places
CORR-03477 | Venus | Place/building/terrain | Lilly | Bride-chambers | Locus: Book I, ch. 12 - Places
CORR-03478 | Venus | Place/building/terrain | Lilly | fair lodgings | Locus: Book I, ch. 12 - Places
CORR-03479 | Venus | Place/building/terrain | Lilly | Beds | Locus: Book I, ch. 12 - Places
CORR-03480 | Venus | Place/building/terrain | Lilly | Hangings | Locus: Book I, ch. 12 - Places
CORR-03481 | Venus | Place/building/terrain | Lilly | Dancing-Schooles | Locus: Book I, ch. 12 - Places
CORR-03482 | Venus | Place/building/terrain | Lilly | Wardrobes. Metals | Locus: Book I, ch. 12 - Places
CORR-03483 | Venus | Place/building/terrain | Lilly | Minerals Copper | Locus: Book I, ch. 12 - Places
CORR-03484 | Venus | Place/building/terrain | Lilly | especially the Corinthian | Locus: Book I, ch. 12 - Places
CORR-03485 | Venus | Place/building/terrain | Lilly | White | Locus: Book I, ch. 12 - Places
CORR-03486 | Venus | Place/building/terrain | Lilly | brass | Locus: Book I, ch. 12 - Places
CORR-03487 | Venus | Place/building/terrain | Lilly | all Lattenware. stones Cornelian | Locus: Book I, ch. 12 - Places
CORR-03488 | Venus | Place/building/terrain | Lilly | the sky-coloured Saphyre | Locus: Book I, ch. 12 - Places
CORR-03489 | Venus | Place/building/terrain | Lilly | white | Locus: Book I, ch. 12 - Places
CORR-03490 | Venus | Place/building/terrain | Lilly | red Coral | Locus: Book I, ch. 12 - Places
CORR-03491 | Venus | Place/building/terrain | Lilly | Margalite | Locus: Book I, ch. 12 - Places
CORR-03492 | Venus | Place/building/terrain | Lilly | Alabaster | Locus: Book I, ch. 12 - Places
CORR-03493 | Venus | Place/building/terrain | Lilly | Lapis Luzuli because it expels Melancholy | Locus: Book I, ch. 12 - Places
CORR-03494 | Venus | Place/building/terrain | Lilly | the Beril | Locus: Book I, ch. 12 - Places
CORR-03495 | Venus | Place/building/terrain | Lilly | Chrisolite. Winde | Locus: Book I, ch. 12 - Places
CORR-03496 | Venus | Place/building/terrain | Lilly | Weather She governeth the South-winde being hot | Locus: Book I, ch. 12 - Places
CORR-03497 | Venus | Place/building/terrain | Lilly | moist | Locus: Book I, ch. 12 - Places
CORR-03498 | Venus | Place/building/terrain | Lilly | in the temperament of the Ayre | Locus: Book I, ch. 12 - Places
CORR-03499 | Venus | Place/building/terrain | Lilly | she ruleth the Etesia | Locus: Book I, ch. 12 - Places
CORR-03500 | Venus | Place/building/terrain | Lilly | she foretelleth in Summer | Locus: Book I, ch. 12 - Places
CORR-03501 | Venus | Place/building/terrain | Lilly | Serenity or cleer weather | Locus: Book I, ch. 12 - Places
CORR-03502 | Venus | Place/building/terrain | Lilly | in Winter | Locus: Book I, ch. 12 - Places
CORR-03503 | Venus | Place/building/terrain | Lilly | rain or snow. Orbe Her Orbe is 7. before | Locus: Book I, ch. 12 - Places
CORR-03504 | Venus | Place/building/terrain | Lilly | after any aspect of hers. Yeers Her greatest years are 151 | Locus: Book I, ch. 12 - Places
CORR-03505 | Venus | Place/building/terrain | Lilly | her greater 82 | Locus: Book I, ch. 12 - Places
CORR-03506 | Venus | Place/building/terrain | Lilly | her mean 45 | Locus: Book I, ch. 12 - Places
CORR-03507 | Venus | Place/building/terrain | Lilly | her least 8. In man she governeth Youth from 14 to 28. countries Arabia | Locus: Book I, ch. 12 - Places
CORR-03508 | Venus | Place/building/terrain | Lilly | Austria | Locus: Book I, ch. 12 - Places
CORR-03509 | Venus | Place/building/terrain | Lilly | Campania | Locus: Book I, ch. 12 - Places
CORR-03510 | Venus | Place/building/terrain | Lilly | Vienna | Locus: Book I, ch. 12 - Places
CORR-03511 | Venus | Place/building/terrain | Lilly | Polonia the greater | Locus: Book I, ch. 12 - Places
CORR-03512 | Venus | Place/building/terrain | Lilly | Turing | Locus: Book I, ch. 12 - Places
CORR-03513 | Venus | Place/building/terrain | Lilly | Parthia | Locus: Book I, ch. 12 - Places
CORR-03514 | Venus | Place/building/terrain | Lilly | Media | Locus: Book I, ch. 12 - Places
CORR-03515 | Venus | Place/building/terrain | Lilly | Cypress | Locus: Book I, ch. 12 - Places
CORR-03516 | Venus | Place/building/terrain | Lilly | the 6 climate. angel Her angel is Anael. Day of the week Her day of the week Friday | Locus: Book I, ch. 12 - Places
CORR-03517 | Venus | Place/building/terrain | Lilly | of which she rules the 1st | Locus: Book I, ch. 12 - Places
CORR-03518 | Venus | Place/building/terrain | Lilly | 8th houre | Locus: Book I, ch. 12 - Places
CORR-03519 | Venus | Place/building/terrain | Lilly | in conception the 1st Month. Her friends are all the planets except Saturn | Locus: Book I, ch. 12 - Places
CORR-03570 | Venus | Place/building/terrain | Lilly | Gardens | Locus: Book I, ch. 12
CORR-03571 | Venus | Place/building/terrain | Lilly | Fountains | Locus: Book I, ch. 12
CORR-03572 | Venus | Place/building/terrain | Lilly | Bride-chambers | Locus: Book I, ch. 12
CORR-03573 | Venus | Place/building/terrain | Lilly | fair lodgings | Locus: Book I, ch. 12
CORR-03574 | Venus | Place/building/terrain | Lilly | Beds | Locus: Book I, ch. 12
CORR-03575 | Venus | Place/building/terrain | Lilly | Hangings | Locus: Book I, ch. 12
CORR-03576 | Venus | Place/building/terrain | Lilly | Dancing-Schooles | Locus: Book I, ch. 12
CORR-03577 | Venus | Place/building/terrain | Lilly | Wardrobes. Metals and | Locus: Book I, ch. 12
<a id="section-8-5-33"></a>
#### 8.5.33. Venus - Country/region/climate

CORR-00700 | Venus | Country/region/climate | al-Biruni | fifth climate | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00772 | Venus | Country/region/climate | al-Biruni | Babylon | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00773 | Venus | Country/region/climate | al-Biruni | Arabia | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00774 | Venus | Country/region/climate | al-Biruni | Hijaz and environs | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00775 | Venus | Country/region/climate | al-Biruni | islands | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00776 | Venus | Country/region/climate | al-Biruni | sugar plantations | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00777 | Venus | Country/region/climate | al-Biruni | Mesopotamian cities | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00778 | Venus | Country/region/climate | al-Biruni | marsh regions | Locus: Zoller sec. 4.12.3 presenting al-Biruni
<a id="section-8-5-34"></a>
#### 8.5.34. Venus - Weather/wind

CORR-00471 | Venus | Weather/wind | Ptolemy | temperate moist air | Locus: Book II, ch. 8
CORR-00472 | Venus | Weather/wind | Ptolemy | nourishing winds | Locus: Book II, ch. 8
CORR-00473 | Venus | Weather/wind | Ptolemy | clear weather | Locus: Book II, ch. 8
CORR-00474 | Venus | Weather/wind | Ptolemy | fertilizing showers | Locus: Book II, ch. 8
CORR-00475 | Venus | Weather/wind | Ptolemy | good sailing | Locus: Book II, ch. 8
CORR-00476 | Venus | Weather/wind | Ptolemy | profitable river conditions | Locus: Book II, ch. 8
CORR-00477 | Venus | Weather/wind | Ptolemy | abundance of fruits | Locus: Book II, ch. 8
CORR-04479 | Venus | Weather/wind | Ramesey | Weather | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04480 | Venus | Weather/wind | Ramesey | she denotes gentle showres in Winter | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04481 | Venus | Weather/wind | Ramesey | temperate heat in Summer. The South wind. Beds | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04482 | Venus | Weather/wind | Ramesey | Bed-chambers | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04483 | Venus | Weather/wind | Ramesey | Dining-rooms | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04484 | Venus | Weather/wind | Ramesey | Dancing-schools | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04485 | Venus | Weather/wind | Ramesey | Gardens | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04486 | Venus | Weather/wind | Ramesey | Fountains | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04487 | Venus | Weather/wind | Ramesey | Wardrobes | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04488 | Venus | Weather/wind | Ramesey | Banqueting-houses | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04489 | Venus | Weather/wind | Ramesey | Play-houses | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04490 | Venus | Weather/wind | Ramesey | Bawdy-houses. Of the Celestial signs | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04491 | Venus | Weather/wind | Ramesey | she ruleth | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04492 | Venus | Weather/wind | Ramesey | hath for her houses Taurus | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04493 | Venus | Weather/wind | Ramesey | Libra. She ruleth the Earthy Triplicity by day | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04494 | Venus | Weather/wind | Ramesey | viz. Taurus | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04495 | Venus | Weather/wind | Ramesey | Virgo | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04496 | Venus | Weather/wind | Ramesey | Capricorn. She hath Exaltation in the 27. Deg. Of Pisces. She suffereth Detriment in Aries | Locus: An Introduction to the Judgment of the Stars, ch. 5
CORR-04497 | Venus | Weather/wind | Ramesey | Scorpio. She is in her Fall in the 27. Deg. Of Virgo. From 14. To 22. Anael. Saturn only | Locus: An Introduction to the Judgment of the Stars, ch. 5
<a id="section-8-5-35"></a>
#### 8.5.35. Venus - Day/hour/time

CORR-00698 | Venus | Day/hour/time | al-Biruni | Friday | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00699 | Venus | Day/hour/time | al-Biruni | Tuesday night | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-04101 | Venus | Day/hour/time | Lilly | Friday | Locus: Book I, planetary chapter for Venus
CORR-04171 | Venus | Day/hour/time | Ramesey | Friday | Locus: Introduction to Judgment, planetary chapter for Venus
<a id="section-8-5-36"></a>
#### 8.5.36. Venus - Friends/enemies

CORR-04172 | Venus | Friends/enemies | Ramesey | friends: Jupiter, Mars, Sun, Mercury, Moon | Locus: Introduction to Judgment, planetary chapter for Venus
<a id="section-8-5-37"></a>
#### 8.5.37. Venus - Orb/timing/lifespan

CORR-04498 | Venus | Orb/timing/lifespan | Ramesey | orb: 7 | Locus: An Introduction to the Judgment of the Stars, ch. 5
<a id="section-8-6"></a>
### 8.6. Mercury

Correspondences for Mercury. Related evidence: [recurrence](#section-7-6); [missing-evidence matrix](#section-9-6); [discrepancies](#section-6).

<a id="section-8-6-1"></a>
#### 8.6.1. Mercury - Fundamental nature/quality

CORR-00356 | Mercury | Fundamental nature/quality | Ptolemy | alternately drying and moistening according to solar situation | Locus: Book I, ch. 4, Of the Power of the Planets
CORR-00624 | Mercury | Fundamental nature/quality | al-Biruni | moderately cold | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00625 | Mercury | Fundamental nature/quality | al-Biruni | dry; dryness predominates | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-01855 | Mercury | Fundamental nature/quality | Abu Ma'shar | adaptive; takes qualities from associated planets | Locus: Great Introduction VII.9.1541-1580
CORR-02617 | Mercury | Fundamental nature/quality | Bonatti | mixed/adaptive; takes qualities from associates and signs | Locus: Zoller sec. 4.12.23
CORR-04102 | Mercury | Fundamental nature/quality | Lilly | cold and dry in Lilly's base elemental scheme | Locus: Book I, planetary chapter for Mercury
CORR-04103 | Mercury | Fundamental nature/quality | Lilly | variable/adaptive according to planetary association | Locus: Book I, planetary chapter for Mercury
CORR-04173 | Mercury | Fundamental nature/quality | Ramesey | variable/adaptive | Locus: Introduction to Judgment, planetary chapter for Mercury
CORR-04174 | Mercury | Fundamental nature/quality | Ramesey | cold/dry base classification in the Renaissance scheme | Locus: Introduction to Judgment, planetary chapter for Mercury
<a id="section-8-6-2"></a>
#### 8.6.2. Mercury - Benefic/malefic status

CORR-00363 | Mercury | Benefic/malefic status | Ptolemy | common/mixed rather than simply benefic or malefic | Locus: Book I, ch. 5
CORR-00626 | Mercury | Benefic/malefic status | al-Biruni | benefic in the presented table but adaptive to associates | Locus: Zoller sec. 4.12.1 presenting al-Biruni
<a id="section-8-6-3"></a>
#### 8.6.3. Mercury - Gender/sex

CORR-00370 | Mercury | Gender/sex | Ptolemy | common/variable | Locus: Book I, ch. 6
CORR-00371 | Mercury | Gender/sex | Ptolemy | masculinized when a morning star | Locus: Book I, ch. 6
CORR-00372 | Mercury | Gender/sex | Ptolemy | feminized when an evening star | Locus: Book I, ch. 6
CORR-00383 | Mercury | Gender/sex | Ptolemy | eastern-quadrant placement masculinizes | Locus: Book I, ch. 6
CORR-00384 | Mercury | Gender/sex | Ptolemy | western-quadrant placement feminizes | Locus: Book I, ch. 6
CORR-00627 | Mercury | Gender/sex | al-Biruni | masculine by nature but adaptive | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-04104 | Mercury | Gender/sex | Lilly | common/variable | Locus: Book I, planetary chapter for Mercury
<a id="section-8-6-4"></a>
#### 8.6.4. Mercury - Sect/day-night

CORR-00393 | Mercury | Sect/day-night | Ptolemy | diurnal as morning star | Locus: Book I, ch. 7
CORR-00394 | Mercury | Sect/day-night | Ptolemy | nocturnal as evening star | Locus: Book I, ch. 7
CORR-00628 | Mercury | Sect/day-night | al-Biruni | diurnal by nature but adaptive | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-04105 | Mercury | Sect/day-night | Lilly | common/variable | Locus: Book I, planetary chapter for Mercury
<a id="section-8-6-5"></a>
#### 8.6.5. Mercury - Element/humor/temperament

CORR-01133 | Mercury | Element/humor/temperament | al-Biruni | black bile | Locus: Zoller sec. 4.12.8 presenting al-Biruni
<a id="section-8-6-6"></a>
#### 8.6.6. Mercury - Properties/form

CORR-00702 | Mercury | Properties/form | al-Biruni | mixture of moderate things | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00703 | Mercury | Properties/form | al-Biruni | compound nature | Locus: Zoller sec. 4.12.2 presenting al-Biruni
<a id="section-8-6-7"></a>
#### 8.6.7. Mercury - General significations/actions/events

CORR-00305 | Mercury | General significations/actions/events | Valens | coinage / money | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00478 | Mercury | General significations/actions/events | Ptolemy | keenness | Locus: Book II, ch. 8
CORR-00479 | Mercury | General significations/actions/events | Ptolemy | practical ability | Locus: Book II, ch. 8
CORR-00480 | Mercury | General significations/actions/events | Ptolemy | ingenuity | Locus: Book II, ch. 8
CORR-00481 | Mercury | General significations/actions/events | Ptolemy | robbery | Locus: Book II, ch. 8
CORR-00482 | Mercury | General significations/actions/events | Ptolemy | theft | Locus: Book II, ch. 8
CORR-00483 | Mercury | General significations/actions/events | Ptolemy | piracy | Locus: Book II, ch. 8
CORR-00484 | Mercury | General significations/actions/events | Ptolemy | assault | Locus: Book II, ch. 8
CORR-00485 | Mercury | General significations/actions/events | Ptolemy | unsuccessful voyage with malefics | Locus: Book II, ch. 8
CORR-00486 | Mercury | General significations/actions/events | Ptolemy | changes in laws/customs | Locus: Book II, ch. 8
CORR-00487 | Mercury | General significations/actions/events | Ptolemy | changes in revenues/administration | Locus: Book II, ch. 8
CORR-00980 | Mercury | General significations/actions/events | al-Biruni | speaking | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00981 | Mercury | General significations/actions/events | al-Biruni | faculty of reflection | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-01522 | Mercury | General significations/actions/events | al-Biruni | teaching manners | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01523 | Mercury | General significations/actions/events | al-Biruni | theology | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01524 | Mercury | General significations/actions/events | al-Biruni | revelation | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01525 | Mercury | General significations/actions/events | al-Biruni | logic | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01526 | Mercury | General significations/actions/events | al-Biruni | eloquence | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01527 | Mercury | General significations/actions/events | al-Biruni | fine voice | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01528 | Mercury | General significations/actions/events | al-Biruni | good memory for stories | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01529 | Mercury | General significations/actions/events | al-Biruni | anxiety | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01530 | Mercury | General significations/actions/events | al-Biruni | fear of enemies | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01531 | Mercury | General significations/actions/events | al-Biruni | frivolity | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01532 | Mercury | General significations/actions/events | al-Biruni | buying slaves/girls in historical social context | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01533 | Mercury | General significations/actions/events | al-Biruni | busybody behavior | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01534 | Mercury | General significations/actions/events | al-Biruni | calumny | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01535 | Mercury | General significations/actions/events | al-Biruni | theft | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01536 | Mercury | General significations/actions/events | al-Biruni | lying | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01537 | Mercury | General significations/actions/events | al-Biruni | falsifying | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01856 | Mercury | General significations/actions/events | Abu Ma'shar | divinity | Locus: Great Introduction VII.9.1541-1580
CORR-01857 | Mercury | General significations/actions/events | Abu Ma'shar | oracles | Locus: Great Introduction VII.9.1541-1580
CORR-01858 | Mercury | General significations/actions/events | Abu Ma'shar | reason | Locus: Great Introduction VII.9.1541-1580
CORR-01859 | Mercury | General significations/actions/events | Abu Ma'shar | speech | Locus: Great Introduction VII.9.1541-1580
CORR-01860 | Mercury | General significations/actions/events | Abu Ma'shar | stories | Locus: Great Introduction VII.9.1541-1580
CORR-01861 | Mercury | General significations/actions/events | Abu Ma'shar | memory | Locus: Great Introduction VII.9.1541-1580
CORR-01862 | Mercury | General significations/actions/events | Abu Ma'shar | wisdom | Locus: Great Introduction VII.9.1541-1580
CORR-01863 | Mercury | General significations/actions/events | Abu Ma'shar | belief | Locus: Great Introduction VII.9.1541-1580
CORR-01864 | Mercury | General significations/actions/events | Abu Ma'shar | learning | Locus: Great Introduction VII.9.1541-1580
CORR-01865 | Mercury | General significations/actions/events | Abu Ma'shar | intellect | Locus: Great Introduction VII.9.1541-1580
CORR-01866 | Mercury | General significations/actions/events | Abu Ma'shar | literature | Locus: Great Introduction VII.9.1541-1580
CORR-01867 | Mercury | General significations/actions/events | Abu Ma'shar | philosophy | Locus: Great Introduction VII.9.1541-1580
CORR-01868 | Mercury | General significations/actions/events | Abu Ma'shar | arithmetic | Locus: Great Introduction VII.9.1541-1580
CORR-01869 | Mercury | General significations/actions/events | Abu Ma'shar | geometry | Locus: Great Introduction VII.9.1541-1580
CORR-01870 | Mercury | General significations/actions/events | Abu Ma'shar | measurement | Locus: Great Introduction VII.9.1541-1580
CORR-01871 | Mercury | General significations/actions/events | Abu Ma'shar | astrology | Locus: Great Introduction VII.9.1541-1580
CORR-01872 | Mercury | General significations/actions/events | Abu Ma'shar | prophecy | Locus: Great Introduction VII.9.1541-1580
CORR-01873 | Mercury | General significations/actions/events | Abu Ma'shar | rhetoric | Locus: Great Introduction VII.9.1541-1580
CORR-01874 | Mercury | General significations/actions/events | Abu Ma'shar | writing | Locus: Great Introduction VII.9.1541-1580
CORR-01875 | Mercury | General significations/actions/events | Abu Ma'shar | books | Locus: Great Introduction VII.9.1541-1580
CORR-01876 | Mercury | General significations/actions/events | Abu Ma'shar | offices | Locus: Great Introduction VII.9.1541-1580
CORR-01877 | Mercury | General significations/actions/events | Abu Ma'shar | land tax | Locus: Great Introduction VII.9.1541-1580
CORR-01878 | Mercury | General significations/actions/events | Abu Ma'shar | colonies | Locus: Great Introduction VII.9.1541-1580
CORR-01879 | Mercury | General significations/actions/events | Abu Ma'shar | slander | Locus: Great Introduction VII.9.1541-1580
CORR-01880 | Mercury | General significations/actions/events | Abu Ma'shar | lies | Locus: Great Introduction VII.9.1541-1580
CORR-01881 | Mercury | General significations/actions/events | Abu Ma'shar | false testimony | Locus: Great Introduction VII.9.1541-1580
CORR-01882 | Mercury | General significations/actions/events | Abu Ma'shar | forgery | Locus: Great Introduction VII.9.1541-1580
CORR-01883 | Mercury | General significations/actions/events | Abu Ma'shar | merchandise | Locus: Great Introduction VII.9.1541-1580
CORR-01884 | Mercury | General significations/actions/events | Abu Ma'shar | deals | Locus: Great Introduction VII.9.1541-1580
CORR-01885 | Mercury | General significations/actions/events | Abu Ma'shar | buying | Locus: Great Introduction VII.9.1541-1580
CORR-01886 | Mercury | General significations/actions/events | Abu Ma'shar | selling | Locus: Great Introduction VII.9.1541-1580
CORR-01887 | Mercury | General significations/actions/events | Abu Ma'shar | deception | Locus: Great Introduction VII.9.1541-1580
CORR-01888 | Mercury | General significations/actions/events | Abu Ma'shar | cunning | Locus: Great Introduction VII.9.1541-1580
CORR-01889 | Mercury | General significations/actions/events | Abu Ma'shar | secrecy | Locus: Great Introduction VII.9.1541-1580
CORR-01890 | Mercury | General significations/actions/events | Abu Ma'shar | skilled handwork | Locus: Great Introduction VII.9.1541-1580
CORR-01891 | Mercury | General significations/actions/events | Abu Ma'shar | springs | Locus: Great Introduction VII.9.1541-1580
CORR-01892 | Mercury | General significations/actions/events | Abu Ma'shar | rivers | Locus: Great Introduction VII.9.1541-1580
CORR-01893 | Mercury | General significations/actions/events | Abu Ma'shar | wells | Locus: Great Introduction VII.9.1541-1580
CORR-01894 | Mercury | General significations/actions/events | Abu Ma'shar | prisons | Locus: Great Introduction VII.9.1541-1580
CORR-01895 | Mercury | General significations/actions/events | Abu Ma'shar | the dead | Locus: Great Introduction VII.9.1541-1580
CORR-02214 | Mercury | General significations/actions/events | Picatrix | intellectual power | Locus: Book III, ch. 1
CORR-02215 | Mercury | General significations/actions/events | Picatrix | learning | Locus: Book III, ch. 1
CORR-02216 | Mercury | General significations/actions/events | Picatrix | knowledge | Locus: Book III, ch. 1
CORR-02217 | Mercury | General significations/actions/events | Picatrix | wisdom | Locus: Book III, ch. 1
CORR-02218 | Mercury | General significations/actions/events | Picatrix | dialectic | Locus: Book III, ch. 1
CORR-02219 | Mercury | General significations/actions/events | Picatrix | grammar | Locus: Book III, ch. 1
CORR-02220 | Mercury | General significations/actions/events | Picatrix | philosophy | Locus: Book III, ch. 1
CORR-02221 | Mercury | General significations/actions/events | Picatrix | geometry | Locus: Book III, ch. 1
CORR-02222 | Mercury | General significations/actions/events | Picatrix | astronomy | Locus: Book III, ch. 1
CORR-02223 | Mercury | General significations/actions/events | Picatrix | geomancy | Locus: Book III, ch. 1
CORR-02224 | Mercury | General significations/actions/events | Picatrix | notarial science | Locus: Book III, ch. 1
CORR-02225 | Mercury | General significations/actions/events | Picatrix | augury | Locus: Book III, ch. 1
CORR-02226 | Mercury | General significations/actions/events | Picatrix | language interpretation | Locus: Book III, ch. 1
CORR-02619 | Mercury | General significations/actions/events | Bonatti | conscience | Locus: Zoller sec. 4.12.23
CORR-02620 | Mercury | General significations/actions/events | Bonatti | thought concerning religion | Locus: Zoller sec. 4.12.23
<a id="section-8-6-8"></a>
#### 8.6.8. Mercury - Manners/character

CORR-01368 | Mercury | Manners/character | al-Biruni | sharp intelligence | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01369 | Mercury | Manners/character | al-Biruni | understanding | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01370 | Mercury | Manners/character | al-Biruni | affable | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01371 | Mercury | Manners/character | al-Biruni | gentle | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01372 | Mercury | Manners/character | al-Biruni | open countenance | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01373 | Mercury | Manners/character | al-Biruni | elegant | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01374 | Mercury | Manners/character | al-Biruni | far-sighted | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01375 | Mercury | Manners/character | al-Biruni | changeable | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01376 | Mercury | Manners/character | al-Biruni | business-minded | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01377 | Mercury | Manners/character | al-Biruni | eager for pleasure | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01378 | Mercury | Manners/character | al-Biruni | keeps secrets | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01379 | Mercury | Manners/character | al-Biruni | seeks friendship | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01380 | Mercury | Manners/character | al-Biruni | seeks power/reputation/approval | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01381 | Mercury | Manners/character | al-Biruni | preserves true friends | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01382 | Mercury | Manners/character | al-Biruni | withdraws from bad friends | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01383 | Mercury | Manners/character | al-Biruni | avoids trickery/strife/malevolence/discord | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-03592 | Mercury | Manners/character | Lilly | when well placed Being well dignified | Locus: Book I, ch. 13 - Manners
CORR-03593 | Mercury | Manners/character | Lilly | he represents a man of a subtil | Locus: Book I, ch. 13 - Manners
CORR-03594 | Mercury | Manners/character | Lilly | politick brain | Locus: Book I, ch. 13 - Manners
CORR-03595 | Mercury | Manners/character | Lilly | intellect | Locus: Book I, ch. 13 - Manners
CORR-03596 | Mercury | Manners/character | Lilly | cogitation | Locus: Book I, ch. 13 - Manners
CORR-03597 | Mercury | Manners/character | Lilly | an excellent disputant or Logician | Locus: Book I, ch. 13 - Manners
CORR-03598 | Mercury | Manners/character | Lilly | arguing with learning | Locus: Book I, ch. 13 - Manners
CORR-03599 | Mercury | Manners/character | Lilly | discretion | Locus: Book I, ch. 13 - Manners
CORR-03600 | Mercury | Manners/character | Lilly | using much eloquence in his speech | Locus: Book I, ch. 13 - Manners
CORR-03601 | Mercury | Manners/character | Lilly | a searcher into all kinds of Mysteries | Locus: Book I, ch. 13 - Manners
CORR-03602 | Mercury | Manners/character | Lilly | Learning | Locus: Book I, ch. 13 - Manners
CORR-03603 | Mercury | Manners/character | Lilly | sharp | Locus: Book I, ch. 13 - Manners
CORR-03604 | Mercury | Manners/character | Lilly | witty | Locus: Book I, ch. 13 - Manners
CORR-03605 | Mercury | Manners/character | Lilly | learning almost any thing without a Teacher | Locus: Book I, ch. 13 - Manners
CORR-03606 | Mercury | Manners/character | Lilly | ambitious of being exquisite in every Science | Locus: Book I, ch. 13 - Manners
CORR-03607 | Mercury | Manners/character | Lilly | desirious naturally of travel | Locus: Book I, ch. 13 - Manners
CORR-03608 | Mercury | Manners/character | Lilly | seeing foraign parts | Locus: Book I, ch. 13 - Manners
CORR-03609 | Mercury | Manners/character | Lilly | a man of an unwearied fancy | Locus: Book I, ch. 13 - Manners
CORR-03610 | Mercury | Manners/character | Lilly | curious in the search of any occult knowledge | Locus: Book I, ch. 13 - Manners
CORR-03611 | Mercury | Manners/character | Lilly | able by his own Genius to produce wonders | Locus: Book I, ch. 13 - Manners
CORR-03612 | Mercury | Manners/character | Lilly | given to Divination | Locus: Book I, ch. 13 - Manners
CORR-03613 | Mercury | Manners/character | Lilly | the more secret knowledge | Locus: Book I, ch. 13 - Manners
CORR-03614 | Mercury | Manners/character | Lilly | if he turn merchant | Locus: Book I, ch. 13 - Manners
CORR-03615 | Mercury | Manners/character | Lilly | no man exceeds him in a way of trade or invention of new ways whereby to obtain wealth. Manners | Locus: Book I, ch. 13 - Manners
CORR-03616 | Mercury | Manners/character | Lilly | when ill placed or dignified A troublesome wit | Locus: Book I, ch. 13 - Manners
CORR-03617 | Mercury | Manners/character | Lilly | a kind of Phrenetick man | Locus: Book I, ch. 13 - Manners
CORR-03618 | Mercury | Manners/character | Lilly | his tongue | Locus: Book I, ch. 13 - Manners
CORR-03619 | Mercury | Manners/character | Lilly | Pen against every man | Locus: Book I, ch. 13 - Manners
CORR-03620 | Mercury | Manners/character | Lilly | wholly bent to spoil his estate | Locus: Book I, ch. 13 - Manners
CORR-03621 | Mercury | Manners/character | Lilly | time in prating | Locus: Book I, ch. 13 - Manners
CORR-03622 | Mercury | Manners/character | Lilly | trying nice conclusions to no purpose | Locus: Book I, ch. 13 - Manners
CORR-03623 | Mercury | Manners/character | Lilly | a great lyar | Locus: Book I, ch. 13 - Manners
CORR-03624 | Mercury | Manners/character | Lilly | boaster | Locus: Book I, ch. 13 - Manners
CORR-03625 | Mercury | Manners/character | Lilly | pratler | Locus: Book I, ch. 13 - Manners
CORR-03626 | Mercury | Manners/character | Lilly | busibody | Locus: Book I, ch. 13 - Manners
CORR-03627 | Mercury | Manners/character | Lilly | false | Locus: Book I, ch. 13 - Manners
CORR-03628 | Mercury | Manners/character | Lilly | a tale-carrier | Locus: Book I, ch. 13 - Manners
CORR-03629 | Mercury | Manners/character | Lilly | given to wicked Arts | Locus: Book I, ch. 13 - Manners
CORR-03630 | Mercury | Manners/character | Lilly | as Necromancy | Locus: Book I, ch. 13 - Manners
CORR-03631 | Mercury | Manners/character | Lilly | such like ungodly knowledges | Locus: Book I, ch. 13 - Manners
CORR-03632 | Mercury | Manners/character | Lilly | easy of beleef | Locus: Book I, ch. 13 - Manners
CORR-03633 | Mercury | Manners/character | Lilly | an asse or very ideot | Locus: Book I, ch. 13 - Manners
CORR-03634 | Mercury | Manners/character | Lilly | constant in no place or opinion | Locus: Book I, ch. 13 - Manners
CORR-03635 | Mercury | Manners/character | Lilly | cheating | Locus: Book I, ch. 13 - Manners
CORR-03636 | Mercury | Manners/character | Lilly | theeving every where | Locus: Book I, ch. 13 - Manners
CORR-03637 | Mercury | Manners/character | Lilly | a news-monger | Locus: Book I, ch. 13 - Manners
CORR-03638 | Mercury | Manners/character | Lilly | pretending all manner of knowledge | Locus: Book I, ch. 13 - Manners
CORR-03639 | Mercury | Manners/character | Lilly | but guilty of no true or solid learning | Locus: Book I, ch. 13 - Manners
CORR-03640 | Mercury | Manners/character | Lilly | a trifler | Locus: Book I, ch. 13 - Manners
CORR-03641 | Mercury | Manners/character | Lilly | a mere frantick fellow | Locus: Book I, ch. 13 - Manners
CORR-03642 | Mercury | Manners/character | Lilly | if he prove a Divine | Locus: Book I, ch. 13 - Manners
CORR-03643 | Mercury | Manners/character | Lilly | then a mere verball fellow | Locus: Book I, ch. 13 - Manners
CORR-03644 | Mercury | Manners/character | Lilly | frothy of no judgment | Locus: Book I, ch. 13 - Manners
CORR-03645 | Mercury | Manners/character | Lilly | easily perverted | Locus: Book I, ch. 13 - Manners
CORR-03646 | Mercury | Manners/character | Lilly | constant in nothing but idle words | Locus: Book I, ch. 13 - Manners
CORR-03647 | Mercury | Manners/character | Lilly | bragging | Locus: Book I, ch. 13 - Manners
<a id="section-8-6-9"></a>
#### 8.6.9. Mercury - People/social classes

CORR-01451 | Mercury | People/social classes | al-Biruni | merchants | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01452 | Mercury | People/social classes | al-Biruni | bankers | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01453 | Mercury | People/social classes | al-Biruni | councillors | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01454 | Mercury | People/social classes | al-Biruni | tax collectors | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01455 | Mercury | People/social classes | al-Biruni | slaves | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01456 | Mercury | People/social classes | al-Biruni | wrestlers | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01896 | Mercury | People/social classes | Abu Ma'shar | youth | Locus: Great Introduction VII.9.1541-1580
CORR-01897 | Mercury | People/social classes | Abu Ma'shar | younger brothers | Locus: Great Introduction VII.9.1541-1580
CORR-01898 | Mercury | People/social classes | Abu Ma'shar | servants | Locus: Great Introduction VII.9.1541-1580
CORR-01899 | Mercury | People/social classes | Abu Ma'shar | writers | Locus: Great Introduction VII.9.1541-1580
CORR-01900 | Mercury | People/social classes | Abu Ma'shar | book workers | Locus: Great Introduction VII.9.1541-1580
CORR-01901 | Mercury | People/social classes | Abu Ma'shar | merchants | Locus: Great Introduction VII.9.1541-1580
CORR-01902 | Mercury | People/social classes | Abu Ma'shar | bloodletters | Locus: Great Introduction VII.9.1541-1580
CORR-01903 | Mercury | People/social classes | Abu Ma'shar | barbers/razor workers | Locus: Great Introduction VII.9.1541-1580
CORR-01904 | Mercury | People/social classes | Abu Ma'shar | comb makers | Locus: Great Introduction VII.9.1541-1580
<a id="section-8-6-10"></a>
#### 8.6.10. Mercury - Family/relations

CORR-00306 | Mercury | Family/relations | Valens | brothers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00307 | Mercury | Family/relations | Valens | younger children | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-01267 | Mercury | Family/relations | al-Biruni | younger brothers | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-02618 | Mercury | Family/relations | Bonatti | younger brothers | Locus: Zoller sec. 4.12.23
<a id="section-8-6-11"></a>
#### 8.6.11. Mercury - Occupations/crafts

CORR-00308 | Mercury | Occupations/crafts | Valens | temple builders | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00309 | Mercury | Occupations/crafts | Valens | modelers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00310 | Mercury | Occupations/crafts | Valens | sculptors | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00311 | Mercury | Occupations/crafts | Valens | doctors | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00312 | Mercury | Occupations/crafts | Valens | secretaries | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00313 | Mercury | Occupations/crafts | Valens | legal advisers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00314 | Mercury | Occupations/crafts | Valens | orators | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00315 | Mercury | Occupations/crafts | Valens | philosophers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00316 | Mercury | Occupations/crafts | Valens | architects | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00317 | Mercury | Occupations/crafts | Valens | musicians | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00318 | Mercury | Occupations/crafts | Valens | prophets | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00319 | Mercury | Occupations/crafts | Valens | diviners | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00320 | Mercury | Occupations/crafts | Valens | augurs | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00321 | Mercury | Occupations/crafts | Valens | dream interpreters | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00322 | Mercury | Occupations/crafts | Valens | braiders | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00323 | Mercury | Occupations/crafts | Valens | weavers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00324 | Mercury | Occupations/crafts | Valens | systematic physicians | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00325 | Mercury | Occupations/crafts | Valens | military strategists | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00326 | Mercury | Occupations/crafts | Valens | accountants | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00327 | Mercury | Occupations/crafts | Valens | performers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00328 | Mercury | Occupations/crafts | Valens | interpreters of the heavens | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00529 | Mercury | Occupations/crafts | Ptolemy | scribes | Locus: Book IV, ch. 4
CORR-00530 | Mercury | Occupations/crafts | Ptolemy | business people | Locus: Book IV, ch. 4
CORR-00531 | Mercury | Occupations/crafts | Ptolemy | calculators | Locus: Book IV, ch. 4
CORR-00532 | Mercury | Occupations/crafts | Ptolemy | teachers | Locus: Book IV, ch. 4
CORR-00533 | Mercury | Occupations/crafts | Ptolemy | merchants | Locus: Book IV, ch. 4
CORR-00534 | Mercury | Occupations/crafts | Ptolemy | bankers | Locus: Book IV, ch. 4
CORR-00535 | Mercury | Occupations/crafts | Ptolemy | diviners | Locus: Book IV, ch. 4
CORR-00536 | Mercury | Occupations/crafts | Ptolemy | astrologers | Locus: Book IV, ch. 4
CORR-00537 | Mercury | Occupations/crafts | Ptolemy | ritual specialists | Locus: Book IV, ch. 4
CORR-00538 | Mercury | Occupations/crafts | Ptolemy | interpreters | Locus: Book IV, ch. 4
CORR-00539 | Mercury | Occupations/crafts | Ptolemy | document workers | Locus: Book IV, ch. 4
CORR-00540 | Mercury | Occupations/crafts | Ptolemy | exchange/commerce | Locus: Book IV, ch. 4
CORR-02236 | Mercury | Occupations/crafts | Picatrix | preaching | Locus: Book III, ch. 1
CORR-02237 | Mercury | Occupations/crafts | Picatrix | verse writing | Locus: Book III, ch. 1
CORR-02238 | Mercury | Occupations/crafts | Picatrix | carpentry | Locus: Book III, ch. 1
CORR-02239 | Mercury | Occupations/crafts | Picatrix | geometry | Locus: Book III, ch. 1
CORR-02240 | Mercury | Occupations/crafts | Picatrix | dream interpretation | Locus: Book III, ch. 1
CORR-02241 | Mercury | Occupations/crafts | Picatrix | flute playing | Locus: Book III, ch. 1
CORR-02242 | Mercury | Occupations/crafts | Picatrix | illustration | Locus: Book III, ch. 1
CORR-02243 | Mercury | Occupations/crafts | Picatrix | subtle skilled arts | Locus: Book III, ch. 1
<a id="section-8-6-12"></a>
#### 8.6.12. Mercury - Sciences/arts/learning

CORR-01905 | Mercury | Sciences/arts/learning | Abu Ma'shar | philosophy | Locus: Great Introduction VII.9.1541-1580
CORR-01906 | Mercury | Sciences/arts/learning | Abu Ma'shar | arithmetic | Locus: Great Introduction VII.9.1541-1580
CORR-01907 | Mercury | Sciences/arts/learning | Abu Ma'shar | geometry | Locus: Great Introduction VII.9.1541-1580
CORR-01908 | Mercury | Sciences/arts/learning | Abu Ma'shar | measurement | Locus: Great Introduction VII.9.1541-1580
CORR-01909 | Mercury | Sciences/arts/learning | Abu Ma'shar | astrology | Locus: Great Introduction VII.9.1541-1580
CORR-01910 | Mercury | Sciences/arts/learning | Abu Ma'shar | prophecy | Locus: Great Introduction VII.9.1541-1580
CORR-01911 | Mercury | Sciences/arts/learning | Abu Ma'shar | rhetoric | Locus: Great Introduction VII.9.1541-1580
CORR-01912 | Mercury | Sciences/arts/learning | Abu Ma'shar | literature | Locus: Great Introduction VII.9.1541-1580
CORR-02621 | Mercury | Sciences/arts/learning | Bonatti | rhetoric | Locus: Zoller sec. 4.12.23-24
CORR-02622 | Mercury | Sciences/arts/learning | Bonatti | geometry | Locus: Zoller sec. 4.12.23-24
CORR-02623 | Mercury | Sciences/arts/learning | Bonatti | trade | Locus: Zoller sec. 4.12.23-24
CORR-02624 | Mercury | Sciences/arts/learning | Bonatti | philosophy | Locus: Zoller sec. 4.12.23-24
CORR-02625 | Mercury | Sciences/arts/learning | Bonatti | augury | Locus: Zoller sec. 4.12.23-24
CORR-02626 | Mercury | Sciences/arts/learning | Bonatti | scripture | Locus: Zoller sec. 4.12.23-24
CORR-02627 | Mercury | Sciences/arts/learning | Bonatti | proverbs | Locus: Zoller sec. 4.12.23-24
CORR-02628 | Mercury | Sciences/arts/learning | Bonatti | arithmetic | Locus: Zoller sec. 4.12.23-24
CORR-02629 | Mercury | Sciences/arts/learning | Bonatti | with Saturn: surveying/land division/accounting/architecture/textiles | Locus: Zoller sec. 4.12.23-24
CORR-02630 | Mercury | Sciences/arts/learning | Bonatti | with Jupiter: number and liturgical/musical knowledge | Locus: Zoller sec. 4.12.23-24
CORR-02631 | Mercury | Sciences/arts/learning | Bonatti | with Mars: military organization/weapons | Locus: Zoller sec. 4.12.23-24
CORR-02632 | Mercury | Sciences/arts/learning | Bonatti | with Sun: royal finance/administration | Locus: Zoller sec. 4.12.23-24
CORR-02633 | Mercury | Sciences/arts/learning | Bonatti | with Venus: music/harmony/instruments | Locus: Zoller sec. 4.12.23-24
CORR-02634 | Mercury | Sciences/arts/learning | Bonatti | with Moon: courts and affairs of rulers | Locus: Zoller sec. 4.12.23-24
<a id="section-8-6-13"></a>
#### 8.6.13. Mercury - Religion/spiritual

CORR-01554 | Mercury | Religion/spiritual | al-Biruni | disputants in all sects | Locus: Zoller sec. 4.12.14 presenting al-Biruni
CORR-02233 | Mercury | Religion/spiritual | Picatrix | forbidden/speculative faiths in the medieval classification | Locus: Book III, ch. 1
CORR-02234 | Mercury | Religion/spiritual | Picatrix | philosophical religious inquiry | Locus: Book III, ch. 1
<a id="section-8-6-14"></a>
#### 8.6.14. Mercury - Body/sense/organ

CORR-00329 | Mercury | Body/sense/organ | Valens | hands | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00330 | Mercury | Body/sense/organ | Valens | shoulders | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00331 | Mercury | Body/sense/organ | Valens | fingers | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00332 | Mercury | Body/sense/organ | Valens | joints | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00333 | Mercury | Body/sense/organ | Valens | belly | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00334 | Mercury | Body/sense/organ | Valens | hearing | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00335 | Mercury | Body/sense/organ | Valens | arteries | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00336 | Mercury | Body/sense/organ | Valens | intestines | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00337 | Mercury | Body/sense/organ | Valens | tongue | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00520 | Mercury | Body/sense/organ | Ptolemy | speech and thought | Locus: Book III, ch. 12
CORR-00521 | Mercury | Body/sense/organ | Ptolemy | tongue | Locus: Book III, ch. 12
CORR-00522 | Mercury | Body/sense/organ | Ptolemy | bile | Locus: Book III, ch. 12
CORR-00523 | Mercury | Body/sense/organ | Ptolemy | buttocks | Locus: Book III, ch. 12
CORR-01135 | Mercury | Body/sense/organ | al-Biruni | arteries | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01136 | Mercury | Body/sense/organ | al-Biruni | gallbladder | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01188 | Mercury | Body/sense/organ | al-Biruni | tongue with Venus | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01189 | Mercury | Body/sense/organ | al-Biruni | taste | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01190 | Mercury | Body/sense/organ | al-Biruni | organs of speech | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-02227 | Mercury | Body/sense/organ | Picatrix | tongue | Locus: Book III, ch. 1
CORR-02228 | Mercury | Body/sense/organ | Picatrix | brain | Locus: Book III, ch. 1
CORR-02229 | Mercury | Body/sense/organ | Picatrix | heart | Locus: Book III, ch. 1
<a id="section-8-6-15"></a>
#### 8.6.15. Mercury - Bodily substance/humor

CORR-01134 | Mercury | Bodily substance/humor | al-Biruni | black bile | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-02230 | Mercury | Bodily substance/humor | Picatrix | intellect | Locus: Book III, ch. 1
CORR-02231 | Mercury | Bodily substance/humor | Picatrix | organizing power | Locus: Book III, ch. 1
CORR-02232 | Mercury | Bodily substance/humor | Picatrix | sensory memory | Locus: Book III, ch. 1
<a id="section-8-6-16"></a>
#### 8.6.16. Mercury - Disease/affliction

CORR-00488 | Mercury | Disease/affliction | Ptolemy | drying diseases | Locus: Book II, ch. 8
CORR-00489 | Mercury | Disease/affliction | Ptolemy | quotidian fever | Locus: Book II, ch. 8
CORR-00490 | Mercury | Disease/affliction | Ptolemy | cough | Locus: Book II, ch. 8
CORR-00491 | Mercury | Disease/affliction | Ptolemy | consumptive conditions | Locus: Book II, ch. 8
CORR-02635 | Mercury | Disease/affliction | Bonatti | disturbance of imagination/intellect | Locus: Zoller sec. 4.12.23
CORR-02636 | Mercury | Disease/affliction | Bonatti | fear | Locus: Zoller sec. 4.12.23
CORR-02637 | Mercury | Disease/affliction | Bonatti | doubt | Locus: Zoller sec. 4.12.23
CORR-02638 | Mercury | Disease/affliction | Bonatti | mental unrest | Locus: Zoller sec. 4.12.23
CORR-04603 | Mercury | Disease/affliction | Ramesey | of the brain | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04604 | Mercury | Disease/affliction | Ramesey | Ptisick | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04605 | Mercury | Disease/affliction | Ramesey | Stammerings | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04606 | Mercury | Disease/affliction | Ramesey | Defects in the memory | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04607 | Mercury | Disease/affliction | Ramesey | Hoarsness | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04608 | Mercury | Disease/affliction | Ramesey | Dry-cough | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04609 | Mercury | Disease/affliction | Ramesey | the Hand | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04610 | Mercury | Disease/affliction | Ramesey | Feet-gout | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04611 | Mercury | Disease/affliction | Ramesey | all imperfections in the Fancy | Locus: An Introduction to the Judgment of the Stars, ch. 6
<a id="section-8-6-17"></a>
#### 8.6.17. Mercury - Age/life stage

CORR-00567 | Mercury | Age/life stage | Ptolemy | childhood, approximately next 10 years | Locus: Book IV, ch. 10
CORR-01191 | Mercury | Age/life stage | al-Biruni | childhood | Locus: Zoller sec. 4.12.9 presenting al-Biruni
<a id="section-8-6-18"></a>
#### 8.6.18. Mercury - Physiognomy

CORR-01268 | Mercury | Physiognomy | al-Biruni | fine figure | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01269 | Mercury | Physiognomy | al-Biruni | brown-greenish complexion | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01270 | Mercury | Physiognomy | al-Biruni | handsome | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01271 | Mercury | Physiognomy | al-Biruni | narrow forehead | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01272 | Mercury | Physiognomy | al-Biruni | thick ears | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01273 | Mercury | Physiognomy | al-Biruni | good nose | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01274 | Mercury | Physiognomy | al-Biruni | joined eyebrows | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01275 | Mercury | Physiognomy | al-Biruni | wide mouth | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01276 | Mercury | Physiognomy | al-Biruni | small teeth | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01277 | Mercury | Physiognomy | al-Biruni | thin beard | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01278 | Mercury | Physiognomy | al-Biruni | fine long hair | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01279 | Mercury | Physiognomy | al-Biruni | well-shaped long feet | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-03648 | Mercury | Physiognomy | Lilly | Vulgarly he denotes one of an high stature | Locus: Book I, ch. 13 - Corporature
CORR-03649 | Mercury | Physiognomy | Lilly | straight thin spare body | Locus: Book I, ch. 13 - Corporature
CORR-03650 | Mercury | Physiognomy | Lilly | an high forehead | Locus: Book I, ch. 13 - Corporature
CORR-03651 | Mercury | Physiognomy | Lilly | somewhat narrow long face | Locus: Book I, ch. 13 - Corporature
CORR-03652 | Mercury | Physiognomy | Lilly | long nose | Locus: Book I, ch. 13 - Corporature
CORR-03653 | Mercury | Physiognomy | Lilly | fair eyes | Locus: Book I, ch. 13 - Corporature
CORR-03654 | Mercury | Physiognomy | Lilly | neither perfectly black or gray | Locus: Book I, ch. 13 - Corporature
CORR-03655 | Mercury | Physiognomy | Lilly | thin lips | Locus: Book I, ch. 13 - Corporature
CORR-03656 | Mercury | Physiognomy | Lilly | nose | Locus: Book I, ch. 13 - Corporature
CORR-03657 | Mercury | Physiognomy | Lilly | little hair on the chin | Locus: Book I, ch. 13 - Corporature
CORR-03658 | Mercury | Physiognomy | Lilly | but much on his head | Locus: Book I, ch. 13 - Corporature
CORR-03659 | Mercury | Physiognomy | Lilly | it a sad brown inclining to blacknesse | Locus: Book I, ch. 13 - Corporature
CORR-03660 | Mercury | Physiognomy | Lilly | long arms | Locus: Book I, ch. 13 - Corporature
CORR-03661 | Mercury | Physiognomy | Lilly | fingers | Locus: Book I, ch. 13 - Corporature
CORR-03662 | Mercury | Physiognomy | Lilly | hands | Locus: Book I, ch. 13 - Corporature
CORR-03663 | Mercury | Physiognomy | Lilly | his complexion like an Olive or Chestnut colour. You must more observe Mercury then all the planets | Locus: Book I, ch. 13 - Corporature
CORR-03664 | Mercury | Physiognomy | Lilly | for having any aspect to a planet | Locus: Book I, ch. 13 - Corporature
CORR-03665 | Mercury | Physiognomy | Lilly | he does more usually partake of the influence of that planet then any other does | Locus: Book I, ch. 13 - Corporature
CORR-03666 | Mercury | Physiognomy | Lilly | if with Saturn then heavy | Locus: Book I, ch. 13 - Corporature
CORR-03667 | Mercury | Physiognomy | Lilly | with Jupiter more temperate | Locus: Book I, ch. 13 - Corporature
CORR-03668 | Mercury | Physiognomy | Lilly | with Mars more rash | Locus: Book I, ch. 13 - Corporature
CORR-03669 | Mercury | Physiognomy | Lilly | with Sun more genteele | Locus: Book I, ch. 13 - Corporature
CORR-03670 | Mercury | Physiognomy | Lilly | with Venus more jesting | Locus: Book I, ch. 13 - Corporature
CORR-03671 | Mercury | Physiognomy | Lilly | with Moon more shifter. oriental When he is oriental | Locus: Book I, ch. 13 - Corporature
CORR-03672 | Mercury | Physiognomy | Lilly | his complexion is honey colour | Locus: Book I, ch. 13 - Corporature
CORR-03673 | Mercury | Physiognomy | Lilly | or like one well Sun-burnt | Locus: Book I, ch. 13 - Corporature
CORR-03674 | Mercury | Physiognomy | Lilly | in the stature of his body not very high | Locus: Book I, ch. 13 - Corporature
CORR-03675 | Mercury | Physiognomy | Lilly | but well joynted | Locus: Book I, ch. 13 - Corporature
CORR-03676 | Mercury | Physiognomy | Lilly | smal eyes | Locus: Book I, ch. 13 - Corporature
CORR-03677 | Mercury | Physiognomy | Lilly | not much hair | Locus: Book I, ch. 13 - Corporature
CORR-03678 | Mercury | Physiognomy | Lilly | in very truth | Locus: Book I, ch. 13 - Corporature
CORR-03679 | Mercury | Physiognomy | Lilly | according to the the height of body | Locus: Book I, ch. 13 - Corporature
CORR-03680 | Mercury | Physiognomy | Lilly | very well composed | Locus: Book I, ch. 13 - Corporature
CORR-03681 | Mercury | Physiognomy | Lilly | but stil a defect in the complexion | Locus: Book I, ch. 13 - Corporature
CORR-03682 | Mercury | Physiognomy | Lilly | viz. swarty brown | Locus: Book I, ch. 13 - Corporature
CORR-03683 | Mercury | Physiognomy | Lilly | in the tongue | Locus: Book I, ch. 13 - Corporature
CORR-03684 | Mercury | Physiognomy | Lilly | viz | Locus: Book I, ch. 13 - Corporature
CORR-03685 | Mercury | Physiognomy | Lilly | all for his own ends | Locus: Book I, ch. 13 - Corporature
CORR-03686 | Mercury | Physiognomy | Lilly | When | Locus: Book I, ch. 13 - Occidental
CORR-03687 | Mercury | Physiognomy | Lilly | a tawny visage | Locus: Book I, ch. 13 - Occidental
CORR-03688 | Mercury | Physiognomy | Lilly | lank body | Locus: Book I, ch. 13 - Occidental
CORR-03689 | Mercury | Physiognomy | Lilly | small slender limbs | Locus: Book I, ch. 13 - Occidental
CORR-03690 | Mercury | Physiognomy | Lilly | hollow eyes | Locus: Book I, ch. 13 - Occidental
CORR-03691 | Mercury | Physiognomy | Lilly | sparkling | Locus: Book I, ch. 13 - Occidental
CORR-03692 | Mercury | Physiognomy | Lilly | red or fiery | Locus: Book I, ch. 13 - Occidental
CORR-03693 | Mercury | Physiognomy | Lilly | the whole frame of body inclining to drinesse. Quality of men | Locus: Book I, ch. 13 - Occidental
CORR-03694 | Mercury | Physiognomy | Lilly | professions He generally signifies all literated men | Locus: Book I, ch. 13 - Occidental
CORR-03695 | Mercury | Physiognomy | Lilly | Philosophers | Locus: Book I, ch. 13 - Occidental
CORR-03696 | Mercury | Physiognomy | Lilly | Mathematicians | Locus: Book I, ch. 13 - Occidental
CORR-03697 | Mercury | Physiognomy | Lilly | astrologians | Locus: Book I, ch. 13 - Occidental
CORR-03698 | Mercury | Physiognomy | Lilly | Merchants | Locus: Book I, ch. 13 - Occidental
CORR-03699 | Mercury | Physiognomy | Lilly | Secretaries | Locus: Book I, ch. 13 - Occidental
CORR-03700 | Mercury | Physiognomy | Lilly | Scriveners | Locus: Book I, ch. 13 - Occidental
CORR-03701 | Mercury | Physiognomy | Lilly | Diviners | Locus: Book I, ch. 13 - Occidental
CORR-03702 | Mercury | Physiognomy | Lilly | Sculptors | Locus: Book I, ch. 13 - Occidental
CORR-03703 | Mercury | Physiognomy | Lilly | Poets | Locus: Book I, ch. 13 - Occidental
CORR-03704 | Mercury | Physiognomy | Lilly | Orators | Locus: Book I, ch. 13 - Occidental
CORR-03705 | Mercury | Physiognomy | Lilly | Advocates | Locus: Book I, ch. 13 - Occidental
CORR-03706 | Mercury | Physiognomy | Lilly | School-masters | Locus: Book I, ch. 13 - Occidental
CORR-03707 | Mercury | Physiognomy | Lilly | Stationers | Locus: Book I, ch. 13 - Occidental
CORR-03708 | Mercury | Physiognomy | Lilly | Printers | Locus: Book I, ch. 13 - Occidental
CORR-03709 | Mercury | Physiognomy | Lilly | Exchangers of money | Locus: Book I, ch. 13 - Occidental
CORR-03710 | Mercury | Physiognomy | Lilly | Atturneys | Locus: Book I, ch. 13 - Occidental
CORR-03711 | Mercury | Physiognomy | Lilly | Emperours | Locus: Book I, ch. 13 - Occidental
CORR-03712 | Mercury | Physiognomy | Lilly | Embassadours | Locus: Book I, ch. 13 - Occidental
CORR-03713 | Mercury | Physiognomy | Lilly | Commissioners | Locus: Book I, ch. 13 - Occidental
CORR-03714 | Mercury | Physiognomy | Lilly | Clerks | Locus: Book I, ch. 13 - Occidental
CORR-03715 | Mercury | Physiognomy | Lilly | Artificers | Locus: Book I, ch. 13 - Occidental
CORR-03716 | Mercury | Physiognomy | Lilly | generally Accomptants | Locus: Book I, ch. 13 - Occidental
CORR-03717 | Mercury | Physiognomy | Lilly | Solicitors | Locus: Book I, ch. 13 - Occidental
CORR-03718 | Mercury | Physiognomy | Lilly | sometimes Theeves | Locus: Book I, ch. 13 - Occidental
CORR-03719 | Mercury | Physiognomy | Lilly | pratling muddy ministers | Locus: Book I, ch. 13 - Occidental
CORR-03720 | Mercury | Physiognomy | Lilly | busie Sectaries | Locus: Book I, ch. 13 - Occidental
CORR-03721 | Mercury | Physiognomy | Lilly | they unlearned | Locus: Book I, ch. 13 - Occidental
CORR-03722 | Mercury | Physiognomy | Lilly | Gramarians | Locus: Book I, ch. 13 - Occidental
CORR-03723 | Mercury | Physiognomy | Lilly | Taylors | Locus: Book I, ch. 13 - Occidental
CORR-03724 | Mercury | Physiognomy | Lilly | carriers | Locus: Book I, ch. 13 - Occidental
CORR-03725 | Mercury | Physiognomy | Lilly | Messengers | Locus: Book I, ch. 13 - Occidental
CORR-03726 | Mercury | Physiognomy | Lilly | foot-men | Locus: Book I, ch. 13 - Occidental
CORR-03727 | Mercury | Physiognomy | Lilly | Userers. Sicknesse All Vertigo's | Locus: Book I, ch. 13 - Occidental
CORR-03728 | Mercury | Physiognomy | Lilly | Lethargies or giddinesse in the Head | Locus: Book I, ch. 13 - Occidental
CORR-03729 | Mercury | Physiognomy | Lilly | Madnesse | Locus: Book I, ch. 13 - Occidental
CORR-03730 | Mercury | Physiognomy | Lilly | either Lightnesse | Locus: Book I, ch. 13 - Occidental
CORR-03731 | Mercury | Physiognomy | Lilly | or any Disease of the Brain | Locus: Book I, ch. 13 - Occidental
CORR-03732 | Mercury | Physiognomy | Lilly | Phisick | Locus: Book I, ch. 13 - Occidental
CORR-03733 | Mercury | Physiognomy | Lilly | all stammering | Locus: Book I, ch. 13 - Occidental
CORR-03734 | Mercury | Physiognomy | Lilly | imperfection in the Tongue | Locus: Book I, ch. 13 - Occidental
CORR-03735 | Mercury | Physiognomy | Lilly | vein | Locus: Book I, ch. 13 - Occidental
CORR-03736 | Mercury | Physiognomy | Lilly | fond Imaginations | Locus: Book I, ch. 13 - Occidental
CORR-03737 | Mercury | Physiognomy | Lilly | all defects in the Memory | Locus: Book I, ch. 13 - Occidental
CORR-03738 | Mercury | Physiognomy | Lilly | Hoarcenesse | Locus: Book I, ch. 13 - Occidental
CORR-03739 | Mercury | Physiognomy | Lilly | dry Coughs | Locus: Book I, ch. 13 - Occidental
CORR-03740 | Mercury | Physiognomy | Lilly | too much abundance of Spettle | Locus: Book I, ch. 13 - Occidental
CORR-03741 | Mercury | Physiognomy | Lilly | all snaffling | Locus: Book I, ch. 13 - Occidental
CORR-03742 | Mercury | Physiognomy | Lilly | snuffling in the Head or Nose | Locus: Book I, ch. 13 - Occidental
CORR-03743 | Mercury | Physiognomy | Lilly | the Hand | Locus: Book I, ch. 13 - Occidental
CORR-03744 | Mercury | Physiognomy | Lilly | Feet Gout | Locus: Book I, ch. 13 - Occidental
CORR-03745 | Mercury | Physiognomy | Lilly | Dumnesse | Locus: Book I, ch. 13 - Occidental
CORR-03746 | Mercury | Physiognomy | Lilly | Toungue-evil | Locus: Book I, ch. 13 - Occidental
CORR-03747 | Mercury | Physiognomy | Lilly | all evils in the Fancy | Locus: Book I, ch. 13 - Occidental
CORR-03748 | Mercury | Physiognomy | Lilly | intellectual parts | Locus: Book I, ch. 13 - Occidental
<a id="section-8-6-19"></a>
#### 8.6.19. Mercury - Color

CORR-00339 | Mercury | Color | Valens | blue | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00417 | Mercury | Color | Ptolemy | variegated/mixed | Locus: Book II, ch. 9, eclipse coloration
CORR-00630 | Mercury | Color | al-Biruni | sky-blue mixed with a darker color | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02276 | Mercury | Color | Picatrix | blue | Locus: Book III, ch. 1
CORR-02277 | Mercury | Color | Picatrix | multicolored | Locus: Book III, ch. 1
CORR-02359 | Mercury | Color | Picatrix | green from lac-resin and orpiment mixture | Locus: Book III, ch. 3 | Discrepancy: D7
CORR-04106 | Mercury | Color | Lilly | mixed colors | Locus: Book I, planetary chapter for Mercury
CORR-04107 | Mercury | Color | Lilly | grey/sky-like colors | Locus: Book I, planetary chapter for Mercury
<a id="section-8-6-20"></a>
#### 8.6.20. Mercury - Taste

CORR-00340 | Mercury | Taste | Valens | sharp | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00629 | Mercury | Taste | al-Biruni | complex/mixed flavor | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02244 | Mercury | Taste | Picatrix | bitter | Locus: Book III, ch. 1
<a id="section-8-6-21"></a>
#### 8.6.21. Mercury - Clothing/fabric

CORR-02235 | Mercury | Clothing/fabric | Picatrix | linen | Locus: Book III, ch. 1
CORR-02360 | Mercury | Clothing/fabric | Picatrix | multicolored silk | Locus: Book III, ch. 3
<a id="section-8-6-22"></a>
#### 8.6.22. Mercury - Metal

CORR-00338 | Mercury | Metal | Valens | copper | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00864 | Mercury | Metal | al-Biruni | coinage | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00865 | Mercury | Metal | al-Biruni | old gold | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00866 | Mercury | Metal | al-Biruni | quicksilver | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02252 | Mercury | Metal | Picatrix | quicksilver | Locus: Book III, ch. 1
CORR-02394 | Mercury | Metal | Picatrix | quicksilver | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02395 | Mercury | Metal | Picatrix | tin in part | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-03805 | Mercury | Metal | Lilly | Quicksilver | Locus: Book I, ch. 13
<a id="section-8-6-23"></a>
#### 8.6.23. Mercury - Mineral/ore

CORR-00867 | Mercury | Mineral/ore | al-Biruni | depilatory compounds | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00868 | Mercury | Mineral/ore | al-Biruni | arsenic | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00869 | Mercury | Mineral/ore | al-Biruni | amber | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02253 | Mercury | Mineral/ore | Picatrix | sublimated/refined minerals | Locus: Book III, ch. 1
CORR-02396 | Mercury | Mineral/ore | Picatrix | glass in part | Locus: Book II, ch. 10 | Discrepancy: D8
<a id="section-8-6-24"></a>
#### 8.6.24. Mercury - Stone/gem

CORR-00870 | Mercury | Stone/gem | al-Biruni | yellow and green stones | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00871 | Mercury | Stone/gem | al-Biruni | turquoise | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00872 | Mercury | Stone/gem | al-Biruni | coral | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00873 | Mercury | Stone/gem | al-Biruni | tree-coral | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02251 | Mercury | Stone/gem | Picatrix | shaped/engraved stones | Locus: Book III, ch. 1
CORR-02397 | Mercury | Stone/gem | Picatrix | emeralds | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02398 | Mercury | Stone/gem | Picatrix | azumbedich in part | Locus: Book II, ch. 10 | Discrepancy: D8
<a id="section-8-6-25"></a>
#### 8.6.25. Mercury - Herb/plant/crop

CORR-00937 | Mercury | Herb/plant/crop | al-Biruni | pungent/evil-smelling trees | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00938 | Mercury | Herb/plant/crop | al-Biruni | savory herbs | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00939 | Mercury | Herb/plant/crop | al-Biruni | garden produce | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00940 | Mercury | Herb/plant/crop | al-Biruni | canes | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00941 | Mercury | Herb/plant/crop | al-Biruni | water plants | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-02254 | Mercury | Herb/plant/crop | Picatrix | reed | Locus: Book III, ch. 1
CORR-02255 | Mercury | Herb/plant/crop | Picatrix | cotton tree | Locus: Book III, ch. 1
CORR-02256 | Mercury | Herb/plant/crop | Picatrix | flax | Locus: Book III, ch. 1
CORR-02257 | Mercury | Herb/plant/crop | Picatrix | pepper | Locus: Book III, ch. 1
CORR-02258 | Mercury | Herb/plant/crop | Picatrix | clove | Locus: Book III, ch. 1
CORR-02259 | Mercury | Herb/plant/crop | Picatrix | bitter plants | Locus: Book III, ch. 1
CORR-02260 | Mercury | Herb/plant/crop | Picatrix | shell-fruited plants | Locus: Book III, ch. 1
CORR-04518 | Mercury | Herb/plant/crop | Ramesey | as are beneficiall to the Muses | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04519 | Mercury | Herb/plant/crop | Ramesey | Divination | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04520 | Mercury | Herb/plant/crop | Ramesey | as Vervin | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04521 | Mercury | Herb/plant/crop | Ramesey | Hiera | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04522 | Mercury | Herb/plant/crop | Ramesey | Treacle | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04523 | Mercury | Herb/plant/crop | Ramesey | Diambra. The Walnut-tree | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04524 | Mercury | Herb/plant/crop | Ramesey | Filbert-tree | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04525 | Mercury | Herb/plant/crop | Ramesey | Hazel | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04526 | Mercury | Herb/plant/crop | Ramesey | etc. Those Birds that are Naturally witty | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04527 | Mercury | Herb/plant/crop | Ramesey | melodious | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04528 | Mercury | Herb/plant/crop | Ramesey | inconstant | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04529 | Mercury | Herb/plant/crop | Ramesey | as the Linet | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04530 | Mercury | Herb/plant/crop | Ramesey | Nightingal | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04531 | Mercury | Herb/plant/crop | Ramesey | Black-bird | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04532 | Mercury | Herb/plant/crop | Ramesey | Thrush | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04533 | Mercury | Herb/plant/crop | Ramesey | the Bird Ibis | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04534 | Mercury | Herb/plant/crop | Ramesey | the Bird Porphyrio | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04535 | Mercury | Herb/plant/crop | Ramesey | Parret | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04536 | Mercury | Herb/plant/crop | Ramesey | Swallow | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04537 | Mercury | Herb/plant/crop | Ramesey | Popinjay | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04538 | Mercury | Herb/plant/crop | Ramesey | Cockatoo | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04539 | Mercury | Herb/plant/crop | Ramesey | Crane the Jack-Daw | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04540 | Mercury | Herb/plant/crop | Ramesey | Lark | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04541 | Mercury | Herb/plant/crop | Ramesey | the Bird Calandra. Serpents | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04542 | Mercury | Herb/plant/crop | Ramesey | Adders. The Emrald | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04543 | Mercury | Herb/plant/crop | Ramesey | Agates | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04544 | Mercury | Herb/plant/crop | Ramesey | Red marble | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04545 | Mercury | Herb/plant/crop | Ramesey | Topaz | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04546 | Mercury | Herb/plant/crop | Ramesey | such as are of divers colours | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04547 | Mercury | Herb/plant/crop | Ramesey | Milstone | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04548 | Mercury | Herb/plant/crop | Ramesey | Marchasite. Quicksilver | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04549 | Mercury | Herb/plant/crop | Ramesey | Tin | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04550 | Mercury | Herb/plant/crop | Ramesey | Silver Marchasite. The Trochius | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04551 | Mercury | Herb/plant/crop | Ramesey | the Fox-fish | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04552 | Mercury | Herb/plant/crop | Ramesey | the Mullet | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04553 | Mercury | Herb/plant/crop | Ramesey | the Pourcontrell | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04554 | Mercury | Herb/plant/crop | Ramesey | the Fork-fish. Of | Locus: An Introduction to the Judgment of the Stars, ch. 6
<a id="section-8-6-26"></a>
#### 8.6.26. Mercury - Food/fruit/grain/drink

CORR-00874 | Mercury | Food/fruit/grain/drink | al-Biruni | peas | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00875 | Mercury | Food/fruit/grain/drink | al-Biruni | beans | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00876 | Mercury | Food/fruit/grain/drink | al-Biruni | caraway | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00877 | Mercury | Food/fruit/grain/drink | al-Biruni | coriander | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00977 | Mercury | Food/fruit/grain/drink | al-Biruni | foods drier than cold | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00978 | Mercury | Food/fruit/grain/drink | al-Biruni | agreeable but rarely useful foods | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00979 | Mercury | Food/fruit/grain/drink | al-Biruni | grains | Locus: Zoller sec. 4.12.6 presenting al-Biruni
<a id="section-8-6-27"></a>
#### 8.6.27. Mercury - Incense/aromatic/spice

CORR-02261 | Mercury | Incense/aromatic/spice | Picatrix | gums | Locus: Book III, ch. 1
CORR-02262 | Mercury | Incense/aromatic/spice | Picatrix | ginger | Locus: Book III, ch. 1
CORR-02263 | Mercury | Incense/aromatic/spice | Picatrix | spikenard | Locus: Book III, ch. 1
CORR-02264 | Mercury | Incense/aromatic/spice | Picatrix | mind-restoring medicinal fragrances | Locus: Book III, ch. 1
CORR-02361 | Mercury | Incense/aromatic/spice | Picatrix | narcissus | Locus: Book III, ch. 3
CORR-02362 | Mercury | Incense/aromatic/spice | Picatrix | violets | Locus: Book III, ch. 3
CORR-02363 | Mercury | Incense/aromatic/spice | Picatrix | myrtle; composite suffumigation | Locus: Book III, ch. 3
<a id="section-8-6-28"></a>
#### 8.6.28. Mercury - Animal/quadruped

CORR-01028 | Mercury | Animal/quadruped | al-Biruni | ass | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01029 | Mercury | Animal/quadruped | al-Biruni | camel | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01030 | Mercury | Animal/quadruped | al-Biruni | domestic dog | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01031 | Mercury | Animal/quadruped | al-Biruni | fox | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01032 | Mercury | Animal/quadruped | al-Biruni | hare | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01033 | Mercury | Animal/quadruped | al-Biruni | jackal | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01034 | Mercury | Animal/quadruped | al-Biruni | ermine | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01035 | Mercury | Animal/quadruped | al-Biruni | nocturnal small animals | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01036 | Mercury | Animal/quadruped | al-Biruni | small aquatic animals | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01037 | Mercury | Animal/quadruped | al-Biruni | small terrestrial animals | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-02265 | Mercury | Animal/quadruped | Picatrix | human beings | Locus: Book III, ch. 1
CORR-02266 | Mercury | Animal/quadruped | Picatrix | small camels | Locus: Book III, ch. 1
CORR-02267 | Mercury | Animal/quadruped | Picatrix | wild asses | Locus: Book III, ch. 1
CORR-02268 | Mercury | Animal/quadruped | Picatrix | ruminants | Locus: Book III, ch. 1
CORR-02269 | Mercury | Animal/quadruped | Picatrix | monkeys | Locus: Book III, ch. 1
CORR-02270 | Mercury | Animal/quadruped | Picatrix | wolves | Locus: Book III, ch. 1
CORR-02271 | Mercury | Animal/quadruped | Picatrix | swift/deceptive-feeding animals | Locus: Book III, ch. 1
CORR-03763 | Mercury | Animal/quadruped | Lilly | The Hyaena | Locus: Book I, ch. 13
CORR-03764 | Mercury | Animal/quadruped | Lilly | Ape | Locus: Book I, ch. 13
CORR-03765 | Mercury | Animal/quadruped | Lilly | Fox | Locus: Book I, ch. 13
CORR-03766 | Mercury | Animal/quadruped | Lilly | Squirrel | Locus: Book I, ch. 13
CORR-03767 | Mercury | Animal/quadruped | Lilly | Weasel | Locus: Book I, ch. 13
CORR-03768 | Mercury | Animal/quadruped | Lilly | the Spider | Locus: Book I, ch. 13
CORR-03769 | Mercury | Animal/quadruped | Lilly | the Grayhound | Locus: Book I, ch. 13
CORR-03770 | Mercury | Animal/quadruped | Lilly | the Hermophradite | Locus: Book I, ch. 13
CORR-03771 | Mercury | Animal/quadruped | Lilly | being partaker of both sexes | Locus: Book I, ch. 13
CORR-03772 | Mercury | Animal/quadruped | Lilly | all cunning creatures. Birds The Lynnet | Locus: Book I, ch. 13
CORR-03773 | Mercury | Animal/quadruped | Lilly | the Parrot | Locus: Book I, ch. 13
CORR-03774 | Mercury | Animal/quadruped | Lilly | the Popinian | Locus: Book I, ch. 13
CORR-03775 | Mercury | Animal/quadruped | Lilly | the Swallow | Locus: Book I, ch. 13
CORR-03776 | Mercury | Animal/quadruped | Lilly | the Pye | Locus: Book I, ch. 13
CORR-03777 | Mercury | Animal/quadruped | Lilly | the Beetle | Locus: Book I, ch. 13
CORR-03778 | Mercury | Animal/quadruped | Lilly | Pifinires | Locus: Book I, ch. 13
CORR-03779 | Mercury | Animal/quadruped | Lilly | Locusts | Locus: Book I, ch. 13
CORR-03780 | Mercury | Animal/quadruped | Lilly | Bees | Locus: Book I, ch. 13
CORR-03781 | Mercury | Animal/quadruped | Lilly | Serpent | Locus: Book I, ch. 13
CORR-03782 | Mercury | Animal/quadruped | Lilly | the Crane | Locus: Book I, ch. 13
CORR-04555 | Mercury | Animal/quadruped | Ramesey | the Dog | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04556 | Mercury | Animal/quadruped | Ramesey | such as are of quick sense | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04557 | Mercury | Animal/quadruped | Ramesey | ingenious | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04558 | Mercury | Animal/quadruped | Ramesey | inconstant | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04559 | Mercury | Animal/quadruped | Ramesey | swift | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04560 | Mercury | Animal/quadruped | Ramesey | such as are easily acquainted with man | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04561 | Mercury | Animal/quadruped | Ramesey | Apes | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04562 | Mercury | Animal/quadruped | Ramesey | Foxes | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04563 | Mercury | Animal/quadruped | Ramesey | Weesles | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04564 | Mercury | Animal/quadruped | Ramesey | the Hart | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04565 | Mercury | Animal/quadruped | Ramesey | Mule | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04566 | Mercury | Animal/quadruped | Ramesey | the Hare | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04567 | Mercury | Animal/quadruped | Ramesey | Civet-cat | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04568 | Mercury | Animal/quadruped | Ramesey | Squirrel | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04569 | Mercury | Animal/quadruped | Ramesey | Spider | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04570 | Mercury | Animal/quadruped | Ramesey | Pismire | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04571 | Mercury | Animal/quadruped | Ramesey | the Hyaena | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04572 | Mercury | Animal/quadruped | Ramesey | etc. He must principally be observed | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04573 | Mercury | Animal/quadruped | Ramesey | the sign he is in | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04574 | Mercury | Animal/quadruped | Ramesey | season of the year | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04575 | Mercury | Animal/quadruped | Ramesey | but usually he causes rain | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04576 | Mercury | Animal/quadruped | Ramesey | hail-storms | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04577 | Mercury | Animal/quadruped | Ramesey | sometimes thunder | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04578 | Mercury | Animal/quadruped | Ramesey | lightning | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04579 | Mercury | Animal/quadruped | Ramesey | according to the nature of the Planets in configuration with him | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04580 | Mercury | Animal/quadruped | Ramesey | of the which more hereafter. He delighteth in the Northern Quarter of Heaven | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04581 | Mercury | Animal/quadruped | Ramesey | yet commonly he causeth such winds as are signified by the Planet to which he applies. Schools | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04582 | Mercury | Animal/quadruped | Ramesey | Common-hals | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04583 | Mercury | Animal/quadruped | Ramesey | Tennis-Courts | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04584 | Mercury | Animal/quadruped | Ramesey | Fairs | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04585 | Mercury | Animal/quadruped | Ramesey | Ordinaries | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04586 | Mercury | Animal/quadruped | Ramesey | Markets | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04587 | Mercury | Animal/quadruped | Ramesey | Bowling-Allies | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04588 | Mercury | Animal/quadruped | Ramesey | Tradesmens-shops | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04589 | Mercury | Animal/quadruped | Ramesey | in a gentlemans-house | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04590 | Mercury | Animal/quadruped | Ramesey | his Hall | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04591 | Mercury | Animal/quadruped | Ramesey | etc. Studies | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04592 | Mercury | Animal/quadruped | Ramesey | Libraries. Of the Celestial signs | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04593 | Mercury | Animal/quadruped | Ramesey | he hath for his houses which he ruleth | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04594 | Mercury | Animal/quadruped | Ramesey | Gemini | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04595 | Mercury | Animal/quadruped | Ramesey | Virgo. He ruleth the Aery Triplicity by night | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04596 | Mercury | Animal/quadruped | Ramesey | viz. Gemini | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04597 | Mercury | Animal/quadruped | Ramesey | Libra | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04598 | Mercury | Animal/quadruped | Ramesey | Aquarius. He is exalted in Virgo the 15. Degree. He suffreth Detriment in Sagittary | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04599 | Mercury | Animal/quadruped | Ramesey | Pisces. His Fall is in the 15. Deg. Of Pisces. From 7. To 14. Raphael. His Enemies are Mars | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04600 | Mercury | Animal/quadruped | Ramesey | Sol | Locus: An Introduction to the Judgment of the Stars, ch. 6
CORR-04601 | Mercury | Animal/quadruped | Ramesey | Luna. His | Locus: An Introduction to the Judgment of the Stars, ch. 6
<a id="section-8-6-29"></a>
#### 8.6.29. Mercury - Bird

CORR-01127 | Mercury | Bird | al-Biruni | pigeon | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01128 | Mercury | Bird | al-Biruni | starling | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01129 | Mercury | Bird | al-Biruni | crickets | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01130 | Mercury | Bird | al-Biruni | falcon | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01131 | Mercury | Bird | al-Biruni | aquatic birds | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01132 | Mercury | Bird | al-Biruni | nightingale | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-02272 | Mercury | Bird | Picatrix | nimble/intelligent-appearing birds | Locus: Book III, ch. 1
CORR-02273 | Mercury | Bird | Picatrix | beautiful-voiced birds | Locus: Book III, ch. 1
CORR-03785 | Mercury | Bird | Lilly | The Lynnet | Locus: Book I, ch. 13
CORR-03786 | Mercury | Bird | Lilly | the Parrot | Locus: Book I, ch. 13
CORR-03787 | Mercury | Bird | Lilly | the Popinian | Locus: Book I, ch. 13
CORR-03788 | Mercury | Bird | Lilly | the Swallow | Locus: Book I, ch. 13
CORR-03789 | Mercury | Bird | Lilly | the Pye | Locus: Book I, ch. 13
CORR-03790 | Mercury | Bird | Lilly | the Beetle | Locus: Book I, ch. 13
CORR-03791 | Mercury | Bird | Lilly | Pifinires | Locus: Book I, ch. 13
CORR-03792 | Mercury | Bird | Lilly | Locusts | Locus: Book I, ch. 13
CORR-03793 | Mercury | Bird | Lilly | Bees | Locus: Book I, ch. 13
CORR-03794 | Mercury | Bird | Lilly | Serpent | Locus: Book I, ch. 13
CORR-03795 | Mercury | Bird | Lilly | the Crane. Fishes The Forke-fish | Locus: Book I, ch. 13
CORR-03796 | Mercury | Bird | Lilly | Mullet. #### | Locus: Book I, ch. 13
<a id="section-8-6-30"></a>
#### 8.6.30. Mercury - Fish/aquatic

CORR-03783 | Mercury | Fish/aquatic | Lilly | The Forke-fish | Locus: Book I, ch. 13
CORR-03784 | Mercury | Fish/aquatic | Lilly | Mullet. #### | Locus: Book I, ch. 13
<a id="section-8-6-31"></a>
#### 8.6.31. Mercury - Reptile/insect/vermin

CORR-02274 | Mercury | Reptile/insect/vermin | Picatrix | ants | Locus: Book III, ch. 1
CORR-02275 | Mercury | Reptile/insect/vermin | Picatrix | easily moving insects | Locus: Book III, ch. 1
<a id="section-8-6-32"></a>
#### 8.6.32. Mercury - Place/building/terrain

CORR-00707 | Mercury | Place/building/terrain | al-Biruni | sandy soil | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00779 | Mercury | Place/building/terrain | al-Biruni | bazaars | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00780 | Mercury | Place/building/terrain | al-Biruni | divans | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00781 | Mercury | Place/building/terrain | al-Biruni | mosques | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00782 | Mercury | Place/building/terrain | al-Biruni | painters' houses | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00783 | Mercury | Place/building/terrain | al-Biruni | bleachers' houses | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00784 | Mercury | Place/building/terrain | al-Biruni | orchards | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00785 | Mercury | Place/building/terrain | al-Biruni | irrigation channels | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00786 | Mercury | Place/building/terrain | al-Biruni | springs | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-02245 | Mercury | Place/building/terrain | Picatrix | preaching houses | Locus: Book III, ch. 1
CORR-02246 | Mercury | Place/building/terrain | Picatrix | craft workshops | Locus: Book III, ch. 1
CORR-02247 | Mercury | Place/building/terrain | Picatrix | springs | Locus: Book III, ch. 1
CORR-02248 | Mercury | Place/building/terrain | Picatrix | rivers | Locus: Book III, ch. 1
CORR-02249 | Mercury | Place/building/terrain | Picatrix | lakes | Locus: Book III, ch. 1
CORR-02250 | Mercury | Place/building/terrain | Picatrix | wells | Locus: Book III, ch. 1
CORR-03749 | Mercury | Place/building/terrain | Lilly | Tradesmens-shops | Locus: Book I, ch. 13 - Places
CORR-03750 | Mercury | Place/building/terrain | Lilly | Markets | Locus: Book I, ch. 13 - Places
CORR-03751 | Mercury | Place/building/terrain | Lilly | Fayres | Locus: Book I, ch. 13 - Places
CORR-03752 | Mercury | Place/building/terrain | Lilly | Schooles | Locus: Book I, ch. 13 - Places
CORR-03753 | Mercury | Place/building/terrain | Lilly | common-Hals | Locus: Book I, ch. 13 - Places
CORR-03754 | Mercury | Place/building/terrain | Lilly | Bowling-Allyes | Locus: Book I, ch. 13 - Places
CORR-03755 | Mercury | Place/building/terrain | Lilly | Ordinaries | Locus: Book I, ch. 13 - Places
CORR-03756 | Mercury | Place/building/terrain | Lilly | Tennis-Courts | Locus: Book I, ch. 13 - Places
CORR-03757 | Mercury | Place/building/terrain | Lilly | Minerals Quicksilver. stones The Milestone | Locus: Book I, ch. 13 - Places
CORR-03758 | Mercury | Place/building/terrain | Lilly | Marchasite or fire-stone | Locus: Book I, ch. 13 - Places
CORR-03759 | Mercury | Place/building/terrain | Lilly | the Achates | Locus: Book I, ch. 13 - Places
CORR-03760 | Mercury | Place/building/terrain | Lilly | Topaz | Locus: Book I, ch. 13 - Places
CORR-03761 | Mercury | Place/building/terrain | Lilly | Vitriol | Locus: Book I, ch. 13 - Places
CORR-03762 | Mercury | Place/building/terrain | Lilly | all stones of divers colours | Locus: Book I, ch. 13 - Places
CORR-03797 | Mercury | Place/building/terrain | Lilly | Tradesmens-shops | Locus: Book I, ch. 13
CORR-03798 | Mercury | Place/building/terrain | Lilly | Markets | Locus: Book I, ch. 13
CORR-03799 | Mercury | Place/building/terrain | Lilly | Fayres | Locus: Book I, ch. 13
CORR-03800 | Mercury | Place/building/terrain | Lilly | Schooles | Locus: Book I, ch. 13
CORR-03801 | Mercury | Place/building/terrain | Lilly | common-Hals | Locus: Book I, ch. 13
CORR-03802 | Mercury | Place/building/terrain | Lilly | Bowling-Allyes | Locus: Book I, ch. 13
CORR-03803 | Mercury | Place/building/terrain | Lilly | Ordinaries | Locus: Book I, ch. 13
CORR-03804 | Mercury | Place/building/terrain | Lilly | Tennis-Courts | Locus: Book I, ch. 13
<a id="section-8-6-33"></a>
#### 8.6.33. Mercury - Country/region/climate

CORR-00706 | Mercury | Country/region/climate | al-Biruni | sixth climate | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00787 | Mercury | Country/region/climate | al-Biruni | Mecca | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00788 | Mercury | Country/region/climate | al-Biruni | Medina | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00789 | Mercury | Country/region/climate | al-Biruni | Iraq | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00790 | Mercury | Country/region/climate | al-Biruni | Dailam | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00791 | Mercury | Country/region/climate | al-Biruni | Gilan | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00792 | Mercury | Country/region/climate | al-Biruni | Tabaristan | Locus: Zoller sec. 4.12.3 presenting al-Biruni
<a id="section-8-6-34"></a>
#### 8.6.34. Mercury - Weather/wind

CORR-00492 | Mercury | Weather/wind | Ptolemy | irregular changeable winds | Locus: Book II, ch. 8
CORR-00493 | Mercury | Weather/wind | Ptolemy | storms | Locus: Book II, ch. 8
CORR-00494 | Mercury | Weather/wind | Ptolemy | thunder | Locus: Book II, ch. 8
CORR-00495 | Mercury | Weather/wind | Ptolemy | hurricanes | Locus: Book II, ch. 8
CORR-00496 | Mercury | Weather/wind | Ptolemy | earthquakes | Locus: Book II, ch. 8
CORR-00497 | Mercury | Weather/wind | Ptolemy | lightning | Locus: Book II, ch. 8
CORR-00498 | Mercury | Weather/wind | Ptolemy | variable waters | Locus: Book II, ch. 8
<a id="section-8-6-35"></a>
#### 8.6.35. Mercury - Day/hour/time

CORR-00704 | Mercury | Day/hour/time | al-Biruni | Wednesday | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00705 | Mercury | Day/hour/time | al-Biruni | Sunday night | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-04108 | Mercury | Day/hour/time | Lilly | Wednesday | Locus: Book I, planetary chapter for Mercury
CORR-04175 | Mercury | Day/hour/time | Ramesey | Wednesday | Locus: Introduction to Judgment, planetary chapter for Mercury
<a id="section-8-6-36"></a>
#### 8.6.36. Mercury - Friends/enemies

CORR-04176 | Mercury | Friends/enemies | Ramesey | friends: Jupiter, Venus, Saturn | Locus: Introduction to Judgment, planetary chapter for Mercury
CORR-04177 | Mercury | Friends/enemies | Ramesey | enemies: Mars, Sun, Moon | Locus: Introduction to Judgment, planetary chapter for Mercury
<a id="section-8-6-37"></a>
#### 8.6.37. Mercury - Orb/timing/lifespan

CORR-02639 | Mercury | Orb/timing/lifespan | Bonatti | orb: 7 degrees | Locus: Zoller sec. 4.12.23
CORR-04602 | Mercury | Orb/timing/lifespan | Ramesey | orb: seven degrees before and after any Aspect | Locus: An Introduction to the Judgment of the Stars, ch. 6
<a id="section-8-7"></a>
### 8.7. Moon

Correspondences for Moon. Related evidence: [recurrence](#section-7-7); [missing-evidence matrix](#section-9-7); [discrepancies](#section-6).

<a id="section-8-7-1"></a>
#### 8.7.1. Moon - Fundamental nature/quality

CORR-00346 | Moon | Fundamental nature/quality | Ptolemy | chiefly moist | Locus: Book I, ch. 4, Of the Power of the Planets
CORR-00347 | Moon | Fundamental nature/quality | Ptolemy | moderately heating through reflected solar light | Locus: Book I, ch. 4, Of the Power of the Planets
CORR-00397 | Moon | Fundamental nature/quality | Ptolemy | new Moon to first quarter: especially moist | Locus: Book I, ch. 8
CORR-00398 | Moon | Fundamental nature/quality | Ptolemy | first quarter to full: especially warm | Locus: Book I, ch. 8
CORR-00399 | Moon | Fundamental nature/quality | Ptolemy | full to last quarter: especially dry | Locus: Book I, ch. 8
CORR-00400 | Moon | Fundamental nature/quality | Ptolemy | last quarter to occultation: especially cold | Locus: Book I, ch. 8
CORR-00631 | Moon | Fundamental nature/quality | al-Biruni | cold | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00632 | Moon | Fundamental nature/quality | al-Biruni | moist | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00633 | Moon | Fundamental nature/quality | al-Biruni | changeable/moderate | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-01913 | Moon | Fundamental nature/quality | Abu Ma'shar | cold | Locus: Great Introduction VII.9.1582-1602
CORR-01914 | Moon | Fundamental nature/quality | Abu Ma'shar | moist | Locus: Great Introduction VII.9.1582-1602
CORR-01915 | Moon | Fundamental nature/quality | Abu Ma'shar | phlegmatic | Locus: Great Introduction VII.9.1582-1602
CORR-01916 | Moon | Fundamental nature/quality | Abu Ma'shar | accidentally heated by the Sun | Locus: Great Introduction VII.9.1582-1602
CORR-02643 | Moon | Fundamental nature/quality | Bonatti | cold | Locus: Zoller sec. 4.12.25
CORR-02644 | Moon | Fundamental nature/quality | Bonatti | wet | Locus: Zoller sec. 4.12.25
CORR-04109 | Moon | Fundamental nature/quality | Lilly | cold | Locus: Book I, planetary chapter for Moon
CORR-04110 | Moon | Fundamental nature/quality | Lilly | moist | Locus: Book I, planetary chapter for Moon
CORR-04111 | Moon | Fundamental nature/quality | Lilly | phlegmatic | Locus: Book I, planetary chapter for Moon
CORR-04178 | Moon | Fundamental nature/quality | Ramesey | cold | Locus: Introduction to Judgment, planetary chapter for Moon
CORR-04179 | Moon | Fundamental nature/quality | Ramesey | moist | Locus: Introduction to Judgment, planetary chapter for Moon
CORR-04180 | Moon | Fundamental nature/quality | Ramesey | feminine | Locus: Introduction to Judgment, planetary chapter for Moon
CORR-04181 | Moon | Fundamental nature/quality | Ramesey | nocturnal | Locus: Introduction to Judgment, planetary chapter for Moon
<a id="section-8-7-2"></a>
#### 8.7.2. Moon - Benefic/malefic status

CORR-00359 | Moon | Benefic/malefic status | Ptolemy | benefic | Locus: Book I, ch. 5
CORR-00634 | Moon | Benefic/malefic status | al-Biruni | benefic and malefic / variable | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02640 | Moon | Benefic/malefic status | Bonatti | benefic in the presented medieval classification | Locus: Zoller sec. 4.12.25
<a id="section-8-7-3"></a>
#### 8.7.3. Moon - Gender/sex

CORR-00368 | Moon | Gender/sex | Ptolemy | feminine | Locus: Book I, ch. 6
CORR-00385 | Moon | Gender/sex | Ptolemy | eastern-quadrant placement masculinizes | Locus: Book I, ch. 6
CORR-00386 | Moon | Gender/sex | Ptolemy | western-quadrant placement feminizes | Locus: Book I, ch. 6
CORR-00635 | Moon | Gender/sex | al-Biruni | feminine | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02641 | Moon | Gender/sex | Bonatti | feminine | Locus: Zoller sec. 4.12.25
CORR-04112 | Moon | Gender/sex | Lilly | feminine | Locus: Book I, planetary chapter for Moon
<a id="section-8-7-4"></a>
#### 8.7.4. Moon - Sect/day-night

CORR-00064 | Moon | Sect/day-night | Valens | night sect | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00390 | Moon | Sect/day-night | Ptolemy | nocturnal | Locus: Book I, ch. 7
CORR-00636 | Moon | Sect/day-night | al-Biruni | nocturnal | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02642 | Moon | Sect/day-night | Bonatti | nocturnal | Locus: Zoller sec. 4.12.25
CORR-04113 | Moon | Sect/day-night | Lilly | nocturnal | Locus: Book I, planetary chapter for Moon
<a id="section-8-7-5"></a>
#### 8.7.5. Moon - Element/humor/temperament

CORR-01143 | Moon | Element/humor/temperament | al-Biruni | phlegm | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-02645 | Moon | Element/humor/temperament | Bonatti | phlegmatic | Locus: Zoller sec. 4.12.25
<a id="section-8-7-6"></a>
#### 8.7.6. Moon - Properties/form

CORR-00708 | Moon | Properties/form | al-Biruni | thickest | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00709 | Moon | Properties/form | al-Biruni | densest | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00710 | Moon | Properties/form | al-Biruni | moistest | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00711 | Moon | Properties/form | al-Biruni | lightest | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00712 | Moon | Properties/form | al-Biruni | density | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00713 | Moon | Properties/form | al-Biruni | moisture | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00714 | Moon | Properties/form | al-Biruni | opacity | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00715 | Moon | Properties/form | al-Biruni | lightness | Locus: Zoller sec. 4.12.2 presenting al-Biruni
<a id="section-8-7-7"></a>
#### 8.7.7. Moon - General significations/actions/events

CORR-00031 | Moon | General significations/actions/events | Valens | life | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00032 | Moon | General significations/actions/events | Valens | physical body | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00033 | Moon | General significations/actions/events | Valens | conception | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00034 | Moon | General significations/actions/events | Valens | beauty | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00035 | Moon | General significations/actions/events | Valens | appearance | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00036 | Moon | General significations/actions/events | Valens | sight | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00037 | Moon | General significations/actions/events | Valens | legitimate marriage | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00038 | Moon | General significations/actions/events | Valens | nurture | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00039 | Moon | General significations/actions/events | Valens | housekeeping | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00040 | Moon | General significations/actions/events | Valens | possessions | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00041 | Moon | General significations/actions/events | Valens | fortune | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00042 | Moon | General significations/actions/events | Valens | city | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00043 | Moon | General significations/actions/events | Valens | public assembly | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00044 | Moon | General significations/actions/events | Valens | gains | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00045 | Moon | General significations/actions/events | Valens | expenses | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00046 | Moon | General significations/actions/events | Valens | household | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00047 | Moon | General significations/actions/events | Valens | voyages | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00048 | Moon | General significations/actions/events | Valens | travel | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00049 | Moon | General significations/actions/events | Valens | wanderings | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00985 | Moon | General significations/actions/events | al-Biruni | natural power | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-01538 | Moon | General significations/actions/events | al-Biruni | lying | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01539 | Moon | General significations/actions/events | al-Biruni | calumny | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01540 | Moon | General significations/actions/events | al-Biruni | anxiety about health/comfort | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01541 | Moon | General significations/actions/events | al-Biruni | generosity in distributing food | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01542 | Moon | General significations/actions/events | al-Biruni | uxoriousness | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01543 | Moon | General significations/actions/events | al-Biruni | levity | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01544 | Moon | General significations/actions/events | al-Biruni | good spirits | Locus: Zoller sec. 4.12.13 presenting al-Biruni
CORR-01917 | Moon | General significations/actions/events | Abu Ma'shar | joy | Locus: Great Introduction VII.9.1582-1602
CORR-01918 | Moon | General significations/actions/events | Abu Ma'shar | beauty | Locus: Great Introduction VII.9.1582-1602
CORR-01919 | Moon | General significations/actions/events | Abu Ma'shar | praise | Locus: Great Introduction VII.9.1582-1602
CORR-01920 | Moon | General significations/actions/events | Abu Ma'shar | beginnings | Locus: Great Introduction VII.9.1582-1602
CORR-01921 | Moon | General significations/actions/events | Abu Ma'shar | riches | Locus: Great Introduction VII.9.1582-1602
CORR-01922 | Moon | General significations/actions/events | Abu Ma'shar | livelihood | Locus: Great Introduction VII.9.1582-1602
CORR-01923 | Moon | General significations/actions/events | Abu Ma'shar | miracles | Locus: Great Introduction VII.9.1582-1602
CORR-01924 | Moon | General significations/actions/events | Abu Ma'shar | sorcery | Locus: Great Introduction VII.9.1582-1602
CORR-01925 | Moon | General significations/actions/events | Abu Ma'shar | engineering | Locus: Great Introduction VII.9.1582-1602
CORR-01926 | Moon | General significations/actions/events | Abu Ma'shar | lands | Locus: Great Introduction VII.9.1582-1602
CORR-01927 | Moon | General significations/actions/events | Abu Ma'shar | waters | Locus: Great Introduction VII.9.1582-1602
CORR-01928 | Moon | General significations/actions/events | Abu Ma'shar | accounting | Locus: Great Introduction VII.9.1582-1602
CORR-01929 | Moon | General significations/actions/events | Abu Ma'shar | surveying | Locus: Great Introduction VII.9.1582-1602
CORR-01930 | Moon | General significations/actions/events | Abu Ma'shar | marriage | Locus: Great Introduction VII.9.1582-1602
CORR-01931 | Moon | General significations/actions/events | Abu Ma'shar | pregnancy | Locus: Great Introduction VII.9.1582-1602
CORR-01932 | Moon | General significations/actions/events | Abu Ma'shar | nourishment | Locus: Great Introduction VII.9.1582-1602
CORR-01933 | Moon | General significations/actions/events | Abu Ma'shar | messages | Locus: Great Introduction VII.9.1582-1602
CORR-01934 | Moon | General significations/actions/events | Abu Ma'shar | post | Locus: Great Introduction VII.9.1582-1602
CORR-01935 | Moon | General significations/actions/events | Abu Ma'shar | reports | Locus: Great Introduction VII.9.1582-1602
CORR-01936 | Moon | General significations/actions/events | Abu Ma'shar | fugitives | Locus: Great Introduction VII.9.1582-1602
CORR-01937 | Moon | General significations/actions/events | Abu Ma'shar | lies | Locus: Great Introduction VII.9.1582-1602
CORR-01938 | Moon | General significations/actions/events | Abu Ma'shar | accusations | Locus: Great Introduction VII.9.1582-1602
CORR-01939 | Moon | General significations/actions/events | Abu Ma'shar | body care | Locus: Great Introduction VII.9.1582-1602
CORR-01940 | Moon | General significations/actions/events | Abu Ma'shar | haircut | Locus: Great Introduction VII.9.1582-1602
CORR-01941 | Moon | General significations/actions/events | Abu Ma'shar | abundance of food | Locus: Great Introduction VII.9.1582-1602
CORR-02278 | Moon | General significations/actions/events | Picatrix | receives planetary powers and pours them into the world | Locus: Book III, ch. 1
CORR-02279 | Moon | General significations/actions/events | Picatrix | natural power | Locus: Book III, ch. 1
CORR-02280 | Moon | General significations/actions/events | Picatrix | geometry | Locus: Book III, ch. 1
CORR-02281 | Moon | General significations/actions/events | Picatrix | arithmetic | Locus: Book III, ch. 1
CORR-02282 | Moon | General significations/actions/events | Picatrix | waters | Locus: Book III, ch. 1
CORR-02283 | Moon | General significations/actions/events | Picatrix | weights/measures | Locus: Book III, ch. 1
CORR-02284 | Moon | General significations/actions/events | Picatrix | noble sciences | Locus: Book III, ch. 1
CORR-02285 | Moon | General significations/actions/events | Picatrix | magic | Locus: Book III, ch. 1
CORR-02286 | Moon | General significations/actions/events | Picatrix | physiology | Locus: Book III, ch. 1
CORR-02287 | Moon | General significations/actions/events | Picatrix | ancient things | Locus: Book III, ch. 1
<a id="section-8-7-8"></a>
#### 8.7.8. Moon - Manners/character

CORR-01384 | Moon | Manners/character | al-Biruni | simple | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01385 | Moon | Manners/character | al-Biruni | adaptable | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01386 | Moon | Manners/character | al-Biruni | king among kings | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01387 | Moon | Manners/character | al-Biruni | servant among servants | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01388 | Moon | Manners/character | al-Biruni | good-hearted | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01389 | Moon | Manners/character | al-Biruni | forgetful | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01390 | Moon | Manners/character | al-Biruni | loquacious | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01391 | Moon | Manners/character | al-Biruni | timid | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01392 | Moon | Manners/character | al-Biruni | reveals secrets | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01393 | Moon | Manners/character | al-Biruni | loves elegance | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01394 | Moon | Manners/character | al-Biruni | respected | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01395 | Moon | Manners/character | al-Biruni | cheerful | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01396 | Moon | Manners/character | al-Biruni | loves women | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01397 | Moon | Manners/character | al-Biruni | over-anxious | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01398 | Moon | Manners/character | al-Biruni | not intellectually strong | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01399 | Moon | Manners/character | al-Biruni | much thought | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-01400 | Moon | Manners/character | al-Biruni | much talk | Locus: Zoller sec. 4.12.11 presenting al-Biruni
CORR-02662 | Moon | Manners/character | Bonatti | with Saturn: hatred/envy | Locus: Zoller sec. 4.12.25-26
CORR-02663 | Moon | Manners/character | Bonatti | with Jupiter: caution/honesty/benignity/peace | Locus: Zoller sec. 4.12.25-26
CORR-02664 | Moon | Manners/character | Bonatti | with Mars: malice/whispering unless mitigated by reception | Locus: Zoller sec. 4.12.25-26
CORR-02665 | Moon | Manners/character | Bonatti | with Sun: royal/noble business | Locus: Zoller sec. 4.12.25-26
CORR-02666 | Moon | Manners/character | Bonatti | with Venus: politeness/sweetness/good behavior | Locus: Zoller sec. 4.12.25-26
CORR-02667 | Moon | Manners/character | Bonatti | with Mercury: rhetoric/writing | Locus: Zoller sec. 4.12.25-26
CORR-02668 | Moon | Manners/character | Bonatti | imagination | Locus: Zoller sec. 4.12.25-26
CORR-02669 | Moon | Manners/character | Bonatti | changeability/sentiment | Locus: Zoller sec. 4.12.25-26
CORR-03806 | Moon | Manners/character | Lilly | or Actions when well placed or dignified She signifies one of composed | Locus: Book I, ch. 14 - Manners
CORR-03807 | Moon | Manners/character | Lilly | a soft | Locus: Book I, ch. 14 - Manners
CORR-03808 | Moon | Manners/character | Lilly | tender creature | Locus: Book I, ch. 14 - Manners
CORR-03809 | Moon | Manners/character | Lilly | a Lover of all honest | Locus: Book I, ch. 14 - Manners
CORR-03810 | Moon | Manners/character | Lilly | ingenuous Sciences | Locus: Book I, ch. 14 - Manners
CORR-03811 | Moon | Manners/character | Lilly | a Searcher of | Locus: Book I, ch. 14 - Manners
CORR-03812 | Moon | Manners/character | Lilly | Delighter in Novelties | Locus: Book I, ch. 14 - Manners
CORR-03813 | Moon | Manners/character | Lilly | naturally propense to frit | Locus: Book I, ch. 14 - Manners
CORR-03814 | Moon | Manners/character | Lilly | shift his habitation | Locus: Book I, ch. 14 - Manners
CORR-03815 | Moon | Manners/character | Lilly | unstedfast | Locus: Book I, ch. 14 - Manners
CORR-03816 | Moon | Manners/character | Lilly | wholly caring for the present Times | Locus: Book I, ch. 14 - Manners
CORR-03817 | Moon | Manners/character | Lilly | Timorous | Locus: Book I, ch. 14 - Manners
CORR-03818 | Moon | Manners/character | Lilly | Prodigal | Locus: Book I, ch. 14 - Manners
CORR-03819 | Moon | Manners/character | Lilly | easily Frighted | Locus: Book I, ch. 14 - Manners
CORR-03820 | Moon | Manners/character | Lilly | however loving Peace | Locus: Book I, ch. 14 - Manners
CORR-03821 | Moon | Manners/character | Lilly | to live free from the cares of this Life | Locus: Book I, ch. 14 - Manners
CORR-03822 | Moon | Manners/character | Lilly | if a Mechannick | Locus: Book I, ch. 14 - Manners
CORR-03823 | Moon | Manners/character | Lilly | the man learnes many Occupations | Locus: Book I, ch. 14 - Manners
CORR-03824 | Moon | Manners/character | Lilly | frequently will be tampering with many ways to trade in | Locus: Book I, ch. 14 - Manners
CORR-03825 | Moon | Manners/character | Lilly | A mere Vagabond | Locus: Book I, ch. 14 - When ill
CORR-03826 | Moon | Manners/character | Lilly | idle Person | Locus: Book I, ch. 14 - When ill
CORR-03827 | Moon | Manners/character | Lilly | hating Labour | Locus: Book I, ch. 14 - When ill
CORR-03828 | Moon | Manners/character | Lilly | a Drunkard | Locus: Book I, ch. 14 - When ill
CORR-03829 | Moon | Manners/character | Lilly | a Sot | Locus: Book I, ch. 14 - When ill
CORR-03830 | Moon | Manners/character | Lilly | one of no Spirit or Forecast | Locus: Book I, ch. 14 - When ill
CORR-03831 | Moon | Manners/character | Lilly | delighting to live beggarly | Locus: Book I, ch. 14 - When ill
CORR-03832 | Moon | Manners/character | Lilly | carefly | Locus: Book I, ch. 14 - When ill
CORR-03833 | Moon | Manners/character | Lilly | one content in no condition of Life | Locus: Book I, ch. 14 - When ill
CORR-03834 | Moon | Manners/character | Lilly | either good or ill | Locus: Book I, ch. 14 - When ill
<a id="section-8-7-9"></a>
#### 8.7.9. Moon - People/social classes

CORR-01458 | Moon | People/social classes | al-Biruni | kings | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01459 | Moon | People/social classes | al-Biruni | nobles | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01460 | Moon | People/social classes | al-Biruni | noble matrons | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01461 | Moon | People/social classes | al-Biruni | celebrated people | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01462 | Moon | People/social classes | al-Biruni | wealthy citizens | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-01946 | Moon | People/social classes | Abu Ma'shar | noble women | Locus: Great Introduction VII.9.1582-1602
CORR-01947 | Moon | People/social classes | Abu Ma'shar | messengers | Locus: Great Introduction VII.9.1582-1602
CORR-01948 | Moon | People/social classes | Abu Ma'shar | engineers | Locus: Great Introduction VII.9.1582-1602
CORR-01949 | Moon | People/social classes | Abu Ma'shar | surveyors | Locus: Great Introduction VII.9.1582-1602
CORR-01950 | Moon | People/social classes | Abu Ma'shar | accountants | Locus: Great Introduction VII.9.1582-1602
<a id="section-8-7-10"></a>
#### 8.7.10. Moon - Family/relations

CORR-00050 | Moon | Family/relations | Valens | mother | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00051 | Moon | Family/relations | Valens | older brother | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00052 | Moon | Family/relations | Valens | queen | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00053 | Moon | Family/relations | Valens | mistress of the house | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-01280 | Moon | Family/relations | al-Biruni | mothers | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01281 | Moon | Family/relations | al-Biruni | maternal aunts | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01282 | Moon | Family/relations | al-Biruni | elder sisters | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01283 | Moon | Family/relations | al-Biruni | nurses | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01942 | Moon | Family/relations | Abu Ma'shar | mothers | Locus: Great Introduction VII.9.1582-1602
CORR-01943 | Moon | Family/relations | Abu Ma'shar | maternal aunts | Locus: Great Introduction VII.9.1582-1602
CORR-01944 | Moon | Family/relations | Abu Ma'shar | older sisters | Locus: Great Introduction VII.9.1582-1602
CORR-01945 | Moon | Family/relations | Abu Ma'shar | nurses/midwives | Locus: Great Introduction VII.9.1582-1602
CORR-02646 | Moon | Family/relations | Bonatti | mother especially in nocturnal nativities | Locus: Zoller sec. 4.12.25
CORR-02647 | Moon | Family/relations | Bonatti | maternal aunts | Locus: Zoller sec. 4.12.25
CORR-02648 | Moon | Family/relations | Bonatti | nurturers | Locus: Zoller sec. 4.12.25
<a id="section-8-7-11"></a>
#### 8.7.11. Moon - Occupations/crafts

CORR-02295 | Moon | Occupations/crafts | Picatrix | polishing | Locus: Book III, ch. 1
CORR-02296 | Moon | Occupations/crafts | Picatrix | tanning | Locus: Book III, ch. 1
CORR-02297 | Moon | Occupations/crafts | Picatrix | coin minting | Locus: Book III, ch. 1
CORR-02298 | Moon | Occupations/crafts | Picatrix | sailing | Locus: Book III, ch. 1
CORR-02649 | Moon | Occupations/crafts | Bonatti | legates | Locus: Zoller sec. 4.12.25
CORR-02650 | Moon | Occupations/crafts | Bonatti | messengers/command-carriers | Locus: Zoller sec. 4.12.25
CORR-02651 | Moon | Occupations/crafts | Bonatti | water management | Locus: Zoller sec. 4.12.25
CORR-02652 | Moon | Occupations/crafts | Bonatti | land management | Locus: Zoller sec. 4.12.25
CORR-02653 | Moon | Occupations/crafts | Bonatti | agriculture | Locus: Zoller sec. 4.12.25
CORR-02654 | Moon | Occupations/crafts | Bonatti | administration for rulers | Locus: Zoller sec. 4.12.25
<a id="section-8-7-12"></a>
#### 8.7.12. Moon - Religion/spiritual

CORR-01555 | Moon | Religion/spiritual | al-Biruni | adherents of prevailing religion | Locus: Zoller sec. 4.12.14 presenting al-Biruni
CORR-02292 | Moon | Religion/spiritual | Picatrix | image/idol worship in the medieval classification | Locus: Book III, ch. 1
<a id="section-8-7-13"></a>
#### 8.7.13. Moon - Language

CORR-02288 | Moon | Language | Picatrix | German | Locus: Book III, ch. 1
<a id="section-8-7-14"></a>
#### 8.7.14. Moon - Body/sense/organ

CORR-00054 | Moon | Body/sense/organ | Valens | left eye | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00055 | Moon | Body/sense/organ | Valens | stomach | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00056 | Moon | Body/sense/organ | Valens | breasts | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00057 | Moon | Body/sense/organ | Valens | breath | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00058 | Moon | Body/sense/organ | Valens | spleen | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00059 | Moon | Body/sense/organ | Valens | dura mater | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00060 | Moon | Body/sense/organ | Valens | marrow | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00524 | Moon | Body/sense/organ | Ptolemy | taste/drinking | Locus: Book III, ch. 12
CORR-00525 | Moon | Body/sense/organ | Ptolemy | stomach | Locus: Book III, ch. 12
CORR-00526 | Moon | Body/sense/organ | Ptolemy | belly | Locus: Book III, ch. 12
CORR-00527 | Moon | Body/sense/organ | Ptolemy | womb | Locus: Book III, ch. 12
CORR-00528 | Moon | Body/sense/organ | Ptolemy | left side of body | Locus: Book III, ch. 12
CORR-01145 | Moon | Body/sense/organ | al-Biruni | skin | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01146 | Moon | Body/sense/organ | al-Biruni | lungs | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01192 | Moon | Body/sense/organ | al-Biruni | left eye | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01193 | Moon | Body/sense/organ | al-Biruni | vision | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01194 | Moon | Body/sense/organ | al-Biruni | taste | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01195 | Moon | Body/sense/organ | al-Biruni | neck | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01196 | Moon | Body/sense/organ | al-Biruni | breasts | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01197 | Moon | Body/sense/organ | al-Biruni | lungs | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01198 | Moon | Body/sense/organ | al-Biruni | stomach | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-01199 | Moon | Body/sense/organ | al-Biruni | spleen | Locus: Zoller sec. 4.12.9 presenting al-Biruni
CORR-02289 | Moon | Body/sense/organ | Picatrix | left eye | Locus: Book III, ch. 1
CORR-02290 | Moon | Body/sense/organ | Picatrix | lungs | Locus: Book III, ch. 1
CORR-02658 | Moon | Body/sense/organ | Bonatti | face | Locus: Zoller sec. 4.12.25
CORR-02659 | Moon | Body/sense/organ | Bonatti | tongue | Locus: Zoller sec. 4.12.25
CORR-02660 | Moon | Body/sense/organ | Bonatti | lips | Locus: Zoller sec. 4.12.25
CORR-02661 | Moon | Body/sense/organ | Bonatti | eyes | Locus: Zoller sec. 4.12.25
<a id="section-8-7-15"></a>
#### 8.7.15. Moon - Bodily substance/humor

CORR-01144 | Moon | Bodily substance/humor | al-Biruni | phlegm | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-02291 | Moon | Bodily substance/humor | Picatrix | breath | Locus: Book III, ch. 1
<a id="section-8-7-16"></a>
#### 8.7.16. Moon - Disease/affliction

CORR-00061 | Moon | Disease/affliction | Valens | dropsical or moist syndromes | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-01457 | Moon | Disease/affliction | al-Biruni | diseases of many kinds | Locus: Zoller sec. 4.12.12 presenting al-Biruni
CORR-02656 | Moon | Disease/affliction | Bonatti | epileptic/paralytic conditions | Locus: Zoller sec. 4.12.25
CORR-02657 | Moon | Disease/affliction | Bonatti | cold-moist/phlegmatic conditions | Locus: Zoller sec. 4.12.25
CORR-04666 | Moon | Disease/affliction | Ramesey | in the bladder | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04667 | Moon | Disease/affliction | Ramesey | Testicles | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04668 | Moon | Disease/affliction | Ramesey | left-side | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04669 | Moon | Disease/affliction | Ramesey | in the liver of women | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04670 | Moon | Disease/affliction | Ramesey | members of Generation | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04671 | Moon | Disease/affliction | Ramesey | Menstrues | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04672 | Moon | Disease/affliction | Ramesey | Fluxes | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04673 | Moon | Disease/affliction | Ramesey | cold Rhumes | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04674 | Moon | Disease/affliction | Ramesey | Belchings | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04675 | Moon | Disease/affliction | Ramesey | cold stomack | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04676 | Moon | Disease/affliction | Ramesey | hurts in the left eyes of men | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04677 | Moon | Disease/affliction | Ramesey | right of women | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04678 | Moon | Disease/affliction | Ramesey | Sciatica | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04679 | Moon | Disease/affliction | Ramesey | Surfets | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04680 | Moon | Disease/affliction | Ramesey | Coughs | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04681 | Moon | Disease/affliction | Ramesey | Convulsions | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04682 | Moon | Disease/affliction | Ramesey | Falling-sickness | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04683 | Moon | Disease/affliction | Ramesey | Aposthumes | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04684 | Moon | Disease/affliction | Ramesey | small Pox | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04685 | Moon | Disease/affliction | Ramesey | Measles | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04686 | Moon | Disease/affliction | Ramesey | the Kings-evil. She is never stationary. Nor | Locus: An Introduction to the Judgment of the Stars, ch. 7
<a id="section-8-7-17"></a>
#### 8.7.17. Moon - Age/life stage

CORR-00566 | Moon | Age/life stage | Ptolemy | infancy, approximately first 4 years | Locus: Book IV, ch. 10
CORR-01200 | Moon | Age/life stage | al-Biruni | infancy to old age according to lunar quarters | Locus: Zoller sec. 4.12.9 presenting al-Biruni
<a id="section-8-7-18"></a>
#### 8.7.18. Moon - Physiognomy

CORR-01284 | Moon | Physiognomy | al-Biruni | clear white complexion | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01285 | Moon | Physiognomy | al-Biruni | erect gait/figure | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01286 | Moon | Physiognomy | al-Biruni | round face | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01287 | Moon | Physiognomy | al-Biruni | long beard | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01288 | Moon | Physiognomy | al-Biruni | joined eyebrows | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01289 | Moon | Physiognomy | al-Biruni | separated/crooked-point teeth | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-01290 | Moon | Physiognomy | al-Biruni | good hair | Locus: Zoller sec. 4.12.10 presenting al-Biruni
CORR-03835 | Moon | Physiognomy | Lilly | She generally presenteth a man of fair stature | Locus: Book I, ch. 14 - Corporature
CORR-03836 | Moon | Physiognomy | Lilly | whitely coloured | Locus: Book I, ch. 14 - Corporature
CORR-03837 | Moon | Physiognomy | Lilly | the face round | Locus: Book I, ch. 14 - Corporature
CORR-03838 | Moon | Physiognomy | Lilly | gray eyes | Locus: Book I, ch. 14 - Corporature
CORR-03839 | Moon | Physiognomy | Lilly | a little louring | Locus: Book I, ch. 14 - Corporature
CORR-03840 | Moon | Physiognomy | Lilly | much Hair both on the Head | Locus: Book I, ch. 14 - Corporature
CORR-03841 | Moon | Physiognomy | Lilly | face | Locus: Book I, ch. 14 - Corporature
CORR-03842 | Moon | Physiognomy | Lilly | other parts | Locus: Book I, ch. 14 - Corporature
CORR-03843 | Moon | Physiognomy | Lilly | usually one Eye a little larger then the other | Locus: Book I, ch. 14 - Corporature
CORR-03844 | Moon | Physiognomy | Lilly | short Hands | Locus: Book I, ch. 14 - Corporature
CORR-03845 | Moon | Physiognomy | Lilly | fleshy | Locus: Book I, ch. 14 - Corporature
CORR-03846 | Moon | Physiognomy | Lilly | the whole Body inclining to be fleshy | Locus: Book I, ch. 14 - Corporature
CORR-03847 | Moon | Physiognomy | Lilly | plump | Locus: Book I, ch. 14 - Corporature
CORR-03848 | Moon | Physiognomy | Lilly | corpulent | Locus: Book I, ch. 14 - Corporature
CORR-03849 | Moon | Physiognomy | Lilly | flegmatique | Locus: Book I, ch. 14 - Corporature
CORR-03850 | Moon | Physiognomy | Lilly | if she be impedited of the Sun in a nativity or question | Locus: Book I, ch. 14 - Corporature
CORR-03851 | Moon | Physiognomy | Lilly | she usually signifies some blemish in | Locus: Book I, ch. 14 - Corporature
CORR-03852 | Moon | Physiognomy | Lilly | or near the Eye | Locus: Book I, ch. 14 - Corporature
CORR-03853 | Moon | Physiognomy | Lilly | a blemish near the Eye | Locus: Book I, ch. 14 - Corporature
CORR-03854 | Moon | Physiognomy | Lilly | if she be impedited in Succedant houses | Locus: Book I, ch. 14 - Corporature
CORR-03855 | Moon | Physiognomy | Lilly | in the Sight | Locus: Book I, ch. 14 - Corporature
CORR-03856 | Moon | Physiognomy | Lilly | if she be unfortunate in angles | Locus: Book I, ch. 14 - Corporature
CORR-03857 | Moon | Physiognomy | Lilly | with fixed stars | Locus: Book I, ch. 14 - Corporature
CORR-03858 | Moon | Physiognomy | Lilly | called Nebulose. Qualities of men | Locus: Book I, ch. 14 - Corporature
CORR-03859 | Moon | Physiognomy | Lilly | women She signifies Queens | Locus: Book I, ch. 14 - Corporature
CORR-03860 | Moon | Physiognomy | Lilly | Countesses | Locus: Book I, ch. 14 - Corporature
CORR-03861 | Moon | Physiognomy | Lilly | Ladies | Locus: Book I, ch. 14 - Corporature
CORR-03862 | Moon | Physiognomy | Lilly | all manner of women | Locus: Book I, ch. 14 - Corporature
CORR-03863 | Moon | Physiognomy | Lilly | as also the common People | Locus: Book I, ch. 14 - Corporature
CORR-03864 | Moon | Physiognomy | Lilly | Travellers | Locus: Book I, ch. 14 - Corporature
CORR-03865 | Moon | Physiognomy | Lilly | Pilgrims | Locus: Book I, ch. 14 - Corporature
CORR-03866 | Moon | Physiognomy | Lilly | Sailors | Locus: Book I, ch. 14 - Corporature
CORR-03867 | Moon | Physiognomy | Lilly | Fishermen | Locus: Book I, ch. 14 - Corporature
CORR-03868 | Moon | Physiognomy | Lilly | Fish-mongers | Locus: Book I, ch. 14 - Corporature
CORR-03869 | Moon | Physiognomy | Lilly | Brewers | Locus: Book I, ch. 14 - Corporature
CORR-03870 | Moon | Physiognomy | Lilly | Tapsters | Locus: Book I, ch. 14 - Corporature
CORR-03871 | Moon | Physiognomy | Lilly | Vintners | Locus: Book I, ch. 14 - Corporature
CORR-03872 | Moon | Physiognomy | Lilly | Letter-carriers | Locus: Book I, ch. 14 - Corporature
CORR-03873 | Moon | Physiognomy | Lilly | Coach-men | Locus: Book I, ch. 14 - Corporature
CORR-03874 | Moon | Physiognomy | Lilly | Hunts-men | Locus: Book I, ch. 14 - Corporature
CORR-03875 | Moon | Physiognomy | Lilly | Messengers | Locus: Book I, ch. 14 - Corporature
CORR-03876 | Moon | Physiognomy | Lilly | Marriners | Locus: Book I, ch. 14 - Corporature
CORR-03877 | Moon | Physiognomy | Lilly | Millers | Locus: Book I, ch. 14 - Corporature
CORR-03878 | Moon | Physiognomy | Lilly | ale-wives | Locus: Book I, ch. 14 - Corporature
CORR-03879 | Moon | Physiognomy | Lilly | Maistors | Locus: Book I, ch. 14 - Corporature
CORR-03880 | Moon | Physiognomy | Lilly | Drunkards | Locus: Book I, ch. 14 - Corporature
CORR-03881 | Moon | Physiognomy | Lilly | Oister-wives | Locus: Book I, ch. 14 - Corporature
CORR-03882 | Moon | Physiognomy | Lilly | Fisher-women | Locus: Book I, ch. 14 - Corporature
CORR-03883 | Moon | Physiognomy | Lilly | Charewomen | Locus: Book I, ch. 14 - Corporature
CORR-03884 | Moon | Physiognomy | Lilly | Tripe-women | Locus: Book I, ch. 14 - Corporature
CORR-03885 | Moon | Physiognomy | Lilly | generally such women as carry commodities in the Streets | Locus: Book I, ch. 14 - Corporature
CORR-03886 | Moon | Physiognomy | Lilly | as also | Locus: Book I, ch. 14 - Corporature
CORR-03887 | Moon | Physiognomy | Lilly | Midwives | Locus: Book I, ch. 14 - Corporature
CORR-03888 | Moon | Physiognomy | Lilly | Nurses | Locus: Book I, ch. 14 - Corporature
CORR-03889 | Moon | Physiognomy | Lilly | etc | Locus: Book I, ch. 14 - Corporature
CORR-03890 | Moon | Physiognomy | Lilly | Hackney-men | Locus: Book I, ch. 14 - Corporature
CORR-03891 | Moon | Physiognomy | Lilly | water-men | Locus: Book I, ch. 14 - Corporature
CORR-03892 | Moon | Physiognomy | Lilly | water-bearers. Sicknesse Apoplexies | Locus: Book I, ch. 14 - Corporature
CORR-03893 | Moon | Physiognomy | Lilly | Palsie | Locus: Book I, ch. 14 - Corporature
CORR-03894 | Moon | Physiognomy | Lilly | the Chollick | Locus: Book I, ch. 14 - Corporature
CORR-03895 | Moon | Physiognomy | Lilly | the Belly-ache | Locus: Book I, ch. 14 - Corporature
CORR-03896 | Moon | Physiognomy | Lilly | disease in the Left Side | Locus: Book I, ch. 14 - Corporature
CORR-03897 | Moon | Physiognomy | Lilly | stones | Locus: Book I, ch. 14 - Corporature
CORR-03898 | Moon | Physiognomy | Lilly | the Bladder | Locus: Book I, ch. 14 - Corporature
CORR-03899 | Moon | Physiognomy | Lilly | members of Generation | Locus: Book I, ch. 14 - Corporature
CORR-03900 | Moon | Physiognomy | Lilly | the Men-stries | Locus: Book I, ch. 14 - Corporature
CORR-03901 | Moon | Physiognomy | Lilly | Liver | Locus: Book I, ch. 14 - Corporature
CORR-03902 | Moon | Physiognomy | Lilly | in women Dropsies | Locus: Book I, ch. 14 - Corporature
CORR-03903 | Moon | Physiognomy | Lilly | Fluxes of Belly | Locus: Book I, ch. 14 - Corporature
CORR-03904 | Moon | Physiognomy | Lilly | all cold Rheumatick | Locus: Book I, ch. 14 - Corporature
<a id="section-8-7-19"></a>
#### 8.7.19. Moon - Color

CORR-00065 | Moon | Color | Valens | green | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00640 | Moon | Color | al-Biruni | blue and white | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00641 | Moon | Color | al-Biruni | deep color mixed with reddish-yellow | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00642 | Moon | Color | al-Biruni | moderate brilliance | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02330 | Moon | Color | Picatrix | yellow mixed with red | Locus: Book III, ch. 1
CORR-02364 | Moon | Color | Picatrix | white | Locus: Book III, ch. 3 | Discrepancy: D7
CORR-03905 | Moon | Color | Lilly | and Saviours Of | Locus: Book I, ch. 14 - Colours
CORR-04114 | Moon | Color | Lilly | white | Locus: Book I, planetary chapter for Moon
CORR-04115 | Moon | Color | Lilly | pale yellow-white | Locus: Book I, planetary chapter for Moon
CORR-04116 | Moon | Color | Lilly | pale green | Locus: Book I, planetary chapter for Moon
CORR-04117 | Moon | Color | Lilly | silver-like | Locus: Book I, planetary chapter for Moon
<a id="section-8-7-20"></a>
#### 8.7.20. Moon - Taste

CORR-00066 | Moon | Taste | Valens | salty | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00637 | Moon | Taste | al-Biruni | salty | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00638 | Moon | Taste | al-Biruni | insipid | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-00639 | Moon | Taste | al-Biruni | somewhat bitter | Locus: Zoller sec. 4.12.1 presenting al-Biruni
CORR-02299 | Moon | Taste | Picatrix | tasteless like water | Locus: Book III, ch. 1
<a id="section-8-7-21"></a>
#### 8.7.21. Moon - Clothing/fabric

CORR-02293 | Moon | Clothing/fabric | Picatrix | pelts | Locus: Book III, ch. 1
CORR-02294 | Moon | Clothing/fabric | Picatrix | canvases | Locus: Book III, ch. 1
CORR-02365 | Moon | Clothing/fabric | Picatrix | shining white silk or linen | Locus: Book III, ch. 3
<a id="section-8-7-22"></a>
#### 8.7.22. Moon - Metal

CORR-00062 | Moon | Metal | Valens | silver | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00878 | Moon | Metal | al-Biruni | silver | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00879 | Moon | Metal | al-Biruni | silver vessels/jewelry | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02301 | Moon | Metal | Picatrix | silver | Locus: Book III, ch. 1
CORR-02302 | Moon | Metal | Picatrix | white-bodied metals | Locus: Book III, ch. 1
CORR-02399 | Moon | Metal | Picatrix | silver | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02655 | Moon | Metal | Bonatti | silver | Locus: Zoller sec. 4.12.25
CORR-04025 | Moon | Metal | Lilly | silver | Locus: Book I, ch. 14
<a id="section-8-7-23"></a>
#### 8.7.23. Moon - Mineral/ore

CORR-00063 | Moon | Mineral/ore | Valens | glass | Locus: Book I, ch. 1, pp. 2-5 (Riley 2022 project edition)
CORR-00880 | Moon | Mineral/ore | al-Biruni | Nabatean glass | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02400 | Moon | Mineral/ore | Picatrix | silver marcasite | Locus: Book II, ch. 10 | Discrepancy: D8
<a id="section-8-7-24"></a>
#### 8.7.24. Moon - Stone/gem

CORR-00881 | Moon | Stone/gem | al-Biruni | white stones | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00882 | Moon | Stone/gem | al-Biruni | emerald | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00883 | Moon | Stone/gem | al-Biruni | moonstone | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00884 | Moon | Stone/gem | al-Biruni | pearls | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00885 | Moon | Stone/gem | al-Biruni | crystal | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00886 | Moon | Stone/gem | al-Biruni | beads | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-02300 | Moon | Stone/gem | Picatrix | tiny pearls | Locus: Book III, ch. 1
CORR-02401 | Moon | Stone/gem | Picatrix | minute pearl | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02402 | Moon | Stone/gem | Picatrix | crystal in part | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02403 | Moon | Stone/gem | Picatrix | azure in part | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02404 | Moon | Stone/gem | Picatrix | onyx in part | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-02405 | Moon | Stone/gem | Picatrix | beryl in part | Locus: Book II, ch. 10 | Discrepancy: D8
CORR-04026 | Moon | Stone/gem | Lilly | The Selenite | Locus: Book I, ch. 14
CORR-04027 | Moon | Stone/gem | Lilly | all soft Stons | Locus: Book I, ch. 14
CORR-04028 | Moon | Stone/gem | Lilly | Cristals | Locus: Book I, ch. 14
<a id="section-8-7-25"></a>
#### 8.7.25. Moon - Tree

CORR-03947 | Moon | Tree | Lilly | Those Hearbs which are subject to the Moon have soft | Locus: Book I, ch. 14
CORR-03948 | Moon | Tree | Lilly | thick juicy leaves | Locus: Book I, ch. 14
CORR-03949 | Moon | Tree | Lilly | of a waterish or a little sweetish taste | Locus: Book I, ch. 14
CORR-03950 | Moon | Tree | Lilly | they love to grow in watery places | Locus: Book I, ch. 14
CORR-03951 | Moon | Tree | Lilly | grow quickly into a juicy magnitude | Locus: Book I, ch. 14
CORR-03952 | Moon | Tree | Lilly | are | Locus: Book I, ch. 14
CORR-03953 | Moon | Tree | Lilly | The Colwort | Locus: Book I, ch. 14
CORR-03954 | Moon | Tree | Lilly | Cabbage | Locus: Book I, ch. 14
CORR-03955 | Moon | Tree | Lilly | Melon | Locus: Book I, ch. 14
CORR-03956 | Moon | Tree | Lilly | Gourd | Locus: Book I, ch. 14
CORR-03957 | Moon | Tree | Lilly | Pompion | Locus: Book I, ch. 14
CORR-03958 | Moon | Tree | Lilly | Onion | Locus: Book I, ch. 14
CORR-03959 | Moon | Tree | Lilly | Mandrake | Locus: Book I, ch. 14
CORR-03960 | Moon | Tree | Lilly | Poppy | Locus: Book I, ch. 14
CORR-03961 | Moon | Tree | Lilly | Lettice | Locus: Book I, ch. 14
CORR-03962 | Moon | Tree | Lilly | Rape | Locus: Book I, ch. 14
CORR-03963 | Moon | Tree | Lilly | the Linden-tree | Locus: Book I, ch. 14
CORR-03964 | Moon | Tree | Lilly | Mushroomes | Locus: Book I, ch. 14
CORR-03965 | Moon | Tree | Lilly | Endine | Locus: Book I, ch. 14
CORR-03966 | Moon | Tree | Lilly | all trees or Hearbs who have round | Locus: Book I, ch. 14
CORR-03967 | Moon | Tree | Lilly | shady | Locus: Book I, ch. 14
CORR-03968 | Moon | Tree | Lilly | great spreading Leaves | Locus: Book I, ch. 14
CORR-03969 | Moon | Tree | Lilly | are little Fruitful | Locus: Book I, ch. 14
<a id="section-8-7-26"></a>
#### 8.7.26. Moon - Herb/plant/crop

CORR-00942 | Moon | Herb/plant/crop | al-Biruni | vine | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00943 | Moon | Herb/plant/crop | al-Biruni | sweet pomegranate | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00944 | Moon | Herb/plant/crop | al-Biruni | grass | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00945 | Moon | Herb/plant/crop | al-Biruni | reeds | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00946 | Moon | Herb/plant/crop | al-Biruni | canes | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00947 | Moon | Herb/plant/crop | al-Biruni | flax | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00948 | Moon | Herb/plant/crop | al-Biruni | hemp | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00949 | Moon | Herb/plant/crop | al-Biruni | cucumber | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-00950 | Moon | Herb/plant/crop | al-Biruni | melon | Locus: Zoller sec. 4.12.5 presenting al-Biruni
CORR-02303 | Moon | Herb/plant/crop | Picatrix | iris | Locus: Book III, ch. 1
CORR-02304 | Moon | Herb/plant/crop | Picatrix | reeds | Locus: Book III, ch. 1
CORR-02305 | Moon | Herb/plant/crop | Picatrix | white plants | Locus: Book III, ch. 1
CORR-02306 | Moon | Herb/plant/crop | Picatrix | pleasant-smelling plants | Locus: Book III, ch. 1
CORR-02307 | Moon | Herb/plant/crop | Picatrix | low-growing plants | Locus: Book III, ch. 1
CORR-02308 | Moon | Herb/plant/crop | Picatrix | tiny plants | Locus: Book III, ch. 1
CORR-02309 | Moon | Herb/plant/crop | Picatrix | cabbages | Locus: Book III, ch. 1
CORR-02310 | Moon | Herb/plant/crop | Picatrix | pastures | Locus: Book III, ch. 1
CORR-03944 | Moon | Herb/plant/crop | Lilly | before they be ripe | Locus: Book I, ch. 14
CORR-03945 | Moon | Herb/plant/crop | Lilly | or such as do moysten the Brain | Locus: Book I, ch. 14
CORR-03946 | Moon | Herb/plant/crop | Lilly | etc. Hearbs | Locus: Book I, ch. 14
CORR-04612 | Moon | Herb/plant/crop | Ramesey | as turn towards the Moon | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04613 | Moon | Herb/plant/crop | Ramesey | increased | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04614 | Moon | Herb/plant/crop | Ramesey | decrease as she doth. The Plam-tree | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04615 | Moon | Herb/plant/crop | Ramesey | for that it sends forth a twig every time the Moon riseth | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04616 | Moon | Herb/plant/crop | Ramesey | all such trees | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04617 | Moon | Herb/plant/crop | Ramesey | plants as participate or sympathize with her | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04618 | Moon | Herb/plant/crop | Ramesey | are juicy | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04619 | Moon | Herb/plant/crop | Ramesey | full of sap. Goose | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04620 | Moon | Herb/plant/crop | Ramesey | Swan | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04621 | Moon | Herb/plant/crop | Ramesey | Duck | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04622 | Moon | Herb/plant/crop | Ramesey | Divedapper | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04623 | Moon | Herb/plant/crop | Ramesey | Moor-hen | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04624 | Moon | Herb/plant/crop | Ramesey | all Fowl using the water | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04625 | Moon | Herb/plant/crop | Ramesey | Night-owl | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04626 | Moon | Herb/plant/crop | Ramesey | Night-raven | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04627 | Moon | Herb/plant/crop | Ramesey | Bat | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04628 | Moon | Herb/plant/crop | Ramesey | etc. All | Locus: An Introduction to the Judgment of the Stars, ch. 7
<a id="section-8-7-27"></a>
#### 8.7.27. Moon - Food/fruit/grain/drink

CORR-00887 | Moon | Food/fruit/grain/drink | al-Biruni | wheat | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00888 | Moon | Food/fruit/grain/drink | al-Biruni | barley | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00889 | Moon | Food/fruit/grain/drink | al-Biruni | cucumbers | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00890 | Moon | Food/fruit/grain/drink | al-Biruni | melons | Locus: Zoller sec. 4.12.4 presenting al-Biruni
CORR-00982 | Moon | Food/fruit/grain/drink | al-Biruni | equally cold/moist foods | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00983 | Moon | Food/fruit/grain/drink | al-Biruni | beverages | Locus: Zoller sec. 4.12.6 presenting al-Biruni
CORR-00984 | Moon | Food/fruit/grain/drink | al-Biruni | drinking water | Locus: Zoller sec. 4.12.6 presenting al-Biruni
<a id="section-8-7-28"></a>
#### 8.7.28. Moon - Incense/aromatic/spice

CORR-02316 | Moon | Incense/aromatic/spice | Picatrix | cinnamon | Locus: Book III, ch. 1
CORR-02317 | Moon | Incense/aromatic/spice | Picatrix | ginger | Locus: Book III, ch. 1
CORR-02318 | Moon | Incense/aromatic/spice | Picatrix | pepper | Locus: Book III, ch. 1
CORR-02319 | Moon | Incense/aromatic/spice | Picatrix | medicinal body-managing spices | Locus: Book III, ch. 1
CORR-02366 | Moon | Incense/aromatic/spice | Picatrix | camphor | Locus: Book III, ch. 3
CORR-02367 | Moon | Incense/aromatic/spice | Picatrix | lily; cold suffumigation | Locus: Book III, ch. 3
<a id="section-8-7-29"></a>
#### 8.7.29. Moon - Animal/quadruped

CORR-01038 | Moon | Animal/quadruped | al-Biruni | camel | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01039 | Moon | Animal/quadruped | al-Biruni | ox | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01040 | Moon | Animal/quadruped | al-Biruni | sheep | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01041 | Moon | Animal/quadruped | al-Biruni | elephant | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01042 | Moon | Animal/quadruped | al-Biruni | giraffe | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01043 | Moon | Animal/quadruped | al-Biruni | beasts of burden | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-01044 | Moon | Animal/quadruped | al-Biruni | domesticated obedient animals | Locus: Zoller sec. 4.12.7 presenting al-Biruni
CORR-02320 | Moon | Animal/quadruped | Picatrix | red rounceys | Locus: Book III, ch. 1
CORR-02321 | Moon | Animal/quadruped | Picatrix | mules | Locus: Book III, ch. 1
CORR-02322 | Moon | Animal/quadruped | Picatrix | asses | Locus: Book III, ch. 1
CORR-02323 | Moon | Animal/quadruped | Picatrix | cows | Locus: Book III, ch. 1
CORR-02324 | Moon | Animal/quadruped | Picatrix | rabbits | Locus: Book III, ch. 1
CORR-03970 | Moon | Animal/quadruped | Lilly | or Birds All such Beasts | Locus: Book I, ch. 14
CORR-03971 | Moon | Animal/quadruped | Lilly | or the like | Locus: Book I, ch. 14
CORR-03972 | Moon | Animal/quadruped | Lilly | as live in the water | Locus: Book I, ch. 14
CORR-03973 | Moon | Animal/quadruped | Lilly | as Frogs | Locus: Book I, ch. 14
CORR-03974 | Moon | Animal/quadruped | Lilly | the Otter | Locus: Book I, ch. 14
CORR-03975 | Moon | Animal/quadruped | Lilly | Snailes | Locus: Book I, ch. 14
CORR-03976 | Moon | Animal/quadruped | Lilly | etc | Locus: Book I, ch. 14
CORR-03977 | Moon | Animal/quadruped | Lilly | the Weasel | Locus: Book I, ch. 14
CORR-03978 | Moon | Animal/quadruped | Lilly | the Cunny | Locus: Book I, ch. 14
CORR-03979 | Moon | Animal/quadruped | Lilly | all sea Fowle | Locus: Book I, ch. 14
CORR-03980 | Moon | Animal/quadruped | Lilly | Coockoe | Locus: Book I, ch. 14
CORR-03981 | Moon | Animal/quadruped | Lilly | Geese | Locus: Book I, ch. 14
CORR-03982 | Moon | Animal/quadruped | Lilly | Duck | Locus: Book I, ch. 14
CORR-03983 | Moon | Animal/quadruped | Lilly | the Night-Owle | Locus: Book I, ch. 14
CORR-04629 | Moon | Animal/quadruped | Ramesey | Mice | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04630 | Moon | Animal/quadruped | Ramesey | Rats | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04631 | Moon | Animal/quadruped | Ramesey | etc. Of the Baboons passions I forbear here to speak | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04632 | Moon | Animal/quadruped | Ramesey | since you have had it related in the 4. Chapter | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04633 | Moon | Animal/quadruped | Ramesey | being caused by the secret influence of Sol | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04634 | Moon | Animal/quadruped | Ramesey | Luna. Fountains | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04635 | Moon | Animal/quadruped | Ramesey | Fields | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04636 | Moon | Animal/quadruped | Ramesey | Sea-Ports | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04637 | Moon | Animal/quadruped | Ramesey | High-ways | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04638 | Moon | Animal/quadruped | Ramesey | Rivers. Deserts | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04639 | Moon | Animal/quadruped | Ramesey | Pools | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04640 | Moon | Animal/quadruped | Ramesey | Fish-Ponds | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04641 | Moon | Animal/quadruped | Ramesey | Bogs | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04642 | Moon | Animal/quadruped | Ramesey | Brooks | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04643 | Moon | Animal/quadruped | Ramesey | Docks | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04644 | Moon | Animal/quadruped | Ramesey | Springs | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04645 | Moon | Animal/quadruped | Ramesey | Common-shores | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04646 | Moon | Animal/quadruped | Ramesey | Wharffs | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04647 | Moon | Animal/quadruped | Ramesey | etc. According to her configuration with the other Planets | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04648 | Moon | Animal/quadruped | Ramesey | viz with Saturn | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04649 | Moon | Animal/quadruped | Ramesey | cold | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04650 | Moon | Animal/quadruped | Ramesey | moyst | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04651 | Moon | Animal/quadruped | Ramesey | clowdy | Locus: An Introduction to the Judgment of the Stars, ch. 7
<a id="section-8-7-30"></a>
#### 8.7.30. Moon - Bird

CORR-01137 | Moon | Bird | al-Biruni | ducks | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01138 | Moon | Bird | al-Biruni | cranes | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01139 | Moon | Bird | al-Biruni | carrion crows | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01140 | Moon | Bird | al-Biruni | herons | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01141 | Moon | Bird | al-Biruni | chicks | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-01142 | Moon | Bird | al-Biruni | partridge | Locus: Zoller sec. 4.12.8 presenting al-Biruni
CORR-02325 | Moon | Bird | Picatrix | agile birds | Locus: Book III, ch. 1
CORR-02326 | Moon | Bird | Picatrix | air-born birds | Locus: Book III, ch. 1
CORR-02327 | Moon | Bird | Picatrix | water birds | Locus: Book III, ch. 1
CORR-02328 | Moon | Bird | Picatrix | white birds | Locus: Book III, ch. 1
CORR-03991 | Moon | Bird | Lilly | All such Beasts | Locus: Book I, ch. 14
CORR-03992 | Moon | Bird | Lilly | or the like | Locus: Book I, ch. 14
CORR-03993 | Moon | Bird | Lilly | as live in the water | Locus: Book I, ch. 14
CORR-03994 | Moon | Bird | Lilly | as Frogs | Locus: Book I, ch. 14
CORR-03995 | Moon | Bird | Lilly | the Otter | Locus: Book I, ch. 14
CORR-03996 | Moon | Bird | Lilly | Snailes | Locus: Book I, ch. 14
CORR-03997 | Moon | Bird | Lilly | etc | Locus: Book I, ch. 14
CORR-03998 | Moon | Bird | Lilly | the Weasel | Locus: Book I, ch. 14
CORR-03999 | Moon | Bird | Lilly | the Cunny | Locus: Book I, ch. 14
CORR-04000 | Moon | Bird | Lilly | all sea Fowle | Locus: Book I, ch. 14
CORR-04001 | Moon | Bird | Lilly | Coockoe | Locus: Book I, ch. 14
CORR-04002 | Moon | Bird | Lilly | Geese | Locus: Book I, ch. 14
CORR-04003 | Moon | Bird | Lilly | Duck | Locus: Book I, ch. 14
CORR-04004 | Moon | Bird | Lilly | the Night-Owle. Fishes The Oyster | Locus: Book I, ch. 14
CORR-04005 | Moon | Bird | Lilly | Cockle | Locus: Book I, ch. 14
CORR-04006 | Moon | Bird | Lilly | all She-fish | Locus: Book I, ch. 14
CORR-04007 | Moon | Bird | Lilly | the Crab | Locus: Book I, ch. 14
CORR-04008 | Moon | Bird | Lilly | Lobster | Locus: Book I, ch. 14
CORR-04009 | Moon | Bird | Lilly | Tortoise | Locus: Book I, ch. 14
CORR-04010 | Moon | Bird | Lilly | Eeles. #### | Locus: Book I, ch. 14
<a id="section-8-7-31"></a>
#### 8.7.31. Moon - Fish/aquatic

CORR-03984 | Moon | Fish/aquatic | Lilly | The Oyster | Locus: Book I, ch. 14
CORR-03985 | Moon | Fish/aquatic | Lilly | Cockle | Locus: Book I, ch. 14
CORR-03986 | Moon | Fish/aquatic | Lilly | all She-fish | Locus: Book I, ch. 14
CORR-03987 | Moon | Fish/aquatic | Lilly | the Crab | Locus: Book I, ch. 14
CORR-03988 | Moon | Fish/aquatic | Lilly | Lobster | Locus: Book I, ch. 14
CORR-03989 | Moon | Fish/aquatic | Lilly | Tortoise | Locus: Book I, ch. 14
CORR-03990 | Moon | Fish/aquatic | Lilly | Eeles. #### | Locus: Book I, ch. 14
<a id="section-8-7-32"></a>
#### 8.7.32. Moon - Reptile/insect/vermin

CORR-02329 | Moon | Reptile/insect/vermin | Picatrix | white snakes | Locus: Book III, ch. 1
<a id="section-8-7-33"></a>
#### 8.7.33. Moon - Place/building/terrain

CORR-00719 | Moon | Place/building/terrain | al-Biruni | plains and level ground | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00793 | Moon | Place/building/terrain | al-Biruni | moist places | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00794 | Moon | Place/building/terrain | al-Biruni | underground/underwater brick-making places | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00795 | Moon | Place/building/terrain | al-Biruni | water-cooling places | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00796 | Moon | Place/building/terrain | al-Biruni | streams | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00797 | Moon | Place/building/terrain | al-Biruni | tree-lined roads | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-02311 | Moon | Place/building/terrain | Picatrix | springs | Locus: Book III, ch. 1
CORR-02312 | Moon | Place/building/terrain | Picatrix | lakes | Locus: Book III, ch. 1
CORR-02313 | Moon | Place/building/terrain | Picatrix | swamps | Locus: Book III, ch. 1
CORR-02314 | Moon | Place/building/terrain | Picatrix | snowy places | Locus: Book III, ch. 1
CORR-02315 | Moon | Place/building/terrain | Picatrix | places where water flows | Locus: Book III, ch. 1
CORR-03906 | Moon | Place/building/terrain | Lilly | fields | Locus: Book I, ch. 14 - Places
CORR-03907 | Moon | Place/building/terrain | Lilly | Fountains | Locus: Book I, ch. 14 - Places
CORR-03908 | Moon | Place/building/terrain | Lilly | Baths | Locus: Book I, ch. 14 - Places
CORR-03909 | Moon | Place/building/terrain | Lilly | Havens of the sea | Locus: Book I, ch. 14 - Places
CORR-03910 | Moon | Place/building/terrain | Lilly | Highwayes | Locus: Book I, ch. 14 - Places
CORR-03911 | Moon | Place/building/terrain | Lilly | Desert places | Locus: Book I, ch. 14 - Places
CORR-03912 | Moon | Place/building/terrain | Lilly | port towns | Locus: Book I, ch. 14 - Places
CORR-03913 | Moon | Place/building/terrain | Lilly | Rivers | Locus: Book I, ch. 14 - Places
CORR-03914 | Moon | Place/building/terrain | Lilly | Fish-ponds | Locus: Book I, ch. 14 - Places
CORR-03915 | Moon | Place/building/terrain | Lilly | standing Pools | Locus: Book I, ch. 14 - Places
CORR-03916 | Moon | Place/building/terrain | Lilly | Boggy places | Locus: Book I, ch. 14 - Places
CORR-03917 | Moon | Place/building/terrain | Lilly | common-shoars | Locus: Book I, ch. 14 - Places
CORR-03918 | Moon | Place/building/terrain | Lilly | little Brooks | Locus: Book I, ch. 14 - Places
CORR-03919 | Moon | Place/building/terrain | Lilly | Springs. Minerals silver. stones The Selenite | Locus: Book I, ch. 14 - Places
CORR-03920 | Moon | Place/building/terrain | Lilly | all soft Stons | Locus: Book I, ch. 14 - Places
CORR-03921 | Moon | Place/building/terrain | Lilly | Cristals. Weather With Saturn cold Ayre | Locus: Book I, ch. 14 - Places
CORR-03922 | Moon | Place/building/terrain | Lilly | with Jupiter Serene | Locus: Book I, ch. 14 - Places
CORR-03923 | Moon | Place/building/terrain | Lilly | with Mars winds red Clouds | Locus: Book I, ch. 14 - Places
CORR-03924 | Moon | Place/building/terrain | Lilly | with the Sun according to the Season | Locus: Book I, ch. 14 - Places
CORR-03925 | Moon | Place/building/terrain | Lilly | with Venus | Locus: Book I, ch. 14 - Places
CORR-03926 | Moon | Place/building/terrain | Lilly | Mercury Showres | Locus: Book I, ch. 14 - Places
CORR-03927 | Moon | Place/building/terrain | Lilly | winds. winds In Hermetical operation | Locus: Book I, ch. 14 - Places
CORR-03928 | Moon | Place/building/terrain | Lilly | she delighteth towards the North | Locus: Book I, ch. 14 - Places
CORR-03929 | Moon | Place/building/terrain | Lilly | usually when she is the strongest planet in the Scheam | Locus: Book I, ch. 14 - Places
CORR-03930 | Moon | Place/building/terrain | Lilly | viz. in any Lunation | Locus: Book I, ch. 14 - Places
CORR-03931 | Moon | Place/building/terrain | Lilly | she stirs up Wind | Locus: Book I, ch. 14 - Places
CORR-03932 | Moon | Place/building/terrain | Lilly | according to the nature of the planet she next applies unto. Orbe Is 12 degrees before | Locus: Book I, ch. 14 - Places
CORR-03933 | Moon | Place/building/terrain | Lilly | after any aspect. Yeers Her greatest years are 320 | Locus: Book I, ch. 14 - Places
CORR-03934 | Moon | Place/building/terrain | Lilly | greater 108 | Locus: Book I, ch. 14 - Places
CORR-03935 | Moon | Place/building/terrain | Lilly | mean 66 | Locus: Book I, ch. 14 - Places
CORR-03936 | Moon | Place/building/terrain | Lilly | least 25. In conceptions she ruleth the 7th month. countries Holland | Locus: Book I, ch. 14 - Places
CORR-03937 | Moon | Place/building/terrain | Lilly | Zealand | Locus: Book I, ch. 14 - Places
CORR-03938 | Moon | Place/building/terrain | Lilly | Denmarke | Locus: Book I, ch. 14 - Places
CORR-03939 | Moon | Place/building/terrain | Lilly | Norimberge | Locus: Book I, ch. 14 - Places
CORR-03940 | Moon | Place/building/terrain | Lilly | Flanders. angel Gabriel. Day of the week Her day is Monday | Locus: Book I, ch. 14 - Places
CORR-03941 | Moon | Place/building/terrain | Lilly | the 1st hour | Locus: Book I, ch. 14 - Places
CORR-03942 | Moon | Place/building/terrain | Lilly | the 8th | Locus: Book I, ch. 14 - Places
CORR-03943 | Moon | Place/building/terrain | Lilly | after the rise of the Sun | Locus: Book I, ch. 14 - Places
CORR-04011 | Moon | Place/building/terrain | Lilly | fields | Locus: Book I, ch. 14
CORR-04012 | Moon | Place/building/terrain | Lilly | Fountains | Locus: Book I, ch. 14
CORR-04013 | Moon | Place/building/terrain | Lilly | Baths | Locus: Book I, ch. 14
CORR-04014 | Moon | Place/building/terrain | Lilly | Havens of the sea | Locus: Book I, ch. 14
CORR-04015 | Moon | Place/building/terrain | Lilly | Highwayes | Locus: Book I, ch. 14
CORR-04016 | Moon | Place/building/terrain | Lilly | Desert places | Locus: Book I, ch. 14
CORR-04017 | Moon | Place/building/terrain | Lilly | port towns | Locus: Book I, ch. 14
CORR-04018 | Moon | Place/building/terrain | Lilly | Rivers | Locus: Book I, ch. 14
CORR-04019 | Moon | Place/building/terrain | Lilly | Fish-ponds | Locus: Book I, ch. 14
CORR-04020 | Moon | Place/building/terrain | Lilly | standing Pools | Locus: Book I, ch. 14
CORR-04021 | Moon | Place/building/terrain | Lilly | Boggy places | Locus: Book I, ch. 14
CORR-04022 | Moon | Place/building/terrain | Lilly | common-shoars | Locus: Book I, ch. 14
CORR-04023 | Moon | Place/building/terrain | Lilly | little Brooks | Locus: Book I, ch. 14
CORR-04024 | Moon | Place/building/terrain | Lilly | Springs | Locus: Book I, ch. 14
<a id="section-8-7-34"></a>
#### 8.7.34. Moon - Country/region/climate

CORR-00718 | Moon | Country/region/climate | al-Biruni | seventh climate | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00798 | Moon | Country/region/climate | al-Biruni | Mosul | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00799 | Moon | Country/region/climate | al-Biruni | Azerbaijan | Locus: Zoller sec. 4.12.3 presenting al-Biruni
CORR-00800 | Moon | Country/region/climate | al-Biruni | narrow common streets generally | Locus: Zoller sec. 4.12.3 presenting al-Biruni
<a id="section-8-7-35"></a>
#### 8.7.35. Moon - Weather/wind

CORR-04652 | Moon | Weather/wind | Ramesey | weather | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04653 | Moon | Weather/wind | Ramesey | with Jupiter heart | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04654 | Moon | Weather/wind | Ramesey | temperate ayr | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04655 | Moon | Weather/wind | Ramesey | with Mars wind | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04656 | Moon | Weather/wind | Ramesey | clouds | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04657 | Moon | Weather/wind | Ramesey | with the Sun according to the time of the year | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04658 | Moon | Weather/wind | Ramesey | with Venus showres | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04659 | Moon | Weather/wind | Ramesey | with Mercury wind | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04660 | Moon | Weather/wind | Ramesey | viz. Cancer. Her Triplicity is the earthy Triplicity | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04661 | Moon | Weather/wind | Ramesey | which she ruleth by night | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04662 | Moon | Weather/wind | Ramesey | viz. Taurus | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04663 | Moon | Weather/wind | Ramesey | Virgo | Locus: An Introduction to the Judgment of the Stars, ch. 7
CORR-04664 | Moon | Weather/wind | Ramesey | Mars. Her | Locus: An Introduction to the Judgment of the Stars, ch. 7
<a id="section-8-7-36"></a>
#### 8.7.36. Moon - Day/hour/time

CORR-00716 | Moon | Day/hour/time | al-Biruni | Monday | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-00717 | Moon | Day/hour/time | al-Biruni | Friday night | Locus: Zoller sec. 4.12.2 presenting al-Biruni
CORR-04118 | Moon | Day/hour/time | Lilly | Monday | Locus: Book I, planetary chapter for Moon
CORR-04182 | Moon | Day/hour/time | Ramesey | Monday | Locus: Introduction to Judgment, planetary chapter for Moon
<a id="section-8-7-37"></a>
#### 8.7.37. Moon - Friends/enemies

CORR-04183 | Moon | Friends/enemies | Ramesey | friends: Jupiter, Sun, Venus, Mercury | Locus: Introduction to Judgment, planetary chapter for Moon
CORR-04184 | Moon | Friends/enemies | Ramesey | enemies: Saturn, Mars | Locus: Introduction to Judgment, planetary chapter for Moon
<a id="section-8-7-38"></a>
#### 8.7.38. Moon - Orb/timing/lifespan

CORR-02670 | Moon | Orb/timing/lifespan | Bonatti | orb: 12 degrees | Locus: Zoller sec. 4.12.25
CORR-04665 | Moon | Orb/timing/lifespan | Ramesey | orb: twelve degrees before and after any Aspect | Locus: An Introduction to the Judgment of the Stars, ch. 7
<a id="section-8-8"></a>
### 8.8. North Node

Correspondences for North Node. Related evidence: [recurrence](#section-7-8); [missing-evidence matrix](#section-9-8); [discrepancies](#section-6).

<a id="section-8-8-1"></a>
#### 8.8.1. North Node - Fundamental nature/quality

CORR-02673 | North Node | Fundamental nature/quality | Bonatti | composed of Jupiter and Venus natures in the medieval presentation | Locus: Zoller sec. 4.12.27
CORR-04030 | North Node | Fundamental nature/quality | Lilly | of the nature of Jupiter and Venus | Locus: Book I, p. 83 / scan p.108
CORR-04037 | North Node | Fundamental nature/quality | Ramesey | not planets but lunar nodal places where the Moon's path intersects the ecliptic | Locus: Introduction to Judgment, ch. 17, Head and Tail of the Dragon
CORR-04038 | North Node | Fundamental nature/quality | Ramesey | nature varies according to placement and planetary aspects/configurations | Locus: Introduction to Judgment, ch. 17, Head and Tail of the Dragon
<a id="section-8-8-2"></a>
#### 8.8.2. North Node - Benefic/malefic status

CORR-02671 | North Node | Benefic/malefic status | Bonatti | benefic by nature, but can become malefic by accidental placement/configuration | Locus: Zoller sec. 4.12.27
CORR-04031 | North Node | Benefic/malefic status | Lilly | a fortune in Lilly's own characterization | Locus: Book I, p. 83 / scan p.108
<a id="section-8-8-3"></a>
#### 8.8.3. North Node - Gender/sex

CORR-02672 | North Node | Gender/sex | Bonatti | masculine | Locus: Zoller sec. 4.12.27
CORR-04029 | North Node | Gender/sex | Lilly | masculine | Locus: Book I, p. 83 / scan p.108
<a id="section-8-8-4"></a>
#### 8.8.4. North Node - Node augmentation/diminution

CORR-00341 | North Node | Node augmentation/diminution | Valens | With benefics: prosperity, effectiveness, and rise in rank | Locus: Book I, ch. 16 and other nodal technical passages
CORR-00342 | North Node | Node augmentation/diminution | Valens | With malefics: upsets and accusations | Locus: Book I, ch. 16 and other nodal technical passages
CORR-00573 | North Node | Node augmentation/diminution | Ptolemy | No developed independent planetary-style correspondence doctrine for the lunar nodes was located in Tetrabiblos | Locus: Books I-IV, corpus + web search | Discrepancy: D3
CORR-01556 | North Node | Node augmentation/diminution | al-Biruni | No independent node correspondence catalogue was located in the inspected al-Biruni correspondence tables (sec. sec. 4.12.1-14 as presented by Zoller) | Locus: second-pass corpus + web search | Work override: Book of Instruction
CORR-01951 | North Node | Node augmentation/diminution | Abu Ma'shar | augmentative/increasing nature | Locus: Abbreviation IV.19-20 | Discrepancy: D5
CORR-01952 | North Node | Node augmentation/diminution | Abu Ma'shar | with a benefic: adds to the good | Locus: Abbreviation IV.19-20 | Discrepancy: D5
CORR-01953 | North Node | Node augmentation/diminution | Abu Ma'shar | with a malefic: adds to the evil | Locus: Abbreviation IV.19-20 | Discrepancy: D5
CORR-02331 | North Node | Node augmentation/diminution | Picatrix | augmentation/increase | Locus: Book III, ch. 1
CORR-02332 | North Node | Node augmentation/diminution | Picatrix | with fortunate planets: honors and powers increase | Locus: Book III, ch. 1
CORR-02333 | North Node | Node augmentation/diminution | Picatrix | with unfortunate planets: damage and misfortune increase | Locus: Book III, ch. 1
CORR-02674 | North Node | Node augmentation/diminution | Bonatti | increase | Locus: Zoller sec. 4.12.27
CORR-02675 | North Node | Node augmentation/diminution | Bonatti | kingdoms | Locus: Zoller sec. 4.12.27
CORR-02676 | North Node | Node augmentation/diminution | Bonatti | dignities | Locus: Zoller sec. 4.12.27
CORR-02677 | North Node | Node augmentation/diminution | Bonatti | elevation | Locus: Zoller sec. 4.12.27
CORR-02678 | North Node | Node augmentation/diminution | Bonatti | good fortune | Locus: Zoller sec. 4.12.27
CORR-02679 | North Node | Node augmentation/diminution | Bonatti | increases benefics' good | Locus: Zoller sec. 4.12.27
CORR-02680 | North Node | Node augmentation/diminution | Bonatti | can increase malefics' evil | Locus: Zoller sec. 4.12.27
CORR-04032 | North Node | Node augmentation/diminution | Lilly | Ancient view reported by Lilly: good with good planets, evil with evil planets | Locus: Book I, p. 83 / scan p.108 | Discrepancy: D9
CORR-04033 | North Node | Node augmentation/diminution | Lilly | Lilly's own practice: increases good when joined benefics and lessens malefic planets' malevolence | Locus: Book I, p. 83 / scan p.108 | Discrepancy: D10
CORR-04039 | North Node | Node augmentation/diminution | Ramesey | School 1 reported: naturally good/fortunate | Locus: ch. 17 | Discrepancy: D13
CORR-04040 | North Node | Node augmentation/diminution | Ramesey | School 2 reported: good with benefics and bad when afflicted by malefics | Locus: ch. 17 | Discrepancy: D14
CORR-04041 | North Node | Node augmentation/diminution | Ramesey | School 3 reported: good with malefics and bad with benefics | Locus: ch. 17 | Discrepancy: D14
CORR-04042 | North Node | Node augmentation/diminution | Ramesey | Ramesey's observational preference: generally good, while allowing accidental reversals | Locus: ch. 17
<a id="section-8-9"></a>
### 8.9. South Node

Correspondences for South Node. Related evidence: [recurrence](#section-7-9); [missing-evidence matrix](#section-9-9); [discrepancies](#section-6).

<a id="section-8-9-1"></a>
#### 8.9.1. South Node - Fundamental nature/quality

CORR-02683 | South Node | Fundamental nature/quality | Bonatti | composed of Saturn and Mars natures in the medieval presentation | Locus: Zoller sec. 4.12.27
<a id="section-8-9-2"></a>
#### 8.9.2. South Node - Benefic/malefic status

CORR-02681 | South Node | Benefic/malefic status | Bonatti | malefic by nature | Locus: Zoller sec. 4.12.27
<a id="section-8-9-3"></a>
#### 8.9.3. South Node - Gender/sex

CORR-02682 | South Node | Gender/sex | Bonatti | feminine | Locus: Zoller sec. 4.12.27
CORR-04034 | South Node | Gender/sex | Lilly | feminine | Locus: Book I, p. 83 / scan p.108
<a id="section-8-9-4"></a>
#### 8.9.4. South Node - Node augmentation/diminution

CORR-00343 | South Node | Node augmentation/diminution | Valens | No independent South-Node terrestrial correspondence catalogue was located in the inspected Valens passages | Locus: Book I, ch. 16 and other nodal technical passages | Discrepancy: D1
CORR-00574 | South Node | Node augmentation/diminution | Ptolemy | No developed independent planetary-style correspondence doctrine for the lunar nodes was located in Tetrabiblos | Locus: Books I-IV, corpus + web search | Discrepancy: D3
CORR-01557 | South Node | Node augmentation/diminution | al-Biruni | No independent node correspondence catalogue was located in the inspected al-Biruni correspondence tables (sec. sec. 4.12.1-14 as presented by Zoller) | Locus: second-pass corpus + web search | Work override: Book of Instruction
CORR-01954 | South Node | Node augmentation/diminution | Abu Ma'shar | diminishing/decreasing nature | Locus: Abbreviation IV.19-20 | Discrepancy: D6
CORR-01955 | South Node | Node augmentation/diminution | Abu Ma'shar | with a benefic: diminishes the good | Locus: Abbreviation IV.19-20 | Discrepancy: D6
CORR-01956 | South Node | Node augmentation/diminution | Abu Ma'shar | with a malefic: diminishes the evil | Locus: Abbreviation IV.19-20 | Discrepancy: D6
CORR-02334 | South Node | Node augmentation/diminution | Picatrix | diminution/decrease | Locus: Book III, ch. 1
CORR-02335 | South Node | Node augmentation/diminution | Picatrix | with fortunate planets: benefits diminish | Locus: Book III, ch. 1
CORR-02336 | South Node | Node augmentation/diminution | Picatrix | with unfortunate planets: damage and misfortune diminish | Locus: Book III, ch. 1
CORR-02684 | South Node | Node augmentation/diminution | Bonatti | decrease | Locus: Zoller sec. 4.12.27
CORR-02685 | South Node | Node augmentation/diminution | Bonatti | dejection | Locus: Zoller sec. 4.12.27
CORR-02686 | South Node | Node augmentation/diminution | Bonatti | fall | Locus: Zoller sec. 4.12.27
CORR-02687 | South Node | Node augmentation/diminution | Bonatti | poverty | Locus: Zoller sec. 4.12.27
CORR-02688 | South Node | Node augmentation/diminution | Bonatti | decreases benefics' good | Locus: Zoller sec. 4.12.27
CORR-02689 | South Node | Node augmentation/diminution | Bonatti | can decrease malefics' evil | Locus: Zoller sec. 4.12.27
CORR-04035 | South Node | Node augmentation/diminution | Lilly | Ancient view reported by Lilly: evil with good planets, good with malefic planets | Locus: Book I, p. 83 / scan p.108 | Discrepancy: D11
CORR-04036 | South Node | Node augmentation/diminution | Lilly | Lilly's own practice: intensifies malefic planets' harm; with benefics creates obstacles, disputes, and possible failure | Locus: Book I, p. 83 / scan p.108 | Discrepancy: D12
CORR-04043 | South Node | Node augmentation/diminution | Ramesey | School 1 reported: naturally bad/unfortunate | Locus: ch. 17 | Discrepancy: D15
CORR-04044 | South Node | Node augmentation/diminution | Ramesey | School 2 reported: good with good planets and bad with bad planets | Locus: ch. 17
CORR-04045 | South Node | Node augmentation/diminution | Ramesey | School 3 reported: bad with fortunes and good with infortunes | Locus: ch. 17
CORR-04046 | South Node | Node augmentation/diminution | Ramesey | Ramesey's observational preference: generally bad/unfortunate like Saturn and Mars, while allowing accidental reversals | Locus: ch. 17

<a id="section-9"></a>
## 9. Compressed Missing-Evidence Matrix

Each row states which authorities were not located for a body/category in the documented research pass. `NONE` means all eight authorities have at least one positive record in that cell. `ALL 8` means none was located.

<a id="section-9-1"></a>
### 9.1. Saturn

- Fundamental nature/quality | not located for: Valens; Picatrix
- Benefic/malefic status | not located for: Valens; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- Gender/sex | not located for: Valens; Abu Ma'shar; Picatrix
- Sect/day-night | not located for: Abu Ma'shar; Picatrix; Ramesey
- Element/humor/temperament | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Lilly; Ramesey
- Properties/form | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- General significations/actions/events | not located for: Lilly; Ramesey
- Manners/character | not located for: Ptolemy; Picatrix; Ramesey
- People/social classes | not located for: Ptolemy; Picatrix
- Family/relations | not located for: Ptolemy; Abu Ma'shar; Picatrix; Lilly; Ramesey
- Occupations/crafts | not located for: Ptolemy; al-Biruni; Lilly; Ramesey
- Sciences/arts/learning | not located for: ALL 8
- Religion/spiritual | not located for: Valens; Ptolemy; Bonatti; Lilly
- Language | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Body/sense/organ | not located for: Abu Ma'shar; Bonatti
- Bodily substance/humor | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti
- Disease/affliction | not located for: Ptolemy; Abu Ma'shar; Picatrix
- Age/life stage | not located for: Valens; Abu Ma'shar; Picatrix; Bonatti
- Physiognomy | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- Color | not located for: Abu Ma'shar; Bonatti
- Taste | not located for: Ptolemy; Abu Ma'shar; Bonatti
- Odor | not located for: Valens; Ptolemy; Picatrix; Bonatti; Lilly; Ramesey
- Clothing/fabric | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Lilly; Ramesey
- Metal | not located for: Ptolemy; Abu Ma'shar; Bonatti
- Mineral/ore | not located for: Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Stone/gem | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Tree | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Ramesey
- Herb/plant/crop | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Food/fruit/grain/drink | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Incense/aromatic/spice | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Animal/quadruped | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly
- Bird | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Fish/aquatic | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly
- Reptile/insect/vermin | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Place/building/terrain | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Country/region/climate | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Weather/wind | not located for: Valens; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly
- Direction | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly
- Day/hour/time | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti
- Talismanic image/iconography | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Magical/ritual correspondence | not located for: ALL 8
- Node augmentation/diminution | not located for: ALL 8
- Injury/death mode | not located for: Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Friends/enemies | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti
- Orb/timing/lifespan | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly

<a id="section-9-2"></a>
### 9.2. Jupiter

- Fundamental nature/quality | not located for: Valens; Picatrix
- Benefic/malefic status | not located for: Valens; Abu Ma'shar; Picatrix
- Gender/sex | not located for: Valens; Abu Ma'shar; Picatrix; Ramesey
- Sect/day-night | not located for: Abu Ma'shar; Picatrix; Ramesey
- Element/humor/temperament | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Properties/form | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- General significations/actions/events | not located for: Lilly; Ramesey
- Manners/character | not located for: Valens; Ptolemy; Picatrix; Ramesey
- People/social classes | not located for: Valens; Ptolemy; Picatrix; Bonatti; Lilly; Ramesey
- Family/relations | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Occupations/crafts | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Lilly; Ramesey
- Sciences/arts/learning | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Lilly; Ramesey
- Religion/spiritual | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly
- Language | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Body/sense/organ | not located for: Abu Ma'shar; Lilly; Ramesey
- Bodily substance/humor | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Disease/affliction | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Lilly; Ramesey
- Age/life stage | not located for: Valens; Abu Ma'shar; Picatrix; Lilly; Ramesey
- Physiognomy | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- Color | not located for: Abu Ma'shar; Ramesey
- Taste | not located for: Ptolemy; Abu Ma'shar; Ramesey
- Odor | not located for: ALL 8
- Clothing/fabric | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Metal | not located for: Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Mineral/ore | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Stone/gem | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Tree | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Herb/plant/crop | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly
- Food/fruit/grain/drink | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Incense/aromatic/spice | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Animal/quadruped | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti
- Bird | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Fish/aquatic | not located for: ALL 8
- Reptile/insect/vermin | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Place/building/terrain | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Country/region/climate | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Weather/wind | not located for: Valens; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly
- Direction | not located for: ALL 8
- Day/hour/time | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti
- Talismanic image/iconography | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Magical/ritual correspondence | not located for: ALL 8
- Node augmentation/diminution | not located for: ALL 8
- Injury/death mode | not located for: ALL 8
- Friends/enemies | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly
- Orb/timing/lifespan | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Lilly

<a id="section-9-3"></a>
### 9.3. Mars

- Fundamental nature/quality | not located for: Valens; Picatrix
- Benefic/malefic status | not located for: Valens; Abu Ma'shar; Picatrix
- Gender/sex | not located for: Valens; Abu Ma'shar; Picatrix; Ramesey
- Sect/day-night | not located for: Abu Ma'shar; Picatrix; Ramesey
- Element/humor/temperament | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Properties/form | not located for: Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- General significations/actions/events | not located for: Lilly; Ramesey
- Manners/character | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- People/social classes | not located for: Valens; Ptolemy; Picatrix; Bonatti; Lilly; Ramesey
- Family/relations | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Lilly; Ramesey
- Occupations/crafts | not located for: al-Biruni; Lilly; Ramesey
- Sciences/arts/learning | not located for: ALL 8
- Religion/spiritual | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Language | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Body/sense/organ | not located for: Abu Ma'shar; Bonatti; Lilly; Ramesey
- Bodily substance/humor | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Disease/affliction | not located for: Abu Ma'shar; Picatrix; Bonatti; Lilly
- Age/life stage | not located for: Valens; Abu Ma'shar; Picatrix; Lilly; Ramesey
- Physiognomy | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Color | not located for: Abu Ma'shar; Bonatti; Ramesey
- Taste | not located for: Ptolemy; Lilly; Ramesey
- Odor | not located for: ALL 8
- Clothing/fabric | not located for: Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Metal | not located for: Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Mineral/ore | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Stone/gem | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Tree | not located for: ALL 8
- Herb/plant/crop | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly
- Food/fruit/grain/drink | not located for: Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Incense/aromatic/spice | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Animal/quadruped | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly
- Bird | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Fish/aquatic | not located for: ALL 8
- Reptile/insect/vermin | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Place/building/terrain | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Country/region/climate | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Weather/wind | not located for: Valens; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Direction | not located for: ALL 8
- Day/hour/time | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti
- Talismanic image/iconography | not located for: ALL 8
- Magical/ritual correspondence | not located for: ALL 8
- Node augmentation/diminution | not located for: ALL 8
- Injury/death mode | not located for: ALL 8
- Friends/enemies | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly
- Orb/timing/lifespan | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Lilly

<a id="section-9-4"></a>
### 9.4. Sun

- Fundamental nature/quality | not located for: Valens; Picatrix
- Benefic/malefic status | not located for: Valens; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Gender/sex | not located for: Valens; Abu Ma'shar; Picatrix; Ramesey
- Sect/day-night | not located for: Abu Ma'shar; Picatrix; Bonatti; Ramesey
- Element/humor/temperament | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Properties/form | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- General significations/actions/events | not located for: Ptolemy; Lilly; Ramesey
- Manners/character | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Ramesey
- People/social classes | not located for: Valens; Ptolemy; Picatrix; Bonatti; Lilly; Ramesey
- Family/relations | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Lilly; Ramesey
- Occupations/crafts | not located for: ALL 8
- Sciences/arts/learning | not located for: ALL 8
- Religion/spiritual | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly
- Language | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Body/sense/organ | not located for: Abu Ma'shar; Lilly; Ramesey
- Bodily substance/humor | not located for: Valens; Ptolemy; Bonatti; Lilly; Ramesey
- Disease/affliction | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Lilly
- Age/life stage | not located for: Valens; Picatrix; Bonatti; Lilly; Ramesey
- Physiognomy | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- Color | not located for: Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Taste | not located for: Ptolemy; Abu Ma'shar; Lilly
- Odor | not located for: ALL 8
- Clothing/fabric | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Metal | not located for: Ptolemy; Abu Ma'shar
- Mineral/ore | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Stone/gem | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly
- Tree | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Herb/plant/crop | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Food/fruit/grain/drink | not located for: Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Incense/aromatic/spice | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Animal/quadruped | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly
- Bird | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Fish/aquatic | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly
- Reptile/insect/vermin | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Place/building/terrain | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Country/region/climate | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Weather/wind | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly
- Direction | not located for: ALL 8
- Day/hour/time | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix
- Talismanic image/iconography | not located for: ALL 8
- Magical/ritual correspondence | not located for: ALL 8
- Node augmentation/diminution | not located for: ALL 8
- Injury/death mode | not located for: ALL 8
- Friends/enemies | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti
- Orb/timing/lifespan | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Lilly; Ramesey

<a id="section-9-5"></a>
### 9.5. Venus

- Fundamental nature/quality | not located for: Valens; Picatrix; Bonatti
- Benefic/malefic status | not located for: Valens; Abu Ma'shar; Picatrix
- Gender/sex | not located for: Valens; Abu Ma'shar; Picatrix; Ramesey
- Sect/day-night | not located for: Abu Ma'shar; Picatrix; Ramesey
- Element/humor/temperament | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Properties/form | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- General significations/actions/events | not located for: Lilly; Ramesey
- Manners/character | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- People/social classes | not located for: Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Family/relations | not located for: Ptolemy; Picatrix; Lilly; Ramesey
- Occupations/crafts | not located for: al-Biruni; Lilly; Ramesey
- Sciences/arts/learning | not located for: ALL 8
- Religion/spiritual | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Language | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Body/sense/organ | not located for: Abu Ma'shar; Lilly; Ramesey
- Bodily substance/humor | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Disease/affliction | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Lilly
- Age/life stage | not located for: Valens; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Physiognomy | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- Color | not located for: Abu Ma'shar; Bonatti; Ramesey
- Taste | not located for: Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Odor | not located for: ALL 8
- Clothing/fabric | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Metal | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Mineral/ore | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Stone/gem | not located for: Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Tree | not located for: ALL 8
- Herb/plant/crop | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly
- Food/fruit/grain/drink | not located for: Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Incense/aromatic/spice | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Animal/quadruped | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Bird | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Fish/aquatic | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- Reptile/insect/vermin | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Place/building/terrain | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Country/region/climate | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Weather/wind | not located for: Valens; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly
- Direction | not located for: ALL 8
- Day/hour/time | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti
- Talismanic image/iconography | not located for: ALL 8
- Magical/ritual correspondence | not located for: ALL 8
- Node augmentation/diminution | not located for: ALL 8
- Injury/death mode | not located for: ALL 8
- Friends/enemies | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly
- Orb/timing/lifespan | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly

<a id="section-9-6"></a>
### 9.6. Mercury

- Fundamental nature/quality | not located for: Valens; Picatrix
- Benefic/malefic status | not located for: Valens; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Gender/sex | not located for: Valens; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- Sect/day-night | not located for: Valens; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- Element/humor/temperament | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Properties/form | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- General significations/actions/events | not located for: Lilly; Ramesey
- Manners/character | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- People/social classes | not located for: Valens; Ptolemy; Picatrix; Bonatti; Lilly; Ramesey
- Family/relations | not located for: Ptolemy; Abu Ma'shar; Picatrix; Lilly; Ramesey
- Occupations/crafts | not located for: al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Sciences/arts/learning | not located for: Valens; Ptolemy; al-Biruni; Picatrix; Lilly; Ramesey
- Religion/spiritual | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Language | not located for: ALL 8
- Body/sense/organ | not located for: Abu Ma'shar; Bonatti; Lilly; Ramesey
- Bodily substance/humor | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Disease/affliction | not located for: Valens; al-Biruni; Abu Ma'shar; Picatrix; Lilly
- Age/life stage | not located for: Valens; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Physiognomy | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- Color | not located for: Abu Ma'shar; Bonatti; Ramesey
- Taste | not located for: Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Odor | not located for: ALL 8
- Clothing/fabric | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Metal | not located for: Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Mineral/ore | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Stone/gem | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Tree | not located for: ALL 8
- Herb/plant/crop | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly
- Food/fruit/grain/drink | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Incense/aromatic/spice | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Animal/quadruped | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti
- Bird | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Fish/aquatic | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- Reptile/insect/vermin | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Place/building/terrain | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Country/region/climate | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Weather/wind | not located for: Valens; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Direction | not located for: ALL 8
- Day/hour/time | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti
- Talismanic image/iconography | not located for: ALL 8
- Magical/ritual correspondence | not located for: ALL 8
- Node augmentation/diminution | not located for: ALL 8
- Injury/death mode | not located for: ALL 8
- Friends/enemies | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly
- Orb/timing/lifespan | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Lilly

<a id="section-9-7"></a>
### 9.7. Moon

- Fundamental nature/quality | not located for: Valens; Picatrix
- Benefic/malefic status | not located for: Valens; Abu Ma'shar; Picatrix; Lilly; Ramesey
- Gender/sex | not located for: Valens; Abu Ma'shar; Picatrix; Ramesey
- Sect/day-night | not located for: Abu Ma'shar; Picatrix; Ramesey
- Element/humor/temperament | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Lilly; Ramesey
- Properties/form | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- General significations/actions/events | not located for: Ptolemy; Bonatti; Lilly; Ramesey
- Manners/character | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Ramesey
- People/social classes | not located for: Valens; Ptolemy; Picatrix; Bonatti; Lilly; Ramesey
- Family/relations | not located for: Ptolemy; Picatrix; Lilly; Ramesey
- Occupations/crafts | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Lilly; Ramesey
- Sciences/arts/learning | not located for: ALL 8
- Religion/spiritual | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Language | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Body/sense/organ | not located for: Abu Ma'shar; Lilly; Ramesey
- Bodily substance/humor | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Disease/affliction | not located for: Ptolemy; Abu Ma'shar; Picatrix; Lilly
- Age/life stage | not located for: Valens; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Physiognomy | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- Color | not located for: Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Taste | not located for: Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Odor | not located for: ALL 8
- Clothing/fabric | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Metal | not located for: Ptolemy; Abu Ma'shar; Ramesey
- Mineral/ore | not located for: Ptolemy; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Stone/gem | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Tree | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- Herb/plant/crop | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti
- Food/fruit/grain/drink | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Incense/aromatic/spice | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Animal/quadruped | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti
- Bird | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Fish/aquatic | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Ramesey
- Reptile/insect/vermin | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Bonatti; Lilly; Ramesey
- Place/building/terrain | not located for: Valens; Ptolemy; Abu Ma'shar; Bonatti; Ramesey
- Country/region/climate | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti; Lilly; Ramesey
- Weather/wind | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly
- Direction | not located for: ALL 8
- Day/hour/time | not located for: Valens; Ptolemy; Abu Ma'shar; Picatrix; Bonatti
- Talismanic image/iconography | not located for: ALL 8
- Magical/ritual correspondence | not located for: ALL 8
- Node augmentation/diminution | not located for: ALL 8
- Injury/death mode | not located for: ALL 8
- Friends/enemies | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Bonatti; Lilly
- Orb/timing/lifespan | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Lilly

<a id="section-9-8"></a>
### 9.8. North Node

- Fundamental nature/quality | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix
- Benefic/malefic status | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Ramesey
- Gender/sex | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Ramesey
- Sect/day-night | not located for: ALL 8
- Element/humor/temperament | not located for: ALL 8
- Properties/form | not located for: ALL 8
- General significations/actions/events | not located for: ALL 8
- Manners/character | not located for: ALL 8
- People/social classes | not located for: ALL 8
- Family/relations | not located for: ALL 8
- Occupations/crafts | not located for: ALL 8
- Sciences/arts/learning | not located for: ALL 8
- Religion/spiritual | not located for: ALL 8
- Language | not located for: ALL 8
- Body/sense/organ | not located for: ALL 8
- Bodily substance/humor | not located for: ALL 8
- Disease/affliction | not located for: ALL 8
- Age/life stage | not located for: ALL 8
- Physiognomy | not located for: ALL 8
- Color | not located for: ALL 8
- Taste | not located for: ALL 8
- Odor | not located for: ALL 8
- Clothing/fabric | not located for: ALL 8
- Metal | not located for: ALL 8
- Mineral/ore | not located for: ALL 8
- Stone/gem | not located for: ALL 8
- Tree | not located for: ALL 8
- Herb/plant/crop | not located for: ALL 8
- Food/fruit/grain/drink | not located for: ALL 8
- Incense/aromatic/spice | not located for: ALL 8
- Animal/quadruped | not located for: ALL 8
- Bird | not located for: ALL 8
- Fish/aquatic | not located for: ALL 8
- Reptile/insect/vermin | not located for: ALL 8
- Place/building/terrain | not located for: ALL 8
- Country/region/climate | not located for: ALL 8
- Weather/wind | not located for: ALL 8
- Direction | not located for: ALL 8
- Day/hour/time | not located for: ALL 8
- Talismanic image/iconography | not located for: ALL 8
- Magical/ritual correspondence | not located for: ALL 8
- Node augmentation/diminution | not located for: Ptolemy; al-Biruni
- Injury/death mode | not located for: ALL 8
- Friends/enemies | not located for: ALL 8
- Orb/timing/lifespan | not located for: ALL 8

<a id="section-9-9"></a>
### 9.9. South Node

- Fundamental nature/quality | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Lilly; Ramesey
- Benefic/malefic status | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Lilly; Ramesey
- Gender/sex | not located for: Valens; Ptolemy; al-Biruni; Abu Ma'shar; Picatrix; Ramesey
- Sect/day-night | not located for: ALL 8
- Element/humor/temperament | not located for: ALL 8
- Properties/form | not located for: ALL 8
- General significations/actions/events | not located for: ALL 8
- Manners/character | not located for: ALL 8
- People/social classes | not located for: ALL 8
- Family/relations | not located for: ALL 8
- Occupations/crafts | not located for: ALL 8
- Sciences/arts/learning | not located for: ALL 8
- Religion/spiritual | not located for: ALL 8
- Language | not located for: ALL 8
- Body/sense/organ | not located for: ALL 8
- Bodily substance/humor | not located for: ALL 8
- Disease/affliction | not located for: ALL 8
- Age/life stage | not located for: ALL 8
- Physiognomy | not located for: ALL 8
- Color | not located for: ALL 8
- Taste | not located for: ALL 8
- Odor | not located for: ALL 8
- Clothing/fabric | not located for: ALL 8
- Metal | not located for: ALL 8
- Mineral/ore | not located for: ALL 8
- Stone/gem | not located for: ALL 8
- Tree | not located for: ALL 8
- Herb/plant/crop | not located for: ALL 8
- Food/fruit/grain/drink | not located for: ALL 8
- Incense/aromatic/spice | not located for: ALL 8
- Animal/quadruped | not located for: ALL 8
- Bird | not located for: ALL 8
- Fish/aquatic | not located for: ALL 8
- Reptile/insect/vermin | not located for: ALL 8
- Place/building/terrain | not located for: ALL 8
- Country/region/climate | not located for: ALL 8
- Weather/wind | not located for: ALL 8
- Direction | not located for: ALL 8
- Day/hour/time | not located for: ALL 8
- Talismanic image/iconography | not located for: ALL 8
- Magical/ritual correspondence | not located for: ALL 8
- Node augmentation/diminution | not located for: Valens; Ptolemy; al-Biruni
- Injury/death mode | not located for: ALL 8
- Friends/enemies | not located for: ALL 8
- Orb/timing/lifespan | not located for: ALL 8

<a id="section-10"></a>
## 10. Coverage and Use Limits

<a id="section-10-1"></a>
### 10.1. Retained CORR-record counts by authority

- Valens: 343
- Ptolemy: 231
- al-Biruni: 983
- Abu Ma'shar: 399
- Picatrix: 457
- Bonatti: 276
- Lilly: 1419
- Ramesey: 578

- Affirmative correspondences (excluding 5 not-located research-status records): Valens 342; Ptolemy 229; al-Biruni 981; Abu Ma'shar 399; Picatrix 457; Bonatti 276; Lilly 1419; Ramesey 578; total 4,681.

<a id="section-10-2"></a>
### 10.2. Retained CORR-record counts by body

- Saturn: 924
- Jupiter: 624
- Mars: 527
- Sun: 482
- Venus: 760
- Mercury: 686
- Moon: 627
- North Node: 31
- South Node: 25

- Affirmative correspondences (excluding 5 not-located research-status records): Saturn 924; Jupiter 624; Mars 527; Sun 482; Venus 760; Mercury 686; Moon 627; North Node 29; South Node 22; total 4,681.

<a id="section-10-3"></a>
### 10.3. Negative evidence

- The original audit contains 2,509 not-located authority/body/category cells. Five retained CORR records are themselves not-located statements rather than affirmative correspondences: CORR-00343, CORR-00573, CORR-00574, CORR-01556, and CORR-01557.
- This file preserves them in 405 body/category rows, with the missing authorities named explicitly.
- `Not located` is a research-status statement, never proof that an authority or manuscript tradition has no such correspondence anywhere.

<a id="section-10-4"></a>
### 10.4. Authority asymmetry

- The authorities do not all use the same correspondence method or level of detail.
- Record counts therefore measure coverage in this dataset, not historical importance, doctrinal authority, or completeness of an author's astrology.

<a id="section-11"></a>
## 11. Operational Synthesis Protocol

When asked for a planet/node correspondence profile:

1. Identify the requested body.
2. Identify the requested category or categories.
3. Retrieve all requested authorities, or all available authorities if comparison is requested.
4. Separate repeated testimony from unique testimony.
5. Surface direct conflicts from Section 6.
6. Do not infer that unmentioned categories are absent until checking Section 9.
7. If the query is tradition-specific, privilege the requested tradition without importing other periods.
8. If the query is generic, present a testimony network rather than a harmonized pseudo-consensus.

When asked `Which planet corresponds to X?`:

1. Search Section 8 for the correspondence term.
2. Return every matching body/node with authority and category.
3. Distinguish exact textual matches from broader semantic matches.
4. If multiple bodies match, do not force a unique planetary ruler.

When asked for magical, medical, or talismanic use:

1. Preserve the historical category and authority.
2. Do not reclassify historical doctrine into modern medical/scientific fact.
3. Keep Picatrix internal variant lists separate by locus.
4. If practical instructions require content outside this correspondence file, state the dependency rather than inventing it.

<a id="section-12"></a>
## 12. Completeness and Integrity Audit

- Input file: `Planetary_and_Node_Correspondences-Compact.md`.
- Input SHA-256: `3297541dd8a2b857ae24a105f4a21c99992c25e06af3f24c2892f11d06b2b0ae`.
- Retained CORR records parsed: 4686; affirmative correspondences: 4681; not-located research-status records: 5.
- Unique CORR record IDs: 4686 (no renumbering; includes the 5 not-located research-status records).
- Bodies/nodes: 9.
- Audit categories: 45.
- Authorities: 8.
- Missing-evidence body/category rows: 405 of 405.
- Original not-located authority/body/category cells represented by the matrix: 2509.
- Record-level discrepancy notes retained: 15.
- Broad unresolved discrepancy families retained: 7.
- Mechanical repeated-testimony entries: 215.
- Search logs, research URLs, layout reconstruction instructions, and byte-restoration machinery are omitted because they do not improve routine correspondence retrieval.
- Source loci and record IDs are retained because they materially help distinguish conflicting or variant testimony.
- No correspondence was reassigned to a different planet/node, category, or authority.
- No authority-specific conflict was reconciled.

<a id="section-12-1"></a>
### 12.1. Verification limitation

- `[Verification Limitation]` This is a runtime transformation of the supplied compiled research database. It is not a new independent rereading of all eight historical source works.
- `[Verification Limitation]` The source database's negative-evidence audit reflects the research pass dated 21-09-2026. It remains a research-status snapshot.

<a id="section-13"></a>
## 13. Sources, Plugins, and Skills Used

<a id="section-13-1"></a>
### 13.1. Sources

1. `Planetary_and_Node_Correspondences-Compact.md` - sole doctrinal and correspondence-data source for this operational transformation.
2. Current Project instructions - source priority, non-reconciliation, ASCII serialization, and output conventions only.
3. Public Valens/Riley material was checked only as contextual verification that the cited translation is publicly identifiable; no external correspondence data was imported.

<a id="section-13-2"></a>
### 13.2. Plugins

1. None.

<a id="section-13-3"></a>
### 13.3. Skills

1. None.

END OF FILE: Planetary and Node Correspondences - Operational Knowledge Base
