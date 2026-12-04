# Bonatti_On_Natal_Astrology_And_The_146_Considerations_14-11-2026_04-09-24_+02-00.md

# Navigation Guide

Title: Bonatti_On_Natal_Astrology_And_The_146_Considerations_14-11-2026_04-09-24_+02-00.md

Purpose: This file merges the Project's operational reference on Bonatti's natal astrology (Treatise 9 of the Book of Astronomy) with the Project's text of Bonatti's 146 Considerations (Treatise 5) into one self-contained, US-ASCII Markdown file. It lets a reader or retrieval system find Bonatti's natal rules, their rule codes, and the related considerations in one place, with the cross-references between the two parts stated explicitly.

Scope: The file covers the complete content of both source files, the merge rules, terminology equivalences, cross-references, and inherited limitations. The file does not contain the full text of Treatise 9, any new astronomical calculation, or any new doctrinal verification beyond the cross-references in section 1.4.

Structure: The file has the following three top-level sections.

- 1. Merged File Provenance, Rules, and Cross-References
- 2. Bonatti Nativity Astrology
- 3. The 146 Considerations of Guido Bonatti

Retrieval logic: Search section 2 by rule code (for example HILAJ-0024 or SUB-0013) and section 3 by consideration identifier (for example BONATTI_146_C004) or by original source anchor. Use section 1.3 to translate terms between the two parts and section 1.4 to move between related rules and considerations. Apply section 1.6 before using any fixed-star position on a chart. Every section number is typed into its heading, and the table of contents below is maintained by hand and matches the headings of this version.

## Table of Contents

The following list gives every numbered heading of this file in order.

- 1. Merged File Provenance, Rules, and Cross-References
- 1.1. Merged File Contents and Source Files
- 1.2. Merge and Normalization Rules
- 1.3. Terminology Equivalences Between the Two Parts
- 1.4. Cross-References Between the Two Parts
- 1.5. Limitations Carried Into the Merged File
- 1.6. Rule: Recalculate Fixed-Star Positions for Every Chart
- 2. Bonatti Nativity Astrology
- 2.1. Document Identity and Navigation
- 2.1.3. Machine Navigation and Retrieval Guide
- 2.2. Attribution, Evidence Labels, and Judgment Discipline
- 2.2.1. Attribution and Source Variants
- 2.2.2. Evidence and Execution Labels
- 2.2.3. Holistic Judgment Rule
- 2.2.4. Technical Meaning of Condition Words
- 2.2.5. Limits on Judgment
- 2.2.6. Reusable Operational Primitives
- 2.2.6.1. Planet Condition (`PLANET_CONDITION`)
- 2.2.6.2. Ordered Significator Selection (`SIGNIFICATOR_CASCADE`)
- 2.2.6.3. Testimony Relation (`TESTIMONY_RELATION`)
- 2.2.6.4. Testimony Weight (`TESTIMONY_WEIGHT`)
- 2.2.6.5. Variant Branch (`VARIANT_BRANCH`)
- 2.2.6.6. Blocked Dependency (`BLOCKED_DEPENDENCY`)
- 2.3. Data Contract and Conventions
- 2.3.1. Required Inputs
- 2.3.1.1. Birth Data
- 2.3.1.2. Swiss Ephemeris Requirement and Calculation Conventions
- 2.3.2. Values to Compute Before Judging
- 2.3.2.1. Lots
- 2.3.3. Tables This Source Does Not Supply
- 2.4. Glossary of Terms
- 2.4.1. Persons and Offices (Transliteration and Meaning)
- 2.4.2. Chart Terms Used in the Source
- 2.5. Master Procedure
- 2.5.1. Overview of Master Procedure
- 2.5.2. Execution Steps for Master Procedure
- 2.5.2.1. Step 1: Intake and Gate on the Birth Moment
- 2.5.2.2. Step 2: Compute the Chart and the Derived Values
- 2.5.2.3. Step 3: Classify the Species of Nativity
- 2.5.2.4. Step 4: Hilaj, Al-Kadukhadah, and Span of Life
- 2.5.2.5. Step 5: Body and Soul
- 2.5.2.6. Step 6: House Modules
- 2.5.2.7. Step 7: Timing
- 2.5.2.8. Step 8: Synthesis
- 2.5.3. Testimony Ledger
- 2.5.3.1. Fields
- 2.5.3.2. Weight Classes
- 2.6. Preliminary Modules: Which Chart, Which Birth Moment, Which Life
- 2.6.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.6.2. Governing Beginning
- 2.6.2.1. Rules for Governing Beginning
- 2.6.3. Order of Work
- 2.6.3.1. Execution Steps for Order of Work
- 2.6.3.2. Author Scheme Recorded
- 2.6.4. Rectification of an Unknown Ascending Degree
- 2.6.4.1. Definitions for Rectification of an Unknown Ascending Degree
- 2.6.4.2. Required Inputs for Rectification of an Unknown Ascending Degree
- 2.6.4.3. Procedure for Rectification of an Unknown Ascending Degree
- 2.6.4.4. Alternative Recorded
- 2.6.4.5. Uncertainties and Limitations for Rectification of an Unknown Ascending Degree
- 2.6.5. Gestation Span and the Hour of Conception
- 2.6.5.1. Purpose of Gestation Span and the Hour of Conception
- 2.6.5.2. Exact Spans for Gestation Span and the Hour of Conception
- 2.6.5.3. Procedure for Gestation Span and the Hour of Conception
- 2.6.5.4. Uncertainties and Limitations for Gestation Span and the Hour of Conception
- 2.6.6. Species of Nativities
- 2.6.6.1. Definitions for Species of Nativities
- 2.6.6.2. Significator Set
- 2.6.6.3. Decision Sequence
- 2.6.6.4. Species 1: Abortive
- 2.6.6.5. Species 2: Nourished Briefly
- 2.6.6.6. Timing of Death in Species 2
- 2.6.6.7. Species 3: Childhood Only
- 2.6.6.8. Species 4: Youth and Beyond
- 2.6.7. Hilaj and Al-Kadukhadah
- 2.6.7.1. Definitions for Hilaj and Al-Kadukhadah
- 2.6.7.2. Step 1: Find the Hilaj
- 2.6.7.3. Recorded Disagreements on Place
- 2.6.7.4. Step 2: Find the Al-Kadukhadah
- 2.6.7.5. Step 3: Choose Greater, Middle, or Lesser Years
- 2.6.7.6. Step 4: Adjust the Years
- 2.6.7.7. Step 5: Direct the Hilaj for Accidents
- 2.6.8. Killers (Destroyers of Life)
- 2.6.8.1. Classification for Killers (Destroyers of Life)
- 2.6.8.2. The Thirteen Accidental Killers
- 2.6.8.3. Additional Killing Rules
- 2.6.9. Benefics and Malefics
- 2.6.9.1. Malefics (Seven)
- 2.6.9.2. Benefics (Eight)
- 2.6.10. Directions by Bound Lords (the Divisor)
- 2.6.10.1. Purpose of Directions by Bound Lords (the Divisor)
- 2.6.10.2. Procedure for Directions by Bound Lords (the Divisor)
- 2.6.10.3. Judgment for Directions by Bound Lords (the Divisor)
- 2.6.11. Two Direction Methods for Distance
- 2.6.11.1. Method 1: Dorothean (Simpler)
- 2.6.11.2. Method 2: Ptolemy (Following the Bounds and the Angles)
- 2.6.11.3. Uncertainties and Limitations for Two Direction Methods for Distance
- 2.7. Form, Shape, and Complexion of the Body
- 2.7.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.7.2. Method for Form, Shape, and Complexion of the Body
- 2.7.2.1. Execution Steps for Method for Form, Shape, and Complexion of the Body
- 2.7.3. Base Descriptions by Sole Significator
- 2.7.3.1. Saturn
- 2.7.3.2. Jupiter
- 2.7.3.3. Mars
- 2.7.3.4. Sun
- 2.7.3.5. Venus
- 2.7.3.6. Mercury
- 2.7.3.7. Moon
- 2.7.4. Modification by a Participant
- 2.7.4.1. Saturn with a Participant
- 2.7.4.2. Jupiter with a Participant
- 2.7.4.3. Mars with a Participant
- 2.7.4.4. Sun with a Participant
- 2.7.4.5. Venus with a Participant
- 2.7.4.6. Mercury with a Participant
- 2.7.4.7. Moon with a Participant
- 2.7.5. General Modifiers of Body Form
- 2.7.5.1. Station, Orientation, and Combustion
- 2.7.5.2. Places and Degrees
- 2.7.5.3. Ecliptic Latitude and Fatness
- 2.7.6. Modification by Quarter of the Zodiac
- 2.7.6.1. First Quarter: Aries through Gemini (Spring)
- 2.7.6.2. Second Quarter: Cancer through Virgo (Summer)
- 2.7.6.3. Third Quarter: Libra through Sagittarius (Autumn)
- 2.7.6.4. Fourth Quarter: Capricorn through Pisces (Winter)
- 2.7.7. Modification by Sign
- 2.7.7.1. Human-Shaped Signs
- 2.7.7.2. Non-Human-Shaped Signs
- 2.7.7.3. Size
- 2.7.7.4. Fat and Thin
- 2.7.7.5. Mixture
- 2.7.7.6. Closing Instruction
- 2.8. Qualities of the Soul
- 2.8.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.8.2. Faculties and Significators
- 2.8.2.1. Rules for Faculties and Significators
- 2.8.3. Definition of "Good Condition" for Soul Judgments
- 2.8.4. Step 1: General Reading by Planet Groups
- 2.8.4.1. Three Superior Planets
- 2.8.4.2. Significators in the First Station
- 2.8.4.3. Three Inferior Planets
- 2.8.4.4. Venus and Mercury
- 2.8.5. Step 2: Reading by Modality of Significators and Angles
- 2.8.6. Step 3: Dispositors of the Moon and Mercury
- 2.8.6.1. Method for Step 3: Dispositors of the Moon and Mercury
- 2.8.6.2. Baruch's Rule and Related Rules
- 2.8.7. Step 4: Qualities by the Sole Dispositor or a Joined Pair
- 2.8.7.1. Saturn as Sole Dispositor
- 2.8.7.2. Saturn Joined With Another Planet
- 2.8.7.3. Jupiter as Sole Dispositor
- 2.8.7.4. Jupiter Joined With Another Planet
- 2.8.7.5. Mars as Sole Dispositor
- 2.8.7.6. Mars Joined With Another Planet
- 2.8.7.7. Venus as Sole Significatrix
- 2.8.7.8. Venus Joined With Mercury, and Mercury Alone
- 2.8.8. Step 5: Luminaries and the Soul
- 2.8.8.1. Sun
- 2.8.8.2. Moon
- 2.9. Second House: Substance, Prosperity, and Fortune
- 2.9.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.9.2. Purpose and Inputs
- 2.9.2.1. Purpose of Purpose and Inputs
- 2.9.2.2. Required Inputs for Purpose and Inputs
- 2.9.2.3. Key Terms
- 2.9.3. Step 1: Find the Significator of Substance (Cascade)
- 2.9.3.1. Preference Rules for Step 1: Find the Significator of Substance (Cascade)
- 2.9.3.2. Part of Fortune Takes Precedence
- 2.9.3.3. Strength of the Increase When the Significator Is Found
- 2.9.3.4. Malefic and Benefic Significators
- 2.9.3.5. Complete Fortune and the Fixed Star Cor Leonis
- 2.9.4. Step 2: Find the Source of Substance (by House)
- 2.9.4.1. Additional Source Indications
- 2.9.4.2. The Part of Fortune in a Planet's Dignities
- 2.9.5. Step 3: Means of Acquisition (Lawful or Not)
- 2.9.6. Step 4: Timing Within Life
- 2.9.6.1. Thirds of Life by the Triplicity Lords
- 2.9.6.2. Time by Orientality and Position
- 2.9.6.3. Time by Houses (Periods of Life)
- 2.9.6.4. Time of Events by Direction
- 2.9.6.5. Good Rearing
- 2.9.7. Step 5: Additional Tests (Increase or Decrease)
- 2.9.7.1. Overall Weighing
- 2.9.7.2. Sect Luminary's Triplicity Lords
- 2.9.7.3. Malefics in the Places of Substance
- 2.9.7.4. Part of Fortune and Its Lord
- 2.9.7.5. Abu 'Ali's Method for the Second House
- 2.9.7.6. Lord of the Ascendant by House Position
- 2.9.7.7. Lord of the House of Substance by Position (Abu 'Ali)
- 2.9.7.8. Ptolemy's Addition: Children's Rulers and Name
- 2.10. Third House: Siblings
- 2.10.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.10.2. Required Inputs for Third House: Siblings
- 2.10.3. Step 1: Condition of the Siblings
- 2.10.4. Step 2: Number of Siblings
- 2.10.5. Step 3: Sex of the Siblings
- 2.10.6. Step 4: Concord and Dignity
- 2.10.7. Step 5: Order of Birth and Survival
- 2.10.8. Step 6: Prosperity by Age Group
- 2.11. Fourth House: Parents
- 2.11.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.11.2. Required Inputs for Fourth House: Parents
- 2.11.3. Step 1: Find the Significator of the Parents
- 2.11.4. Step 2: Length and Condition of the Father's Life
- 2.11.5. Step 3: Hilaj and Years of the Father's Life
- 2.11.6. Step 4: Length or Shortness of the Father's Life
- 2.11.7. Step 5: Kind of Death and Relations
- 2.11.8. Step 6: Condition of Both Parents (Abu 'Ali)
- 2.11.9. Step 7: Date of the Parent's Death (Ptolemy)
- 2.11.9.1. Father
- 2.11.9.2. Mother
- 2.12. Fifth House: Children
- 2.12.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.12.2. Required Inputs for Fifth House: Children
- 2.12.3. Step 1: Whether the Native Has Children
- 2.12.3.1. Annuz, Baruch, and Ptolemy
- 2.12.3.2. Particulars of the Children
- 2.12.4. Step 2: Number of Children
- 2.12.4.1. Part of Children
- 2.12.4.2. Abu 'Ali's Additional Tests
- 2.12.5. Step 3: Age at Which Children Come
- 2.12.6. Step 4: Timing and Relations
- 2.12.7. Uncertainties and Limitations for Fifth House: Children
- 2.12.7.1. Sterile-Sign Lists
- 2.13. Sixth House: Slaves, Servants, Small Animals, and Infirmities
- 2.13.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.13.2. Part A: Slaves, Servants, and Domestics
- 2.13.2.1. Required Inputs for Part A: Slaves, Servants, and Domestics
- 2.13.2.2. Judgment for Part A: Slaves, Servants, and Domestics
- 2.13.3. Part B: Flock Animals and Unridden Animals
- 2.13.3.1. Required Inputs for Part B: Flock Animals and Unridden Animals
- 2.13.3.2. Judgment for Part B: Flock Animals and Unridden Animals
- 2.13.4. Part C: Infirmities and Diseases
- 2.13.4.1. Definitions for Part C: Infirmities and Diseases
- 2.13.4.2. Required Inputs for Part C: Infirmities and Diseases
- 2.13.4.3. Step 1: General Health
- 2.13.4.4. Step 2: Mutilation and Eyes ('Umar, 'Umar al-Tabari, Abu 'Ali)
- 2.13.4.5. Step 3: Cause and Quality of Illness
- 2.13.4.6. Step 4: Timing
- 2.13.4.7. Step 5: Where in the Body
- 2.13.4.8. Step 6: Specific Impediments (Ptolemy)
- 2.13.5. Part D: Infirmities and Impediments of the Soul
- 2.13.5.1. Definitions for Part D: Infirmities and Impediments of the Soul
- 2.13.5.2. Step 1: Impediments
- 2.13.5.3. Step 2: Insanity, Epilepsy, and Demonic Passion
- 2.13.5.4. Step 3: Excess and Deviance in Venereal Acts
- 2.14. Seventh House: Marriage, Partners, and Open Enemies
- 2.14.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.14.2. Part A: Marriage
- 2.14.2.1. Required Inputs for Part A: Marriage
- 2.14.2.2. Step 1: Whether the Marriage Is Good
- 2.14.2.3. Step 2: Timing of Marriage (Age)
- 2.14.2.4. Step 3: Kind of Wife
- 2.14.2.5. Step 4: Durability and Dissolution
- 2.14.2.6. Step 5: Marriages of Women (Ptolemy)
- 2.14.2.7. Step 6: Combinations of Venus, Mars, Saturn, and Others
- 2.14.3. Part B: Partners and Associates
- 2.14.3.1. Required Inputs for Part B: Partners and Associates
- 2.14.3.2. Judgment for Part B: Partners and Associates
- 2.14.3.3. How Separation Occurs
- 2.14.4. Part C: Open Enemies
- 2.14.4.1. Required Inputs for Part C: Open Enemies
- 2.14.4.2. Judgment for Part C: Open Enemies
- 2.15. Eighth House: Death
- 2.15.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.15.2. Required Inputs for Eighth House: Death
- 2.15.3. Step 1: Occasion of Death from the Hilaj
- 2.15.4. Step 2: Natural or Violent Death
- 2.15.5. Step 3: Kind of Death by the Sole Significator
- 2.15.5.1. Saturn
- 2.15.5.2. Jupiter
- 2.15.5.3. Mars
- 2.15.5.4. Sun
- 2.15.5.5. Venus
- 2.15.5.6. Mercury
- 2.15.5.7. Moon
- 2.15.6. Step 4: Place, Manner, and Circumstances of Death
- 2.15.6.1. Place of Death (Abu 'Ali)
- 2.15.6.2. Manner by Saturn
- 2.15.6.3. Manner by Mars
- 2.15.6.4. Severity and Burial
- 2.15.6.5. Fixed Stars in the Place of Death (Ptolemy)
- 2.16. Ninth House: Religion, Knowledge, and Journeys
- 2.16.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.16.2. Part A: Religion and Faith
- 2.16.2.1. Required Inputs for Part A: Religion and Faith
- 2.16.2.2. Step 1: Which Religion
- 2.16.2.3. Step 2: Depth of Faith and Knowledge
- 2.16.2.4. Step 3: Modality of the Ninth (Abu 'Ali)
- 2.16.2.5. Step 4: Additional Indications
- 2.16.3. Part B: Pilgrimages and Long Journeys
- 2.16.3.1. Required Inputs for Part B: Pilgrimages and Long Journeys
- 2.16.3.2. Step 1: Whether and How the Native Travels
- 2.16.3.3. Step 2: Additional Indications (Abu 'Ali)
- 2.16.4. Part C: Which Planets Aid Journeys
- 2.16.4.1. Direction and Service
- 2.16.4.2. Dangers
- 2.16.4.3. Additional Indications (Abu 'Ali)
- 2.17. Tenth House: Profession, Force, Kingdom, and the Mother
- 2.17.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.17.2. Part A: Profession and Work
- 2.17.2.1. Step 1: Find the Significator of the Profession (Ptolemy, via Bonatti)
- 2.17.2.2. Step 2: Judge the Profession by the Significator's Condition
- 2.17.2.3. Step 3: Kind of Work (Ptolemy)
- 2.17.2.4. Step 4: Sign Modifiers for the Profession (Ptolemy)
- 2.17.2.5. Step 5: Standing in the Profession
- 2.17.3. Part B: Force, Prosperity, Duties, and Kingdom
- 2.17.3.1. Required Inputs for Part B: Force, Prosperity, Duties, and Kingdom
- 2.17.3.2. Step 1: Whether a King
- 2.17.3.3. Step 2: Source of Future Force (Ptolemy)
- 2.17.3.4. Step 3: Relationship With Kings and Authorities
- 2.17.3.5. Step 4: Level of Force by the Dignity of the Lord of the Part
- 2.17.3.6. Step 5: Timing and Hindrance ('Umar)
- 2.17.4. Part C: The Mother
- 2.17.4.1. Required Inputs for Part C: The Mother
- 2.17.4.2. Years of the Mother's Life
- 2.17.4.3. Status, Force, and Relations of the Mother
- 2.18. Eleventh House: Friends, Good Fortune, and Hope
- 2.18.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.18.2. Required Inputs for Eleventh House: Friends, Good Fortune, and Hope
- 2.18.3. Step 1: Choose the Significator
- 2.18.4. Step 2: Number and Quality of Friends
- 2.18.5. Step 3: Kind of Friends by the Planet Owning the Eleventh
- 2.18.6. Step 4: Durability by Modality
- 2.18.7. Step 5: Kinds of Friendship Between Two Natives (Ptolemy)
- 2.18.7.1. Harmony of Spirits
- 2.18.7.2. Joy or Sorrow
- 2.18.7.3. Profit
- 2.18.7.4. Aspects Between the Significators
- 2.18.7.5. The Four Greater Places
- 2.19. Twelfth House: Hidden Enemies and House-Wide Judgments
- 2.19.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.19.2. Part A: Hidden and Jealous Enemies
- 2.19.2.1. Required Inputs for Part A: Hidden and Jealous Enemies
- 2.19.2.2. Many Hidden Enemies
- 2.19.2.3. Few Hidden Enemies
- 2.19.2.4. Who the Hidden Enemies Are (by the al-mubtazz of the Twelfth)
- 2.19.2.5. When the Native Prevails
- 2.19.3. Part B: General Method for Judging All Twelve Houses
- 2.19.3.1. Method for Part B: General Method for Judging All Twelve Houses
- 2.19.3.2. Scope of the Planet-in-Domicile Readings
- 2.19.4. Part C: Significator of the Nativity in a Planet's Domicile
- 2.19.4.1. Saturn
- 2.19.4.2. Jupiter
- 2.19.4.3. Mars
- 2.19.4.4. Sun
- 2.19.4.5. Venus
- 2.19.4.6. Mercury
- 2.19.4.7. Moon
- 2.20. Timing Techniques
- 2.20.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.20.2. Firdaria (Planetary Periods)
- 2.20.2.1. Definitions for Firdaria (Planetary Periods)
- 2.20.2.2. Period Lengths
- 2.20.2.3. Sequence for Firdaria (Planetary Periods)
- 2.20.2.4. Sub-Periods
- 2.20.2.5. Judgment for Firdaria (Planetary Periods)
- 2.20.3. Eminence of Planets (al-Qabisi)
- 2.20.3.1. Purpose of Eminence of Planets (al-Qabisi)
- 2.20.3.2. Method A: Epicycle Position
- 2.20.3.3. Method B: Ecliptic Latitude (Stronger Than Method A)
- 2.20.3.4. Uncertainties and Limitations for Eminence of Planets (al-Qabisi)
- 2.20.4. Opening of the Gates (al-Qabisi)
- 2.20.5. The Twelve Hours of the Sun and Moon (al-Qabisi)
- 2.20.5.1. Structure of The Twelve Hours of the Sun and Moon (al-Qabisi)
- 2.20.5.2. Combust Hours
- 2.20.6. Profections
- 2.20.6.1. Definitions for Profections
- 2.20.6.2. Procedure for Profections
- 2.20.6.3. Profecting Other Points for Specific Topics
- 2.20.6.4. Combining Profection With the Revolution
- 2.20.6.5. Worked Example From the Source (Regression Fixture)
- 2.20.6.6. Mundane Profection (Not Used for Natives)
- 2.20.7. Directions of the Seven Significators
- 2.20.7.1. The Seven Significators and What Each Shows
- 2.20.7.2. Judgment for Directions of the Seven Significators
- 2.20.7.3. Directions in Annual Revolutions
- 2.20.8. Twelfth-Parts of the Signs
- 2.20.8.1. Method (Project Convention)
- 2.20.8.2. Alternative Recorded
- 2.20.8.3. Judgment for Twelfth-Parts of the Signs
- 2.20.9. Ninth-Parts of the Signs
- 2.20.9.1. Method for Ninth-Parts of the Signs
- 2.20.9.2. Tables for Ninth-Parts of the Signs
- 2.20.9.3. Worked Example From the Source
- 2.20.9.4. Judgment for Ninth-Parts of the Signs
- 2.20.10. Lord of the Orb (Planetary Hours and Houses by Year)
- 2.20.10.1. Procedure for Years 1 to 12
- 2.20.10.2. The Leftover Hours (Years Continue)
- 2.20.10.3. Uncertainties and Limitations for Lord of the Orb (Planetary Hours and Houses by Year)
- 2.20.11. Direction of a Significator (al-Qabisi's Method)
- 2.20.11.1. Purpose of Direction of a Significator (al-Qabisi's Method)
- 2.20.11.2. Units
- 2.20.11.3. Procedure by Position of the Significator
- 2.20.11.4. Uncertainties and Limitations for Direction of a Significator (al-Qabisi's Method)
- 2.21. Synthesis and Output Template
- 2.21.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- 2.21.2. Synthesis Method
- 2.21.2.1. Execution Steps for Synthesis Method
- 2.21.3. Output Template
- 2.21.3.1. Sections of a Delineation
- 2.22. Discrepancy and Gap Register
- 2.22.1. Discrepancies Within the Source
- 2.22.2. Uncertainties and Gaps
- 2.22.3. Blocked Steps
- 2.23. Runtime Retrieval Indexes
- 2.23.1. Topic Index
- 2.23.2. House Index
- 2.23.3. Planet Reverse Index
- 2.23.3.1. Sun
- 2.23.3.2. Moon
- 2.23.3.3. Mercury
- 2.23.3.4. Venus
- 2.23.3.5. Mars
- 2.23.3.6. Jupiter
- 2.23.3.7. Saturn
- 2.23.3.8. North Node
- 2.23.3.9. South Node
- 2.23.4. Condition Index
- 2.23.5. Technique Index
- 2.24. Fast Execution Recipes
- 2.24.1. Atomic factual lookup
- 2.24.2. Topical natal delineation
- 2.24.3. Predictive delineation
- 2.24.4. Variant-sensitive procedure
- 2.24.5. Blocked procedure
- 3. The 146 Considerations of Guido Bonatti
- 3.1. Document Identity and Navigation
- 3.1.1. Document Scope and Provenance
- 3.1.3. Semantic Retrieval and Citation Guide
- 3.2. Introductory Matter
- 3.2.1. Overview
- 3.2.2. Proem
- 3.2.3. Necessary Premises
- 3.3. The 146 Considerations
- 3.3.1. Consideration 1 -- To consider what moves a man to propose a Question ...
- 3.3.2. Consideration 2 -- The course the Querent should take when he goes to an Astrologer ...
- 3.3.3. Consideration 3 -- How many ways the Planets operate in Inferiors ...
- 3.3.4. Consideration 4 -- Of the causes assisting to accomplish things ...
- 3.3.5. Consideration 5 -- How many ways such states of the Moon does happen ...
- 3.3.6. Consideration 6 -- Another way of the Planets being debilitated not much different ...
- 3.3.7. Consideration 7 -- To beware of those things that lead an Artist into error ...
- 3.3.8. Consideration 8 -- To see how many Considerations thou shouldst use ...
- 3.3.9. Consideration 9 -- To consider the helpers or hinderers of a business ...
- 3.3.10. Consideration 10 -- The Fixed Stars that so hinder or help ...
- 3.3.11. Consideration 11 -- To consider the Infortunes, what they signify ...
- 3.3.12. Consideration 12 -- What the Fortunes signify ...
- 3.3.13. Consideration 13 -- What the Sun signifies ...
- 3.3.14. Consideration 14 -- What Mercury and the Moon signifies ...
- 3.3.15. Consideration 15 -- How the Planets make their Impressions on Inferiors ...
- 3.3.16. Consideration 16 -- Whether the Significator be afflicted by either of the Infortunes ...
- 3.3.17. Consideration 17 -- Whether the Planet be free from Impediment ...
- 3.3.18. Consideration 18 -- Whether a Planet is in the Angles of the Inferiors ...
- 3.3.19. Consideration 19 -- Whether the Moon be Void of Course ...
- 3.3.20. Consideration 20 -- Whether the Moon or Significator be joined to any of the Planets ...
- 3.3.21. Consideration 21 -- From what Planet the Moon separates ...
- 3.3.22. Consideration 22 -- Whom she next applies to ...
- 3.3.23. Consideration 23 -- Her condition as joined ...
- 3.3.24. Consideration 24 -- Whether a Planet be in his declension ...
- 3.3.25. Consideration 25 -- Whether a Planet be Retrograde or Stationary ...
- 3.3.26. Consideration 26 -- Whether Stationary or Retrogradation or Direction ...
- 3.3.27. Consideration 27 -- Whether the Infortunes be Significators ...
- 3.3.28. Consideration 28 -- Whether the Significator be slow ...
- 3.3.29. Consideration 29 -- Whether the Moon be in Corporal Conjunction with any Planet ...
- 3.3.30. Consideration 30 -- Whether the Significator or Moon be past 29 degrees of the Sign they are in ...
- 3.3.31. Consideration 31 -- When one Planet applies to the Conjunction of another ...
- 3.3.32. Consideration 32 -- If an Infortune be Significator, his condition ...
- 3.3.33. Consideration 33 -- Whether an Infortune be Significator ...
- 3.3.34. Consideration 34 -- On what to ground Judgment ...
- 3.3.35. Consideration 35 -- Whether a Planet be in Signs agreeable ...
- 3.3.36. Consideration 36 -- When the Infortunes signify Impediment ...
- 3.3.37. Consideration 37 -- Whether Fortunes are Significators ...
- 3.3.38. Consideration 38 -- If Significators are Cadent ...
- 3.3.39. Consideration 39 -- Whether the Significator be in Reception ...
- 3.3.40. Consideration 40 -- If an Infortune be Peregrine ...
- 3.3.41. Consideration 41 -- Whether an Infortune be Significator ...
- 3.3.42. Consideration 42 -- Whether a Fortune be Significator ...
- 3.3.43. Consideration 43 -- If Fortunes and Infortunes be in Malignant Places ...
- 3.3.44. Consideration 44 -- If the Significator be in his own House ...
- 3.3.45. Consideration 45 -- Whether Infortunes are in Angles of the Ascendant ...
- 3.3.46. Consideration 46 -- Whether the Significator be a Fortune or Infortune ...
- 3.3.47. Consideration 47 -- Whether the Significator be in his proper Light ...
- 3.3.48. Consideration 48 -- Whether if an Infortune be Significator, the evil shall be avoided ...
- 3.3.49. Consideration 49 -- Whether one of the Infortunes be Significator ...
- 3.3.50. Consideration 50 -- To consider the Ascendant or Moon ...
- 3.3.51. Consideration 51 -- Whether the Significator be Cadent ...
- 3.3.52. Consideration 52 -- When the three Inferior Planets come from under the Sun's beams ...
- 3.3.53. Consideration 53 -- Whether the Significator be under the Sun's Beams ...
- 3.3.54. Consideration 54 -- Whether one of the Superior Planets in 12 degrees distant from the Sun ...
- 3.3.55. Consideration 55 -- Whether the Significator be Peregrine ...
- 3.3.56. Consideration 56 -- Whether the Significator give virtue to any of the other Planets ...
- 3.3.57. Consideration 57 -- Whether the Significator be in the 8th from the Ascendant ...
- 3.3.58. Consideration 58 -- Whether a Significator be settled in the Sign wherein he is ...
- 3.3.59. Consideration 59 -- Whether the Significator be 15 degrees behind the cusp of an Angle ...
- 3.3.60. Consideration 60 -- Whether the Significator be in a Fixed, Moveable, or Common Sign ...
- 3.3.61. Consideration 61 -- Whether the Lord of the Ascendant and Moon be with North Node or South Node ...
- 3.3.62. Consideration 62 -- Whether the Moon be void of course ...
- 3.3.63. Consideration 63 -- Whether she be far from joining with the Infortunes ...
- 3.3.64. Consideration 64 -- Whether she be in Cancer, Taurus or Pisces ...
- 3.3.65. Consideration 65 -- Whether the Lord of the 7th be afflicted ...
- 3.3.66. Consideration 66 -- When the Infortunes threaten ill ...
- 3.3.67. Consideration 67 -- Whether any Eclipse be near ...
- 3.3.68. Consideration 68 -- In questions of sickness whether the Lord of the 7th be free ...
- 3.3.69. Consideration 69 -- In Journeys whether the Significators be equal ...
- 3.3.70. Consideration 70 -- Whether the Lord of the New or Full Moon preventional, be in any of the Angles ...
- 3.3.71. Consideration 71 -- Whereabout the Significator happens in the Figure ...
- 3.3.72. Consideration 72 -- Whether the Question be of a Journey ...
- 3.3.73. Consideration 73 -- Whether it signify good or ill ...
- 3.3.74. Consideration 74 -- Whether a Planet be Stationary to Retrogradation ...
- 3.3.75. Consideration 75 -- Whether the Moon be afflicted ...
- 3.3.76. Consideration 76 -- From what Planet the Moon separates and to whom she is joined ...
- 3.3.77. Consideration 77 -- Whether the Significator or the Moon be in opposition to their own Houses ...
- 3.3.78. Consideration 78 -- To observe the Sign signifying the thing enquired about ...
- 3.3.79. Consideration 79 -- To observe whether the Significator or the Moon be joined to Fortunes or Infortunes ...
- 3.3.80. Consideration 80 -- In what Sign the Significator of the thing enquired after is ...
- 3.3.81. Consideration 81 -- Whether the Significator be in an Angle, Succedent, or Cadent House ...
- 3.3.82. Consideration 82 -- Whether the Significator receive virtue from any Planet ...
- 3.3.83. Consideration 83 -- Whether the Fortunes and Infortunes be equally strong ...
- 3.3.84. Consideration 84 -- Whether the Fortunes be strongest ...
- 3.3.85. Consideration 85 -- Whether Part of Fortune fall well or ill ...
- 3.3.86. Consideration 86 -- Whether an Infortune behold the Significator ...
- 3.3.87. Consideration 87 -- To observe the Novenary of the Moon ...
- 3.3.88. Consideration 88 -- What Planet the Moon separates from ...
- 3.3.89. Consideration 89 -- To observe the Duodenary of the Moon ...
- 3.3.90. Consideration 90 -- Whether the Lords of the House where the Sun and Moon are, etc., are oriental ...
- 3.3.91. Consideration 91 -- Whether Mars be in an Angle ...
- 3.3.92. Consideration 92 -- Whether the Significator of death apply to the Native's Significator ...
- 3.3.93. Consideration 93 -- Of what kind of thing the Question is ...
- 3.3.94. Consideration 94 -- Whether the Significator be Cadent ...
- 3.3.95. Consideration 95 -- Whether the Planets signifying the thing enquired, joined mutually ...
- 3.3.96. Consideration 96 -- Whether the Significator and Moon be in Angles ...
- 3.3.97. Consideration 97 -- In what climate before the Question is proposed ...
- 3.3.98. Consideration 98 -- Whether the meaning of the Question be signified by conjunction or aspect ...
- 3.3.99. Consideration 99 -- What the issue of the Question will be ...
- 3.3.100. Consideration 100 -- To observe the Benevolent Fixed Stars ...
- 3.3.101. Consideration 101 -- Which is the Killing Planet or destroyer of Life, etc.
- 3.3.102. Consideration 102 -- How to find what it signifies ...
- 3.3.103. Consideration 103 -- In what House the Part of Fortune is ...
- 3.3.104. Consideration 104 -- Whether the significator be in his 7th House ...
- 3.3.105. Consideration 105 -- Whether the Infortune unfortunate be in the 7th ...
- 3.3.106. Consideration 106 -- Whether a Fortune fortunate be there ...
- 3.3.107. Consideration 107 -- Whether Mars be in the 2nd or 10th ...
- 3.3.108. Consideration 108 -- Whether any Planet behold two Houses ...
- 3.3.109. Consideration 109 -- Whether the Lord of the 5th, be in the 7th, afflicted ...
- 3.3.110. Consideration 110 -- Whether Scorpio ascend ...
- 3.3.111. Consideration 111 -- Whether South Node be in the 7th ...
- 3.3.112. Consideration 112 -- If Virgo ascend ...
- 3.3.113. Consideration 113 -- Whether any of the Infortunes be in the 9th afflicted ...
- 3.3.114. Consideration 114 -- Whether a Fortune be Lord of the 8th ...
- 3.3.115. Consideration 115 -- Whether the 8th or its Lord be afflicted ...
- 3.3.116. Consideration 116 -- Which of the Houses are afflicted ...
- 3.3.117. Consideration 117 -- In which House the South Node is ...
- 3.3.118. Consideration 118 -- In which House a Fortune fortunate is ...
- 3.3.119. Consideration 119 -- If the Lord of the 2nd be in the 7th ...
- 3.3.120. Consideration 120 -- Whether any of the Lords of the 3rd, 4th, 5th, 6th, 9th, 10th, 11th or 12th be in the 7th ...
- 3.3.121. Consideration 121 -- Whether the Moon be in the 8th ...
- 3.3.122. Consideration 122 -- Whether the Part of Fortune be in the first 10 degrees of the 4th house ...
- 3.3.123. Consideration 123 -- Whether the Sun and Moon be in conjunction ...
- 3.3.124. Consideration 124 -- To observe the Significator of substance ...
- 3.3.125. Consideration 125 -- To note what sign ascends ...
- 3.3.126. Consideration 126 -- Whether Mercury be Significator in a Nativity ...
- 3.3.127. Consideration 127 -- Whether the Lord of the Ascendant at Birth be an Infortune ...
- 3.3.128. Consideration 128 -- Whether the Ascendant be a Sign resembling man ...
- 3.3.129. Consideration 129 -- Whether the Moon be in opposition to Sun and with nebulous stars ...
- 3.3.130. Consideration 130 -- Whether the Moon be with Mercury ...
- 3.3.131. Consideration 131 -- Whether in a Man's Nativity the Luminaries be in Masculine Signs ...
- 3.3.132. Consideration 132 -- Whether Mars be corporally joined to a Fixed Star of his own nature ...
- 3.3.133. Consideration 133 -- Whether Gemini or Sagittarius ascend ...
- 3.3.134. Consideration 134 -- Whether Mars and Venus be in the 6th ...
- 3.3.135. Consideration 135 -- Whether the Lord of the Ascendant and the Moon, Jupiter, or Venus be in the ascendant ...
- 3.3.136. Consideration 136 -- Whether the Sun and Moon are in their Exaltations ...
- 3.3.137. Consideration 137 -- Whether Mercury be with Saturn ...
- 3.3.138. Consideration 138 -- Whether in a Nativity the two Infortunes are in term of the 4th house ...
- 3.3.139. Consideration 139 -- In what House the South Node is ...
- 3.3.140. Consideration 140 -- Whether the Significator be weak ...
- 3.3.141. Consideration 141 -- What gifts are bestowed by the Fixed Stars ...
- 3.3.142. Consideration 142 -- What gifts are bestowed by the Planets ...
- 3.3.143. Consideration 143 -- To observe the Method of Judging ...
- 3.3.144. Consideration 144 -- When the Significators show their intent obscurely ...
- 3.3.145. Consideration 145 -- Whether in a Diurnal Nativity Cor Leonis be in the Ascendant ...
- 3.3.146. Consideration 146 -- To observe who shall partake in the dominion with the Significators ...

# 1. Merged File Provenance, Rules, and Cross-References

## 1.1. Merged File Contents and Source Files

This merged file combines two Project reference files on the astrology of Guido Bonatti into one self-contained Markdown file created on 14-11-2026. Section 2 holds the complete content of the file Bonatti_Nativity_Astrology_27-10-2026_19-25-32_+02-00.md, which is an operational rule reference for natal astrology based on Treatise 9 (On Nativities) of Bonatti's Book of Astronomy. Section 3 holds the complete content of the file The_146_Considerations_of_Guido_Bonatti_27-10-2026_20-13-24_+02-00.md, which is the English text of Bonatti's 146 Considerations (Treatise 5 of the Book of Astronomy) for horary questions, elections, and nativities. The two source files are kept as separate parts and are not harmonized, because they derive from different treatises and different English translations.

## 1.2. Merge and Normalization Rules

The following list records every change made while merging the two source files.

- Every heading of the Bonatti Nativity Astrology file received the prefix "2.", and every heading of the 146 Considerations file received the prefix "3.", so that each source section number reappears unchanged after its new prefix (for example, source section 6.7.4 is now section 2.6.7.4, and source Consideration section 3.41 is now section 3.3.41).
- Every internal hyperlink of the Bonatti Nativity Astrology file was replaced by the plain renumbered section number, because CommonMark 0.31.2 does not generate heading anchors and the source file relied on GitHub-style generated anchors.
- The separate tables of contents of the two source files were removed, and one table of contents for the whole merged file replaces them at the start of this file.
- The two source end-of-file markers were removed, and one end-of-file marker closes this merged file.
- The pipe tables of the Topic Index and the House Index (sections 2.23.1 and 2.23.2) were converted into lists of records with the same cells in the same order, because the Project's Markdown rule does not rely on GitHub-style pipe tables.
- The metadata records of the Bonatti Nativity Astrology file (formerly section 2.1.1, whose number is not reused) were later removed, because they described the source file's GitHub-style anchors and heading levels, which no longer apply. The root metadata record of the 146 Considerations file was placed in a fenced code block so that its line structure is preserved exactly; the two SHA-256 checksum fields and the integrity note of the 146 Considerations root record were later removed, because the file does not need them and the supplied checksum could not be verified.
- The raw HTML anchors of the 146 Considerations file were removed; each original source anchor identifier is kept as a plain line ("Original source anchor") directly under the heading it marked, and the anchors that the earlier restructuring had generated (such as section-3-1) were dropped because they named an obsolete numbering.
- The 409 HTML citation comments (which two source sentences in section 3.1 still described as preserved; those mentions were removed) of the 146 Considerations file (block-level keys of the form cite:bonatti_146_considerations|chapter|block) were removed as retrieval noise; the chapter identifiers they contained remain available in the original source anchors, and the consideration identifiers (BONATTI_146_C001 to BONATTI_146_C146) remain in each section.
- The 146 Considerations text was converted to US-ASCII: curly quotation marks became straight quotation marks, dashes between words became a double hyphen (--), dashes between numbers became a hyphen, the degree sign became the word "degrees", a minute sign after a number became the word "minutes", and "e contra" lost its accent. The Bonatti Nativity Astrology file was already US-ASCII.
- Eight evident letter-for-digit extraction errors in the 146 Considerations text were repaired, each of which printed the lowercase letter l in place of the digit 1: six ordinals in the opening sentences of Considerations 104, 105, 106, 125, 128, and 146 now read 104th, 105th, 106th, 125th, 128th, and 146th, and two fixed-star positions in Consideration 100 now read 1 degrees 03 minutes (Taurus) and 9 degrees 01 minutes (Taurus).
- Four sentences that described the removed navigation of the source files were updated to point to the merged numbering: one sentence in section 2.24.2 now cites section 2.5.3, and the sentences in section 3.1.3 now cite sections 3.2, 3.3, and the merged table of contents.
- The source wordings for the lunar nodes were replaced throughout sections 2 and 3 and in the table of contents: "Head of the Dragon", "Dragon's Head", and "the Head" became "North Node", and "Tail of the Dragon", "Dragon's Tail", and "the Tail" became "South Node" (combined phrases such as "the Dragon's Head or Tail" became "the North Node or South Node"). The fixed-star names "Head of Algol", "Head of Aries", "Head of Gemini", and "Devil's Head" were not changed, because they do not name the lunar nodes.
- Passages of section 3 that are not Bonatti's own words are marked inline in parentheses where they stand, with three short labels: "Lilly's note, not Bonatti" (notes by William Lilly, the 1676 editor, in Considerations 2, 53, 59, 74, 97, 132, and 142), "Coley's note, not Bonatti" (the note by Henry Coley, the translator, in Consideration 99), and "Later footnote, not Bonatti" (footnotes of a later edition in Considerations 16, 43, 71, 76, 104, 132, 139, and 145). The wording of these passages is unchanged; separate note paragraphs were joined to the end of the paragraph they followed.
- In Consideration 100, the letters V, T, and R (planet symbols printed in a symbol font) were replaced by Jupiter, Venus, and the Moon, which are the planets those symbols stand for.
- The section numbers in each record of the Technique Index (section 2.23.5) were recomputed from the rule codes printed in that record, replacing section numbers that the source had inherited from an earlier numbering and that did not match its headings; the lead-in of section 2.23.5 explains the method.
- The five chapter metadata blocks of the 146 Considerations file and its archival contents listing (formerly section 3.1.4, whose number is not reused) were removed as retrieval noise; the original source anchors remain.
- The bibliographic paragraph and the two external catalogue links in section 3.1.1 were removed, so that the file does not depend on outside references.
- In the example of Consideration 16, the abbreviated angular unit "54 min." was spelled out as "54 minutes", and in Consideration 110 the parenthesis opened before "the Exaltation of Jupiter" and left unclosed in the source was closed after the inner parenthesis.
- No rule text, rule identifier, consideration identifier, or doctrinal statement was otherwise changed, and no content was added inside sections 2 and 3 except the lead-in sentences that introduce converted blocks, the [Inference] lead-in of section 2.23.5, the short labels of the notes and footnotes, and the merge note in Consideration 100.

## 1.3. Terminology Equivalences Between the Two Parts

The two parts use different English renderings for several of the same technical terms, and the following list records the equivalences needed to search across both parts.

- The lunar nodes are called the North Node and the South Node throughout this merged file. The source files called the North Node "the Head of the Dragon" or "the Head" (section 2) and "the Dragon's Head" (section 3), and called the South Node "the Tail of the Dragon" or "the Tail" (section 2) and "the Dragon's Tail" (section 3); those wordings were replaced (see section 1.2).
- The giver of years is called "al-kadukhadah" (also "alcochoden") in section 2 and "Alcocoden" in section 3 (Consideration 141).
- The heart of the Sun is called "kasmimi" or "cazimi" in section 2 and "Cazimi", "Zaminium", or "Zamini Solis" in section 3 (Considerations 53, 112, and 130).
- [Interpretation] The dominant planet over a place is called "al-mubtazz" in section 2; section 3 uses "Almuten" in Consideration 124 for what appears to be the same office.
- The fixed star Regulus is called "Cor Leonis" in section 2 (rule SUB-0038) and "Cor Leonis" or "Regulus" in section 3 (Consideration 145).

## 1.4. Cross-References Between the Two Parts

The following list connects rules in section 2 with considerations in section 3 that treat the same matter; each connection names its evidence, and connections that are not stated by either source are labeled.

- Rule SIB-0013 (section 2.10.4) refers to "the ways of effecting" listed in Bonatti's earlier treatise on the Considerations and marks the list as a [Blocked Step]. Consideration 4 (section 3.3.4) lists the sixteen ways (from Profection, called Alchecohol, to the ill-affected Moon, called Gnaymel). Treatise 9 refers here to the 4th Consideration, so section 3.3.4 supplies the list that rule SIB-0013 lacks.
- The discrepancy register in section 2.22.1 records the number of ways as "14 in one place and 16" without explanation. The two numbers come from two authorities: 'Umar counts 14 conditions, while Bonatti, following Sahl, uses 16.
- [Discrepancy] Rule FIRD-0008 (section 2.20.2.2) states that the source omits Jupiter's firdaria years and infers 12 years from the stated total of 75. The full text of Treatise 9 (Chapter 3 of the Twelfth House) states Jupiter's firdaria years as 12 explicitly. The number 12 in rule FIRD-0008 is therefore correct, but the number is not omitted from the treatise.
- Rule SUB-0038 (section 2.9.3.5) and Consideration 145 (section 3.3.145) both give Cor Leonis a window of 1 degree before the cusp line to 3 degrees after it in the Ascendant or the Midheaven, with an exalted rise followed by a bad end.
- [Inference] Rule SUB-0038 also cites "fixed stars of the malefic nature" that Bonatti says he listed earlier and marks the list as a [Blocked Step]; Considerations 99 and 100 (sections 3.3.99 and 3.3.100) list malefic and benefic fixed stars by sign and degree, but neither source states that these are the list Bonatti meant.
- The killing planets of rules KILL-0001 to KILL-0013 (section 2.6.8) correspond to Consideration 101 (section 3.3.101) on the cutter-off of life.
- Rule SIB-0040 (section 2.10.7) on the North Node and the South Node in the domicile of siblings corresponds to Considerations 111, 117, and 139 (sections 3.3.111, 3.3.117, and 3.3.139) on the South Node by house.
- Rules SOULIMP-0009 and SOULIMP-0010 (section 2.13.5.3) on epilepsy and insanity when the Moon and Mercury are not united correspond to Consideration 130 (section 3.3.130).
- Rules SOULIMP-0018 to SOULIMP-0023 (section 2.13.5.4) on luminaries, Venus, and Mars in masculine or feminine signs correspond to Consideration 131 (section 3.3.131).
- Rules DEATH-0047 and DEATH-0056 (sections 2.15.6.3 and 2.15.6.5) on beheading by Mars or the significator at the Head of Algol correspond to Consideration 132 (section 3.3.132).
- Rule RELIG-0014 (section 2.16.2.3) on Mercury in Capricorn or Aquarius aspected by Saturn corresponds to Consideration 126 (section 3.3.126).

## 1.5. Limitations Carried Into the Merged File

The following list records limitations of the source content that the merge did not resolve.

- The source lists in the Planet Reverse Index (section 2.23.3) end with "...." because the source truncates them; the merge reproduces the truncation as printed.
- The headings of the 146 Considerations end with "..." because the source abbreviates them; the merge reproduces the abbreviations as printed.
- [Assumption] Latin and other non-English terms in both parts are kept as printed without added English translations, because they are already written in ASCII letters and most are glossed in their own sentences.

## 1.6. Rule: Recalculate Fixed-Star Positions for Every Chart

This rule applies to every fixed star used anywhere in this file, in both parts.

- Fixed stars move forward in tropical ecliptic longitude because of the precession of the equinoxes. The rate is about 50.3 arcseconds per year (50.2882 arcseconds per Julian year at the epoch J2000.0), which is about 1 degree every 71.6 years, commonly rounded to 1 degree every 72 years.
- The movement is continuous: a star does not jump once every 72 years; it advances a little every year, and 72 years is only the time it needs to advance about 1 degree.
- Every fixed-star degree printed in this file is valid only for the epoch at which it was written (Bonatti's time, the 1676 translation, or a later edition), so a printed degree must never be compared directly with a chart.
- For every chart, recalculate the ecliptic longitude and latitude of each named fixed star for the date and time of that chart, using Swiss Ephemeris (the Project convention), before testing any conjunction, orb, latitude condition, or cusp window.
- This rule governs the fixed-star rules HILAJ-0073, KILL-0008, SUB-0038, CHILD-0008, CHILD-0010, HEALTH-0039, MAR-0070, DEATH-0047, and DEATH-0054 to DEATH-0057 in section 2, and Considerations 9, 10, 99, 100, 124, 129, 132, and 145 in section 3.
- Example: Consideration 132 (section 3.3.132) places Algol at 24 degrees 17 minutes of Taurus, which was true only for the epoch of the edition that wrote it; Algol's position for a chart must be recalculated for the chart's date.
- [Blocked Step] Considerations 99 and 100 (sections 3.3.99 and 3.3.100) list stars by sign and degree without naming them, and they do not state the epoch of those degrees, so those stars cannot be identified or recalculated from this file alone; do not apply their printed degrees to a chart.

# 2. Bonatti Nativity Astrology

This reference contains traditional natal astrology doctrine attributed to Guido Bonatti unless a rule explicitly names another authority. Named authorities and materially different methods remain separate and are not harmonized. Project calculation conventions are identified as project conventions and are not attributed to Bonatti.

## 2.1. Document Identity and Navigation

### 2.1.3. Machine Navigation and Retrieval Guide

- For scope, attribution, terminology, and evidence labels, read Sections 2.2 through 2.4.
- For chart inputs, judgment procedure, and initial life and rectification methods, use Sections 2.3, 2.5, and 2.6.
- For body, mind, and topical house methods, use Sections 2.7 through 2.19.
- For timing techniques, use Section 2.20; read its source-specific methods and limitations rather than combining unrelated procedures.
- For synthesis, discrepancy handling, runtime indexes, and short execution recipes, use Sections 2.21 through 2.24.
- A source rule identifier in backticks is a stable local retrieval key; preserve its original spelling and attribute the rule to Bonatti or the explicitly named authority.
- All numerical section references in the following source text and indexes are mapped to the current numbering; source passages are not amended doctrinally.
- When a section is retrieved separately, include its heading, scope and input requirements where provided, locally relevant rule IDs, and method-specific uncertainty or blocked-step qualifications.

## 2.2. Attribution, Evidence Labels, and Judgment Discipline

### 2.2.1. Attribution and Source Variants

- Unless a rule names another authority, the operative doctrine is attributed to Bonatti.
- When a rule names Ptolemy, Dorotheus, 'Umar, 'Umar al-Tabari, Abu 'Ali, al-Qabisi, al-Kindi, Masha'allah, Sacerdos, Baruch, Annuz, Bernardus, Remigius, Vettius Valens, Papiensis, Sahl, ad-Dawla, al-Mansur, or another authority, preserve that attribution as part of the rule.
- When two authorities differ, retain each rule as a separate branch and do not reconcile them unless the source itself does so.
- [Verification Limitation] Where a statement is explicitly flagged as possibly editorial rather than authorial, retain that uncertainty and do not attribute it categorically to Bonatti.

### 2.2.2. Evidence and Execution Labels

- [Assumption]: a value or reading adopted because required inputs or the text are silent.
- [Uncertainty]: the text is ambiguous, incomplete, or may be corrupt.
- [Discrepancy]: two source or method statements materially conflict; state each separately.
- [Verification Limitation]: a claim or attribution cannot be fully checked from the available material.
- [Error]: an error identified in the source or in a calculation.
- [Blocked Step]: a required calculation, table, formula, or input is unavailable; do not substitute an unstated method.
- [Inference]: a conclusion derived by arithmetic or rule application rather than stated directly by the source.
- [SOURCE_DOCTRINE]: source-derived Bonatti doctrine unless another authority is explicitly named.
- [SOURCE_VARIANT]: a materially distinct authority-specific or method-specific branch preserved by the writings.
- [PROJECT_CONVENTION]: a calculation or implementation rule imposed by the current project rather than by Bonatti.
- [DERIVED_INFERENCE]: equivalent to [Inference] for deterministic arithmetic or logical output.

### 2.2.3. Holistic Judgment Rule

- Never base a major judgment on one placement when corroborating or contradicting testimony exists. Bonatti repeatedly instructs the reader to combine significators and weigh them by more and less.
- Begin with sect, the luminaries, the Ascendant and its Lord, the Midheaven and its Lord, and the principal significators. Then apply the topic modules.
- Record corroboration and material counter-testimony for each judgment. Give the technical judgment first, then concrete manifestations. Do not extend beyond testimony.

### 2.2.4. Technical Meaning of Condition Words

- "Free," "fortunate and strong," "well disposed," "not impeded": the planet is free from the impediments the source lists (retrogradation, combustion, corporal conjunction or malefic aspect by square or opposition, cadence, peregrine status, its own fall, descension, or detriment, being void in course, being besieged by the two malefics) and is in a good or dignified place.
- "Impeded," "badly disposed," "unfortunate": the planet suffers one or more of those impediments.
- "Good condition" for soul readings: oriental in the world and from the Sun, angular, not otherwise impeded (see section 2.8.3.).
- "Reception": one planet receiving another in a dignity the received planet occupies (domicile, exaltation, or two lesser dignities, as the source uses the term).
- "Lighter": faster. A planet that is lighter joins a slower (heavier) one.
- When no qualifier appears, the source's default is a benefic well disposed.

### 2.2.5. Limits on Judgment

- Do not invent numerical probabilities. Give timing only to the precision the method supports.
- Do not use the treatise's moral or religious characterizations of the native as additional testimony; they are recorded as the source's delineations.
- The treatise describes violent, sexual, and religious matters frankly. Report them as the source's doctrine without softening or amplifying, and without adding evaluation.

### 2.2.6. Reusable Operational Primitives

#### 2.2.6.1. Planet Condition (`PLANET_CONDITION`)

- Evaluate essential dignity/debility, house/angularity, sect/hayz where applicable, speed and motion, station, solar condition, oriental/occidental state in the sense required by the rule, benefic/malefic assistance or affliction, reception, besiegement, void-in-course status where applicable, and any topic-specific impediments.
- Do not replace a source-specific definition of "free," "good condition," "impeded," or similar wording with this generic primitive when the source supplies a narrower checklist.

#### 2.2.6.2. Ordered Significator Selection (`SIGNIFICATOR_CASCADE`)

- When a module supplies an ordered list of candidates, test them in that order unless the module explicitly directs comparison of strength before selection.
- Stop at the first valid candidate only where the module states or implies a true fallback cascade; otherwise retain all qualifying significators and weigh them.

#### 2.2.6.3. Testimony Relation (`TESTIMONY_RELATION`)

- `confirming`: supports the judgment currently under review.
- `contradicting`: materially pushes the judgment in the opposite direction.
- `uncertain`: cannot be classified because the source, calculation, or dependency is unresolved.

#### 2.2.6.4. Testimony Weight (`TESTIMONY_WEIGHT`)

- Use Strong / Moderate / Weak as qualitative classes only. Consider significator importance, dignity, angularity, repetition, precision, direct topical relevance, and whether a testimony is primary or merely modifying.
- Never convert these classes into invented numerical probabilities.

#### 2.2.6.5. Variant Branch (`VARIANT_BRANCH`)

- If the writings preserve materially different procedures, calculate or delineate each applicable branch separately.
- Do not average, harmonize, or silently choose a branch unless the user or controlling project convention selects one.

#### 2.2.6.6. Blocked Dependency (`BLOCKED_DEPENDENCY`)

- Stop only the dependent calculation, identify exactly what is missing, and continue with unaffected modules.
- A missing table or formula is not permission to import an unstated one.

## 2.3. Data Contract and Conventions

### 2.3.1. Required Inputs

#### 2.3.1.1. Birth Data

- Date in DD-MM-YYYY, time of birth to the best available precision, and place (latitude and longitude). The treatise defines birth as the moment two thirds of the child has emerged; using the moment of full emergence causes no perceptible error.
- Time zone: use the historically correct offset and daylight-saving treatment for the place and date; give a numeric UTC offset whenever the instant matters.
- Whether the time is certain, approximate, or unknown. If not certain, run section 2.6.4. before anything else.
- The sex of the native (the treatise's marriage and several soul rules vary by sex).
- The governing chart-specific data source, when one exists. It controls chart-specific values and must not be silently replaced by generic defaults.

#### 2.3.1.2. Swiss Ephemeris Requirement and Calculation Conventions

[PROJECT_CONVENTION] Use Swiss Ephemeris exclusively for every astronomical or ephemeris-dependent calculation. If Swiss Ephemeris is unavailable, report [Blocked Step]; do not use another ephemeris, table, approximation, or fallback. For a non-Natus chart, every required chart setting and location input must be explicitly supplied by the user or the governing chart source; do not import Natus-specific defaults.

- Astronomical frame, zodiac, apparent/true setting, equinox/ecliptic reference, node type, house system, geographic coordinates, and civil-time treatment must follow the governing chart input. If a required non-Natus setting is absent, mark the dependent calculation [Blocked Step].
- Dignities: domicile, exaltation, Dorothean triplicity (day and night rulers by element and sect, with the participating ruler), Egyptian bounds (project-canonical tables only), Chaldean faces (10-degree faces in the order Mars, Sun, Venus, Mercury, Moon, Saturn, Jupiter), detriment, fall, peregrine.
- Twelfth-parts: twelve-fold projection (12 times D projected from 0 degrees of the natal sign).
- Antiscia: solstitial reflection across 0 degrees Cancer and 0 degrees Capricorn. Contra-antiscia: equinoctial reflection across 0 degrees Aries and 0 degrees Libra.
- Orbs: Sun 15 degrees, Moon 12, Saturn 9, Jupiter 9, Venus 7, Mars 7, Mercury 7. Planet-to-planet effective orb is the mean of the two orbs. For angles, Nodes, Lots, fixed stars, and similar points: 5 degrees maximum unless a technique specifies narrower.
- Date serialization: DD-MM-YYYY for full dates; DD-MM-YYYY HH:MM:SS[.ffffff] plus a numeric offset for datetimes. Do not use year-first formats.

### 2.3.2. Values to Compute Before Judging

For every planet and point, compute and record (as a table the later steps read):

- Ecliptic longitude, sign, degree within sign, and house under the explicitly selected governing house system for the Sun, Moon, Mercury, Venus, Mars, Jupiter, Saturn, any required lunar nodes, the Ascendant, Midheaven, seventh cusp, fourth cusp, and all cusps. If the house system or node type required for a non-Natus chart is not supplied, mark the dependent calculation [Blocked Step].
- Ecliptic latitude (for the latitude and "elevation" rules), speed, and direction (direct, retrograde, stationary), with the first and second station identified.
- Sect of the nativity (diurnal or nocturnal); whether the planet is in its own hayz; solar phase, elongation, visibility (oriental or occidental in the world and from the Sun), combustion, under the beams, cazimi; the 20-degree and 7-day conditions some rules use.
- Essential dignities and debilities of each planet at its own degree; Lords of the bound, triplicity, and face for each relevant degree.
- Aspects with orb, exactness, application or separation, and dexter or sinister direction; reception; besiegement; void in course.
- The prenatal syzygy (conjunction or prevention) nearest before birth: its degree, sign, time, Lord, and whether the nativity is conjunctional or preventional.
- Right ascensions, oblique ascensions at the birth latitude, semi-arcs, and seasonal hour lengths for directions (derived from Swiss Ephemeris positions and obliquity with standard spherical formulas; state the method and precision).
- Planetary day and hour of birth (project convention).
- Fixed stars named by the source (Aldebaran (Cor Tauri), Antares (Cor Scorpionis), Regulus (Cor Leonis), Algol (Head of Algol), the Pleiades, Adhafera, and others named in section 2.13.4.8. and section 2.15.6.5.) with ecliptic longitude and latitude of date.

#### 2.3.2.1. Lots

- The treatise names these Lots: Part of Fortune, Part of Substance, Part of Siblings, Part of Fathers, Part of the Mother, Part of Children, Part of Infirmities, Part of Slaves, Part of Marriage (also called Part of Betrothal), Part of Enemies, Part of Death (and Part of the Death of the Mother), Part of Faith (also called Part of Knowledge), Part of Journeys (Part of Pilgrimage), Part of Friends, Part of the Kingdom (Part of the Native's Work and Kingdom), and Part Azemena.
- The only Lot formula this source gives is the Part of the Mother: by day taken from Venus to the Moon, by night the reverse, projected from the Ascendant.
- [Blocked Step] The formulas (and sect reversals) for all other Lots are not in this source. Use the project's Lots material. Do not invent formulas.

### 2.3.3. Tables This Source Does Not Supply

- [Blocked Step] The greater, middle, and lesser years of each planet. Needed for any numerical span of life (section 2.6.7.5.).
- [Blocked Step] The Lot formulas other than the Part of the Mother.
- [Blocked Step] The list of the "ways of effecting and detriment" of matters (cited in section 2.10.4.).
- [Blocked Step] The writings do not supply the Egyptian bound table. [PROJECT_CONVENTION] Use the project-canonical bounds when executing a rule that requires them.
- [Blocked Step] Al-Qabisi's procedure for the western half in section 2.20.11.
- [Blocked Step] The Ptolemaic mean-course and epicycle data for the method in section 2.20.3.2.

## 2.4. Glossary of Terms

### 2.4.1. Persons and Offices (Transliteration and Meaning)

- Hilaj (Arabic transliteration): the planet or point giving the root of life ("the giver of life"). Bonatti: it gives life formally.
- Al-kadukhadah (Persian-derived transliteration; Arabic form used in the source; translation as glossed in the source: the divisor and giver of years). Also rendered alcochoden in the source. Bonatti: it gives life effectively (the number of years).
- Al-mubtazz (Arabic transliteration; translation: the prevailing or dominant planet): the planet strongest by dignities over a place or point. The source treats each dignity as counting one and does not assign points; it differs from the later scoring notion.
- Almudabit (Arabic transliteration; translation: the administrator or manager): the strongest significator by multitude of dignities, used in the second species of nativities.
- Jarbakhtar (Persian-derived transliteration; translation as glossed in the source: the divisor): the Lord of the bound through which the Ascendant is directed.
- Salkhuday (Persian-derived transliteration; translation as used in the source: participator or co-helper in the accidents of each year): the Lord of the profected sign.
- Dasturiya (Persian-derived transliteration; no translation given in the source). The source's editor identifies it with Ptolemy's doruphoria (Greek transliteration; translation: spear-bearing, bodyguard), a condition of planets attending a luminary.
- Kasmimi (Arabic transliteration; translation: the heart of the Sun, cazimi): a planet within about the Sun's heart.
- Jawzahirr (Arabic transliteration; translation: the node, the point of zero ecliptic latitude): used for latitude rules.
- Hayz (Arabic transliteration; the source writes haym; translation: condition of sect and gender): a masculine planet in a masculine sign above the earth in a diurnal figure, a feminine planet in a feminine sign below the earth in a nocturnal figure, as the source states it.
- Al-'ittisal (Arabic transliteration; translation: connection, conjunction or application) and al-'insiraf (Arabic transliteration; translation: turning away, separation).
- Azemena (Arabic-derived transliteration; translation: an inseparable or chronic infirmity such as lameness, as the source uses it).
- Firdariah (Persian-derived transliteration; translation: disposed years, as the source glosses it).
- At-tasirat (Arabic-derived transliteration as it appears in the source; translation: [Uncertainty] not given in the source; context is the "turning around" of directions).
- Al-bust (Arabic transliteration as the source uses it for the twelve-hour periods after a conjunction; translation: [Uncertainty] not given in the source).
- Ad-darijan (Arabic-derived transliteration; translation: the decan or face division).
- Nawbahrat (Arabic-derived transliteration, noted by the source's editor; translation: the ninth-part division).

### 2.4.2. Chart Terms Used in the Source

- Conjunctional nativity: the preceding syzygy was a conjunction of the luminaries (new Moon). Preventional nativity: the preceding syzygy was a prevention (opposition, full Moon).
- Angle, succeedent, cadent: places by angularity; succeedents follow angles; cadents fall from them. In the source, "angles" often means the quadrant cusps of the figure; its editor notes that Bonatti uses the Latin word for house to mean quadrant houses in some places and domicile in others.
- Oriental and occidental: each has two senses: in the world (above or below the horizon, eastern or western quarters) and from the Sun (rising before or after the Sun).
- Elevated over: to stand higher in the source's ordering (see section 2.20.3.).
- Besieged: a planet with a malefic on each side (for example the Moon with malefics in the first and seventh houses in the source's usage).
- Void in course: a planet that completes no aspect before leaving its sign (used for the Moon).
- The four quarters of the zodiac and the four quarters of the lunar month are both used; Ptolemy calls the first and third lunar quarters "oriental" and the second and fourth "western."
- Masculine signs: Aries, Gemini, Leo, Libra, Sagittarius, Aquarius. Feminine signs: Taurus, Cancer, Virgo, Scorpio, Capricorn, Pisces. Accidentally masculine houses: first, third, fifth, seventh, ninth, eleventh.
- Movable signs: Aries, Cancer, Libra, Capricorn. Fixed: Taurus, Leo, Scorpio, Aquarius. Common (bicorporeal): Gemini, Virgo, Sagittarius, Pisces.
- Signs of human form: Gemini, Virgo, Libra, the first half of Sagittarius, Aquarius.

## 2.5. Master Procedure

### 2.5.1. Overview of Master Procedure

- [`MASTER-0001`] Run the steps in order. Each step has a gate: if the gate fails, stop or fall back as stated.
- [`MASTER-0002`] For a narrow question, run the steps needed for that question, but always run Steps 1 through 4 first. For a comprehensive delineation, run every step.
- [`MASTER-0003`] Log every test as a line in the testimony ledger (section 2.5.3.).

### 2.5.2. Execution Steps for Master Procedure

#### 2.5.2.1. Step 1: Intake and Gate on the Birth Moment

1. [`MASTER-0004`] Collect and validate inputs (section 2.3.1.).
2. [`MASTER-0005`] Gate: if the birth time is uncertain, run section 2.6.4. and record the resulting Ascendant degree and hour as [Assumption] or as a confirmed result. If the birth time is unknown, report [Blocked Step] for every time-dependent module.

#### 2.5.2.2. Step 2: Compute the Chart and the Derived Values

1. [`MASTER-0006`] Compute every item in section 2.3.2. with Swiss Ephemeris.
2. [`MASTER-0007`] Determine sect, the prenatal syzygy and whether the nativity is conjunctional or preventional.
3. [`MASTER-0008`] Compute the Lots needed, from project material (section 2.3.2.1.).
4. [`MASTER-0009`] Gate: if any required Lot formula or table is missing, mark the dependent modules [Blocked Step] and continue with the rest.

#### 2.5.2.3. Step 3: Classify the Species of Nativity

1. [`MASTER-0010`] Run section 2.6.6.
2. [`MASTER-0011`] Gate: species 1, 2, or 3 gives short-life judgments with stated timing; report them and continue with the other modules as conditional on survival [Assumption]. Species 4 proceeds to Step 4.

#### 2.5.2.4. Step 4: Hilaj, Al-Kadukhadah, and Span of Life

1. [`MASTER-0012`] Run section 2.6.7. (find the hilaj, find the al-kadukhadah by both methods, choose greater, middle, or lesser years, adjust years).
2. [`MASTER-0013`] Gate: a numerical span requires the planetary year tables (section 2.3.3.). Without them, give only the placement of the years (greater, middle, lesser, or months, weeks, hours, days) and the adjustments.
3. [`MASTER-0014`] Run section 2.6.8. and section 2.6.9. to classify killers and benefics and malefics.

#### 2.5.2.5. Step 5: Body and Soul

1. [`MASTER-0015`] Run section 2.7.
2. [`MASTER-0016`] Run section 2.8.

#### 2.5.2.6. Step 6: House Modules

[`MASTER-0017`] Run in order or as the question requires:

- [`MASTER-0018`] Second house: section 2.9.
- [`MASTER-0019`] Third house: section 2.10.
- [`MASTER-0020`] Fourth house: section 2.11.
- [`MASTER-0021`] Fifth house: section 2.12.
- [`MASTER-0022`] Sixth house: section 2.13.
- [`MASTER-0023`] Seventh house: section 2.14.
- [`MASTER-0024`] Eighth house: section 2.15.
- [`MASTER-0025`] Ninth house: section 2.16.
- [`MASTER-0026`] Tenth house: section 2.17.
- [`MASTER-0027`] Eleventh house: section 2.18.
- [`MASTER-0028`] Twelfth house and the judgment of planets in domiciles: section 2.19.

[`MASTER-0029`] The first house is served by the body and soul modules (Step 5).

#### 2.5.2.7. Step 7: Timing

1. [`MASTER-0030`] Bound directions (divisor): section 2.6.10.
2. [`MASTER-0031`] Directions of the seven significators and al-Qabisi's method: section 2.20.7. and section 2.20.11.
3. [`MASTER-0032`] Firdaria: section 2.20.2. Profections: section 2.20.6. Lord of the orb: section 2.20.10. Twelfth-parts and ninth-parts: section 2.20.8. and section 2.20.9.
4. [`MASTER-0033`] Other techniques named in the treatise: eminence (section 2.20.3.), the opening of the gates (section 2.20.4.), and the twelve hours (section 2.20.5.).
5. [`MASTER-0034`] [PROJECT_CONVENTION] This knowledge base itself contains only the timing systems encoded in these writings. When the wider project adds other traditional timing systems, keep their testimony separately attributed and prefer convergence; do not make a substantive prediction from one isolated timing indicator when corroborating systems are available.

#### 2.5.2.8. Step 8: Synthesis

1. [`MASTER-0035`] Build the testimony ledger (section 2.5.3.).
2. [`MASTER-0036`] Synthesize across topics and timing (section 2.21.).
3. [`MASTER-0037`] Check the discrepancy register (section 2.22.) for any conflict that affects a judgment.

### 2.5.3. Testimony Ledger

#### 2.5.3.1. Fields

[`MASTER-0038`] For every rule applied, record:

- [`MASTER-0039`] The module and rule (by section number in this file).
- [`MASTER-0040`] The authority the source names, if any.
- [`MASTER-0041`] The input values used (planet, sign, degree, house, aspect, orb, dignity).
- [`MASTER-0042`] The conclusion the rule gives, stated as the source states it.
- [`MASTER-0043`] Relation: confirming, contradicting, or uncertain, relative to the judgment under consideration.
- [`MASTER-0044`] Weight (classified by dignity, angularity, repetition, aspect precision, and significator importance; no numerical probabilities).
- [`MASTER-0045`] Labels: any [Assumption], [Uncertainty], [Discrepancy], or [Blocked Step] that applies.

#### 2.5.3.2. Weight Classes

- [`MASTER-0046`] Strong: the significator is angular, dignified, repeated across several rules, with a precise aspect.
- [`MASTER-0047`] Moderate: present in some of those respects.
- [`MASTER-0048`] Weak: incidental, cadent, peregrine, or isolated.
- [`MASTER-0049`] When tests in different modules give opposite results for the same matter, record both and state which is weightier by these classes; do not average.

## 2.6. Preliminary Modules: Which Chart, Which Birth Moment, Which Life

### 2.6.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: establish a usable birth figure, classify the species of nativity, determine life significators, and prepare life-span/direction procedures.
- Requires: birth time status, planetary positions, angles/cusps, prenatal syzygy, dignities, aspects, sect, and the project tables explicitly called by a rule.
- Outputs: rectified/accepted birth moment status, species, Hilaj candidate/status, al-kadukhadah branch results, killers/benefics/malefics, and direction inputs.
- Stop conditions: unresolved birth time blocks time-dependent modules; missing planetary-year tables block a numerical life-span total but not the classification of year class or modifiers.

### 2.6.2. Governing Beginning

#### 2.6.2.1. Rules for Governing Beginning

- [`BEGIN-0001`] Two beginnings exist for any person: the first beginning (the falling of the seed into the womb) and the second beginning (the nativity).
- [`BEGIN-0002`] Use the nativity chart for every accident of the native from the hour of birth to the end of life. The nativity is the complete beginning and the certain one; the first beginning is incomplete and untrustworthy as a source of the native's later accidents.
- [`BEGIN-0003`] A chart for the falling of the seed concerns only the conceived child in the womb, from conception to birth. Knowledge of it is obtained by a question (an interrogation chart), not by the nativity chart.
- [`BEGIN-0004`] The condition and disposition of the stars at the hour of birth is the container; the native's dispositions are the contained; the contained is moved by the container and drawn to its being, unless free will works against it.
- [`BEGIN-0005`] Nourishment is read through the Lords of the triplicity of the Ascendant. The status of life and everything in the native's being is prognosticated through the direction of the Lords of the bounds.

### 2.6.3. Order of Work

#### 2.6.3.1. Execution Steps for Order of Work

1. [`ORDER-0001`] Fix the degree of the Ascendant first (see section 2.6.4.). Nothing else is reliable until this is certain.
2. [`ORDER-0002`] Classify the nativity among the four species (see section 2.6.6.).
3. [`ORDER-0003`] If the native is of the fourth species, find the hilaj and the al-kadukhadah and compute the span of life (see section 2.6.7.).
4. [`ORDER-0004`] Judge the form and shape of the body, then the qualities of the soul (see section 2.7. and section 2.8.).
5. [`ORDER-0005`] Judge the houses in order (the first house is served by the body and soul modules; see the house modules from section 2.9. onward).
6. [`ORDER-0006`] Apply the timing techniques (see section 2.20.).

#### 2.6.3.2. Author Scheme Recorded

- [`ORDER-0007`] Ptolemy's order of topics: form and shape of the body; infirmities and impediments of the body; qualities of the soul and its accidents; fortune and misfortune; kingdom, exaltation, and loftiness; works; marriage and the duration of time with the spouse; children; close relationships with men and friends; pilgrimages; manner of death.
- [`ORDER-0008`] Bonatti's chosen order: the signification of the houses from the first through the twelfth. Bonatti states his order reaches the same end as Ptolemy's by a different path.
- [`ORDER-0009`] Ptolemy's division of accidents: before birth (for example siblings who already exist or will be born later); at the hour of birth (sex; twins or more; monstrous forms; those who do not thrive); after birth (quantity of life, given by the hilaj and the al-kadukhadah; quality of life, varied by the dispositions and directions of the Lords of the bounds of the nativity figure).

### 2.6.4. Rectification of an Unknown Ascending Degree

#### 2.6.4.1. Definitions for Rectification of an Unknown Ascending Degree

- [`RECT-0001`] The Ascendant degree of a nativity is the degree of the sign on the eastern line when the child is born, the umbilical cord having been severed.
- [`RECT-0002`] A child is born when two thirds have emerged from the mother and one third remains hidden. If the Ascendant is fixed at the moment the last third emerges, no perceptible error results.
- [`RECT-0003`] A conjunctional nativity is one whose preceding syzygy was a conjunction (new Moon). A preventional nativity is one whose preceding syzygy was a prevention (opposition, full Moon).
- [`RECT-0004`] Al-mubtazz (Arabic transliteration; translation: the dominant or prevailing one, as used for the planet with greatest dignity in a place).

#### 2.6.4.2. Required Inputs for Rectification of an Unknown Ascending Degree

- [`RECT-0005`] The best available estimate of the hour of birth (astrolabe preferred; quadrant, waterclock, or reports from midwives or attendants acceptable).
- [`RECT-0006`] The latitude of the birthplace, for ascensions of the region.
- [`RECT-0007`] The positions of the planets and the twelve cusps for the estimated hour.

#### 2.6.4.3. Procedure for Rectification of an Unknown Ascending Degree

1. [`RECT-0008`] Compute the planets for the estimated hour, verify their places, compute the twelve cusps, and erect the figure by the ascensions of the region.
2. [`RECT-0009`] Find the degree of the prenatal syzygy:
    - [`RECT-0010`] If conjunctional, use the degree of the conjunction of the luminaries nearest to the birth.
    - [`RECT-0011`] If preventional, use the degree of the luminary that was above the earth at the hour of the prevention.
    - [`RECT-0012`] If one luminary was on the eastern horizon and the other on the western horizon, the eastern one is preferred and its degree is the degree of the prevention.
3. [`RECT-0013`] Find the al-mubtazz of that degree by domicile, exaltation, bound, triplicity, and relationship with the Sun. If all of these significators are impotent, impeded, or unfortunate, use the Lord of the face.
4. [`RECT-0014`] Choose the operative significator:
    1. [`RECT-0015`] The Lord of the domicile is preferred to all others if he aspects the degree or is in it.
    2. [`RECT-0016`] If he does not, the Lord of the exaltation is preferred to him and to all others if he aspects it or is in it.
    3. [`RECT-0017`] If neither does, the Lord of the triplicity if he aspects or is in it.
    4. [`RECT-0018`] If he does not, the Lord of the bound by the same conditions.
    5. [`RECT-0019`] Do not judge by this order alone. Compare the strengths of all of them first. The one with more strengths in the degree is preferred, unless another's aspect works to the contrary.
    6. [`RECT-0020`] If all aspect equally, the one with more dignities is the significator.
    7. [`RECT-0021`] If they stand in different degrees or minutes, take the one whose degrees-within-its-sign are nearer to the degree of the angle (if it is in an angle), or nearer to the Sun (if it is oriental).
    8. [`RECT-0022`] If that does not decide, take the one nearer to the first or last degree of the bound it occupies.
    9. [`RECT-0023`] If all are equal in strength and dignity, take the one nearer by aspect or presence.
5. [`RECT-0024`] Determine which angle cusp (Ascendant, Midheaven, seventh, or fourth) the chosen al-mubtazz is nearest to.
6. [`RECT-0025`] Apply the test:
    - [`RECT-0026`] If it is nearest the Ascendant cusp and the number of degrees it has traveled in its sign equals the number of degrees of the Ascendant sign's degree in the tentative figure, the tentative Ascendant is confirmed.
    - [`RECT-0027`] If they differ, discard the tentative Ascendant degree. Make the Ascendant degree equal in number to the degrees of the al-mubtazz, and construct the other houses from it.
    - [`RECT-0028`] If it is nearest the Midheaven cusp, make its degree the degree of the Midheaven and construct the angles and other houses from it. Judge the seventh and fourth cusps likewise.
7. [`RECT-0029`] Find the hour and minute at which the confirmed degree (or the confirmed angle cusp degree, or the nadir of the Ascendant) was ascending. That is the hour of birth.
8. [`RECT-0030`] Recompute the planets for that hour and construct the houses by the ascensions of the region. This is the natural Ascendant.
9. [`RECT-0031`] If working from the Midheaven degree, begin from the beginning of Capricorn and operate by the direct circle, reducing the Ascendant into equal degrees, or find it by the circle of the region beginning from the start of Aries to the sought degree.

#### 2.6.4.4. Alternative Recorded

- [`RECT-0032`] Papiensis: the degree in which the Moon stood at the hour of the falling of the seed is the Ascendant degree of the nativity, and conversely.

#### 2.6.4.5. Uncertainties and Limitations for Rectification of an Unknown Ascending Degree

- [`RECT-0033`] [Uncertainty] The test in step 6 compares "the number of degrees traveled in the sign" of the al-mubtazz with the Ascendant degree. The text does not state whether minutes must also match or what tolerance applies.
- [`RECT-0034`] [Discrepancy] Step 2 uses the degree of the luminary above the earth (Ptolemy, as cited by Bonatti) for a prevention, while 'Umar, as cited in the hilaj chapter, uses the degree in which the Moon stood at the prevention.

### 2.6.5. Gestation Span and the Hour of Conception

#### 2.6.5.1. Purpose of Gestation Span and the Hour of Conception

[`GEST-0001`] Compute the date and the Ascendant of the falling of the seed from a known birth date. This module supports the conception chart and Papiensis's alternative in section 2.6.4.4. It does not govern judgment of the native.

#### 2.6.5.2. Exact Spans for Gestation Span and the Hour of Conception

- [`GEST-0002`] Greater span: 283 days from the falling of the seed to birth.
- [`GEST-0003`] Middle span: 273 days.
- [`GEST-0004`] Lesser span: 258 days.

#### 2.6.5.3. Procedure for Gestation Span and the Hour of Conception

1. [`GEST-0005`] Establish the Moon at the hour of the falling of the seed, or at a question made after conception.
2. [`GEST-0006`] Choose the span:
    - [`GEST-0007`] Moon in the upper part of her epicycle, moving from east to west: greater span.
    - [`GEST-0008`] Moon in the lower part of her epicycle, moving from west to east, and exactly 90 degrees from the degree she held at the falling of the seed (or from the then-ascending degree): middle span.
    - [`GEST-0009`] Moon exactly in the Ascendant degree of the falling of the seed: lesser span.
    - [`GEST-0010`] Moon distant by more or less than the stated 90 degrees: a span between the greater and middle.
    - [`GEST-0011`] Moon above the earth, distant from the east or west by more than 5 degrees: a span between the middle and lesser.
3. [`GEST-0012`] If the Moon is directly opposite the degree ascending at the falling of the seed, an error of one month is possible. 'Ali's correction: take the degrees between the setting degree and the Moon, double them, divide by 24; the quotient is days and the remainder below 24 is hours (the Moon passes one degree in two equal hours by mean motion). Add these days and hours to the lesser span. The sum is the stay in the womb.
4. [`GEST-0013`] Subtract the stay from the date and time of birth to obtain the date and time of conception. If an intercalary day intervenes, add 5 hours and 59 minutes, and compute the Moon for that moment by the tables. The degree then ascending is the Ascendant of the falling of the seed.
5. [`GEST-0014`] If the Moon is below the earth moving from east to west: take the degrees and minutes between the ascending degree and the Moon, divide by 24 as above, add the result to the middle span, subtract the total from the birth date and time, compute the Moon for the resulting moment, and find the Ascendant as above.

#### 2.6.5.4. Uncertainties and Limitations for Gestation Span and the Hour of Conception

- [`GEST-0015`] [Uncertainty] Step 5 is ambiguous about which ascending degree is used and whether the span is iterated; the source gives no worked example.

### 2.6.6. Species of Nativities

#### 2.6.6.1. Definitions for Species of Nativities

[`LIFE-0001`] The four species (determinations), as given by the ancient authorities:

1. [`LIFE-0002`] Abortive: born dead or half dead, or living too briefly to take any nourishment.
2. [`LIFE-0003`] Nourished briefly: takes nourishment, but life does not last long enough for any perceptible benefit.
3. [`LIFE-0004`] Childhood only: takes nourishment and lives for a month or for years, but does not pass the years of childhood, and if passing them does not reach long life.
4. [`LIFE-0005`] Youth and beyond: takes nourishment and reaches youth, sometimes old age. A subgroup of this species reaches decrepit age and dies of old age (Bonatti cites a relative who lived 120 years).

#### 2.6.6.2. Significator Set

[`LIFE-0006`] Collect the following for testing (all four species use this set):

- [`LIFE-0007`] The degree of the Ascendant and its Lord.
- [`LIFE-0008`] The Lords of the triplicity of the Ascendant degree (first, second, and third).
- [`LIFE-0009`] The other angles and their Lords.
- [`LIFE-0010`] The degrees of the luminaries and their Lords.
- [`LIFE-0011`] Abu 'Ali: the Lords of the triplicity of the Sun by day and of the Moon by night; Jupiter; Venus; the diurnal and nocturnal planets according to the sect of the nativity.
- [`LIFE-0012`] The Part of Fortune and its Lord.
- [`LIFE-0013`] The Lord of the conjunction or prevention that preceded the birth.
- [`LIFE-0014`] The al-mubtazz of these places, meaning the planet strongest among them by multitude of dignities.

#### 2.6.6.3. Decision Sequence

1. [`LIFE-0015`] Test species 1 (section 2.6.6.4.). If it does not apply, test species 2 (section 2.6.6.5.), then species 3 (section 2.6.6.7.).
2. [`LIFE-0016`] If none of the first three applies and the significators are free, the nativity is of the fourth species (section 2.6.6.8.).

#### 2.6.6.4. Species 1: Abortive

- [`LIFE-0017`] If only one planet is strongest among the significators, and it is cadent from the Ascendant (or only from the angles) with a malefic in the same degree impeding it, the native dies before taking nourishment.
- [`LIFE-0018`] The same follows if the Ascendant degree is impeded: a malefic in it without dignity there, or a malefic in square or opposition to it.
- [`LIFE-0019`] The same follows if the degree of the luminaries is impeded.
- [`LIFE-0020`] Ptolemy (different emphasis, not contrary): if the luminary that holds authority by sect is impeded, and the Ascendant degree is impeded, and the Lords of the degrees of the luminaries recede from the angles, the native will not taste anything until he dies. The hour is when the luminaries reach a malefic.
- [`LIFE-0021`] Other ancients: if all three Lords of the triplicity recede from the angles, the luminaries and their Lords recede, and the syzygy and its Lord recede, the native will die without taste of nourishment, or will not be a human, or will be born with unnatural signs (extra, missing, or transposed limbs).
- [`LIFE-0022`] Continuing the same condition: if all significators are cadent and a malefic impedes the Lord of the Ascendant, the Moon, or the al-mubtazz of those places, or the al-mubtazz is itself a malefic, the native will be a wild animal of the forest (for example a wolf), unwilling to associate with people.
- [`LIFE-0023`] If benefics and malefics share charge, especially with Mercury having dignity in these places, the creature associates with people ('Umar: like dogs).
- [`LIFE-0024`] Bonatti reports his own observations of malformed and animal births as illustrations; they are not additional rules.

#### 2.6.6.5. Species 2: Nourished Briefly

1. [`LIFE-0025`] Identify the strongest significator by dignities; this planet is called the almudabit (Arabic transliteration; translation: the administrator or manager, in the sense of the governing planet).
2. [`LIFE-0026`] If the almudabit is cadent from the angles and a malefic is in charge over it with some distance between them, the native takes some nourishment and lives until the almudabit reaches the malefic, or the malefic reaches it, by body or aspect, degree by degree.
3. [`LIFE-0027`] Convert the distance into time according to the malefic's condition:
    - [`LIFE-0028`] Malefic impeded in an angle and in a fixed sign: years equal to the degrees of distance.
    - [`LIFE-0029`] Malefic in a succeedent and in a common sign: months.
    - [`LIFE-0030`] Malefic in a cadent and in a movable sign: days.
4. [`LIFE-0031`] Corrections:
    - [`LIFE-0032`] Malefic in an angle and in a common sign: subtract one sixth of those years.
    - [`LIFE-0033`] Malefic in a succeedent and in a movable sign: subtract one fourth of those months.
    - [`LIFE-0034`] Malefic in a cadent and in a movable sign: subtract one third of those days.
5. [`LIFE-0035`] If a benefic stands in place of the malefic:
    - [`LIFE-0036`] In a cadent and in a common sign: prolongs the days by one sixth.
    - [`LIFE-0037`] In a cadent and in a fixed sign: prolongs them by one fourth.
    - [`LIFE-0038`] In a cadent and in a movable sign: prolongs them by one third.
6. [`LIFE-0039`] Apply the same method to the Ascendant degree, and to the degree of the Moon if she is joined to a malefic.
7. [`LIFE-0040`] If all or most of the significators are cadent, the native will taste food but will not be nourished.
8. [`LIFE-0041`] If one of the Lords of the triplicity of the Ascendant stands in the cusp of the Ascendant, tenth, eleventh, or fifth, or Jupiter or Venus stands there free from malefics, nourishment is signified, but without a determined length unless other testimonies give it.
9. [`LIFE-0042`] If those significators are impeded, examine the Lords of the triplicity of the Part of Fortune and judge by their nature and by the Sun's aspect to the Part. Judge the same from the Lords of the triplicity of the prenatal syzygy.
10. [`LIFE-0043`] If the Moon is besieged by the two malefics, one in the first house and one in the seventh, the life will be short.

#### 2.6.6.6. Timing of Death in Species 2

1. [`LIFE-0044`] Direct the Ascendant degree to the body of the impeding malefic, or to its square or opposition, giving a day, a month, or a year to each degree according to whether the significators indicate days, months, or years.
2. [`LIFE-0045`] If the native has already passed a year, use profections: one year to each 30 degrees in equal degrees, one month to each 2 degrees 30 minutes, one day to each 5 minutes, and an hour to approximately each 12 seconds. When the count ends the native dies.
3. [`LIFE-0046`] 'Umar: check at that hour whether certain benefics are in angles or in their own dignities, or look to the planet most worthy in the Ascendant degree and the Part of Fortune; according to its strength or weakness the life will reach years, months, or days, by the donation of that planet from its lesser years.
4. [`LIFE-0047`] Dorotheus: if the three Lords of the triplicity of the Ascendant are cadent, the native will not be nourished, especially with Saturn in an angle in nocturnal nativities and Mars in diurnal ones. The hour of death is when the profection of some year arrives at the angles, with the malefic in that angle, when the year comes to an angle where the light of the malefic's square aspect falls. If the native does not die in the first year he continues to live as his chart allows.
5. [`LIFE-0048`] 'Umar (attributed to the Book of Likenesses; Latin title Liber Similitudinum, translation: Book of Likenesses): with multiple al-mubtazzes, if one is impeded the native dies and the other cannot suffice to keep him alive. With three Lords and one impeded, the native lasts but his life is not prolonged. With four and one impeded, or two and one useful, the child remains longer but life is not prolonged. If three are impeded, even with the other strong, the native does not live unless a strong benefic aspects the significator of the nativity, more strongly if the Moon is impeded and not received. If she is free and received, the shortness of life is prolonged.

#### 2.6.6.7. Species 3: Childhood Only

- [`LIFE-0049`] Conditions: there is no hilaj or al-kadukhadah from the nativity, and the Lord of the Ascendant, the luminaries, and the Lords of the domiciles they occupy are free of retrogradation, combustion, corporal conjunction with the malefics, malefic square and opposition, and of the Lords of the domiciles in which the malefics stand. They may still be cadent from the angles, or impeded in the angles.
- [`LIFE-0050`] Judgment: the native stays in the world and is nourished, but life is not prolonged. It hardly or never extends beyond twelve years. He dies earlier by the number of degrees between the Lord of the Ascendant and the angle from which it is cadent.
- [`LIFE-0051`] 'Umar al-Tabari: defer judgment until the Ascendant completes one orb, giving one year per sign (twelve years), because of the cadence of the significators.
- [`LIFE-0052`] Whenever the orb of the Ascendant reaches the bodies of the malefics, or a square or opposition of any of them, fear for the native until the Ascendant has run through one orb.
- [`LIFE-0053`] After one orb has passed, direct from the Ascendant, giving one year to each degree by the ascensions of the region of birth, until the direction arrives at the malefics, as in species 2.

#### 2.6.6.8. Species 4: Youth and Beyond

- [`LIFE-0054`] Conditions: the native has a hilaj and al-kadukhadah, and all significators in section 2.6.6.2. are free.
- [`LIFE-0055`] Proceed to section 2.6.7.

### 2.6.7. Hilaj and Al-Kadukhadah

#### 2.6.7.1. Definitions for Hilaj and Al-Kadukhadah

- [`HILAJ-0001`] Hilaj (Arabic transliteration; translation: no direct translation is given in the source; function: the giver or root of life; Bonatti states it gives life formally).
- [`HILAJ-0002`] Al-kadukhadah (Persian-derived transliteration; translation as used in the source: the divisor and giver of years; Bonatti states it gives life effectively).
- [`HILAJ-0003`] Neither suffices without the other, as neither man nor woman alone suffices for generation.
- [`HILAJ-0004`] Also named in the source: the alcochoden (Latin rendering of the same office).

#### 2.6.7.2. Step 1: Find the Hilaj

[`HILAJ-0005`] Follow this order:

1. [`HILAJ-0006`] Diurnal nativity: test the Sun.
    - [`HILAJ-0007`] Sun in the first, eleventh, or tenth house: fit, whether in a masculine or feminine sign.
    - [`HILAJ-0008`] Sun in the seventh, eighth, or ninth house: fit only in a masculine sign.
    - [`HILAJ-0009`] 'Umar: the Sun (or any other place used as hilaj) is fit only if one of the Lords of its domicile, exaltation, triplicity, bound, or face aspects it. Abu 'Ali's view on the face is recorded in the source. If none of those Lords aspects it, the Sun is unfit.
2. [`HILAJ-0010`] If the Sun is unfit, test the Moon: fit if in an angle or succeedent, in a feminine sign, with one of the Lords of those four dignities aspecting her.
3. [`HILAJ-0011`] Preventional nativity: seek the hilaj next from the Part of Fortune. Conjunctional nativity: seek it next from the ascending degree, which signifies the hilaj if one of the significators or the Moon aspects it, and it is placed before the Part of Fortune.
4. [`HILAJ-0012`] If the ascending degree is not suitable, test the Part of Fortune: it is hilaj if it is with the hilaj or with the Ascendant degree.
5. [`HILAJ-0013`] If none is fit, use the degree of the conjunction (conjunctional nativity) or the degree of the prevention (preventional nativity). 'Umar uses, for the prevention, the degree in which the Moon stood then.
6. [`HILAJ-0014`] If none of the significators of the Lords aspects the degrees tested, the hilaj is made useless and the native will have a short life.

#### 2.6.7.3. Recorded Disagreements on Place

- [`HILAJ-0015`] Ptolemy: the hilaj is not sought in the eighth house (the Ascendant gives no help, it is a dark place, and it does not aspect the Ascendant). The ninth house is acceptable (of the triplicity of the Ascendant, the Sun rejoices there, it is the Sun's foundation). A well-disposed Sun in the ninth gives a good, honest, durable life.
- [`HILAJ-0016`] Dorotheus: the hilaj is not sought from the eighth, nor from the seventh unless in masculine signs. The Sun in these two houses is not fit in feminine signs. In nocturnal nativities the Sun is hilaj in places opposite these masculine signs. Ptolemy does not mention the sex of the signs.
- [`HILAJ-0017`] Bonatti's resolution: follow Dorotheus if possible, as safer, without discarding Ptolemy's opinion. If the Sun by day is not in masculine signs in these places, it is unfit; seek the hilaj from the Moon.
- [`HILAJ-0018`] Moon: fit in an angle or succeedent regardless of the sex of the sign. In a woman's nativity she is more useful in a feminine sign; in a man's, in a masculine sign. All agree she is fit in the third house. On the ninth house: Dorotheus is not certain (she is impeded there); Ptolemy allows it only in a feminine sign.
- [`HILAJ-0019`] 'Umar: if the Moon is not in these places and the nativity is conjunctional, seek the hilaj from the Ascendant degree. If preventional, seek it from the Part of Fortune (called the Ascendant of the Moon) and place the Ascendant degree last. The sages put the Part of Fortune first in a prevention because the Moon then holds the whole of her light and rules the night; in a conjunction begin from the Ascendant because the Moon is deprived of her light.
- [`HILAJ-0020`] If the Part of Fortune signifies the hilaj and stands in an angle or succedent, disregard the sex of the sign.
- [`HILAJ-0021`] If the hilaj is sought from the Ascendant degree and the Ascendant is not impeded, it is hilaj even if the Part of Fortune is not there. 'Umar: its cadence or not does not matter, because the Ascendant is itself an angle.
- [`HILAJ-0022`] 'Umar: if the Sun, Moon, Part of Fortune, and Ascendant are all unfit, look at the degree of the syzygy. Whichever of the Sun, Moon, Lord of the Ascendant, or benefics aspects it, and is in an angle or succedent, is the hilaj, disregarding the sex of the sign.

#### 2.6.7.4. Step 2: Find the Al-Kadukhadah

[`HILAJ-0023`] Candidates: the Lord of the domicile, exaltation, bound, and triplicity of the hilaj degree.

[`HILAJ-0024`] Method A (Part 2, first chapter): the candidate closer to the hilaj degree by aspect or conjunction, whether the aspect is forward or backward, is the al-kadukhadah. If all aspect equally, the one stronger in his own place with equal dignity. If one has more dignities, he is preferred provided he aspects the degree, even if another with only one dignity is closer.

[`HILAJ-0025`] Method B (Part 2, second chapter): test in this order, choosing the first that projects rays to the hilaj degree itself.

1. [`HILAJ-0026`] Lord of the bound.
2. [`HILAJ-0027`] Lord of the domicile.
3. [`HILAJ-0028`] Lord of the exaltation.
4. [`HILAJ-0029`] Lord of the triplicity.
5. [`HILAJ-0030`] Lord of the face, lastly and weakly.

[`HILAJ-0031`] [Discrepancy] Method A ranks by proximity; Method B ranks by a fixed dignity order starting with the bound. The source does not reconcile them. Report both results when they differ.

[`HILAJ-0032`] Tie-breaks, applied in order:

1. [`HILAJ-0033`] Among candidates aspecting equally, more dignities prevail (two beat one, three beat two).
2. [`HILAJ-0034`] Equal in dignity count: the one in an angle or succedent.
3. [`HILAJ-0035`] Both angular or succedent: the one nearer the cusp.
4. [`HILAJ-0036`] Still equal: the one in his own dignity over one peregrine or of lesser dignity.
5. [`HILAJ-0037`] Still equal: the oriental one.
6. [`HILAJ-0038`] All oriental: the one nearer the Sun, cosmically or heliacally rising, provided not combust.
7. [`HILAJ-0039`] If the Sun stands on the eastern line, it is preferred to the rest.

[`HILAJ-0040`] Participator rule: a planet in the Ascendant or the Midheaven, not more than 3 degrees ahead of the cusp line or 5 degrees behind it, is made a participator with the hilaj whether or not it has dignity there. With a dignity, it is stronger than any planet outside those places, even if the outside planet has one or two more dignities. Without a dignity, its participation is weak.

[`HILAJ-0041`] Additional rules:

- [`HILAJ-0042`] Dorotheus: a superior planet that is oriental, in the kasmimi of the Sun (Arabic transliteration; translation: the heart of the Sun, cazimi), or before its second station, or after it by the space it can travel in seven days, with some dignity in the place of the hilaj and otherwise well disposed, can supply the hilaj and al-kadukhadah unless the Lord of the bound of the hilaj degree works against it.
- [`HILAJ-0043`] Ptolemy: an aspect is one strength. A planet with three dignities, even without aspect, is stronger than one with a single dignity that aspects. The more worthy ruler has more dignities in the Ascendant, the places of the luminaries, the Part of Fortune, and the syzygy degree. A planet with dignity in three or four of these places, or at least two, is set up as the al-mubtazz over the nativity.
- [`HILAJ-0044`] Abu 'Ali: if the Sun is the hilaj and stands in Aries or Leo with no Lord of his five dignities aspecting him, he is both hilaj and al-kadukhadah. The same holds for the Moon in Taurus or Cancer.

#### 2.6.7.5. Step 3: Choose Greater, Middle, or Lesser Years

1. [`HILAJ-0045`] Greater years: the al-mubtazz is oriental, in an angle, in its own hayz (Arabic transliteration; translation: condition of sect and gender, meaning a masculine planet in a masculine sign above the earth, a feminine planet in a feminine sign below the earth), in one of its own dignities, in the Ascendant or tenth house.
2. [`HILAJ-0046`] Middle years (Ptolemy): oriental, in a succeedent (especially the eleventh), in one of its own dignities, and free from impediments.
3. [`HILAJ-0047`] Lesser years: cadent, even if otherwise free.
4. [`HILAJ-0048`] If cadent and otherwise impeded (retrograde, in opposition to its own domicile or exaltation, peregrine, or besieged by the two malefics), it gives months in place of years, or perhaps weeks.
5. [`HILAJ-0049`] If also combust, it gives hours in place of years, or at most days.
6. [`HILAJ-0050`] Abu 'Ali: all angles are equal for greater years, all succedents for middle years, all cadents for lesser years.

[`HILAJ-0051`] [Blocked Step] The numerical greater, middle, and lesser years of each planet are not given in this source text. A project source or another table must supply them before a numerical span of life can be computed.

#### 2.6.7.6. Step 4: Adjust the Years

[`HILAJ-0052`] Benefic aspect:

- [`HILAJ-0053`] A benefic that aspects the al-kadukhadah by trine or sextile, or is joined to it corporally, and is made fortunate and strong, adds its own lesser years, and so many months as its middle years.
- [`HILAJ-0054`] If it does not receive him under those conditions, it adds its lesser years, and so many days as its lesser years.
- [`HILAJ-0055`] The same applies if the benefic receives him from a square or opposition.
- [`HILAJ-0056`] If the benefic is impeded, it adds months according to the number of its lesser years.

[`HILAJ-0057`] Malefic aspect:

- [`HILAJ-0058`] A malefic aspecting from square or opposition, or joined corporally, subtracts from its own years according to the number of its lesser years.
- [`HILAJ-0059`] If it is made fortunate and strong it subtracts only one third of its lesser years.
- [`HILAJ-0060`] Mars is the most harmful malefic.
- [`HILAJ-0061`] Mercury is convertible: with increasing planets he adds his lesser years; with decreasing planets he subtracts the same amount.

[`HILAJ-0062`] Nodes:

- [`HILAJ-0063`] Al-Kindi: the North Node within 12 degrees before or after the al-kadukhadah subtracts one fourth of its years (Bonatti states he has not proven this). The South Node does harm, more so with the Moon than with another significator.

[`HILAJ-0064`] Other alteration:

- [`HILAJ-0065`] The native's years may also be altered by children who come after him, or by the surviving one, as years are altered by revolutions (see the father chapter, section 2.11.4.).

#### 2.6.7.7. Step 5: Direct the Hilaj for Accidents

1. [`HILAJ-0066`] Direct the hilaj to the rays of the malefics (square, opposition, corporal conjunction in one sign, and even trine and sextile).
2. [`HILAJ-0067`] Convert distance to time: one year per degree of distance by the oblique ascensions of the region, one month per 5 minutes, six days per minute, one day per 10 seconds, one hour per 25 thirds.
3. [`HILAJ-0068`] When the hilaj arrives at a malefic, or at a degree where a malefic or its ray stood at birth:
    - [`HILAJ-0069`] If the hilaj or the al-kadukhadah is badly disposed, the accidents are burdened and severe.
    - [`HILAJ-0070`] If no benefic projects a ray to that place, and that year is the last of the years given by the al-kadukhadah, the native dies in that year, month, day, and hour, by the kind of death the giver of years signified.
    - [`HILAJ-0071`] The prediction of death is strongest and most certain if the malefic also impedes the Lord of the Ascendant of the nativity, the Lord of the Ascendant of the revolution of that year, and the Lord of the profection of the same year, or if it and another malefic impede all those significators.
    - [`HILAJ-0072`] One remedy exists: if the malefic's ecliptic latitude differs from the hilaj's by more than 1 degree, so that they do not oppose along a straight diameter, the native does not die but is imperiled by a danger like death.
    - [`HILAJ-0073`] Direct also to fixed stars of the malefic nature at their own latitudes, and check latitudes of planets and stars before directing.
4. [`HILAJ-0074`] In other years, arrival at those places without a benefic ray burdens the native with severe but not fatal contrary events. A benefic ray prevents serious impediment.
5. [`HILAJ-0075`] Arrival at benefics (or their places or rays at birth) without malefic ray brings prosperous and pleasing events. A malefic ray subtracts from the good in proportion to its condition.
6. [`HILAJ-0076`] Arrival at malefics without a benefic ray brings contrary events and worsens the native's condition. A benefic ray subtracts from the malice according to its condition.
7. [`HILAJ-0077`] If the hilaj arrives at a malefic that impeded at birth, or at any aspect of his, without perfect reception, and the malefic is impeded, the native dies in that year.

### 2.6.8. Killers (Destroyers of Life)

#### 2.6.8.1. Classification for Killers (Destroyers of Life)

[`KILL-0001`] All planets are givers of years, but not all are preservers. Seventeen killers exist: four natural (Saturn, Mars, the North Node, and the South Node) and thirteen accidental, some by time and some by position.

#### 2.6.8.2. The Thirteen Accidental Killers

[`KILL-0002`] The source numbers the accidental killers 5 to 17 (numbers 1 to 4 are the natural killers Saturn, Mars, the North Node, and the South Node). The list below keeps the source's numbering.

- [`KILL-0003`] 5. The Sun kills by corporal conjunction, square, and opposition (to the hilaj).
- [`KILL-0004`] 6. The Moon kills by corporal conjunction with the Sun, whether or not she is the hilaj, unless she is in the kasmimi of the Sun; and when she is in the Sun's square or opposition.
- [`KILL-0005`] 7. The Moon kills if she arrives at the Ascendant degree of the nativity without the aspect of a benefic, if she was the hilaj in the nativity and that degree was the Ascendant of some revolution. Reason given: her nature (cold, night) is inimical to the Ascendant, which is friendly to the Sun (heat, day); she is friendly to its nadir, the seventh house.
- [`KILL-0006`] 8 and 9. The North Node and the South Node kill, by compression in the sectioning of the circles, when the hilaj is joined to one of them in the nativity or in the revolution, unless benefics aspect the degree of the hilaj.
- [`KILL-0007`] 10 to 12. The same holds for the degree that was the twelfth house at birth, the sixth house, and the eighth house.
- [`KILL-0008`] 13 and 14. Cor Tauri (Latin; translation: Heart of the Bull, the fixed star in Taurus) and Cor Scorpionis (Latin; translation: Heart of the Scorpion, the fixed star in Scorpio) act likewise, by overflowing abundance of heat.
- [`KILL-0009`] 15. Mercury kills if corporally joined to a malefic, or in its square or opposition, without perfect reception or benefic aspect, and stands in the degree that was the Ascendant at birth, or is joined to the hilaj, or in its square or opposition, not with benefics.
- [`KILL-0010`] 16. The hilaj kills if it is joined to the degree of the nadir of the Ascendant of the nativity (the seventh house cusp).
- [`KILL-0011`] 17. The Moon kills likewise if joined to that degree, more so if the planet whose degree is being directed to the hilaj was badly disposed at birth.

#### 2.6.8.3. Additional Killing Rules

- [`KILL-0012`] 'Umar: if a direction is completed at the end of a sign, at half of the lesser, middle, or greater years of the al-kadukhadah, it kills.
- [`KILL-0013`] 'Umar: if the disposition passes from the bound of a malefic into the bound of a malefic, it kills at the entrance of that malefic.

### 2.6.9. Benefics and Malefics

#### 2.6.9.1. Malefics (Seven)

- [`VALENCE-0001`] Naturally malefic: Saturn and Mars.
- [`VALENCE-0002`] Accidentally malefic: the Sun (when conjoined to Mars, or in his opposition or square, without perfect reception) and Mercury (when combust, or in the aspects of Mars or Saturn, with or without reception).
- [`VALENCE-0003`] Malefic by misfortune: the Moon, when made unfortunate.
- [`VALENCE-0004`] Malefic by location: the North Node if with malefics; the South Node if with benefics (as stated in the source).
- [`VALENCE-0005`] 'Umar al-Tabari: if the malefics congregate over Venus without a benefic aspect, the native will be a eunuch. If the primary Lord of the triplicity of Venus is strong, it profits him; otherwise he labors all his days for food.
- [`VALENCE-0006`] The ancient sages counted four malefics; Bonatti counts seven.

#### 2.6.9.2. Benefics (Eight)

- [`VALENCE-0007`] Naturally benefic: Jupiter, the Sun, Venus, and the Moon.
- [`VALENCE-0008`] Accidentally benefic: Mercury, if joined corporally to them or to one of them, or in their trine or sextile with or without reception, or in square or opposition with perfect reception, and not impeded by a malefic without reception.
- [`VALENCE-0009`] Accidentally benefic: Mars and Saturn together, if united by body (the same minute) in the domicile or exaltation of one of them, or in two of their lesser dignities, or within 5 minutes with Mars moving toward Saturn. Elsewhere they are not made benefic unless received by a benefic, but their malice lies hidden. Two malefics joined make one fortune.
- [`VALENCE-0010`] Benefic by location: the North Node, by increasing with benefics; the South Node, by diminishing with malefics.
- [`VALENCE-0011`] Jupiter and Venus are called benefics because they always aid the works of the virtues and the operations of nature. Saturn and Mars always strive to harm them. The others act both ways.

[`VALENCE-0012`] [Discrepancy] The Sun and Moon appear in both the malefic and benefic lists (as accidental or misfortune-based malefics, and as natural benefics). The North Node and South Node are each listed in both lists under different conditions. The source does not reconcile them; evaluate each condition separately.

### 2.6.10. Directions by Bound Lords (the Divisor)

#### 2.6.10.1. Purpose of Directions by Bound Lords (the Divisor)

[`DIRBOUND-0001`] Determine which planet disposes the native's life in each period, by moving the Ascendant degree through the bounds.

#### 2.6.10.2. Procedure for Directions by Bound Lords (the Divisor)

1. [`DIRBOUND-0002`] Find the Ascendant degree and its minute, and the bound in which it lies. The Lord of that bound is called the jarbakhtar (Persian-derived transliteration; translation as glossed in the source: the divisor), which disposes the life from birth.
2. [`DIRBOUND-0003`] Compute how many degrees of that bound remain above the Ascendant degree by oblique ascension.
3. [`DIRBOUND-0004`] The Lord of that bound disposes life for as many years, months, and days as those degrees, minutes, and seconds yield (one year per degree, one month per 5 minutes, six days per minute).
4. [`DIRBOUND-0005`] Next, subtract the ascensions of the last degree of the first bound from the ascensions of the last degree of the following bound. Give one year per degree of that difference. The Lord of the second bound then disposes life for that time.
5. [`DIRBOUND-0006`] Continue bound to bound through the end of Pisces, then from the beginning of Aries, for as long as the native lives.
6. [`DIRBOUND-0007`] Always judge the condition of the bound Lord: good, bad, or middling. The life is disposed accordingly unless another planet impedes.

#### 2.6.10.3. Judgment for Directions by Bound Lords (the Divisor)

- [`DIRBOUND-0008`] Division with a benefic (or in its rays), no malefic aspecting, and the divisor a benefic: the native is in a good, praiseworthy, tranquil, and increasing condition, until the direction reaches a malefic or its degree.
- [`DIRBOUND-0009`] If a malefic aspects, it subtracts from that goodness in proportion to its malice. It impedes less if those degrees are its own dignity.
- [`DIRBOUND-0010`] Several planets with dignity and aspect: the one with more dignities or strengths is more worthy in disposing that time. If one has one dignity and aspects while another has more and does not aspect, each participates and disposes life according to his own condition.
- [`DIRBOUND-0011`] Benefic divisor, malefic rays (or the reverse): the native's condition is middling (sometimes healthy and sometimes infirm, sometimes wealthy and sometimes poor). If the benefic is impeded the condition leans toward adversity; if the malefic is well disposed it leans toward prosperity.
- [`DIRBOUND-0012`] Divisor a malefic and the division found in the rays of a malefic: bad condition in that division, with infirmities and bad mixture of the bodily complexion according to the malefic's nature. Worse if another malefic's rays are present.
- [`DIRBOUND-0013`] Better conditions appear more strongly in kings, the wealthy, and great men than in small men and paupers.
- [`DIRBOUND-0014`] Ptolemy: the Moon is directed to the rays of malefics and benefics to know the condition of the body (health and infirmity) and of the mother. The Part of Fortune is directed for acquisitions (riches or poverty). The Sun is directed for the condition of the father or the native's kingdom. The Midheaven is directed for kingdom and profession, by the ascensions of the right circle. The Ascendant is directed through the division of the bounds for the native's general condition.

### 2.6.11. Two Direction Methods for Distance

#### 2.6.11.1. Method 1: Dorothean (Simpler)

1. [`DIR-0001`] Place the hilaj degree. For the planet whose aspect is sought, find the aspect point (ray) by equal degrees and minutes.
2. [`DIR-0002`] Reduce both to degrees of ascension of the region.
3. [`DIR-0003`] Subtract the ascensions of the hilaj degree from the ascensions of the ray degree. The remainder in degrees is the number of years.
4. [`DIR-0004`] Worked example in the source: hilaj at 17 degrees Leo, planet at 28 degrees Pisces; direct the hilaj to the opposition point, 28 degrees Virgo. The difference in ascensions gives 41 years (as stated in the source).
5. [`DIR-0005`] Then test whether adders add years or subtractors diminish years, and judge the span accordingly.

#### 2.6.11.2. Method 2: Ptolemy (Following the Bounds and the Angles)

1. [`DIR-0006`] All rays converge at the center of the earth and become one; diversity of rays arises from the site of the place. Measure the longitude of the planets from the angles, using the ascensions of the city and the ascensions of the right circle.
2. [`DIR-0007`] If the hilaj lies between the Midheaven and the seventh house, direct forward according to the succession of the signs.
3. [`DIR-0008`] If the hilaj lies between the seventh and the Midheaven, direct backward, against the succession of signs: subtract the ascensions of the hilaj degree from the ascensions of the malefic degree.
4. [`DIR-0009`] To the North Node, direct backward, subtracting the ascensions of the North Node from those of the hilaj. To the South Node, direct forward.
5. [`DIR-0010`] If the hilaj arrives at the western degree or at a malefic standing between the Midheaven and the seventh house toward which it was directed, the native dies, unless a strong benefic aspects that degree from a trine or sextile with reception. In that case the native is endangered by something like death and dies if he does not protect himself.
6. [`DIR-0011`] The more complicated method is given at the end of the treatise (see section 2.20.11.).

#### 2.6.11.3. Uncertainties and Limitations for Two Direction Methods for Distance

- [`DIR-0012`] [Uncertainty] The source does not state which house system or which oblique-ascension table supports the region's ascensions. [PROJECT_CONVENTION] Use the governing chart's explicitly selected house system and Swiss Ephemeris astronomical inputs; if a required non-Natus setting is absent, mark the dependent calculation [Blocked Step].
- [`DIR-0013`] [Assumption] The text's "ascensions" are equatorial (right and oblique) ascensions of the birth latitude. Compute them with Swiss Ephemeris.

## 2.7. Form, Shape, and Complexion of the Body

### 2.7.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: derive bodily form, complexion, and physical modifiers from the Ascendant network and participating planets.
- Requires: Ascendant/sign, Ascendant ruler, al-mubtazz, participating aspects/conjunctions, sect, station, latitude, solar condition, dignity, and zodiacal quarter.
- Outputs: base planetary description, participating modifications, sign/quarter modifiers, and material counter-testimony.

### 2.7.2. Method for Form, Shape, and Complexion of the Body

#### 2.7.2.1. Execution Steps for Method for Form, Shape, and Complexion of the Body

1. [`BODY-0001`] Identify the Ascendant, its Lord, and the al-mubtazz of the Ascendant. Take the significations of form and shape from the planet that rules the nativity and from the ascending sign.
2. [`BODY-0002`] Do not judge one planet or one sign alone. Nobody is purely Saturnine, Jovial, Martial, Solar, Venereal, Mercurial, or Lunar. The sign, the house position, and the family's inherited features also contribute.
3. [`BODY-0003`] Family inheritance: a person receives features from ancestors up to the seventh generation, and more from the mother than from others, because the child is nourished by maternal humors even though the members are organized by the paternal seed. Also note that the relationship of one's ancestors often affects fatness, thinness, and fleshiness.
4. [`BODY-0004`] Identify the sole significator, or the principal significator with a participant (a second planet in conjunction with, or aspecting, the first). Read the base description from the principal planet (section 2.7.3.), then modify it by each participant (section 2.7.4.).
5. [`BODY-0005`] Modify by sect condition, station, latitude, combustion, and sign location (section 2.7.5., section 2.7.6., section 2.7.7.).
6. [`BODY-0006`] Judge the planets' dignity and fortune. If the significators are well disposed and fortunate, the descriptions hold. If badly disposed, judge the contrary in proportion to the impediment. Any description below applies to both sexes.

### 2.7.3. Base Descriptions by Sole Significator

[`BODY-0007`] Each entry gives the source's reading when the planet is the sole significator of the nativity and is otherwise well disposed. "Oriental" means rising before the Sun, above the earth, or eastern in the world as stated; "occidental" means the opposite.

#### 2.7.3.1. Saturn

- [`BODY-0008`] Oriental (Ptolemy): temperate size and middling thickness; honey-colored; black hair, dense on the chest; head hair curly or wavy; cold and moist complexion.
- [`BODY-0009`] Occidental: thin, blackish, small body, straight and thin head hair, fitting combination of members, black eyes, dry complexion.
- [`BODY-0010`] Dorotheus: very hairy body, joined eyebrows.
- [`BODY-0011`] Ad-Dawla: swarthy, sparse beard, gray color, sometimes thin chest, rough unkempt head hair, sores or fissures in the heels.

#### 2.7.3.2. Jupiter

- [`BODY-0012`] Oriental: white color, fitting and comely; moderate stature; white comely hair; average eyes; hot and moist complexion.
- [`BODY-0013`] Occidental: whiteness less fitting; straight hair; balding; average eyes and stature; moist complexion.
- [`BODY-0014`] If impeded and unfortunate: the contrary, with greater deformity in proportion to the impediment.

#### 2.7.3.3. Mars

- [`BODY-0015`] Oriental (above the earth and rising before the Sun): unhealthy color with unclear whiteness and untrue redness; good bodily size and fitting fleshiness (Ptolemy); varied eyes; thick average head hair; hot and dry complexion.
- [`BODY-0016`] Occidental: red color, moderate stature, small eyes, straight thin hair with a golden yellow tint; dry complexion.
- [`BODY-0017`] Masha'allah: red color, red head hair, round face, wide eyes, horrible look, a mark on the foot. Dorotheus agrees about the look.
- [`BODY-0018`] Sacerdos: crooked body, semi-brown (like those long in the sun), sometimes red grains on the face, thin beard hairs like a eunuch.

#### 2.7.3.4. Sun

- [`BODY-0019`] Oriental: color between saffron and almost black, covered with redness or an imitative color (some say white); average stature, sometimes larger; beautiful and comely, even balding.
- [`BODY-0020`] Dorotheus: the shape of the Sun or Moon resembles that of the planets with them. Sun in the Ascendant: a mark on the face, saffron-red hair, slightly saffron eyes.
- [`BODY-0021`] Occidental: stature above average, imitative color, flaxen long head hair, sometimes slightly curly.

#### 2.7.3.5. Venus

- [`BODY-0022`] Oriental (Ptolemy): a beautiful and decent color, better than Jupiter's; soft face, more feminine than virile; handsome stature; blackish comely eyes.
- [`BODY-0023`] Masha'allah: white tending to a shading of blackness; beautiful eyes with blackness somewhat greater than usual; beautiful hair; round face, not big.
- [`BODY-0024`] Dorotheus: beautiful face; eyes with excess blackness; much beautiful head hair; dense white complexion with blush; moist complexion.
- [`BODY-0025`] Occidental: the above less; cold complexion.

#### 2.7.3.6. Mercury

- [`BODY-0026`] Oriental and otherwise well disposed: honey, chestnut, or olive color; coordinated members; small eyes; average head hair in quantity and color; hot complexion.
- [`BODY-0027`] Occidental: saffron color with some blackishness; thin; meager voice; hollow eyes with goat-like pupil tending to redness; dry complexion.

#### 2.7.3.7. Moon

- [`BODY-0028`] Oriental and otherwise well disposed: white commixed with rosy red; verging on thinness; benevolent eyebrows; eyes not totally big; round face; wholly beautiful stature.

### 2.7.4. Modification by a Participant

[`BODY-0029`] Apply when a second planet participates with the principal one, with the principal planet well disposed.

#### 2.7.4.1. Saturn with a Participant

- [`BODY-0030`] With Jupiter: face not truly white, chestnut or olive; comely; blackish medium comely eyes; stature above average; half bald; teeth not truly white; semi-curly chestnut head hair; black body hair. Both oriental is best; one oriental and one occidental somewhat below; both occidental much below.
- [`BODY-0031`] With Mars: not very straight, half thick, blackish with unsightly redness; sometimes unsightly marks on the face; half-sparse body hair; head hair tinged with obscure redness.
- [`BODY-0032`] With the Sun: average stature leaning large; color imitative but more blackish; the most comely stature of any pairing; semi-fleshy; semi-thick eyes; semi-full beard; chestnut or honey head hair, semi-curly to long. The Sun adds fatness and beauty.
- [`BODY-0033`] With Venus: blackish or honey or olive but comely; head hair neither truly gray nor chestnut; practically round face; medium whiskers; eyes praised for beauty with blackness greater than with Saturn alone; usually semi-fleshy.
- [`BODY-0034`] With Mercury: blackish; half-raised forehead; semi-long face and nose; semi-handsome eyes leaning black; thin black beard; semi-long fingers; suitable stature.
- [`BODY-0035`] With the Moon: white but tinged cloudy with some redness; beautiful eyebrows; black eyes; round face; fine stature; fitting coordination of members.
- [`BODY-0036`] If the participants are badly disposed: deformed, inept, stinking, horrible, vile, with disordered members, in proportion to Saturn's and the participant's impediment.
- [`BODY-0037`] The Moon helps form and complexion and makes the native thinner than Saturn alone would, more so if she is separating from conjunction or aspect with a planet, or joined to Saturn, in proportion to her light and elongation.

#### 2.7.4.2. Jupiter with a Participant

- [`BODY-0038`] With Mars: redness mixed into color; eyes somewhat wider; a mark on the right foot if Mars is oriental, the left if occidental (rarely fails).
- [`BODY-0039`] With the Sun: some whiteness removed; more comely than Jupiter alone; stature slightly below average; some curliness; some orange in the eyes.
- [`BODY-0040`] With Venus: color leaning black but comely; beautiful nearly honey-colored hair (imitative); handsome stature; semi-round face; beautiful eyes with slightly excess blackness; semi-bald.
- [`BODY-0041`] With Mercury: color not differing much; semi-raised forehead; semi-long face and nose; comely eyes not totally black; black sparse beard; semi-long fingers; semi-slim body; average stature; thin lips.
- [`BODY-0042`] With the Moon: not truly white with untrue redness; comely eyebrows; eyes not truly black, sometimes one bigger or flawed; round face; average stature.
- [`BODY-0043`] With Saturn: color somewhat more beautiful than honey; lowers eyes to the ground when walking; crooked feet joined when walking; small eyes; joined eyebrows; dry skin; thick lips; visible veins; thin beard; rough head hair.

#### 2.7.4.3. Mars with a Participant

- [`BODY-0044`] With the Sun: color not truly white, red, or brown; semi-bald and semi-wide; stature comely; head hair grayish; eyes not truly black.
- [`BODY-0045`] With Venus: semi-red with suitable whiteness; handsome average stature; much decent head hair; semi-round face; average whiskers; blackness of the eyes above what is appropriate but not inappropriate; semi-thick; lively face.
- [`BODY-0046`] With Mercury: semi-slender; average stature; color leaning to Mars's; beautiful but sparse small beard; thin lips and nose.
- [`BODY-0047`] With the Moon: beautiful white color with semi-redness; semi-wide eyes; beautiful eyebrows; practically round face; decent stature.
- [`BODY-0048`] With Saturn: semi-thick, not very straight, unsightly reddish-black color; sometimes marks on the face; semi-sparse body hair; head hair between black and obscure red.
- [`BODY-0049`] With Jupiter: slightly blush color; semi-wide eyes; a sign on one foot.

#### 2.7.4.4. Sun with a Participant

- [`BODY-0050`] With Venus (well disposed): average beautiful stature; commixed white and red; much suitable head hair; slight frontal baldness (not truly bald); almost round happy face; beautiful eyes; fleshy, almost fat.
- [`BODY-0051`] With Mercury (well disposed): honey color modified by the color of the planet aspecting or joined to him; beautiful but not thick beard; semi-wide decent eyes.
- [`BODY-0052`] With the Moon (good condition): beautiful semi-clear white with some redness; beautiful eyes and eyebrows; round face.
- [`BODY-0053`] With Saturn (good condition): average stature; honey color; semi-wide eyes; semi-fleshy; chestnut or honey curly hair.
- [`BODY-0054`] With Jupiter: honey, olive, or chestnut color with some whiteness; fitting stature; slightly saffron eyes; hair tending to curliness.
- [`BODY-0055`] With Mars: blackness verging on redness; stature following the average; semi-thick almost gray head hair; semi-wide eyes.

#### 2.7.4.5. Venus with a Participant

- [`BODY-0056`] With Mercury (well disposed): beautiful comely man; raised forehead; long face and nose (sometimes thin); beautiful eyes not totally black; long fingers. Sacerdos: slender body, average stature, thin beautiful beard, sometimes thin lips.
- [`BODY-0057`] With the Moon (well disposed): white and red mixed; semi-black eyes; beautiful eyebrows; average beautiful stature; round face; sometimes one eye larger or defective.
- [`BODY-0058`] With Saturn: honey or blackish with comeliness; hair between silver and honey; semi-round face; medium whiskers; beautiful eyes; semi-fleshy.
- [`BODY-0059`] With Jupiter: blackish decent color; beautiful imitative-colored hair; beautiful harmonious stature; semi-round face; medium decent whiskers; eyes with slightly excess blackness; very beautiful face; semi-fleshy.
- [`BODY-0060`] With Mars: suitable white-red color; beautiful average stature; much decent hair; average whiskers; semi-round face; eyes with superabundant but not unbecoming blackness; semi-thick; cheerful face.
- [`BODY-0061`] With the Sun: beautiful white-red color, not very clear; average beautiful stature; happy almost semi-round face; semi-fat; beautiful eyes.

#### 2.7.4.6. Mercury with a Participant

- [`BODY-0062`] With the Moon, well disposed and oriental: beautiful color (white and red); benevolent eyebrows; eyes not totally black; round decent face; fitting beautiful stature. Occidental: less; more so if the Moon is impeded.
- [`BODY-0063`] With Saturn, oriental: blackish; somewhat elevated forehead; average face and nose; semi-decent eyes leaning black; sparse black beard; average fingers. Occidental: below this.
- [`BODY-0064`] With Jupiter, oriental: comely blackness; imitative hair; semi-round face; beautiful eyes with blackness prevailing; semi-fleshy. Occidental: below.
- [`BODY-0065`] With Mars, oriental: untrue redness mixed with untrue whiteness; sparse small beard; thin lips and nose; average stature; often slender.
- [`BODY-0066`] With the Sun, oriental: honey color; average beautiful thin beard; decent semi-thick eyes. Occidental: below.
- [`BODY-0067`] With Venus, oriental in the world or from the Sun: beautiful decent color; long face and thin long nose; high forehead; beautiful eyes not totally black; long fingers. Occidental: below.

#### 2.7.4.7. Moon with a Participant

- [`BODY-0068`] With Saturn (both well disposed): whitish with some redness; beautiful eyebrows; black eyes; round face approaching thin; agreeable stature; fitting coordination. If badly disposed: vile appearance, members unfitly assembled, in proportion to misfortune.
- [`BODY-0069`] With Jupiter: not truly white with clear redness; beautiful semi-black eyes, one sometimes defective; round face.
- [`BODY-0070`] With Mars: beautiful color; beautiful eyebrows; semi-wide eyes leaning black; agreeable stature; semi-round face.
- [`BODY-0071`] With the Sun: decent color; agreeable white and red; beautiful eyebrows and eyes; round face.
- [`BODY-0072`] With Venus: very beautiful white-and-red color; decent eyebrows; eyes not truly black and not wholly equal; average beautiful stature; round face.
- [`BODY-0073`] With Mercury (well disposed): agreeable white and red; beautiful eyebrows; semi-black eyes; round face in proportion; decent stature.

### 2.7.5. General Modifiers of Body Form

#### 2.7.5.1. Station, Orientation, and Combustion

- [`BODY-0074`] Planets oriental in the world or from the Sun, joined with Saturn, add to bodily size.
- [`BODY-0075`] In the first station a planet makes bodies stronger and more vigorous. Past the first station, this moderates, and the body becomes smaller in proportion to distance from it. Approaching the second station makes bodies weaker.
- [`BODY-0076`] Combustion removes beauty and form, and makes the body burdened, impeded, and wretched.
- [`BODY-0077`] First station and retrogradation make for fattening. Second station and direct motion make for thinning.

#### 2.7.5.2. Places and Degrees

- [`BODY-0078`] The places and degrees of the significators and of the Moon affect form and complexion according to the nature and complexion of the signs in which they stand.

#### 2.7.5.3. Ecliptic Latitude and Fatness

- [`BODY-0079`] Latitude is measured from the planet's own jawzahirr (Arabic transliteration; translation: the node, the point of zero latitude) or its opposite.
- [`BODY-0080`] Significator with no latitude (at its node or its opposite): the native is thin.
- [`BODY-0081`] Great latitude: fat.
- [`BODY-0082`] Between great and small latitude: fleshy, light in pace, carrying burdens easily.
- [`BODY-0083`] Between greater and middle latitude: increasing fleshiness up to fatness as latitude approaches the greater.
- [`BODY-0084`] Between middle and lesser latitude: diminishing fleshiness toward thinness as it approaches the node.
- [`BODY-0085`] These effects are stronger if the Ascendant is at the end of a sign, and the Lord of the tenth house is occidental.
- [`BODY-0086`] Lord of the Ascendant and other significators in the nearer longitude: fatness. In the farther longitude: thinness.
- [`BODY-0087`] Southern latitude (from the node up to its opposite on the southern half, 179 degrees or less): light in pace ('Ali), hot and dry half. Northern latitude: heavy, slow-moving, cold and moist half.

### 2.7.6. Modification by Quarter of the Zodiac

[`BODY-0088`] If the Moon and all significators are in one quarter, the following holds. If only some are, they act according to where they stand; those in other quarters act according to their own quarters.

#### 2.7.6.1. First Quarter: Aries through Gemini (Spring)

- [`BODY-0089`] Beautiful body, fitting stature, comely eyes, suitable fleshiness. Complexion: hot and moist (Ptolemy).

#### 2.7.6.2. Second Quarter: Cancer through Virgo (Summer)

- [`BODY-0090`] Temperate quality, medium stature, suitable fleshiness, large (not unsightly) eyes, thick curly head hair. Complexion: hot and dry.

#### 2.7.6.3. Third Quarter: Libra through Sagittarius (Autumn)

- [`BODY-0091`] Honey color; stature between average and thin; round or full shoulders; suitable eyes; average head hair. Complexion: cold and dry.

#### 2.7.6.4. Fourth Quarter: Capricorn through Pisces (Winter)

- [`BODY-0092`] Color verging on black; fitting temperate size; straight thin head hair; fit assemblage of members. Complexion: cold and moist.

### 2.7.7. Modification by Sign

#### 2.7.7.1. Human-Shaped Signs

- [`BODY-0093`] Gemini, Virgo, Libra, the first half of Sagittarius, and Aquarius give symmetrical bodies and fit assemblage of members. With the Moon and significators there, they help all of these.

#### 2.7.7.2. Non-Human-Shaped Signs

- [`BODY-0094`] Aries, Taurus, Leo, Scorpio, the last half of Sagittarius, Capricorn, and Pisces make the members deputed to those signs stronger, more temperate, and more ready for their functions.

#### 2.7.7.3. Size

- [`BODY-0095`] Large: Taurus, Leo, and Virgo make bodies and members large; Taurus and Leo also make them strong.
- [`BODY-0096`] Small: Cancer, Capricorn, and Pisces make bodies and members small, smaller from the rear than from the front.

#### 2.7.7.4. Fat and Thin

- [`BODY-0097`] First parts of Aries, Taurus, and Leo incline the body toward fat; their last halves incline toward thinness.
- [`BODY-0098`] First halves of Gemini, Scorpio, and Sagittarius incline toward thinness; their last parts toward fat.

#### 2.7.7.5. Mixture

- [`BODY-0099`] Virgo, Libra, and Sagittarius prepare a temperate complexion and good assemblage of members.
- [`BODY-0100`] Taurus, Scorpio, and Pisces impede and slacken a good mixture (without exterminating it altogether).

#### 2.7.7.6. Closing Instruction

- [`BODY-0101`] Weigh these testimonies by more and less, according to the approach or remoteness of the significators to these places, and their strength or weakness, fortune or misfortune.

## 2.8. Qualities of the Soul

### 2.8.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: judge faculties, manners, and soul qualities through the Moon, Mercury, their dispositors, luminaries, sign modality, angularity, and planetary combinations.
- Requires: Moon/Mercury conditions, dispositors, aspects, sign modalities, angles, solar condition, and the source-specific definition of good condition.
- Outputs: technical faculty judgment plus concrete source-described manifestations, including mixed-condition outcomes.

### 2.8.2. Faculties and Significators

#### 2.8.2.1. Rules for Faculties and Significators

- [`SOUL-0001`] Reason and intellect are known through Mercury.
- [`SOUL-0002`] The vegetative and perceptive (sensible) parts of the soul are known through the luminary that holds authority by sect: by day the Sun; by night the Moon and the planet with which she is joined. A planet separating from her (al-'insiraf, Arabic transliteration; translation: turning away or separation), contrary to her, or in al-'ittisal (Arabic transliteration; translation: connection, meaning conjunction or application) with her also counts.
- [`SOUL-0003`] One path alone is not enough. Use all six ways:
    1. [`SOUL-0004`] The condition of the Moon and Mercury.
    2. [`SOUL-0005`] The signs in which they stand (one or more).
    3. [`SOUL-0006`] The Lords of those signs.
    4. [`SOUL-0007`] The conjunctions of planets in the figure.
    5. [`SOUL-0008`] The peculiar signification of each planet participating in the figure.
    6. [`SOUL-0009`] The angles and their Lords, because the significators and signs in which they stand aid and help much.

### 2.8.3. Definition of "Good Condition" for Soul Judgments

[`SOUL-0010`] The source repeatedly uses this standard: a planet is "of good condition and well disposed" when it is oriental in the world and from the Sun, in the angles, and not otherwise impeded. A planet "in the contrary condition" is impeded or badly disposed. A planet neither wholly well nor wholly badly disposed gives qualities in proportion: if its condition tilts toward good, judge the qualities tilted toward good; if toward bad, toward bad.

### 2.8.4. Step 1: General Reading by Planet Groups

#### 2.8.4.1. Three Superior Planets

- [`SOUL-0011`] Oriental from the Sun or from the Lord of the Ascendant, or in the Ascendant or its angles, or in the facing of the Sun, Moon, or Lord of the Ascendant: the soul is liberal, capable of freedom, stern, sure of its own counsel, great, open, exalted, bringing thoughts into the open, but not very discreetly.
- [`SOUL-0012`] Stations and motion (Ptolemy): rising from the Sun or in the first station, strong, and the soul is strong. Retrograde, weak, and the soul is inert. Second station, average. Direct and oriental, stronger, and the soul is strong and skillful.
- [`SOUL-0013`] Opposition to the Sun (the middle of retrogradation): hidden at the beginning of the day. United with the Sun: hidden at the beginning of the night. They are then weaker than ever and make the soul vile or low-class and of little goodness.
- [`SOUL-0014`] In the second station and in the tenth, around its cusp: see the combined reading with Venus and Mercury below.

#### 2.8.4.2. Significators in the First Station

- [`SOUL-0015`] If the stellar significators are in their first station, fortunate and strong, and more so near the cusp of the tenth: a thinking soul, steward or dispenser of goods, good memory and comprehension, good intellect, stable, quiet, immovable, magnanimous, not deceitful, lawful, investigating, a lover of works, a true interpreter of dreams.

#### 2.8.4.3. Three Inferior Planets

- [`SOUL-0016`] In the aforesaid places, occidental, direct, and strong, particularly in nocturnal nativities (less in diurnal): weak soul, easily changing from proposition to proposition, faint-hearted, unfortunate, false, slow to understand, timid, a lover of great tempests of falsity, gladly alone.
- [`SOUL-0017`] [Uncertainty] The source does not name the three inferior planets. The passage also combines "occidental, direct, and strong" with weakness; an editorial note in the source suspects a textual error.

#### 2.8.4.4. Venus and Mercury

- [`SOUL-0018`] Ptolemy: first station with a diurnal nativity, or second station with a nocturnal nativity: middling, an average soul, neither good nor bad, inclined to both.
- [`SOUL-0019`] Abu 'Ali: first station with a nocturnal nativity, or second station with a diurnal nativity: most strong, and the soul is strong.
- [`SOUL-0020`] In the middle of direct motion: weak, the soul nimble, changeable, faint-hearted, unfortunate, gladly alone.
- [`SOUL-0021`] Venus and Mercury retrograde and entering under the Sun's rays, or under them with a diurnal nativity, or direct and entering or under the rays with a diurnal nativity: pure, intelligent, gentle soul with an imperfect memory; avoids labor; inquires into secret things, including the sciences of necromancy, magic, and other hidden arts; does well in the judgments of the stars and in the interpretation of dreams.

### 2.8.5. Step 2: Reading by Modality of Significators and Angles

[`SOUL-0022`] If the significators and the angles (including the Ascendant) stand in signs of one modality:

- [`SOUL-0023`] Fixed signs: benevolent, upright, lawful, not deceitful, stable, bears many labors, talented, true and rigid, accomplishes what it wills, free of malice, defends itself from pleasures; collects and retains what it sees and hears; zealous in the sciences; a lover of honor; contentious in lawful matters; changes only with great difficulty.
- [`SOUL-0024`] Common signs: multiform, slow to act, hard to understand, easily in love and easily leaving love, unstable, cunning, wanting now this and now that, persevering in few things, gifted in music, easily repenting; a manifest intellect.
- [`SOUL-0025`] Movable signs: lives gladly in cities and among others, loves communities and guilds, strives for praise, ponders divine things, praiseworthy talent, ready to act, investigative, liberal, well-disposed to nearly all, attentive to the judgments of the stars.

### 2.8.6. Step 3: Dispositors of the Moon and Mercury

#### 2.8.6.1. Method for Step 3: Dispositors of the Moon and Mercury

1. [`SOUL-0026`] Find the planets ruling (by domicile, exaltation, bound, or triplicity) the places of the Moon and of Mercury.
2. [`SOUL-0027`] If those rulers stand in their own peculiar dignities or in their own sects, they make the soul great, generous, open, free, prosperous, faring well, unless something against its nature mitigates. This is stronger if a single significator rules both places, or is associated with both, or at least has al-'ittisal with the Moon.
3. [`SOUL-0028`] If no single ruler governs both, see to which of the two (the Moon or Mercury) another planet approaches more. The soul is disposed according to how that one, or the planet associating with it, is disposed.
4. [`SOUL-0029`] If the five other planets stand outside their dignities or are badly disposed, the qualities are contrary: rough, hidden, imperfect, without prosperity.

#### 2.8.6.2. Baruch's Rule and Related Rules

- [`SOUL-0030`] Baruch: the ruler of the places of the Moon and Mercury, or planets elevated over them, if malefics or made unfortunate, make the soul perform rigid and harmful works, unjust things, easily moved to rule over and harm others, unreformable by its own discernment, delighting in wounding others.
- [`SOUL-0031`] If those impeding are malefics of the sect contrary to them, the soul is weak, detestable, changeable (more toward bad than good), with torments and misfortunes.
- [`SOUL-0032`] If benefics are the significators, free, with nothing impeding elevated above them, the soul delights in doing good to others and receives praise and benefit.
- [`SOUL-0033`] If benefics are the significators but malefics are elevated above them, the soul is soft, benevolent, quiet, not rigid. The native is then reviled, spurned, accused when innocent, not heard, reputed as nothing, abandoned by friends without cause, thanked less the more he serves, and often unlucky in his undertakings.

### 2.8.7. Step 4: Qualities by the Sole Dispositor or a Joined Pair

[`SOUL-0034`] Reading rule for every entry: "good condition" means as defined in section 2.8.3. When the planet is a sole dispositor, it must also be the al-mubtazz of the places of the Moon and Mercury. Joined pairs are conjoined planets (the source uses "joined"). Where one planet is well disposed and the other badly disposed, the result is a middle signification, neither truly good nor thoroughly evil.

#### 2.8.7.1. Saturn as Sole Dispositor

- [`SOUL-0035`] Good condition (Ptolemy): a lover of just and good men; solid and profound counsel; self-confident; a disputant; bears labor; not always truthful, keeping some malice; loves enrichment and desires dignities; does not observe promises firmly; gathers treasure; jealous; hides secrets.
- [`SOUL-0036`] Bad condition: low-class, unclean, faint-hearted in knowledge, trusts only his own counsel yet believes he is always deceived by the counsel of others, jealous, timid, avoids men, loves concealment and mourning, unfortunate, cunning, shameless, difficult, a deceiver, loves no one, malevolent, never able to enjoy his goods.
- [`SOUL-0037`] Middle: judge according to condition; if nearer freedom, the good is less removed; if nearer impediment, the bad is less removed.

#### 2.8.7.2. Saturn Joined With Another Planet

- [`SOUL-0038`] With Jupiter, good condition: just, honors the old, sound counsel, succors others, knowledgeable, a giver of gifts, generous, patient, quiet, intelligent, a lover of friends and philosophy. Bad condition: inexperienced in doing good, unintelligent, devoted to diabolical words, loves hypocrisy, pretends piety while inwardly the contrary, predicts the future without knowing letters, hates having children and friends, lives apart, sometimes speaks like a wise man while foolish, chooses evils, quick to repent any good, difficult.
- [`SOUL-0039`] With Mars, good condition (Ptolemy, on account of the malice of both): misunderstanding, miserable, an imbecile, harming, laborious, faint-hearted, hardly ever attempts anything, lacks reverence, an impostor, critical, without method, pretends to be timid, loves confusion, jealous, a traitor, persevering in malice, hates kings and superiors, boasts of others' victories, rustic, unjust, gladly harms and despises men, unalterable, involved in many trades and persevering in none. Bad condition: a plunderer and highway besieger, worst qualities, does not know or revere God, gains money unlawfully, a blasphemer, a thief, a traitor, deceiver, killer, shameless, impure, sacrilegious, a necromancer, may commit homicide against his own, a fornicator, violator of tombs, worthless in all things.
- [`SOUL-0040`] With Venus, good condition: peaceful, benevolent, faithful, modest, abstaining, takes counsel, loves knowledge, avoids impurities, loves, fears, and reveres God. Bad condition: bad restraint, opinion, and law; immodest, unclean, irksome, jealous, abhors women, inclined to unseemly and unclean sex (including same-sex acts described in the source as "sodomitical," acts with old and dirty men, and acts with brutes), chooses vile and deformed women, sometimes deceived by women, isolates himself, trusts only his own counsel, a fornicator, ignorant, adulterous, shameless, impure (more with blood relatives), proud, accursed, a scoundrel, conceals his thoughts, does not reverence God, despises dreams, involved in necromancy.
- [`SOUL-0041`] With Mercury, good condition: inquirer into laws and legal affairs, investigates necromancy, loves medical science, deliberates on hidden things and hides himself, a sophist, performs wonders, good talent, an easy interpreter, a good investigator, acute bitterness, a lover of understanding almost all works, and it goes well. Bad condition: turbulent, jealous, laborious, annoying to men (especially relatives), pained by their good and pleased by their evils, loves sorrows, sees fantasies at night, a deceiver, traitor, concealer of his dealings, adheres to necromancy without benefit.

#### 2.8.7.3. Jupiter as Sole Dispositor

- [`SOUL-0042`] Good condition: just, generous, magnanimous, even, modest, famous, benevolent, liberal, calm, gentle, distinguished, reverent, of great thoughts, amiable, gladly does good, a conductor of matters who can establish rule.
- [`SOUL-0043`] Bad condition: weak and hidden, poor intellect, wasteful, demoniacal, exercises services in diabolical things, evil opinion, deceitful, loves delights and strong desires, stubborn, disdains and is ignorant of knowledge, resembling the qualities listed under Saturn but much less.

#### 2.8.7.4. Jupiter Joined With Another Planet

- [`SOUL-0044`] With Mars, good condition: cunning, an appeaser, litigious, enjoys controversy, bellicose, an arranger of wars, leads armies especially in a just cause, most strong, humbles himself before none, loves revenge and victory, wants dignities and rulerships, not ignorant of truth, seeks honor and thanks and prosperity, prudent, easily provoked, a liar, enjoins many people to many things. Bad condition: a blasphemer, shameless, a malicious divulger of secrets, despises others, feigns sanctity, proud, a deceiver, disobedient, lying, a plunderer, a cutter of roads, a rapist (possibly; the source uses a term an editor reads as either taking things at will or sexual violation), loses his possessions, evil words, confused, low-class, unfaithful, unstable, ill repute, bad advice, unintelligent, changeable, without a definite manner of living.
- [`SOUL-0045`] With Venus, good condition: polished, simple, without malice, loves professions and investigations, loves games, song, dancing, feasts, and drinking parties, good capacity and counsel, reverent, loves and serves God, humble, intelligent, obliging, enjoys reading, temperate in sexual acts, lawful, loves relatives, desires honor and good reputation, just and honest. Bad condition: easily provoked, anger like a woman's, unintelligent, wasteful in women's affairs, libidinous, a wooer or uncompliant, gives gifts, does wrong, adorns the body, ignorant of friends, extols himself, blushes among men, hindered by trifles, feminine sense, competent in church oversight, faithful, ignorant of malice, submissive, honorable, but in all his works other than commendable.
- [`SOUL-0046`] With Mercury, good condition (fortunate, strong, oriental, angular): fit for syllogizing and geometry, reads gladly, expert in every area of mathematics, a sermonizer, versifier, compliant, an arranger, a lover of associations, sound counsel, good belief, finishes well what he begins, very proficient if he turns to medicine (with honor and benefit), called on by kings, great men, and the wealthy, loves and fears God, loves relatives and neighbors, has riches, a rational lover of sciences. Bad condition: stupid, ignorant, talkative, often deceived, loses the little sense he has, impetuous, wishes to engage divine things without knowing how, bitter, proud of his stupidity, considers himself wise, serves another, disorganized, verbose, cannot hide his pursuits, yet has some memory and doctrine.

#### 2.8.7.5. Mars as Sole Dispositor

- [`SOUL-0047`] Good condition: most strong and powerful, easily provoked, spirited, desires arms, judges everything as pertaining to arms, humbles himself to none, risks death for any matter, cares little for money, destroys almost everything, wants to be first in war, despises all things, wants to bring violence into everything, most confident in his own powers.
- [`SOUL-0048`] Bad condition: proud, stupid, unintelligent, a whisperer, irritating, a blasphemer, garrulous, irreverent, a plunderer, a deceiver, a waster and destroyer, delights in shedding blood and in others' harm, abhors relatives, ignorant of and irreverent toward his Creator.

#### 2.8.7.6. Mars Joined With Another Planet

- [`SOUL-0049`] With Venus, good condition: glad, joking, compliant, likeable, joyous, happy quiet life with games, loves partners, fit form, loves leaping and dancing, gladly with beautiful women, inclined to delights and knows how to manage a praiseworthy life of them, easy in sex, wise, modest, on guard against illicit and dangerous things, but easily angered and jealous, a destroyer of his own matters by abusing men through sodomitical means (as stated). Bad condition: delinquent, excessive in sexual pursuit, bending now to one quality, now to another, a blasphemer, liar, traitor, deceiver, disgusting, desires illicit things and quickly leaves what he sought, deals in illicit sex (corrupter of nuns, virgins, and brides), disordered, cunning, sharp in malices, immodest, low-class intellect, impetuous, shameless, eager to ornament the body.
- [`SOUL-0050`] With Mercury, good condition: commingled and diverse: wise and able, understands, knows how to rule, changes easily from proposition to proposition, wants quick arrival at what he proposes, often engaged in bad things, cunning, a traitor, astute, unstable, raging, shallow intellect, a deceiver, loves feigned sanctity, stubborn, a shapeshifter, delights in quarrels, a great inquirer, unlucky in all these reprehensible things, loves those like himself and harms enemies skillfully. Bad condition: seems to know something and knows nearly nothing, foolish, feigns obedience, quickly repents, wants to be called wise, a deceiver, disorganized, a destroyer, a robber, a liar, cunning, a perjurer, loves discord, low-class but wants to be called honest, a blasphemer, plunderer, a digger under walls, performs incantations, a traitor, a killer, a necromancer, irreverent toward God.

#### 2.8.7.7. Venus as Sole Significatrix

- [`SOUL-0051`] Good condition: just, humble, quiet, intelligent, has riches and uses them well, suffers injuries, deliberates wisely, loves games, leaping, and dancing, abhors impiety, reveres God, inclined to know professions, bestows beautiful form and good quality, good dreams, likeable, reverent, prospers, nevertheless lazy, a wooer, effeminate with women's qualities, not spirited, not magnanimous, his name nearly absent among other names, rushes easily into most professions.

#### 2.8.7.8. Venus Joined With Mercury, and Mercury Alone

- [`SOUL-0052`] Venus with Mercury, good condition: loves professions and sciences (especially the quadrivium), good character, versifier, inclined to music, loves commendable things and delights, loves quiet, loves friends, intelligent, good law, loves horses, straight path, learns from himself and others, imitates good and honest men, eager and fit in public speeches, likeable, temperate, calm, magnanimous, helps those in need; faulty in desiring boys and shameful acts with them, preferring them to women; jealous.
- [`SOUL-0053`] Venus with Mercury, Mercury badly disposed: two-tongued, speaks evil, sly, duplicitous, astute, a liar, deceiver, false, a traitor, perjurer, confuses things, evil in all, loves no one and loved by no one, deceives women; a woman so born suffocates and destroys her own children; blames others; wants all things and tries them, sometimes (rarely) toward good but mostly bad; freely commits shameful acts; blameworthy in many things.
- [`SOUL-0054`] Mercury as sole significator, good condition: many good qualities and sciences, sharp mind, good intellect, good memory for ancient things, recorder of experience, advocate and interpreter of natural things, doer of good, investigator of the sciences, able to learn the quadrivium, an evaluator of goods, a true and secret concealer of what must be concealed.
- [`SOUL-0055`] Mercury as sole significator, bad condition: low-class, deceiver, leads others astray, trusts his own counsel, shallow and quick motive, changeable, ignorant, false, a liar, unstable, disorganized, unfaithful, irreverent to God, disobedient, unjust, uses falseness in all things.
- [`SOUL-0056`] Mercury joined with any other planet converts to that planet's nature. Judge the qualities by the disposition and condition of the other planet, good or evil.

### 2.8.8. Step 5: Luminaries and the Soul

#### 2.8.8.1. Sun

- [`SOUL-0057`] The Sun has the natural signification of religion and participates with the dispositor of the soul's qualities.
- [`SOUL-0058`] Good condition (in the world, in the angles) and joined to the dispositor: helps the soul be more discerning, mindful, separated from unjust and illicit things, greater, more powerful, with a better and more faithful law.
- [`SOUL-0059`] Bad condition: helps the dispositor make the soul miserable, bad in qualities, base in its harm, laborious, confident in its own counsel, suspicious of strangers, stupid, grave, with a wicked will against others, not easily leaving vices.

#### 2.8.8.2. Moon

- [`SOUL-0060`] The Moon does not individually dispose the soul's qualities; she aids according to her disposition (good to good, bad to bad).
- [`SOUL-0061`] Ptolemy (Tetrabiblos, Book 3): Moon in the bending places (beginning of her return toward the ecliptic, at greatest elongation north or south): helps the soul's qualities change suddenly. Moon in one of the Nodes: helps the native employ his qualities more quickly.
- [`SOUL-0062`] Moon above the earth, increased in light, at fullness, or in opposition to the Sun: helps qualities become truthful, revealed, and proper. Below the earth, decreased in light, or under the rays: helps qualities become hidden, less active, and less quick.
- [`SOUL-0063`] When the Moon is in the dignities of a planet (its domicile or exaltation, or two other dignities) and joined to or applying to it:
    - [`SOUL-0064`] Saturn: a sad, laborious, foolish-in-inquiring, anxious, cold soul, and a cold native, unless Saturn is oriental, which improves the condition.
    - [`SOUL-0065`] Jupiter: magnanimous, mingles with kings and great men, religious, fortunate, praised in his actions.
    - [`SOUL-0066`] Mars: bold, a lover of quarrels, loves labor and pilgrimages, mingles with bellicose men and gains good from it.
    - [`SOUL-0067`] Sun, joined or applied by a good aspect: mingles with kings, great men, and high men, or is one himself. Applied by a bad aspect: a bad condition, a short life, and many infirmities.
    - [`SOUL-0068`] Mercury, joined or applying: clever, ingenious, wise in contentions, with fortune and good following.

## 2.9. Second House: Substance, Prosperity, and Fortune

### 2.9.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: select the significator of substance, judge magnitude and durability, identify source/mode of acquisition, and time increase or decrease.
- Requires: House 2 and ruler, Part of Fortune and ruler, Part of Substance when available, Moon, sect light and triplicity rulers, relevant planets/aspects/dignities, and directions for event timing.
- Outputs: substance significator, quantity/quality, source, lawful/unlawful mode where stated, increase/decrease testimony, and timing hooks.

### 2.9.2. Purpose and Inputs

#### 2.9.2.1. Purpose of Purpose and Inputs

[`SUB-0001`] Determine how much substance the native will have, from what source and by what means it will come, in which part of life it will come, and whether it will stay.

#### 2.9.2.2. Required Inputs for Purpose and Inputs

- [`SUB-0002`] The Part of Fortune and the Part of Substance (Lots), with their positions, Lords, and the al-mubtazz of each place.
- [`SUB-0003`] The second sign from the Ascendant, its Lord, and planets in it.
- [`SUB-0004`] Jupiter (natural significator of substance).
- [`SUB-0005`] The Lords of the triplicity of the second sign, of the sign of the luminary holding authority by sect (the Sun by day; the Moon by night), and of the Ascendant sign.
- [`SUB-0006`] The sect of the nativity, dignities, angularity, and reception.

#### 2.9.2.3. Key Terms

- [`SUB-0007`] "Fortunate and strong, free from impediments": the planet is well disposed, not impeded by malefics, combustion, retrogradation, or cadence. Use this standard for every "fit" test below.
- [`SUB-0008`] "Elevated over": a planet that precedes another (rises earlier in the zodiacal order), or stands northern in latitude from it. The source defines the expression for this house by citing conjunction with the al-mubtazz.

### 2.9.3. Step 1: Find the Significator of Substance (Cascade)

[`SUB-0009`] Test candidates in this order. Use the first that is fit (fortunate, strong, and free from impediments). Each later candidate signifies less than the earlier ones. Ptolemy says to take substance from the Part of Fortune alone; 'Umar and Abu 'Ali add to this and are not contrary to it.

1. [`SUB-0010`] The Part of Fortune and its al-mubtazz. Consider the Lord of the domicile where the Part stands first. If he does not aspect the Part, or is impeded, try the Lord of the exaltation, then the bound, then the triplicity, then the face. Also consider the planets conjoined with the al-mubtazz or elevated over it, and whether it is of the sect of the nativity.
2. [`SUB-0011`] The Part of Substance (if the Part of Fortune and its Lords cannot signify), using the same method on the Lord of its place.
3. [`SUB-0012`] The second sign from the Ascendant, its Lord, or a planet in it. A benefic in the second, or joined to the Lord of the second by trine or sextile, signifies much substance, most with Jupiter; the Sun by day is below Jupiter; the Moon by night is below the Sun; Venus is below the Moon.
4. [`SUB-0013`] Jupiter, who naturally signifies substance. Jupiter in the second: affluent, never poor, stronger if he is Lord of the Ascendant. A proposition attributed in the source to al-Mansur (Arabic name; translation: the victorious one): he never will be a pauper whose nativity Lord is Jupiter; stronger still with Sagittarius rising and Pisces on the fourth.
5. [`SUB-0014`] If Jupiter is impeded: by day, the Sun, if in a good place from the Ascendant and free (below Jupiter's signification). By night, the Moon, if in the second or another good place and free (below the Sun's).
6. [`SUB-0015`] The planet that is the al-mubtazz over the place where the al-mubtazz of the Part of Substance or Part of Fortune stands (below the Moon's).
7. [`SUB-0016`] The planet in whose domicile the Moon stands, if in the Ascendant, second, an angle, or another good place, and free (below item 6).
8. [`SUB-0017`] A planet in the second, if free and especially with dignity there or a benefic (below item 7).
9. [`SUB-0018`] If the Lord of the Ascendant and the Lord of the fourth are the same planet, and he is free: equal to a benefic in the second.
10. [`SUB-0019`] The Lords of the triplicity of the house of substance. If all are free, riches come in abundance. If two are sound, riches come in two parts of life. If one is sound, in one third of life. If none is sound, riches never come by this means.
11. [`SUB-0020`] The Lords of the triplicity of the sign of the Sun (diurnal) or of the Moon (nocturnal), judged as in item 10.
12. [`SUB-0021`] The Lords of the triplicity of the Ascending sign (below item 11).
13. [`SUB-0022`] The Lord of the sign in which the Part of Fortune stands, if in the second or another good place and free (less than item 12).
14. [`SUB-0023`] The Lord of the sign in which the Part of Substance stands (comparable to item 13).
15. [`SUB-0024`] The special configuration: the Sun on the line of the Midheaven (2 degrees ahead or 5 degrees after the cusp), the Moon going toward him from the left by trine or sextile, and the Lord of the house of substance in his own domicile or exaltation going to conjunction, trine, or sextile with the Lord of the Ascendant. This signifies a great name, great fame, and great power. It is stronger if Jupiter is Lord of the house of substance. If the Lord is another planet, immense substance comes without exceeding fame. The source cites the figure with 19 degrees Aries on the Midheaven and 25 degrees Cancer rising with the Sun and Jupiter free from malefics and their Lords: the native's name will be exalted and his fame broadcast through the whole world.
16. [`SUB-0025`] The planets with which those significators are joined, or who are elevated over them, especially the one stronger in dignity or fortune (much below item 13).
17. [`SUB-0026`] The al-mubtazz over the aforesaid places (lowest of all).
18. [`SUB-0027`] If all those Lords are impeded: the Lords of the exaltations, then the bounds, then the triplicities, then the faces.

#### 2.9.3.1. Preference Rules for Step 1: Find the Significator of Substance (Cascade)

[`SUB-0028`] The principal and stronger significators are: the Part of Fortune, the Part of Substance, the second and its Lord (generally and more for substance), and Jupiter, who is always the most general significator of substance even if not always the strongest.

#### 2.9.3.2. Part of Fortune Takes Precedence

- [`SUB-0029`] The Part of Fortune signifies the native's substance, prosperity, status, and whole condition. The Part of Substance is attributed to riches alone. The Part of Fortune is therefore preferred to the Part of Substance.

#### 2.9.3.3. Strength of the Increase When the Significator Is Found

[`SUB-0030`] If the chosen significator stands in the Ascendant or another angle, or in one of its own domiciles (especially the one holding the Part of Fortune), and is free, prosperity and much wealth come.

- [`SUB-0031`] If the Lord of the Ascendant or a benefic also aspects him, free, more so by trine or sextile, more so with reception: substance increases by half of the total when he is the Lord of the domicile; by one third if he is the Lord of the exaltation (with greater fame); by one fifth if the Lord of the bound; by one seventh if the Lord of the triplicity; by one twelfth if the Lord of the face.
- [`SUB-0032`] If the aspect is square or opposition: much less than this; worse without reception.
- [`SUB-0033`] [Uncertainty] The source's wording makes the fraction depend on which dignity the aspecting or significant planet holds; it is not fully explicit whether the fraction attaches to the significator or to the aspecting planet. Report both readings when the case arises.

#### 2.9.3.4. Malefic and Benefic Significators

- [`SUB-0034`] A malefic significator, even well disposed, conveys less good than a benefic. If made unfortunate and badly disposed, it brings intolerable poverty.
- [`SUB-0035`] A malefic in the second, or its ray without dignity there, without the presence or aspect of a benefic, or in one of the places signifying substance, or if the significators of substance are impeded: judge the contrary of the good readings.
- [`SUB-0036`] Strong benefic significators show great good; impeded, little.

#### 2.9.3.5. Complete Fortune and the Fixed Star Cor Leonis

- [`SUB-0037`] If all the significators are fortunate and strong (the source says this hardly or never occurs), the native will have immense and inestimable riches and a sublime, excellent status, even rulership over the whole world regardless of his origin, and this remains for his whole life.
- [`SUB-0038`] Fixed stars of the malefic nature that Bonatti says he listed earlier may diminish this. [Blocked Step] That list is not in this source. Cor Leonis (Latin; translation: Heart of the Lion, the fixed star in Leo) in the Ascendant or Midheaven, within 1 degree before or 3 degrees after the cusp line, raises the sublimities to an immense degree but ends them badly unless a strong benefic aspects the star by trine or sextile. The native then dies a bad death or falls from his dignities. A benefic aspect diminishes Cor Leonis's malice by one fourth. A malefic aspect increases his misfortune.
- [`SUB-0039`] If only some of the significators are sound, judge the prosperity and wealth in proportion to the share that is sound.

### 2.9.4. Step 2: Find the Source of Substance (by House)

[`SUB-0040`] Take the house in which the significator of substance stands, the al-mubtazz over that house, and any planet in that house. Also note the planet with which the significator is joined. Judge the source as follows.

- [`SUB-0041`] First house: from his own person, industry, little worry or labor.
- [`SUB-0042`] Second house: from his own possessions and goods; commerce and arts employing money.
- [`SUB-0043`] Third house: through siblings, unrelated neighbors, short journeys of two days or less, younger or lower relatives and in-laws.
- [`SUB-0044`] Fourth house: through fathers, uncles, fathers-in-law, older ancestral blood relatives; land and houses; things dug from the ground; a buried treasure (most rarely); furnaces.
- [`SUB-0045`] Fifth house: through children, magnates carrying out the affairs of kings, moderate journeys (two to four days), banquets, taverns, games.
- [`SUB-0046`] Sixth house: through male and female slaves, servants, small unridden animals (sheep, goats, pigs, dogs, birds).
- [`SUB-0047`] Seventh house: through women, partners, enemies.
- [`SUB-0048`] Eighth house: through women's dowries and goods, partners' or enemies' goods, someone's death, inheritances, a woman's goods apart from her dowry.
- [`SUB-0049`] Ninth house: through religion and the religious, long journeys (merchants traveling far).
- [`SUB-0050`] Tenth house: through a king, a profession, magistracy, office, lay dignity such as generalship or civil authority.
- [`SUB-0051`] Eleventh house: through friends, a ruler's soldiers or household, business dealings, lending, harvests, unexpected fortune, or matters on which he hopes for money.
- [`SUB-0052`] Twelfth house: through prison or prisoners (guards or those who release prisoners for money), hidden enemies, great animals, low-class detestable duty, thievery.

#### 2.9.4.1. Additional Source Indications

- [`SUB-0053`] Saturn as significator: heavy labors or great buildings.
- [`SUB-0054`] Jupiter: offices, duties, and burden-bearing, both extraordinary (deputyship of fortresses, judge's office) and ordinary, by means of honor.
- [`SUB-0055`] Mars: raising armies and ruling cities.
- [`SUB-0056`] Sun: discovering raw gold or buying it at a low price; Sun in the fourth: finds it underground.
- [`SUB-0057`] Venus: women or donations.
- [`SUB-0058`] Mercury: merchants, mercantile dealings, scientific industry.
- [`SUB-0059`] Moon: unexpected silver, journeys, sailing, managing merchandise.
- [`SUB-0060`] Saturn as al-mubtazz over the Part of Substance with Jupiter conjoined, more so in the Ascendant, Midheaven, or another good place, in a common sign: inheritances from foreign parts, especially through women. More so if Jupiter has al-'ittisal with the Moon, and more if planets of the significators' sect are in her conjunction; the inheritances then remain in his possession. If a planet of the contrary sect is elevated over the al-mubtazz, or follows him from the neighboring sign, the native loses what he acquired, and it will not remain long.

#### 2.9.4.2. The Part of Fortune in a Planet's Dignities

[`SUB-0061`] If the Part of Fortune is in the domicile, exaltation, or two lesser dignities of a planet, and that planet is joined to it or aspects it, the source of substance and the company of the native's fortune are:

- [`SUB-0062`] Saturn: slaves; middle-aged and older men (fifties up to middle old age); low-class persons. Stronger in the exaltation than in the domicile or other dignities. If in the angles, the fortune is raised and greatly exalted.
- [`SUB-0063`] Jupiter: great men and nobles, bishops, and other wise people.
- [`SUB-0064`] Mars: generals of armies, bellicose men, warriors.
- [`SUB-0065`] Sun: kings and princes like kings.
- [`SUB-0066`] Venus: women, eunuchs, and effeminate men.
- [`SUB-0067`] Mercury: the wise, scribes, and those doing business.
- [`SUB-0068`] Moon: persons skilled in law, legal men.
- [`SUB-0069`] Condition qualifier: if the aforesaid planets are in angles and of good condition, fortune increases; in succeedents, moderate; in cadents or badly disposed, laborious, burdened, impeded, and diminished.

### 2.9.5. Step 3: Means of Acquisition (Lawful or Not)

[`SUB-0070`] Judge by the planet that is the significator of substance (Lord of the Part of Fortune or Substance, the Sun, the Moon, or a triplicity Lord).

- [`SUB-0071`] Saturn, good condition (fortunate, strong, joined to benefics, in an angle or succeedent): licit and suitable means, by law. Impeded (retrograde, combust, with malefics, cadent): more likely wickedness, deception, lying, pilfering, or something clandestine.
- [`SUB-0072`] Jupiter, good: licit and praiseworthy means. Impeded: sometimes lawful, sometimes wicked, sometimes licit, sometimes illicit.
- [`SUB-0073`] Mars, good: licit and illicit means without care for the source ("a denarius in the purse, a peasant in the ditch"). Impeded: law and wickedness, robbery, cutting of roads, arson, illicit bloodshed, from anyone regardless of sex, rank, or dignity.
- [`SUB-0074`] Sun, good: licit, required, and reputable means. Impeded: any means, caring little about law or wickedness, but able to whitewash the wickedness.
- [`SUB-0075`] Venus, good: praiseworthy and licit. Contrary condition: reprehensible ways, in which lies are committed, and he is not despised for taking such advantage.
- [`SUB-0076`] Mercury and the Moon are not like the others: substance is acquired according to the condition and nature of the planet with which Mercury or the Moon is joined. If joined to none: small merchandise and short journeys.
- [`SUB-0077`] Always check whether the significator of substance is joined to another planet. The joined planet interposes:
    - [`SUB-0078`] Good with good: goodness increased.
    - [`SUB-0079`] Bad with bad: malice increased.
    - [`SUB-0080`] Benefic with malefic: goodness decreased.
    - [`SUB-0081`] Malefic with benefic: malice decreased.

### 2.9.6. Step 4: Timing Within Life

#### 2.9.6.1. Thirds of Life by the Triplicity Lords

- [`SUB-0082`] The Lords of the triplicity of the house of substance (preferred by Bonatti over other significators for time): the first Lord rules the first one third of life, the second the second third, and the third the last third.
- [`SUB-0083`] If a Lord is of good condition and well disposed, the native has substance in that third and is in need in the others. If two are made fortunate, substance comes in their two thirds. If all are fortunate, substance abounds all life. If all are unfortunate, he is in need for his whole life.
- [`SUB-0084`] If the al-mubtazz over the place of substance is other than a triplicity Lord: oriental means substance in youth (the first half of life); occidental means the last half. Make him a participator with the triplicity Lord. If they agree in good, substance increases; if they disagree, the better signification is decreased.
- [`SUB-0085`] Combine every significator of substance with the triplicity Lord who governs the time: agreeing in good, increase; both bad, diminished and need; one fortunate and one weak, the goodness is less; if the more worthy significator is fortunate and the other unfortunate, the goodness is diminished; reverse, the malice is diminished.
- [`SUB-0086`] Abu 'Ali: if the Lords of the triplicity of the authority luminary are all sound, free, and in the angles, prosperity lasts all life, more so if the significator of substance stands on the cusp of the angle and less the farther from the angle to the end of that house.
- [`SUB-0087`] Abu 'Ali: if only the first Lord of that triplicity is free, prosperity is in the first third, need in the second and third; if only the second, in the second third; if only the third, in the last third. If only the first is impeded, detriment is in the first third; second, second third; third, last third. If all are impeded, need for the whole life and a shortened life. Benefics in angles, malefics cadent, and luminaries well disposed mitigate this; the same is true if the Lord of the Ascendant and the Moon are in angles free of malefics or apply to planets in angles, more so with reception.
- [`SUB-0088`] If the Lord of the Ascendant applies to the luminaries, or they to him, and the Sun is in Aries or Leo, the Moon in Taurus or Cancer when applying to the Lord of the Ascendant (or the Lord of the Ascendant is in his own domicile and exaltation when applying, or one of them is in two of its own lesser dignities): prosperity for all his life, unless the Lords of the triplicity of the house of substance work against it.

#### 2.9.6.2. Time by Orientality and Position

- [`SUB-0089`] The significator of substance oriental and above the earth: fortune and good in the beginning of life. Occidental and below the earth: at the end. Oriental below the earth, or occidental above the earth: the middle.

#### 2.9.6.3. Time by Houses (Periods of Life)

- [`SUB-0090`] The Ascendant and second sign: the beginning of life to the end of adolescence.
- [`SUB-0091`] The tenth and eleventh signs: youth or young adulthood up to the end of mature age.
- [`SUB-0092`] The seventh and eighth signs: from the end of youth to the middle of old age.
- [`SUB-0093`] The fourth and fifth signs: from the middle of old age to the end of life.
- [`SUB-0094`] Abu 'Ali: the Part of Fortune signifies the beginning of life, its Lord the end. Each significator signifies the native's condition in its own time, according to its disposition at birth.

#### 2.9.6.4. Time of Events by Direction

- [`SUB-0095`] Direct the Part of Fortune to the bodies or rays of benefics and malefics.
- [`SUB-0096`] Joined to a benefic (especially Jupiter or Venus): good condition. Joined to malefics (especially Saturn or Mars): the contrary, unless the significators work against it.
- [`SUB-0097`] If benefics or their rays come to the Part of Fortune and the significators are joined to benefics or their rays, prosperity is increased twofold. If malefics or their rays come to it and the significators are joined to malefics or their rays, misfortune is increased twofold and goods diminished.
- [`SUB-0098`] If the Part is joined to benefics and the significators to malefics, or the reverse, each is decreased.
- [`SUB-0099`] Timing of events from the significators: they occur when the significators arrive at the angles of the nativity figure; the distance from the angles (considered in degrees) indicates years or months.
- [`SUB-0100`] Nearness to the angles: the closer to the cusp the faster the effect. Abu 'Ali: the Lords of the triplicity stand best in the first 15 degrees before the cusp of any angle (degrees going toward the cusp, not those that have passed it): more in the seventh than the fourth, more in the tenth than the seventh, more in the first than the tenth. Degrees after the first 15 through to the end of the angle give progressively less.

#### 2.9.6.5. Good Rearing

- [`SUB-0101`] Part of Fortune with the Moon in a nativity, with Jupiter aspecting it in a diurnal nativity or Venus in a nocturnal nativity: good rearing of the native, more so if the Part is in a good place from the Ascendant.
- [`SUB-0102`] If one triplicity Lord is well disposed but the Lord of the Part of Substance or Part of Fortune is badly disposed, he detracts from the triplicity Lord, and the reverse.
- [`SUB-0103`] If the significator of the nativity is in a masculine sign in diurnal nativities, or a feminine sign in nocturnal nativities, and is not impeded, his strength is greater and his testimony for good rearing is more true, whether life is long or short.

### 2.9.7. Step 5: Additional Tests (Increase or Decrease)

#### 2.9.7.1. Overall Weighing

- [`SUB-0104`] If all significators are well disposed, prosperity is increased. If all are badly disposed, it is decreased. If the more principal ones are well disposed and the less principal ones badly, prosperity is decreased and profit less; if the more principal are badly disposed and the less principal well, the misfortune is decreased and harms less.

#### 2.9.7.2. Sect Luminary's Triplicity Lords

- [`SUB-0105`] Consider the Lords of the triplicity of the Sun's sign (diurnal) or the Moon's sign (nocturnal).
    - [`SUB-0106`] In angles, fortunate and strong, aspected by benefics (more so if received): prosperous and happy fortune.
    - [`SUB-0107`] In succeedents: middling.
    - [`SUB-0108`] Malefics in angles and benefics in succeedents: need and labor in the first half of life, fortune and good condition in the last half. The reverse gives the contrary.
    - [`SUB-0109`] In cadents: misfortune and a life full of labor, unless the other significators work against it.

#### 2.9.7.3. Malefics in the Places of Substance

- [`SUB-0110`] Look at the second sign from the Ascendant, the second from the sign of the Part of Fortune, and the second from the sign of the Sun (diurnal) or Moon (nocturnal).
    - [`SUB-0111`] A malefic in any of them decreases other good significations. If the native has no other good significations, it signifies a fall of prosperity and bad condition, unless that malefic has its domicile, exaltation, or two lesser dignities there.
- [`SUB-0112`] Abu 'Ali: the Sun not aspecting the Part of Fortune or its Lord, or the sect luminary's Lord, signifies detriment and decrease of fortune. The same if the Moon is besieged by malefics, by day or night. The al-kadukhadah cadent from the angles or the Ascendant, in a bad place, and aspected by a malefic signifies the same.
- [`SUB-0113`] Malefics in angles and benefics in succeedents: labor at the beginning of life, prosperity at the end. The same holds if the Sun (diurnal) or Moon (nocturnal) is separating from malefics and joining benefics.
- [`SUB-0114`] The same applies to the Lords of the triplicity of the authority luminary, if cadent from the angles or the Ascendant and joining planets in their own domiciles, exaltations, or two other dignities.

#### 2.9.7.4. Part of Fortune and Its Lord

- [`SUB-0115`] Oriental, free from malefics, in the angles, aspecting the Ascendant, aspected by benefics: prosperity durable, good of life increased, firm, constant, vigorous.
- [`SUB-0116`] The Moon in her own domicile or exaltation, safe from the malefics: exaltation of the native and greatness of name.
- [`SUB-0117`] If these are cadent and impeded: a life full of labor and little usefulness, more so if they do not aspect the Ascendant.
- [`SUB-0118`] Benefics and malefics both aspecting the Part of Fortune and its Lord, benefics in angles: mediocre fortune.
- [`SUB-0119`] Lords of the triplicity of the Ascendant joined to planets in angles while themselves cadent: fortune and prosperity after labor and exhaustion. The same for the Lord of the Ascendant joined to a planet in an angle in its domicile or exaltation while himself cadent and in his own descension.
- [`SUB-0120`] These rules hold unless the significators of substance work to the contrary. Each significator interposes his share: if well disposed, he increases what the benefics signify and decreases what the malefics signify; if badly disposed, the reverse.

#### 2.9.7.5. Abu 'Ali's Method for the Second House

1. [`SUB-0121`] Look at the second sign and the planets in it. Benefics present, malefics and their aspects absent, its Lord free and in a good place from the Ascendant and the Sun: fortune with substance. The reverse: misfortune.
2. [`SUB-0122`] If the Lord of the Ascendant is joined to the Lord of the second: a multitude of substance easily, nearly without weariness. Look at the lighter of them (the one in an angle or applying): from matters already known, not fortuitous. If the lighter or applying planet is in a succeedent, acquisition is less, but good, fair, and licit. If in a cadent or another bad or shameful place, he gains by law and wickedness, persistent and greedy.
3. [`SUB-0123`] If no conjunction or application between them: the Lord of the domicile of substance in angles, free, with the Moon likewise: moderate substance. In succeedents: little. In cadents: labor, distress, and burden in acquiring a living; worse if impeded by the malefics.
4. [`SUB-0124`] The Lord of the Ascendant and Jupiter joined by body or aspect, fortunate and strong: prosperous life and much substance, more so if the applying planet is received. Otherwise less, in proportion.
5. [`SUB-0125`] The same for the Part of Fortune and its Lord in good places from the Ascendant, free from the malefics and their rays. And for the Moon in a good place from the Ascendant aspecting it, especially if received, and more if the reception is from a benefic.
6. [`SUB-0126`] The Moon's prerogative: in angles or their succeedents, increased in light and number, committing her virtue to a receiving planet, she signifies good fortune, a multitude of goods, and abundance.
7. [`SUB-0127`] The eleventh sign from the sign of the Part of Fortune: a benefic there signifies honesty of acquisition and a good method; a malefic signifies a dishonest method, illegitimate means, stronger if the sign is the malefic's domicile or exaltation or he has two lesser dignities there.
8. [`SUB-0128`] The Lord of substance, the Lord of the sign with the Part of Fortune, or the Lord of the eleventh sign from the Part of Fortune entering combustion: destruction of fortune, prosperity, substance, and good condition.
9. [`SUB-0129`] The Part of Fortune joined to benefics or in their opposition or square aspect, with malefics cadent from it: good fortune and increase. The reverse: the contrary.
10. [`SUB-0130`] The Lord of the Ascendant and the Lord of the second joined or applying: good condition. If they do not join, and the benefics are cadent from the Ascendant, the second, and their Lords: detriment, laborious suffering life, need throughout life.
11. [`SUB-0131`] These apply unless the main significators (the triplicity Lords of the house of substance and of the authority luminary, the Part of Fortune and its Lord, Jupiter, and the Part of Substance), especially the ones with more dignities in good places from the Ascendant, work against the malice of the malefic planets in the eleventh sign from the Part of Fortune. If those significators are impeded, they work against the goodness.

#### 2.9.7.6. Lord of the Ascendant by House Position

- [`SUB-0132`] First house: powerful among those near him, in his household, acquaintances, and equals in age.
- [`SUB-0133`] Second: fortunate in acquiring substance if good condition, joined to benefics, and received; otherwise a destroyer of substance.
- [`SUB-0134`] Third: fortunate among siblings (or appearing so); gladly goes on short and sometimes moderate journeys.
- [`SUB-0135`] Fourth: not malicious; loved by his father and older ancestors, good following from them.
- [`SUB-0136`] Fifth: happy in children and because of them; loved by men.
- [`SUB-0137`] Sixth: full of labor, worries, and many infirmities.
- [`SUB-0138`] Seventh: quarrels, contentions, irascible, litigious, goes with women here and there, appearing taken in by their will.
- [`SUB-0139`] Eighth: faint-hearted, deceiver, crafty, sad, indifferent to others, rejoices in others' inconvenience and suffers at their prosperity.
- [`SUB-0140`] Ninth: a man of the sciences and a lover of them; many pilgrimages and long journeys.
- [`SUB-0141`] Tenth: deals gladly with kings, great men, and those fit for a kingdom.
- [`SUB-0142`] Eleventh: compliant, good dealings, loved, many friends, few children.
- [`SUB-0143`] Twelfth: heavy, laborious, hindered life; many enemies, no or very few friends.

#### 2.9.7.7. Lord of the House of Substance by Position (Abu 'Ali)

- [`SUB-0144`] First house: acquires without labor, fatigue, or worry; more fruitfully if received by a benefic in an angle or succeedent.
- [`SUB-0145`] Second: from something belonging to the native.
- [`SUB-0146`] Third: the badness of the brothers.
- [`SUB-0147`] Fourth: good condition of the parents; continued residence in his house.
- [`SUB-0148`] Fifth: children known in kings' palaces.
- [`SUB-0149`] Sixth: flight of slaves, loss of animals (especially small ones).
- [`SUB-0150`] Seventh: upheaval or turning around of things through injustice, dispersion, women, and contentions.
- [`SUB-0151`] Eighth: acquisition from what the dead leave; indifferent to how he makes or spends money.
- [`SUB-0152`] Ninth: acquisition from pilgrimages and religions from sects; cares only for hidden things.
- [`SUB-0153`] Tenth: substance from kings and because of them.
- [`SUB-0154`] Eleventh: from friends, business dealings, leasing, and merchandise.
- [`SUB-0155`] Twelfth: from prisons and enemies (especially hidden), low-class and shameful work; a thief and robber.

#### 2.9.7.8. Ptolemy's Addition: Children's Rulers and Name

- [`SUB-0156`] If the rulers of the domiciles or signs that give children (see the fifth house) stand in their proper places (the tenth, eleventh, first, and fifth) and are oriental, the native is powerful with a great name. If occidental and in the contrary sect, poor and unknown. [Uncertainty] An editorial note in the source suggests the Latin "natus" may refer to the native's child.
- [`SUB-0157`] If the aforesaid rulers and the Part of Fortune are in the Ascendant or with the Lord of the Ascendant: the native lives until he takes a wife, is loved by his parents, and is their heir. If contrary or in square or opposition to each other: a litigator, bitterly hating his parents, treating them badly, and not succeeding to their inheritance.

## 2.10. Third House: Siblings

### 2.10.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: judge existence, number, sex, concord, order, survival, and age-group condition of siblings.
- Requires: House 3 and ruler, Mars and its triplicity lords where used, Moon/Venus, Part of Siblings when available, signs of many/few children where the rule calls them, and relevant aspects.
- Outputs: sibling quantity/quality, sex indications, older/middle/younger indications, concord, survival, and blocked dependencies.

### 2.10.2. Required Inputs for Third House: Siblings

- [`SIB-0001`] The third sign from the Ascendant, its Lord, and planets in it.
- [`SIB-0002`] The Part of Siblings and its Lord.
- [`SIB-0003`] Mars (participates in the signification of siblings) and the Lords of the triplicity of the sign in which Mars stands.
- [`SIB-0004`] The al-mubtazz over all of these places, and planets that stand in or aspect those signs (by opposition, square, or other aspects).
- [`SIB-0005`] Ptolemy's alternative: siblings from the same mother are read from the tenth and eleventh houses (the eleventh signifies the mother as the tenth does, and the third is the fifth from the eleventh, the house of children of the same mother).

### 2.10.3. Step 1: Condition of the Siblings

- [`SIB-0006`] Benefics in those places, or aspecting the signs by trine or sextile (with or without dignity), or by square if they hold domicile or exaltation, bound, or triplicity there (bound and triplicity rank below domicile and exaltation): good condition and prosperity of the siblings. With dignity and trine or sextile: better still.
- [`SIB-0007`] Malefics in them, or aspecting by square or opposition: the contrary; stronger without dignity.
- [`SIB-0008`] Ptolemy's method (tenth and eleventh houses): benefics there give a multitude of siblings and their prosperity; malefics the contrary. Jupiter there, or Venus by day or the Moon by night (significators of the mother's purpose): the same. If these aspect Saturn by trine or sextile and are fortunate and strong, the siblings are good and numerous but below the previous case. If badly disposed, or malefics aspect from square or opposition: scarcity and weakness, stronger under the Sun's rays.
- [`SIB-0009`] A malefic in an angle, more strongly in the Ascendant: scarcity and bad condition (Saturn for the first-born, Mars for those born later). Mars mostly reduces their number by death.
- [`SIB-0010`] If the significators of siblings are well disposed and aspect the place of siblings by trine or sextile: the siblings are skillful or virtuous, powerful, and exalted. In the contrary condition: imbeciles, weak, or impotent. Many malefics impeding the significators: short life for the siblings.

### 2.10.4. Step 2: Number of Siblings

- [`SIB-0011`] Signs signifying many children: Cancer, Scorpio, and Pisces. The third sign among these, with its Lord in one of them: many siblings.
- [`SIB-0012`] Signs signifying few children: Gemini, Leo, Virgo, Capricorn, and Aquarius: scarcity of siblings. The remaining signs: a middling number.
- [`SIB-0013`] If between the Lord of the Ascendant and the aforesaid al-mubtazz there is one of the ways of "effecting" (listed in the source's earlier treatise on Considerations): many siblings. [Blocked Step] The list of those ways is not contained in this source; a project source must supply it.
- [`SIB-0014`] Mars in a sign of many children, with the planet in whose domicile he stands oriental, and the Moon not in a sign of few children: many siblings. The Moon in a sign of few children reduces the number.
- [`SIB-0015`] Scarcity indicators:
    - [`SIB-0016`] The Lord of the domicile of siblings combust, or entering combustion in a nocturnal nativity. Stronger if the Moon is separating from Saturn in a nocturnal nativity with Saturn in an angle, or from Mars in a diurnal nativity with Mars in an angle.
    - [`SIB-0017`] Abu 'Ali: Mars entering combustion; a malefic peregrine planet in the third sign (scarcity and death of the older siblings).
    - [`SIB-0018`] Abu 'Ali: Mars and the Lords of his triplicity in a good place in the circle and from the Sun: good condition, fitness, prosperity, and multitude. Mars in his descension or entering combustion, with the triplicity Lords in bad places: scarcity, weakness, and bad condition. The same if the Lords of the triplicity of the Ascendant are cadent. If they stand in signs of few children, scarcity; in middling signs, a middling quantity.
- [`SIB-0019`] Part of Siblings and its Lord: if they agree with the Lord of the domicile of the native's substance, the virtue of the significator is increased. If contrary, the virtue of the Lord of the domicile of siblings is reduced, but it still prevails over the Lord of the Part.
- [`SIB-0020`] Indications of older, middle, and younger siblings: 'Umar: the first, second, and third Lords of the triplicity of Mars signify older, middle, and younger siblings respectively; take the stronger and better condition among them. Ptolemy: eastern planets impart older siblings; western planets, younger.

### 2.10.5. Step 3: Sex of the Siblings

- [`SIB-0021`] Places and significators in masculine signs: mostly male siblings. In feminine signs: mostly female. In signs of few children: scarcity.
- [`SIB-0022`] If the domicile of siblings is a common sign and its Lord is in a common and masculine sign: siblings only from the same father. Both masculine: male. Both feminine: female. One of each: both.
- [`SIB-0023`] If the domicile is a feminine sign and its Lord is in a feminine sign: siblings only from the same mother. With Venus and the Moon also in feminine signs: only female.
- [`SIB-0024`] Moon in a masculine sign and Venus in a feminine one (or the reverse): both sexes; more so if the Ascendant is a sign of many children and the Moon is in one.
- [`SIB-0025`] If the Ascendant and the domicile of siblings (or either) are masculine, their Lords (or either) and the Lord of the fourth are in them, and Venus and the Moon are in feminine signs (or the reverse): siblings of the same father and the same mother.
- [`SIB-0026`] Ptolemy: masculine planets (free of impediments, in their qualities of the world) give male siblings; feminine planets give female ones. Bonatti reports an earlier source treating this differently.

### 2.10.6. Step 4: Concord and Dignity

- [`SIB-0027`] The Lord of the Ascendant and the Lord of the domicile of siblings agreeing, loving each other, or in trine or sextile: concord, love, and good will. Contrary: deceivers and grave enemies. Square: some friendship but not perfect, even with reception.
- [`SIB-0028`] Ptolemy: if the planetary significators of siblings are conjoined and united with Saturn by trine or sextile, the siblings love and honor each other. If not conjoined or in square or opposition, the native brings adversity.
- [`SIB-0029`] 'Umar: compare the strength of the al-mubtazz over the Ascendant with that of the al-mubtazz over the domicile of siblings. The stronger is in charge (native or siblings).
- [`SIB-0030`] Also: compare the Lords of the triplicity of the domicile of siblings with those of the Ascendant: whichever group is better disposed is preferred and exalted.
- [`SIB-0031`] The Lord of the Part of Fortune with the Part of Siblings: the older brothers hate each other.

### 2.10.7. Step 5: Order of Birth and Survival

- [`SIB-0032`] 'Umar: look at the space between the Midheaven and the Ascendant. A benefic there means children were born to the father before the native and still live. A malefic there means they have died. Benefics and malefics in common signs: two survivors or two dead.
- [`SIB-0033`] The space between the Ascendant and the fourth house (the angle of the earth) signifies siblings born after the native. The number of planets there is the number of siblings; planets in common signs double it. Malefics there: their death. Benefics: their durability.
- [`SIB-0034`] Sun and Saturn signify the father; Venus and the Moon the mother. The Moon's separation from planets (especially the Sun or Saturn) signifies those born before the native. The Moon's conjunction with other planets signifies those born after him and younger.
- [`SIB-0035`] 'Umar: take the stronger of the triplicity Lords of Mars. It indicates the native's rank among the children: first, fourth, seventh, or tenth. In an angle: first, or by the number of angles. In the Ascendant: first or fourth. In the Midheaven: first, fourth, or more. In the seventh: seventh, fourth, or first. In the fourth: first or fourth. Bonatti suspects a scribal error.
- [`SIB-0036`] Abu 'Ali: Lord of the triplicity of the Ascendant in the Ascendant: first-born of his mother. In the Midheaven or fourth: first or tenth. In the seventh: first or seventh. If not in an angle, look at planets between the Ascendant degree and the Midheaven degree: benefics mean living brothers; malefics mean he had one, but they died; neither means first-born of his mother.
- [`SIB-0037`] Abu 'Ali: planets between the Ascendant and the angle of the earth: benefics, his mother gives birth again and the children live. Malefics: she gives birth again but they do not live, or she conceives and aborts. None: she does not conceive after him.
- [`SIB-0038`] Abu 'Ali: Lord of the domicile of siblings in the Ascendant or seventh: no siblings. In the Midheaven: older siblings. In the fourth: siblings born after him.
- [`SIB-0039`] Abu 'Ali: the Moon in the Ascendant separating from benefics: good condition of siblings, especially long-lived. Separating from malefics: their detriment and approaching death.
- [`SIB-0040`] Abu 'Ali: the North Node in the domicile of siblings: the native's condition is below all his siblings'. The South Node there: the native's condition prevails over theirs.

### 2.10.8. Step 6: Prosperity by Age Group

- [`SIB-0041`] The first Lord of the triplicity of the domicile of siblings signifies the older siblings; the second, the middle ones; the third, the younger ones.
- [`SIB-0042`] A Lord of good condition and well disposed (in its own domicile or exaltation, or two other dignities, or in an angle or succeedent, in a good place from the Sun and the Ascendant, free): good condition, good disposition, exaltation, and fame for that group.
- [`SIB-0043`] The Lord of the third joined to a well-disposed planet of good nature, in its own dignities: prosperity, exaltation, and company and renown among princes, great men, nobles, kings, and the wealthy.
- [`SIB-0044`] Joined to a malefic (not receiving him), or made unfortunate, cadent, in its descension or detriment: vileness, imbecility, and low-class companions. The same logic applies to the second and third Lords for their groups.
- [`SIB-0045`] The Moon void in course: bad condition and impediment of the siblings.
- [`SIB-0046`] A free benefic as Lord of the domicile of siblings, or a free benefic in it applying to an unimpeded benefic: fitness of the siblings and of the native. A malefic with another malefic aspecting it, impeded: bad condition, detriment, and destruction of the siblings and the evil and impediment of the native.

## 2.11. Fourth House: Parents

### 2.11.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: judge father and mother, their condition, life indications, relations with the native, and death timing where supplied.
- Requires: parent significators, Houses 4/10 where the rule uses them, luminaries, Saturn/Venus, relevant Parts, triplicity lords, aspects, dignity, and direction inputs.
- Outputs: parent-specific testimony networks and timing branches.

### 2.11.2. Required Inputs for Fourth House: Parents

- [`PARENT-0001`] The fourth sign and its Lord, and any planet in it.
- [`PARENT-0002`] The Part of Fathers and its Lord; the Part of Mothers (by day taken from Venus to the Moon; by night the reverse; projected from the Ascendant) and its Lord.
- [`PARENT-0003`] The Sun (day) or Saturn (night) for the father; Venus (day) or the Moon (night) for the mother.
- [`PARENT-0004`] The degree of the conjunction or prevention and its sign and Lord.
- [`PARENT-0005`] The Lords of the triplicity of the Sun (day) or Saturn (night).

### 2.11.3. Step 1: Find the Significator of the Parents

1. [`PARENT-0006`] For the father, see the place of each: the fourth sign, its Lord, the Part of Fathers, the Sun (by day) and Saturn (by night), and the planet in the fourth.
2. [`PARENT-0007`] Find the al-mubtazz over the place of each and operate through the strongest. Follow this order: the Lord of the fourth house, then the Part of the Father and its Lord, then the Sun, then Saturn, lastly the planet in the fourth.
3. [`PARENT-0008`] The operative significator is stronger if in an angle not more than 3 degrees ahead of or 5 degrees behind the cusp, or likewise in a succeedent, or if it is one of the Lords of the other four dignities of the degree where it stands.
4. [`PARENT-0009`] This gives the span of the father's life, especially of the first-born. It is truest when the father's own nativity is unknown, because the father's life varies with revolutions as the years of nativities do.

### 2.11.4. Step 2: Length and Condition of the Father's Life

1. [`PARENT-0010`] Take the hilaj and the al-kadukhadah for the father (see section 2.11.5.).
2. [`PARENT-0011`] Direct the Part of the Father, the Sun, and the degree of the fourth to the benefics and malefics. According to the years given by the al-mubtazz, state the end of the father's life (said hardly ever to differ from what is signified in his own nativity).
3. [`PARENT-0012`] For the condition in each year: direct the profection of the father to the degrees of benefics and malefics; judge the year by the profection or revolution, and so judge the father's body and health.
4. [`PARENT-0013`] Dignities and honors of the father: the dasturiya (Persian-derived transliteration; translation as used in the source: no separate translation is given; it is a relation of diurnal planets oriental from the Sun) of the Sun by the diurnal planets if diurnal; by night, Saturn's dasturiya from the Sun. If the dasturiya exists, great dignities and honors come to the father. If not, the contrary.
5. [`PARENT-0014`] Time of events: the Lords of the triplicity of the Sun (diurnal) or of Saturn (nocturnal): the first, second, and third Lords govern the successive thirds.

### 2.11.5. Step 3: Hilaj and Years of the Father's Life

- [`PARENT-0015`] Diurnal nativity:
    1. [`PARENT-0016`] The Sun, if in an angle or succeedent with a Lord of his domicile, exaltation, bound, or triplicity aspecting him, is hilaj whatever the aspect. If only the Lord of the face aspects by trine or sextile and the Sun is otherwise well disposed, he is still hilaj.
    2. [`PARENT-0017`] The al-mubtazz over the Sun's degree is the al-kadukhadah and the significator of the years of the father's life.
    3. [`PARENT-0018`] If the Sun fails, test Saturn the same way, then the Part of the Father, then (Abu 'Ali) the degree of the house of the father.
- [`PARENT-0019`] Nocturnal nativity: test Saturn first, then the Sun, then the Part of Fathers, lastly the degree of the house of fathers.
- [`PARENT-0020`] Ptolemy: if benefics aspecting the Sun or Moon also aspect the Part of Fortune, the parents' substance lasts and is used profitably. If not, and malefics aspect, the native does not enjoy the parents' goods.

### 2.11.6. Step 4: Length or Shortness of the Father's Life

- [`PARENT-0021`] Jupiter and Venus joined to the Sun or Saturn (for the mother: Jupiter joined with the Moon or Venus, and the Sun and Saturn so joined), with mutual reception, each fortunate and strong: long life. The contrary: the contrary; one should more likely fear shortness than hope for length.
- [`PARENT-0022`] Short life if Mars is northern from the Sun or Saturn, or oriental from Saturn and occidental from the Sun, or follows them in the next sign, and Saturn is joined with the Sun by square or opposition. Trine or sextile decreases the malice; reception decreases it more.
- [`PARENT-0023`] The Sun and Saturn cadent from the angles: unlucky condition and weakness of the father.
- [`PARENT-0024`] Ptolemy: the Sun and Saturn in angles or ascending places signifies the father's short life, or a detriment or equal harm; more so in the first, tenth, second, or eleventh houses (faster places). In the seventh, fourth, eighth, or fifth: a less short life. Bonatti notes this concerns life after the hilaj; the earlier statement that these planets in angles signify a long life concerns the hilaj itself.
- [`PARENT-0025`] Mars aspecting the Sun by square or opposition: sudden death or impending damage to the eyes. From the eighth: death, more strongly if the eighth is Scorpio. From the sixth: the eye impediment, more strongly if the sixth is Virgo.
- [`PARENT-0026`] Mars aspecting Saturn by those aspects: death, a very cold fever, mutilation, burning, or harm by robbery. Conjunction from the eighth: death. From the sixth: fever. From other places besides the twelfth: mutilation. From the twelfth: robbery or hidden enemies.
- [`PARENT-0027`] Saturn and the Sun joined by these aspects without perfect reception (from whatever houses): death because of diseases, especially cold ones.

### 2.11.7. Step 5: Kind of Death and Relations

- [`PARENT-0028`] The al-mubtazz over the father's matter free from impediments: the father dies in his bed, a seemly death; more so if Jupiter or Venus stands in the eighth from the father's house. Impeded: the contrary; more so if Saturn or Mars is in the eighth from the father's house.
- [`PARENT-0029`] The al-mubtazz impeded by Mars by day or Saturn by night, from opposition or square, without a benefic's presence or aspect and without reception by the malefic: a bad and severe death of the father.
- [`PARENT-0030`] If the impeding malefic is the Lord of the Ascendant or the al-mubtazz over the Ascendant: the native kills his father or is the cause of his death.
- [`PARENT-0031`] Relations between native and father: the al-mubtazz over the Ascendant and over the father's house agreeing and in reception: concord and good will. Discordant: discord, lawsuits, hatred. 'Umar: in that case you could say he is not a legitimate son.
- [`PARENT-0032`] The Sun impeded by Mars (day) or Saturn (night): the father suspects evil from the native. The Moon impeded by Mars (day) or Saturn (night): the father will not believe him and always suspects evil from him.
- [`PARENT-0033`] Legitimacy ('Umar, citing certain sages): if the Lord of the Part of Fathers does not aspect the domicile of children, the Sun does not aspect the Lord of his domicile, and the Lord of the Part does not aspect the Part, the native is not that father's son. If any of these aspects, he is legitimate.

### 2.11.8. Step 6: Condition of Both Parents (Abu 'Ali)

- [`PARENT-0034`] For the father: the Sun by day, Saturn by night, and in both the fourth, the Part of Fathers, and their Lords. For the mother: the fourth, and the Part of the Mother and its Lord (by day from Venus to the Moon, by night the reverse, projected from the Ascendant).
- [`PARENT-0035`] Significators of the parents (or their sign Lords) in angles or succeedents, a benefic in the domicile signifying the father, and the Lords of the triplicity of the authority luminary sound and well disposed and in a good place: prosperity, good condition, gladness, and joy. The contrary: the contrary.
- [`PARENT-0036`] Sun in a good place and well disposed but the Lords of his triplicity impeded: good condition of the father at the time of birth but the contrary in future. Sun impeded but his triplicity Lords sound: bad condition at the native's birth but good fortune in future.
- [`PARENT-0037`] Direction: by day direct from the Sun and the Part of Fathers; by night from Saturn and the Part of Fathers, to the bodies and rays of the benefics and malefics.
    - [`PARENT-0038`] Arrival at a benefic without a malefic: good accidents, advantage, health; stronger if the Part of the Father and its Lord are in angles or succeedents.
    - [`PARENT-0039`] Arrival at a malefic: the contrary, with infirmities, impediments, and vile things; stronger if the Part and its Lord are cadent.
    - [`PARENT-0040`] For the mother: by day from Venus and the Part of the Mother; by night from the Moon and the Part of the Mother.
- [`PARENT-0041`] Degrees of the conjunction and prevention: benefics aspecting the conjunction degree with malefics cadent from it: good condition and exaltation of the father. Malefics aspecting with benefics cadent: his baseness. Both aspecting: middling. The sign of the conjunction and its Lord signify the father's affairs; the sign of the prevention and its Lord the mother's.
- [`PARENT-0042`] The fourth sign: Jupiter, the Sun, or Venus in it or aspecting it well: exaltation, height, and fortune of the father. A malefic in it or aspecting it badly without a benefic, or the fourth sign being the domicile or exaltation of the planet in whose domicile the Lord of the fourth stands: weakness and servitude of the father. If the afflicted sign is Taurus or Cancer: the same for the mother.
- [`PARENT-0043`] Sun and Moon in movable signs: the father is not of the same stock as the mother; the lower place indicates the lower stock (the Sun for the father, the Moon for the mother).
- [`PARENT-0044`] The Sun by day and the Moon by night signify the parents' affairs at the time of the child's birth; the Lords of the domiciles in which they stand signify the future of the father.
- [`PARENT-0045`] The significators of the father (the Lord of the domicile where the Sun stands by day; the triplicity Lord and exaltation Lord; by night the Lord of the domicile where Saturn stands with its triplicity and exaltation Lord; the Part of the Father; the Lord of the domicile where it stands) in their own domiciles or exaltations, free from malefics, aspected by benefics: exaltation, dignity, and acquisition of substance for the father. Stronger if the Part of Fortune and its Lord are fortunate; stronger again if the Part of the Father and its Lord are fortunate: lasting and constant good.
- [`PARENT-0046`] Force of the father: a diurnal planet in the dasturiya of the Sun signifies greatness of the father's force unless his own nativity works against it. If the father's and child's figures agree, it is increased.
- [`PARENT-0047`] The luminaries and the Lords of their domiciles and triplicities, in angles and free: good fortune of the native's parents. Impeded, joined to malefics, cadent, void in course: bad condition of the native and parents and destruction of their affairs.
- [`PARENT-0048`] The significators impeded, in bad places, void in course, in fall, descension, or detriment: the father's fall, baseness, miserable life, and loss of goods. More if Venus and Saturn are badly disposed. More again if Mars ascends after the Sun, or Saturn after the Moon, and benefics do not aspect the Sun or Moon.

### 2.11.9. Step 7: Date of the Parent's Death (Ptolemy)

#### 2.11.9.1. Father

1. [`PARENT-0049`] If the Sun aspects the Ascendant by day, direct him to the bodies and rays of the malefics by degrees of ascensions, one year per degree.
2. [`PARENT-0050`] If the Sun does not aspect the Ascendant and Saturn does, direct Saturn the same way.
3. [`PARENT-0051`] If neither aspects, direct the degree of the fourth.
4. [`PARENT-0052`] If the years reached equal the years signified by the planet with greater dignity (by day from the Sun and the Lord of his domicile; by night from Saturn and the Lord of his domicile; in both from the fourth and its Lord and the Part of Fathers and its Lord, or near them), the father dies in that year.

#### 2.11.9.2. Mother

1. [`PARENT-0053`] By day, Venus: if she aspects the Ascendant, direct her to the bodies and rays of the malefics by degrees of ascensions, one year per degree.
2. [`PARENT-0054`] If Venus does not aspect the Ascendant and the Moon does, direct the Moon; if neither, direct the degree of the tenth house.
3. [`PARENT-0055`] By night begin with the Moon, then Venus, then the tenth house degree.
4. [`PARENT-0056`] If the years reached equal the years signified by the planet of greater dignity (by day Venus and the Lord of her domicile; by night the Moon and the Lord of her domicile; in both the tenth house degree and its Lord and the Part of the Mother and the Lord of its domicile, or near them), the mother dies in that year.

## 2.12. Fifth House: Children

### 2.12.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: judge whether children are promised, number, sex, survival, timing, and relations.
- Requires: House 5/ruler, Jupiter, Venus, Moon, Mercury where called, Part of Children when available, fertility/sterility sign classifications, and relevant aspects.
- Outputs: child promise, quantity/sex/survival indications, age/timing, and explicit handling of the conflicting sterile-sign lists.

### 2.12.2. Required Inputs for Fifth House: Children

- [`CHILD-0001`] The tenth, eleventh, first, seventh, and fifth houses (places to examine for the givers of children).
- [`CHILD-0002`] Givers of children: Jupiter, Venus, the Moon, Mercury, the Lord of the fifth, the Part of Fortune, the Part of Children, and the Lords of those Lots.
- [`CHILD-0003`] Deniers of children: the Sun, Mars, and Saturn.
- [`CHILD-0004`] The sign of children, the sign of the al-mubtazz over the native's condition, and the Ascendant.
- [`CHILD-0005`] The Lords of the triplicity of Jupiter.
- [`CHILD-0006`] Signs signifying many children: Cancer, Scorpio, and Pisces (the watery signs). Signs signifying few or no children (sterile signs): see the discrepancy note in section 2.12.7.1.

### 2.12.3. Step 1: Whether the Native Has Children

#### 2.12.3.1. Annuz, Baruch, and Ptolemy

1. [`CHILD-0007`] Look at the tenth, eleventh, first, and seventh houses, and at the fifth.
2. [`CHILD-0008`] If one or more givers of children stand in those places or in the fifth, fortunate and strong, and a benefic aspects them by trine or sextile (with or without reception) or by square with reception: the native will indubitably have children. The exception: the significator is with a fixed star of the nature of Mars or Saturn in the same minute.
3. [`CHILD-0009`] If the givers are weak: few children.
4. [`CHILD-0010`] If no giver is in those places but the Part of Fortune or the Part of Children is there, and a malefic aspects it: children are denied completely, weak or strong. The exceptions: a benefic aspects the malefic by trine or sextile with reception; or the malefic is with a fixed star of the nature of Jupiter, Venus, or the Moon in the same minute; and the sign is not one of the sterile signs or Taurus (as the source states).
5. [`CHILD-0011`] Mercury takes the nature of the planet he is joined to.
6. [`CHILD-0012`] If a giver of children in one of those places is void in course: the native will have only one child.
7. [`CHILD-0013`] Mars and Saturn, or the Sun, in the Ascendant, tenth, seventh, eleventh, or fifth, or aspecting those places, with no benefic's conjunction or aspect to the places or to those planets, or with a sterile Ascendant and sterile signs on the places of children: no children.
8. [`CHILD-0014`] Ptolemy: malefics in masculine or sterile signs signify no child even if benefics aspect them, because masculine signs speak against children as sterile ones do. In feminine signs or signs of many children with benefics aspecting: a child with some defect of person, or a short-lived child.
9. [`CHILD-0015`] A masculine or sterile sign in one of the places of children and a feminine or many-children sign in another: children whom no one wants to befriend, or who abort. The majority decides, along with which planet is stronger, elevated over another, more numerous, stronger in those places, oriental, or nearer the angles.
10. [`CHILD-0016`] 'Umar: if the sign of children, the sign of the al-mubtazz over the native's condition, and the Ascendant are signs of many children: abundance of children. If there is no concord between the al-mubtazz of the Ascendant and the al-mubtazz of the house of children, and Jupiter is combust and Venus impeded: sterile; judge each sex separately.

#### 2.12.3.2. Particulars of the Children

- [`CHILD-0017`] Ptolemy: the particulars of the children can be understood by treating the planetary giver of children as an Ascendant (reading derived houses from it).
- [`CHILD-0018`] 'Umar: the al-mubtazz over the house of children (one or many) agreeing with the Lord of the Ascendant: the children are good, just, and love their father. The contrary: they hinder him.
- [`CHILD-0019`] A malefic significator of children impeding the Ascendant and its Lord: the children bring diverse impediments to the father. Impeding the Moon: to the mother.
- [`CHILD-0020`] Significators of children sound: the children are saved and do not die. Impeded: the children are rarely agreeable.

### 2.12.4. Step 2: Number of Children

- [`CHILD-0021`] Jupiter and Venus signify many children; Saturn and Mars, few; the Moon, a middling number; Mercury as he is disposed.
- [`CHILD-0022`] Places and significator in common signs (not sterile ones): twins, of the sex indicated by the places and significators.
- [`CHILD-0023`] Places in the watery signs (Cancer, Scorpio, Pisces): many children.
- [`CHILD-0024`] A feminine planet with a masculine place (or the reverse): children of both sexes. Planet and place of the same sex: children of that sex.
- [`CHILD-0025`] Givers in sterile signs, malefics elevated over them, or malefics as al-mubtazz over the places of children: they work to deny children. If they finally give them, hardly or never more than one child, whose death the father will see; if he lives, he is unfortunate and troubled.

#### 2.12.4.1. Part of Children

- [`CHILD-0026`] In the angles, or the succeedents of the tenth or fourth: multitude, goodness, and joy with them.
- [`CHILD-0027`] In the other six places: scarcity and their quick death.
- [`CHILD-0028`] Void in course: death of the first-born, or the mother aborts him and is saddened.
- [`CHILD-0029`] Abu 'Ali: the Part in a good, angular or succeedent place and well disposed: multitude, good condition, and good interaction. Cadent from the Ascendant, especially in the sixth or twelfth: scarcity and short life.
- [`CHILD-0030`] A free benefic aspecting the Part by trine or sextile, especially with reception: a great multitude. The same aspects without reception, or square with reception: a suitable quantity (somewhat below). Square without reception: children, but much below this. A benefic impeded, or a malefic aspecting (more so by square or opposition): weaker, fewer children.
- [`CHILD-0031`] If Jupiter does not aspect the Part of Children and Venus is impeded by Saturn: sterility or the fewest children; more if the Moon is also impeded.

#### 2.12.4.2. Abu 'Ali's Additional Tests

- [`CHILD-0032`] Lord of the Ascendant applying to the Lord of the seventh: many children from concubines. To the Lord of the sixth: from female attendants or slaves.
- [`CHILD-0033`] The Lords of the triplicity of Jupiter in angles or succeedents: multitude. In places other than the sixth and twelfth, in their own dignities, not impeded: a suitable quantity. Cadent, impeded by malefics, or combust: scarcity and unfitness.
- [`CHILD-0034`] Jupiter and Mercury in their own domiciles or exaltations, in angles or succeedents, with the Lords of their triplicities in good places from the Ascendant: multitude of children, with good and joy.
- [`CHILD-0035`] Jupiter, Venus, and Mercury free from the malefics, retrogradation, and combustion: many children. Impeded by the malefics, in their own detriment or descension, or under the rays: no children, or children who die before their father.
- [`CHILD-0036`] The fifth sign: a benefic in it, its Lord free from the aforesaid impediments and aspecting the tenth house: many benevolent children. A malefic in the fifth and its Lord impeded: scarcity and hastened death, especially if the impediment is in the third or sixth.
- [`CHILD-0037`] The Sun or Moon impeded by malefics without a benefic's aspect: scarcity of children and diminution of the native's substance.

### 2.12.5. Step 3: Age at Which Children Come

- [`CHILD-0038`] Mercury as significator: joined to an oriental planet, children in youth; to an occidental planet, after youth.
- [`CHILD-0039`] Lords of the triplicity of Jupiter: first oriental, in youth; second, in middle age; third, in old age. All oriental: any age, most in the first 25 years. All occidental: after youth.
- [`CHILD-0040`] The al-mubtazz over the house of children, or Jupiter, or the planet in whose domicile the al-mubtazz stands, oriental, or the Part of Children in the Ascendant: children in youth.
- [`CHILD-0041`] A planet appearing in the morning before the Sun, three signs or more away, or the Part of Children in the tenth: children in middle age.
- [`CHILD-0042`] Occidental, or the Part of Children in the seventh or fourth: children in old age.
- [`CHILD-0043`] Abu 'Ali: the most worthy planet in the significations of children oriental: youth; occidental: old age. In the tenth or eleventh: youth. In the fifth, eighth, or ninth: middle age. In the fourth or seventh: the end of life. The Part of Children in the Ascendant: youth; in the Midheaven: middle age; in the fourth or seventh: the end of life.
- [`CHILD-0044`] Combine the statements of the authorities by inference.

### 2.12.6. Step 4: Timing and Relations

- [`CHILD-0045`] Abu 'Ali: Jupiter or Venus arriving in a solar revolution at the place of the Part of Children, or aspecting it by square or opposition: children at that time (Jupiter has greater signification). The year (profection) arriving at the sign where Jupiter or Venus stood in the nativity: children in that year.
- [`CHILD-0046`] Concord between father and children: the planet most worthy in the significations of children and the Lord of the Ascendant. If either makes the other fortunate: concord. If one impedes the other: discord and enmity.

### 2.12.7. Uncertainties and Limitations for Fifth House: Children

#### 2.12.7.1. Sterile-Sign Lists

- [`CHILD-0047`] [Discrepancy] Sterile (few-children) signs: the third-house chapter lists Gemini, Leo, Virgo, Capricorn, and Aquarius. The fifth-house chapter's exception clause lists Leo, Virgo, Libra, Capricorn, Aquarius, and Taurus. The source does not reconcile them; report both when a judgment depends on the list.

## 2.13. Sixth House: Slaves, Servants, Small Animals, and Infirmities

### 2.13.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: keep four subdomains distinct: servants/domestics, animals, bodily infirmities, and impediments of the soul.
- Requires: House 6/ruler, Ascendant/ruler, Moon, malefics, relevant Parts, body/sign correspondences, aspects, dignity, and timing factors.
- Outputs: topic-specific condition, cause, body region, severity, timing, or other source-defined manifestations.

### 2.13.2. Part A: Slaves, Servants, and Domestics

#### 2.13.2.1. Required Inputs for Part A: Slaves, Servants, and Domestics

- [`SERVANT-0001`] The sixth sign and its Lord; the Part of Slaves and its Lord; the planet most worthy in the sixth; any planet in the sixth; Mercury and the Moon; the Lord of the Ascendant.

#### 2.13.2.2. Judgment for Part A: Slaves, Servants, and Domestics

[`SERVANT-0002`] Abu 'Ali (followed by Bonatti):

- [`SERVANT-0003`] Abundance of slaves, servants, household members, and domestics, with good, wealth, joy, and usefulness from them, if any of these holds:
    - [`SERVANT-0004`] Mercury oriental, in the Ascendant or tenth, joined to Jupiter by body or aspect, in a movable or common sign.
    - [`SERVANT-0005`] A luminary or another benefic in the sixth or twelfth.
    - [`SERVANT-0006`] The Lord of the domicile of slaves fortunate and free, joined to Mercury in an angle.
    - [`SERVANT-0007`] Mercury free, joined with a benefic or seeking its conjunction.
    - [`SERVANT-0008`] The Lord of the domicile of slaves in a good place from the Ascendant, or in the Ascendant, or in the sixth, free, joined to a benefic.
- [`SERVANT-0009`] Want and scarcity of slaves, with anger, sorrow, and discomfort because of them, if any of these holds:
    - [`SERVANT-0010`] Mercury retrograde or combust, or joined with the malefics in a fixed sign, or seeking their conjunction.
    - [`SERVANT-0011`] A malefic in the domicile of slaves or in the twelfth.
    - [`SERVANT-0012`] The Lord of the domicile of slaves a malefic, retrograde, impeded by malefics, or cadent from the angles or Ascendant without a benefic's aspect.
    - [`SERVANT-0013`] Mercury in the condition just listed for the Lord.
    - [`SERVANT-0014`] The South Node in the domicile of slaves.
- [`SERVANT-0015`] Relations between native and slaves: look at the planet most worthy in the sixth, the Lord of the sixth, the Part of Slaves and its Lord, any planet in the sixth, Mercury, and the Lord of the Ascendant. If they make each other fortunate: success, goodness, and concord with slaves. If they impede each other: the contrary. If the Lord of the Ascendant behaves well toward the significator of slaves and the significator toward him, goodness of each toward the other; if both badly, evil of each; if one well and the other badly, one seeks good and the other evil from his contrary.

### 2.13.3. Part B: Flock Animals and Unridden Animals

#### 2.13.3.1. Required Inputs for Part B: Flock Animals and Unridden Animals

- [`ANIMAL-0001`] The sixth sign and its Lord; Mars (natural significator of these animals) and whether he is direct or retrograde.

#### 2.13.3.2. Judgment for Part B: Flock Animals and Unridden Animals

- [`ANIMAL-0002`] Mars in Aries or Capricorn, in the Ascendant, tenth, or sixth, with Jupiter or the Sun aspecting him by trine or sextile, fortunate and strong, free: the native is fortunate in having a multitude of these animals, with good, usefulness, and joy. More if Mars is in his own dignities (praised also in Leo). More if the sixth is one of those signs and its Lord is in one of them, joined to a benefic or in its trine or sextile: wealth and profit, and the animals multiply.
- [`ANIMAL-0003`] The sixth is Taurus, Leo, Scorpio, or Aquarius, and Saturn is in it or aspects it by opposition or square: the native is saddened and impeded by these animals and suffers harm; more in Leo than in the others; less in Aquarius. If Mars or Jupiter has a dignity in the sixth, Saturn's hindrance is greater, unless one of them aspects him by trine or sextile with reception and is fortunate and strong.
- [`ANIMAL-0004`] Abu 'Ali: one of the signs of beasts there, the Ascendant suitable, and the Lord of the Ascendant with Mars or in his aspects from praiseworthy places: the native loves beasts and rejoices with them. The Moon in the aforesaid places signifies the same as the Lord of the Ascendant.

### 2.13.4. Part C: Infirmities and Diseases

#### 2.13.4.1. Definitions for Part C: Infirmities and Diseases

- [`HEALTH-0001`] An infirmity is a weakness or accident of the body that comes and goes away.
- [`HEALTH-0002`] A disease is an infirmity that comes and does not go away.

#### 2.13.4.2. Required Inputs for Part C: Infirmities and Diseases

- [`HEALTH-0003`] The Ascendant and its Lord; the sixth and its Lord; the Moon and the Lord of her domicile; any planet in the sixth; Mercury; the Part of Infirmities and the planet in whose domicile it stands; the places of these significators; the al-mubtazz over these places, especially the sixth.

#### 2.13.4.3. Step 1: General Health

- [`HEALTH-0004`] The al-mubtazz a benefic, in conjunction with the Lord of the Ascendant (more with reception): good health; few and light illnesses. 'Umar: fortunate with animals, slaves, and domestics if the al-mubtazz is a benefic or agrees with the Lord of the Ascendant.
- [`HEALTH-0005`] The al-mubtazz a malefic, joined to the Lord of the Ascendant or in an angle or succeedent, impeding the Lord of the Ascendant or the Ascendant: many infirmities and diseases.
- [`HEALTH-0006`] If the al-mubtazz is Saturn: illnesses mostly from cold and dryness, long-lasting: cancer, hunchback, gout, epilepsy, hyposarca, anasarca, morphew, elephantia, paralysis, and similar incurable or nearly incurable illnesses.
- [`HEALTH-0007`] If Mars is al-mubtazz, in an angle, joined with and impeding the Lord of the Ascendant: illnesses from heat and dryness (red cholera or blood): acute fevers, mania, abscesses not easily brought to maturity.

#### 2.13.4.4. Step 2: Mutilation and Eyes ('Umar, 'Umar al-Tabari, Abu 'Ali)

- [`HEALTH-0008`] 'Umar: the Part Azemena (translation: an inseparable accident; source term, described as a Lot of lameness) with the Moon in the ninth and Mars in the eighth, in signs of severed limbs: a limb cut off by a sword. With the Moon in another quarter and the Ascendant impeded by a malefic: accidents to the limb of the sign the Moon occupies, or the left eye in diurnal nativities and the right eye in nocturnal nativities.
- [`HEALTH-0009`] Luminaries in conjunction or prevention with malefics in square to the conjunction or prevention, and a malefic ascending: later loss of the right eye (Sun) and left eye (Moon).
- [`HEALTH-0010`] A luminary impeded by the square or opposition of malefics, or their corporal conjunction, with no benefic aspecting: loss of the eye that luminary signifies. Both luminaries impeded: both eyes.
- [`HEALTH-0011`] The Moon impeded by the malefics in some sign, without benefic rays to that bound: the member of that sign is destroyed.
- [`HEALTH-0012`] The Moon in Cancer, Leo, Scorpio, Sagittarius, Capricorn, or Aquarius: impediment of the eyes (and likewise the Ascendant). The Moon in Sagittarius, impeded or not: eye impediment; blindness feared unless a benefic aspects her.
- [`HEALTH-0013`] The Moon in Gemini, Libra, or Aquarius afflicted by Mars: rottenness and inflammation of the eyes; 'Umar adds leprosy unless a benefic aspects her.
- [`HEALTH-0014`] The Moon impeded by Saturn in Cancer, Scorpio, or Pisces without a benefic: cancers, gouts, swelling in the throat, white leprosy, and sore throats.
- [`HEALTH-0015`] 'Umar al-Tabari: the Moon in the Sun's square, or combust in one sign, or in the square or opposition of Mars: burning by fire.
- [`HEALTH-0016`] Venus impeded by Saturn or Mars and by the Sun and Mercury, without a benefic's aspect: the genitals are cut off. If the Lord of the eighth aspects the Moon, or is one of those planets, the native dies from the severing. If the Lords of the triplicity of the sign with Venus are fortunate and strong, dignity and honor follow the severing; if impeded, evil upon evil. A woman so afflicted will not give milk for weaning nor care for men or sexual solace.
- [`HEALTH-0017`] The Moon in the first or last degree of the signs with malefics (especially Saturn) projecting rays to that bound: the native loves with the greatest love and is publicly known because of it.
- [`HEALTH-0018`] Abu 'Ali: a malefic in the Ascendant (Mars in diurnal, Saturn in nocturnal nativities) joined to the Sun or Moon: weakness or destruction of vision. The luminaries impeded by the malefics or by the South Node joined to them: the same.

#### 2.13.4.5. Step 3: Cause and Quality of Illness

- [`HEALTH-0019`] Saturn in the domicile of infirmities, or in the sixth from the Moon's sign, or in the opposition or square of those places: illnesses from cold cause, more in a moist sign.
- [`HEALTH-0020`] Mars in the sixth from the Ascendant or the sixth from the Moon's sign, or in their square or opposition: illnesses from a hot cause, quickly ending, for good or ill.
    - [`HEALTH-0021`] The Lord of the Ascendant or the Moon aspecting Mars by trine or sextile without receiving him: a good determination.
    - [`HEALTH-0022`] Aspecting him by square, opposition, or any other aspect with reception: a bad determination; more likely he dies of those illnesses.
- [`HEALTH-0023`] The Moon, her domicile Lord, and the sixth sign free from the malefics: liberation from illness. The Moon, her Lord, and the Lord of the domicile of infirmities impeded by the malefics: many different illnesses.
- [`HEALTH-0024`] Abu 'Ali: the Moon joined to malefics or in their square or opposition, in a moist sign: most infirmities from cold and moisture. In a dry sign: illnesses from heat and dryness.

#### 2.13.4.6. Step 4: Timing

- [`HEALTH-0025`] The significator of infirmities oriental: illnesses in the first half of life; occidental: last half. In the Ascendant: beginning of life. Tenth: mature age. Seventh: decline. Fourth: near the end.
- [`HEALTH-0026`] The strength or weakness of the significator is the strength or weakness of the illnesses.
- [`HEALTH-0027`] The Part of Infirmities and its Lord free from impediments: salvation and good health. Impeded: infirmities and serious pains, more if no benefic aspects either.
- [`HEALTH-0028`] Abu 'Ali: the Ascendant and Moon are significators of the body; the Lord of the Ascendant and the Lord of the domicile of the Moon are significators of the soul. If the Ascendant and Moon are impeded by malefics and their Lords are sound: body infirm, soul healthy. If the Ascendant and Moon are free and their Lords impeded: body healthy, soul in quaking fear and sorrow.
- [`HEALTH-0029`] Ptolemy: consider the Ascendant, the seventh, and the sixth (which naturally signifies infirmity because it has no friendship with the Ascendant), and Saturn and Mars. If either or both are in those places or aspect them by square or opposition (or from wherever the aspect arrives): many infirmities and impediments. More if the Sun and Moon are impeded. More if the impediment is in the angles or succeedents. More if a malefic also aspects them. More again if the malefics are in angles or succeedents and aspect them by square or opposition, or trine or sextile without reception. The illnesses signified by the Ascendant, seventh, sixth, or the malefics themselves are weak according to how the al-mubtazz of those places over infirmities was found.

#### 2.13.4.7. Step 5: Where in the Body

- [`HEALTH-0030`] Illnesses occur in the part of the body signified by the sign in which the impeded al-mubtazz stands, and in the part signified by the al-mubtazz itself. If they differ, in both.
- [`HEALTH-0031`] Sign rulership of the body: Aries the head; Taurus the neck; Gemini the arms; and so on through the zodiac.
- [`HEALTH-0032`] Planetary rulership: Saturn the right eye, spleen, bladder; Jupiter the right hand, lungs, ribs; Mars the left eye, left ear, male genitals; the Sun each eye (more the right), the face, and practically the whole right side (because of his diurnality); Venus the buttocks and liver; Mercury the tongue and interior of the nostrils; the Moon the interior of the throat, epiglottis, and stomach, and in women the belly and private parts and the whole left side (because of her nocturnality).
- [`HEALTH-0033`] Ptolemy: the impeding stars oriental in the figure or from the Sun: mostly impediments (single events, short pains). Occidental in the world or from the Sun: mostly infirmities (lasting forever or recurring at intervals).
- [`HEALTH-0034`] Malefics in the beginnings of the signs: impediments from the navel upward. In the ends of the signs: from the navel downward. The same if the Moon is impeded in those places.
- [`HEALTH-0035`] Malefics in the last parts of signs: infirmities in the extremities (leprosy, foot gout, hand arthritis) unless a benefic aspects the malefics or is joined to them corporally. Such infirmities are serious and incurable.
- [`HEALTH-0036`] The Ascendant, seventh, sixth, or the malefics' conjunction in Cancer, Capricorn, Pisces, Leo, or Scorpio (signs of illnesses, but not the sole ones): cancers, fistulas, impetigoes, and leprosies. Gemini and Sagittarius: epilepsy or falling sickness.
- [`HEALTH-0037`] Ptolemy: the same effect if the benefics are united with the malefics and the malefics are elevated over them or stronger. If the benefics are in their own dignities, stronger than the malefics, and oriental in the world: the impediments are light, not foul or shameful.
- [`HEALTH-0038`] Jupiter conceals impediments and makes infirmities quiet down with external aids like physicians and money, more so with Mercury. Venus beautifies the impediments: the native consecrates himself to God and is freed or alleviated (incantations of the just, exorcisms, divine pronouncements, dreams and apparitions). Saturn joined with Venus: this will be noted and manifest. Mercury with Venus: with the patient's advantage and wealth, which will come because of his illness.

#### 2.13.4.8. Step 6: Specific Impediments (Ptolemy)

- [`HEALTH-0039`] Loss of vision in either eye if the Moon alone is impeded in the angles (oriental or occidental) at a conjunction or prevention; or in another figure with the Sun with al-'ittisal, or in a trine, sextile, or square with stars of a cloud-like nature: the nebulous star in Cancer, the Pleiades in Taurus, the point of the arrow of Sagittarius, the tail of Scorpio, the area around Adhafera and the tresses of Leo, Regulus, and the Pitcher of Aquarius.
- [`HEALTH-0040`] The Moon impeded in the fourth, occidental from the Sun, with Mars and Saturn oriental and the Moon going toward either; or the Sun in the fourth with both malefics ascending before the Sun or joined to him, and the luminaries conjoined in one sign or opposite each other with the malefics occidental from the Moon: impediments in each eye, by a blow or sword. In Aries, Leo, or Sagittarius: by fire. If Mars at least is joined with Mercury: in battle or a game like a battle, or by something moved unfairly against the native. Mercury with Saturn: by running of water into the eye or torture of the eyes.
- [`HEALTH-0041`] The Moon in the oriental half joined to Mars, with Venus joined to Saturn and united with Mercury as stated, Mars northern from her or in opposition: the native lacks genitals, plays both sexes' roles, or is born without an anus or with it excessively constricted. A woman: her private parts are not as they should be.
- [`HEALTH-0042`] Venus behaving so with Mercury, Mars, and Saturn, seeking the Sun's conjunction, the luminaries in masculine signs and quarters, Venus and the Moon occidental from the Sun, malefics following: a male is mutilated or suffers impediments in his testicles (especially in Leo, Aries, Scorpio, Capricorn, or Aquarius). A woman is sterile and may not escape impediments in one eye.
- [`HEALTH-0043`] Mercury and Saturn in the aforesaid angles with the diurnal luminary, Mercury retrograde, occidental, going toward the Sun's conjunction, with the Moon in their conjunction: the native is a stutterer and holds his tongue but is not wholly deprived of speech. Mars joined to them: holds his tongue less. Jupiter aspecting: his tongue is impeded little.
- [`HEALTH-0044`] The luminaries going to the conjunction of Mars and Saturn appearing in angles, or in their opposition; or the Moon in the node (jawzahirr) of one of them, or in the North Node or South Node; or in signs of infirmities (Ptolemy lists Aries, Taurus, Cancer, Scorpio, and Capricorn): a hunchback, a destroyed limb, azemena, lameness, crookedness, or shrinking of an official limb. The same if the malefics are joined to the luminaries corporally or by opposition or square at birth.
- [`HEALTH-0045`] The malefics in the tenth and northern of the luminaries, or the luminaries in the fourth: the impediments often come by accidents that follow the greatest terrors (drowning, falling into the hands of deadly enemies or robbers, a fall from or trampling by a horse, goring by a bull).
- [`HEALTH-0046`] Mars northern from the luminaries and al-mubtazz over one of those places: occasion of fire, burning, or great wounds. Saturn northern and al-mubtazz: submersion, falling headlong, and paralysis.
- [`HEALTH-0047`] The Moon in the two equinoctial and two solstitial points (if only the Moon and those signs are impeded): vernal equinoctial point, a peculiar curable white leprous morphew; summer solstitial point, impetigo, erysipelas, and the like; autumnal equinoctial point, white morphew; winter solstitial point, lentigo.
- [`HEALTH-0048`] The malefics in angles joined to the luminaries or either, oriental from them: Saturn, illnesses thinning and drying the body (cold humors), wounds, jaundice, coughing, intestinal wounds, sometimes leprosy; a woman, illness in the private parts. Mars, illness from hot and dry cause: bloody stinking spit, soreness of the lung and windpipe, loss of sense, scabies, lung blisters and cavities, inflamed choleric blood; wounds, cuts, and burnings inflicted because of his illnesses, especially hidden ones (fistulas, hemorrhoids), hot fiery ulcers, corroding ulcers; in women, illnesses from abortions and improper births.
- [`HEALTH-0049`] Mercury with one of those malefics in those places, with no benefic aspecting: he assists that malefic, increasing its malice.

### 2.13.5. Part D: Infirmities and Impediments of the Soul

#### 2.13.5.1. Definitions for Part D: Infirmities and Impediments of the Soul

- [`SOULIMP-0001`] Infirmities of the soul (for the astrologer) are principally two: magnanimity (excess) and pusillanimity (deficiency). These are hardly or never cured.
- [`SOULIMP-0002`] Secondary infirmities (ardor, sorrow, anger, and the like) are easily cured.
- [`SOULIMP-0003`] Impediments of the soul are excess or deficiency in a quality (for example wisdom so excessive that one is deceived, or so scant that one cannot avoid doing evil; impetuosity beyond measure; fearlessness beyond measure). These usually do not go away.

#### 2.13.5.2. Step 1: Impediments

- [`SOULIMP-0004`] Look at Mercury and the Moon: their condition, whether in angles or succeedents, and whether joined with the malefics by body or aspect.
- [`SOULIMP-0005`] If both are joined together, or joined with the malefics in the Ascendant, with the malefics northern from them, besieging them, or opposite them: many impediments of the soul.
- [`SOULIMP-0006`] The same if the al-mubtazz over the Ascendant is impeded by the malefics in these ways.
- [`SOULIMP-0007`] Qualities not exceeding or falling below measure are commendable.
- [`SOULIMP-0008`] These apply to the irrational soul and not to the rational one.

#### 2.13.5.3. Step 2: Insanity, Epilepsy, and Demonic Passion

- [`SOULIMP-0009`] Epileptics: the Moon and Mercury not united with each other, nor with the Lord of the Ascendant or its al-mubtazz, and the al-mubtazz is Saturn in diurnal nativities or Mars in nocturnal. Ptolemy: Saturn (day) or Mars (night) rules this quality.
- [`SOULIMP-0010`] Insanity and the like, in a nocturnal nativity with Saturn dominant (Mars by day), more if the Moon and Mercury are not united with each other or with the Lord of the Ascendant, a malefic stands in an angle, and this is in Cancer, Virgo, or Pisces. Saturn makes people possessed by an evil spirit more; Mars makes them more raging. Saturn's cause: superfluous moisture in the brain.
- [`SOULIMP-0011`] Occasions: a malefic in the angles with the aforesaid quality, more if Saturn is in his own being or Mars in his, elevated over the Moon, with her next to her exit from under the Sun's rays, and the Lord of her domicile joined to Saturn (conjunctional nativity) or Mars (preventional), with Saturn or Mars in Sagittarius or Pisces.
- [`SOULIMP-0012`] Saturn and Mars both predominant and both al-mubtazz: the infirmities (epilepsy, insanity, mania) are incurable but not very intense, nor very calmed.
- [`SOULIMP-0013`] Jupiter and Venus instead of the malefics, in the Ascendant, with the malefics in the seventh: curable, though often seeming intensified. Only Jupiter joined with the Moon: cured by diet and medicine, less severe. Only Venus united with the Moon: curable by Psalms, exorcism, incantations, prayers of a saint, intercessions, and the like.
- [`SOULIMP-0014`] The malefics in the Ascendant and Jupiter and Venus in the seventh: incurable, intense, obvious, loud, and fearful; the sick are unstable, must be chained or incarcerated, speak foul and shameful things and do foul deeds.
- [`SOULIMP-0015`] The demonic infirmity is caused by a moisture that takes away sense and makes him rage; such persons sometimes foretell future things and sometimes insult or strike people.
- [`SOULIMP-0016`] The Sun with Mars in those places, or in the angles (particularly the Ascendant or seventh): increased insanity. Jupiter in partnership with Mercury: increased epilepsy. Venus increases the aforesaid. Saturn with the Moon in those places: increased demonic passions and harmful moisture, and increased harmful impediments of the rational soul.

#### 2.13.5.4. Step 3: Excess and Deviance in Venereal Acts

[`SOULIMP-0017`] The source treats deviations of the nonrational soul by the following conditions, which it sets out as a group and then varies by sex and sign gender.

- [`SOULIMP-0018`] Base configuration: the Sun not united with the Moon or the Lord of the Ascendant and not in the Ascendant; Saturn in an angle in diurnal nativities or Mars in nocturnal ones; either is al-mubtazz over the Ascendant or over the domicile of the Lord of the Ascendant; Mars or Venus aspect the Sun or Moon; the Lord of the Moon's domicile is joined to Saturn (conjunctional) or Mars (preventional), principally in a domicile of Jupiter; the malefics conquer in the figure; the Moon and Sun are in masculine signs. Result: illnesses of the nonrational soul exceeding natural measure in venereal acts beyond what nature permits. In a woman, she takes the male role in what nature permits and unduly pursues what nature prohibits.
- [`SOULIMP-0019`] Mars or Venus (or both) in a masculine sign and masculine quarters, with neither luminary joined to them, nor to the Lord of the Ascendant, nor to the Lord of their sign: exceeding incitement to venereal acts, pursued against the permission of the law. A woman: drawn to unnatural acts with women, more than she should.
- [`SOULIMP-0020`] Ptolemy: Venus alone masculine: the acts are hidden. Mars also masculine: so open that sometimes women are presented as wives. Both masculine: between open and hidden.
- [`SOULIMP-0021`] If instead only the luminaries are so disposed in feminine signs: women do what is natural to them; men act contrary to their nature, with softness and femininity. If only Venus is feminine: a woman is excessive in unlawful sex with anybody; men are effeminate and soft, prone to sex, and do not prohibit illicit acts but do them in secret. If Mars is feminine and not Venus: they engage in fornication and illicit, uncovered acts without blushing.
- [`SOULIMP-0022`] Venus and Mars both oriental (from the Sun) assist open acts in masculinity; their evening and occidental quality assists hiddenness in femininity.
- [`SOULIMP-0023`] Saturn with them assists horrid, rotten, and great shameful things (bad morals). Jupiter with them increases beauty and decorum and a fit sense of shame. Mercury with them helps the detection of matters, hastens what is to come, and multiplies and increases their kinds.

## 2.14. Seventh House: Marriage, Partners, and Open Enemies

### 2.14.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: judge marriage quality/timing/spouse/durability, partners/associates, separation, and open enemies as separate branches.
- Requires: House 7/ruler, Venus, relevant luminary according to the source rule and native sex, marriage Part when available, planetary applications/combinations, reception, modality, and timing factors.
- Outputs: marriage and partnership testimony, dissolution/separation indications, and open-enemy judgments.

### 2.14.2. Part A: Marriage

#### 2.14.2.1. Required Inputs for Part A: Marriage

- [`MAR-0001`] The seventh sign and its Lord; any planet in the seventh; the Moon and Venus.
- [`MAR-0002`] The Part of Marriage (also called the Part of Betrothal; 'Umar calls it the Part of Wedlock) and the planet in whose domicile it stands.
- [`MAR-0003`] The al-mubtazz over these places and over the angles and their succeedents. For the al-mubtazz of the Ascendant and of the seventh, the source follows 'Umar: the al-mubtazz over the Ascendant and over the seventh themselves, not over their Lords.
- [`MAR-0004`] The Sun and the Moon, and the significators of marriage partners.

#### 2.14.2.2. Step 1: Whether the Marriage Is Good

- [`MAR-0005`] The Lord of the seventh (or its al-mubtazz) joined to the Lord of the Ascendant (or its al-mubtazz) by trine or sextile, more with reception, with the Lord of the seventh lighter (faster) than the Lord of the Ascendant: the native marries a good and fitting woman and rejoices.
- [`MAR-0006`] The same aspect without reception, or square with reception: marriage, but much below the above. Square without reception: much less again.
- [`MAR-0007`] The Lord of the Ascendant joined to the Lord of the seventh so that he is lighter than the Lord of the seventh: the native desires to copulate with women.
- [`MAR-0008`] The seventh sign Cancer, Scorpio, or Pisces, or the conjunction of the Lord of the seventh (or its al-mubtazz) with the Lord of the first (or its al-mubtazz) falling in them or out of them: many wives or an abundance of other women. The contrary conditions give the contrary.
- [`MAR-0009`] Abu 'Ali: Venus free from the malefics and impediments, in fit places, in a man's or woman's nativity: a good and fit betrothal. Impeded and in a bad place: destruction and malignity of the betrothal.
- [`MAR-0010`] Venus free and strong, but the Lords of the triplicity of her sign impeded: a good and decent wife, but evil and detriment follow because of the marriage.
- [`MAR-0011`] Only Venus impeded, with the triplicity Lords of her sign free: an unsuitable and disagreeable wife, but fortune, usefulness, and suitable good follow the marriage.

#### 2.14.2.3. Step 2: Timing of Marriage (Age)

- [`MAR-0012`] Venus in an angle or succeedent, fortunate and strong, with the Lords of the triplicity of her sign and she and they oriental: marriage in youth; fortunate with women, loved by them.
- [`MAR-0013`] The same holds (with later marriage, to a young girl, and less fortune) if the Moon is in the first or third quarter of her month (from separation from the Sun to half of her increase in light, or from the prevention to the middle of its decrease); Ptolemy calls these two portions "oriental."
- [`MAR-0014`] Venus impeded (cadent, combust, retrograde, or joined to malefics), the triplicity Lords impeded, she and they occidental, or between the Ascendant and fourth or between the seventh and tenth, or the Moon in the second or last quarter of the month (Ptolemy calls these "western"): marriage delayed to mature age, to an old woman, with misfortune because of women.
- [`MAR-0015`] 'Umar: Venus exalted above Saturn from the tenth: marriage in middle age, at a suitable time, and children in middle age.
- [`MAR-0016`] Venus in a movable sign, especially Cancer or Capricorn: firm stability on one wife.
- [`MAR-0017`] The Moon and Venus opposite or in square: evil and impediment in the marriage. In Gemini, Virgo, Sagittarius, or Pisces: more than one woman.
- [`MAR-0018`] Date of marriage: when the year of the nativity (profection) arrives at its seventh; or when the seventh is the Ascendant of a revolution (betrothal that year); or by the direction of the Moon to the planetary significator of the betrothal.
- [`MAR-0019`] Abu 'Ali (number of wives): seventh movable: betrothal to many women. The Moon joined to many planets in the same sign, or in al-'ittisal with them by trine or sextile: the same. Common: exactly two. Fixed, or the Moon void in course, or joined with only one planet: one woman.

#### 2.14.2.4. Step 3: Kind of Wife

[`MAR-0020`] By the Moon's conjunction (good condition, with reception):

- [`MAR-0021`] Joined to benefics by trine or sextile: a good, useful, suitable, and fit wife.
- [`MAR-0022`] Joined to Saturn by trine or sextile: difficult, feral, inflexible. By square or opposition: low-class, foul, and tasteless.
- [`MAR-0023`] Joined to Mars: unlearned, unruly, understands badly, unstable, a devastatrix. Mars in good condition subtracts from the malice; in bad condition he adds and makes her a fornicatrix.
- [`MAR-0024`] Joined to Jupiter (not impeded): good, suitable, proper, shrewd and wise in disposing household matters.
- [`MAR-0025`] Joined to Venus: full of jests, happy, very beautiful. If Venus or Mercury is impeded, less.
- [`MAR-0026`] Joined to Mercury: fond of learning, attentive, intelligent.
- [`MAR-0027`] The Moon combust and Saturn aspecting her by opposition or square, Jupiter not aspecting, and Saturn not receiving her: the native does not take a wife.
- [`MAR-0028`] Ptolemy: Venus with Jupiter, Saturn, or Mercury profits the native in marriage; the wife loves him and the children.
- [`MAR-0029`] 'Umar: Venus in the domiciles of Saturn with Saturn aspecting her, or Saturn prevailing and al-mubtazz over the house of marriage: the native is frigid in intercourse.
- [`MAR-0030`] 'Umar: the Lord of the seventh not aspecting the seventh, the Lord of the Moon not aspecting the Moon, the Lord of the Part of Marriage not aspecting the Part, and the Lord of Venus not aspecting Venus: the native does not marry.
- [`MAR-0031`] 'Umar: an al-mubtazz that is victor over the Ascendant, Moon, Sun, Part of Fortune, and the prenatal syzygy, with most planets feminine: an effeminate, soft native. In a woman's nativity with planets masculine: a masculine girl, nearly male.

[`MAR-0032`] By the Part of Betrothal:

- [`MAR-0033`] The Part and its Lord (or al-mubtazz) in angles or succeedents, fortunate and strong, joined with benefics: good, beautiful, suitable women.
- [`MAR-0034`] The Part cadent and the planet sound, or the planet impeded and the Part sound: middling.
- [`MAR-0035`] Both cadent and impeded with no benefic aspecting: low-class, unclean women.
- [`MAR-0036`] A benefic aspecting the Part (or the Lord of its sign), in an angle and direct: many good women free of vices. A malefic impeded (cadent, retrograde, combust): women of no usefulness, goodness, or profit, full of vices.
- [`MAR-0037`] Venus aspecting Saturn (especially by square or opposition), either cadent from the Ascendant, with Jupiter not aspecting either: the native delights little in women; if he marries, he delights little or not at all in intercourse.

[`MAR-0038`] By Venus's sign and condition:

- [`MAR-0039`] Venus in Taurus, Cancer, Libra, or Pisces: a wife related to him.
- [`MAR-0040`] Venus in Sagittarius or Pisces, or Jupiter in Taurus or Libra: a betrothal tending more to the majority than the minority, to good more than malice; praise from men.
- [`MAR-0041`] Venus in Capricorn or Aquarius: an aged woman. In Gemini or Virgo: an ignoble, low-class woman, a waiting-woman, or a female slave.
- [`MAR-0042`] The planetary significator of the woman free in its own domicile or exaltation: a noble woman. In other dignities: women corresponding in dignity. If received: a low-class woman but not much. If peregrine and not received: a female slave. In Cancer: an unsuitable and malign woman who permits no rest.
- [`MAR-0043`] Venus in Taurus, Libra, or Pisces, in an angle or succeedent, free of combustion, retrogradation, and malefic conjunction or aspect: a good and fitting marriage with good following. More with Jupiter aspecting her (not impeded); more with reception.
- [`MAR-0044`] Venus oriental: some rulership of the wife over the husband, by gladness, games, and dancing. Occidental, or in Virgo: little delight with his wives or other women unless Jupiter aspects Venus.
- [`MAR-0045`] Venus impeded (retrograde, combust, cadent): marriage delayed, with burdens and contrary experience.
- [`MAR-0046`] The Ascendant Aries or Scorpio and Venus combust (in front or behind, more behind): a sick wife with a hidden illness.
- [`MAR-0047`] Venus in her own domicile or exaltation: a woman elevated above the native who predominates over him; more so if the Lord of the seventh is northern from the Lord of the Ascendant. In her own triplicity or bound: much less. In her own face: less again, often.

#### 2.14.2.5. Step 4: Durability and Dissolution

- [`MAR-0048`] The Sun and Moon aspecting each other by trine or sextile in a man's or woman's nativity: the marriage is not dissolved except for a great reason.
- [`MAR-0049`] The Sun and Moon not aspecting, or in square or opposition, or malefics aspecting one of them: litigation or separation. Malefics aspecting the Moon in a man's nativity: dissent on the man's side. Aspecting the Sun in a woman's nativity: dissent on the woman's side. If the marriage remains, it endures with litigation, duress, contention, and hatred.
- [`MAR-0050`] Benefics aspecting the Sun or Moon: the marriage of the man (Moon) or the woman (Sun) endures in jesting, happiness, delight, and health.
- [`MAR-0051`] Malefics and benefics both testifying to the Sun or Moon: dissolved, then re-instituted and lasting in peace.
- [`MAR-0052`] Malefics aspecting the Sun by square or opposition without reception: a divorce with lawsuit, accusations, and great harshness. If Mercury aspects the malefics: the divorce is made public. If Venus testifies to those malefics: suspicion of adultery.
- [`MAR-0053`] A malefic in the seventh or fourth in a man's nativity: death of his wives; in a woman's nativity: of her husband. Venus occidental, peregrine, joined to malefics or in their square or opposition: their hastened death.
- [`MAR-0054`] Males whose significators or most are feminine: low-class, effeminate, soft, stupid, idle, weak ("without bones"); if wholly so, a man of passion. 'Umar: their life is cut short because moisture holds sway. Women with most significators masculine: vigorous, like a man; their life is cut short because dryness predominates.

#### 2.14.2.6. Step 5: Marriages of Women (Ptolemy)

- [`MAR-0055`] The Sun in the eastern quarters (from the tenth up to the Ascendant, and from the fourth up to the seventh): she is betrothed to an adult man in her youth, or to a young man in her old age; she does not take an old man.
- [`MAR-0056`] The Sun between the Ascendant and fourth or between the seventh and tenth: marriage delayed, or she marries an old man while young.
- [`MAR-0057`] The Sun from the beginning of Aries to the middle of Taurus, or from the middle of Leo to the end of Virgo, or from the middle of Scorpio to the middle of Aquarius, with the significator oriental: marriage in youth or to a young man.
- [`MAR-0058`] The Sun from the middle of Taurus to the middle of Leo, or from the beginning of Libra to the middle of Scorpio, or from the middle of Aquarius to the end of Pisces, with the significator occidental: marriage in old age or to an old man.
- [`MAR-0059`] 'Ali: the significator under the rays: she has none.
- [`MAR-0060`] The Sun in a fixed sign: one man (an oriental planet in that sign: a young man, and she may acquire another; occidental: past his youth). Common: two husbands; each oriental planet in that sign adds another husband; poor condition fewer. Movable: many husbands.
- [`MAR-0061`] Nature of the husband: the Sun joined to Saturn by trine or sextile: wise, honest, just, laborious. To Jupiter: humble, gentle, magnanimous, of good judgment. To Mars: unruly, cruel, disobedient, of bad judgment. To Venus: honest, decent, fine, handsome. To Mercury: laborious and profitable in matters of a man's life.
- [`MAR-0062`] Venus joined to Saturn: the husband is fatigued and withholds himself from venereal ways. To Jupiter: good, pure, honest, and modest. To Mars: hot complexion, a fornicator, soliciting venereal experience. To Mercury: inclined to love his wife but not a firm lover; loves his children.

#### 2.14.2.7. Step 6: Combinations of Venus, Mars, Saturn, and Others

- [`MAR-0063`] Venus, Mars, or Saturn conjoined or in good aspect in a suitable admixture: a good, useful, legitimate marriage.
- [`MAR-0064`] Venus joined to Mars by a good aspect with the Moon aspecting either: a male native marries a young girl or teenager. Venus joined to Saturn: an old woman. If the Sun is joined to them or to one of them: a female native marries a young man. If Mercury is joined: this is openly known.
- [`MAR-0065`] Ptolemy: Venus and Saturn in signs common to both (Capricorn and Libra) in a male nativity: union with his own sister or relatives (the source names the act as defilement). The Moon joined with Venus, Mars, and Saturn: something impure with two sisters or women related by close intimacy. In a woman's nativity, the Moon in signs common to Venus and Mars: something impure with two brothers or blood relatives.
- [`MAR-0066`] Venus joined to Saturn in those signs: a suitable and long-lasting marriage. With Mercury applying: profit and usefulness. With Mars also joined: not useful, not durable, ending quickly, harmful.
- [`MAR-0067`] Venus disposed like Mars and Saturn (in the domicile, exaltation, bound, or triplicity of one of them, or in a sign common to both): she marries a man her own age. All oriental with Venus most oriental: a younger husband (man's nativity: a younger wife). Occidental with Venus most occidental: an older husband (a man: an older wife).
- [`MAR-0068`] Ptolemy: Venus and Saturn in common signs: the marriage is between blood relatives. If the Moon shares the quality in the Ascendant or Midheaven, the source (following Ptolemy) lists specific forbidden unions with mothers, stepmothers, aunts, and other close relatives; if the Sun shares it with planets occidental, it lists forbidden unions with daughters and other close relatives. (The source notes the relationships in this passage appear jumbled.)
- [`MAR-0069`] The same quality in naturally masculine signs (Aries, Gemini, Leo, Libra, Sagittarius, Aquarius), naturally feminine signs (Taurus, Cancer, Virgo, Scorpio, Capricorn, Pisces), accidentally masculine places (the eastern quarters; the first, third, fifth, seventh, ninth, and eleventh houses), accidentally feminine places (western quarters; second, fourth, sixth, eighth, tenth, and twelfth houses), or with Venus in masculine signs and Mars and Saturn in feminine (or the reverse): the native is subject to venereal experience beyond what is proper.
- [`MAR-0070`] Near Aldebaran, or near the end of Leo or beginning of Cancer: foul, shameful, reprehensible venereal acts. In the Ascendant or tenth: made known immodestly. In the seventh or fourth: as secret as possible, or he lacks the male genitals or is sterile. With Mars there: the penis and testicles are cut off; for a woman, unsuitable female parts or castration.
- [`MAR-0071`] Venus separating from Mars, or Mars from Saturn, in a man's nativity, with Jupiter testifying: moderate intercourse, natural means only. Mars joined to Saturn alone: not eager, not willing, lazy. Mars united with Venus and Jupiter: easy and willing though he repents and denies, tries to restrain himself and pretends abstinence. Mars joined with Jupiter and Venus, or with only one, without Saturn aspecting: eager for adultery and debauchery; gladly uses indulgent foods and drinks.
- [`MAR-0072`] Venus, Mars, or Jupiter occidental with another oriental: foul intercourse with both men and women. Only Mars and Venus occidental with Jupiter oriental: abhors foul intercourse with men, engages with women. Mars and Venus joined in feminine signs or quarters: submits to foul and wicked intercourse. Both oriental: inclined to do it with men more than with women. Oriental and in masculine signs with Mars stronger than Venus and she more remote from the Sun: prefers men to women in every way. Occidental with Venus more remote from the Sun: inclined to women, gladly to low-class and ugly ones (waiting-women and slaves). Mars more occidental than Venus: noble women, married women, or his own mistress.
- [`MAR-0073`] Woman's nativity: Venus joined at once to Jupiter and Mercury: humble, modest, clean. Venus with Mercury, or with Saturn participating: gladly cleaves to venereal experience, with remorse of conscience and restraint. Venus only with Mars: willing and indecent. If Jupiter aspects them and Mars is under the Sun's rays: much aroused, avoids no man (low-class, servants, slaves, strangers). Venus under the rays with Mars: lies with her lord or with nobles. Venus and Mars in feminine signs or quarters, occidental: delights with men. Saturn joined to both: horrid and wild; if Saturn is oriental: desires adultery and loves men she finds alone.
- [`MAR-0074`] Ptolemy: Jupiter always mitigates these impediments. Mercury assists these delights and their foulnesses.

### 2.14.3. Part B: Partners and Associates

#### 2.14.3.1. Required Inputs for Part B: Partners and Associates

- [`PARTNER-0001`] For the native: the Ascendant, its Lord, and the Moon. For the partners: the seventh and its Lord. For the nature of the partnership: the tenth and its Lord. For its end: the fourth and its Lord.

#### 2.14.3.2. Judgment for Part B: Partners and Associates

- [`PARTNER-0002`] The Lord of the Ascendant and the Moon in fixed signs, with a benefic Lord and the Moon free: good, lasting participation, but not much wealth.
- [`PARTNER-0003`] The same with a malefic Lord and the Moon impeded: the contrary.
- [`PARTNER-0004`] Common signs: good, faithful partners; wealth together; the partnership and merchant dealings often renewed, often with usefulness.
- [`PARTNER-0005`] Movable signs: the participation is not uniform; sometimes litigation, suspicion, and confusion, followed by reconciliation and durability.
- [`PARTNER-0006`] A malefic in the Ascendant impeding them: pain, fraud, and the cause of separation come from the native's side. In the seventh: from the partners' side.
- [`PARTNER-0007`] Sahl: benefics in the Midheaven multiply their wealth; malefics decrease it.

#### 2.14.3.3. How Separation Occurs

- [`PARTNER-0008`] The Moon joined to the Lord of her domicile or its al-mubtazz, in good condition: separation with delight, a full spirit, usefulness, and wealth.
- [`PARTNER-0009`] The Lord of her domicile (or its al-mubtazz) not aspecting her, or aspecting her and unfortunate: separation through the partners' bad will and suspicion of deceit; stronger if the impeding malefics are below the earth. They do not remain good friends.
- [`PARTNER-0010`] Sahl: the Moon joined to the Lord of her domicile and a malefic joined to them in one sign or aspecting them: they are not separated except by death.

### 2.14.4. Part C: Open Enemies

#### 2.14.4.1. Required Inputs for Part C: Open Enemies

- [`ENEMYOPEN-0001`] The Ascendant and its Lord; the seventh and its Lord; the places of the luminaries; the Part of Fortune and its Lord; the Part of Enemies and its Lord; Saturn and its Lord.

#### 2.14.4.2. Judgment for Part C: Open Enemies

[`ENEMYOPEN-0002`] Many enemies, with suffering, if most of the above are badly disposed, specifically:

- [`ENEMYOPEN-0003`] Malefics in them, with them, or aspecting them by opposition or square (the square is less malicious than the opposition).
- [`ENEMYOPEN-0004`] The Lord of the Ascendant and the Lord of the seventh aspecting each other by those aspects.
- [`ENEMYOPEN-0005`] The Lord of the Ascendant in the seventh and the Lord of the seventh in the first, more if the Lord of the seventh is a malefic.
- [`ENEMYOPEN-0006`] A malefic in the seventh or in the place of the Part of Enemies.
- [`ENEMYOPEN-0007`] A significator that is a malefic (or impeded by malefics) aspecting the Lord of the Ascendant.

[`ENEMYOPEN-0008`] Few enemies: a benefic or well-disposed planet in those places (or one of them), fortunate and strong, aspecting the Lord of the Ascendant, who is not the Lord of the seventh, with the Lord of the seventh not aspecting the Lord of the Ascendant.

[`ENEMYOPEN-0009`] Harm and destruction from enemies:

- [`ENEMYOPEN-0010`] The Lord of the seventh (or its al-mubtazz) aspecting the Lord of the first, or the al-mubtazz of the first impeding him: harm, impediment, and possible ruin. More if the Lord of the eighth aspects him.
- [`ENEMYOPEN-0011`] More again if the Lord of the first has a dignity in the eighth (besides the face) and the Lord of the eighth impedes him: death by the hands of enemies. More certainly if Mars is Lord of the eighth: hardly escapable, more often in war.

[`ENEMYOPEN-0012`] Nature and duration of enmity:

- [`ENEMYOPEN-0013`] The native's significator and the significator of his enemies (or the Lord of the Part of Enemies) more than 17 degrees apart, not aspecting one another from the noted aspects or opposite each other: public enemies and long-lasting enmity, perhaps never ended.
- [`ENEMYOPEN-0014`] Square: lesser and shorter enmity, rooted in envy (one making more money than the other).
- [`ENEMYOPEN-0015`] No trine, sextile, or harmony between them through a luminary: inextinguishable enmity.
- [`ENEMYOPEN-0016`] The hilaj of the native being separated from the hilaj of the enemies: temporary enmities.
- [`ENEMYOPEN-0017`] Saturn as the hilaj of one and Mars of the other (or the reverse): enmity for practically no reason, from contrariety of natures. Mars and Mercury: enmity over knowledge and the like.
- [`ENEMYOPEN-0018`] The native's significator a malefic impeding the significator of enemies: many enemies, all overcome and slain or ruined by the native, though evil and detriment follow for him.
- [`ENEMYOPEN-0019`] The sign of the Part of Enemies: the native hates that sign and what it signifies. Saturn or Mars in the house of enemies: he destroys them and rejoices over them and sees them dead before him. Impeding the house of enemies: the same.
- [`ENEMYOPEN-0020`] The significator of enemies in an angle or succedent with a dignity: their nobility and strength over him. Peregrine, cadent, combust, or in descension or fall: their lasting bad condition, poverty and want, and the native's prosperity against them (more if a malefic is in the house of enemies or their significator is impeded by malefics).
- [`ENEMYOPEN-0021`] A benefic in the house of enemies with their significator joined to it: prosperity and strength of the enemies over the native.
- [`ENEMYOPEN-0022`] Their significator in the Ascendant or opposite one of the luminaries: many enemies and condemners. If a malefic: enmity for great and famous things. If not: for great, small, and middling things, sometimes as though for nothing.

## 2.15. Eighth House: Death

### 2.15.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: judge occasion, natural/violent classification, planetary manner, place, circumstances, severity, and fixed-star testimony actually contained in the writings.
- Requires: Hilaj/life framework, House 8/ruler, relevant malefics/benefics, Part of Death when available, aspects, directions, and named fixed stars.
- Outputs: death-mode testimony with uncertainties and counter-testimony kept explicit.

### 2.15.2. Required Inputs for Eighth House: Death

- [`DEATH-0001`] The Ascendant and its Lord; the hilaj and the projection of planetary rays to it; the hilaj's arrival at the seventh.
- [`DEATH-0002`] The Part of Death and the planet in whose domicile it stands.
- [`DEATH-0003`] The eighth sign, its Lord, and planets in it or aspecting it (benefics or malefics).
- [`DEATH-0004`] The Lords of the triplicity of the fourth house.
- [`DEATH-0005`] The eighth sign from the Sun (diurnal nativity) or from the Moon (nocturnal nativity), and the planets in whose domiciles those places stand.

### 2.15.3. Step 1: Occasion of Death from the Hilaj

- [`DEATH-0006`] When the hilaj is directed to a killing planet (see section 2.6.8.), the house in which that killer falls signifies the reason for death. This is stronger if the conjunction or aspect happens when the hilaj reaches the seventh of the nativity.

### 2.15.4. Step 2: Natural or Violent Death

- [`DEATH-0007`] If all or most of the significators are of good condition and free from retrogradation, combustion, and malefic conjunction or aspect, or benefics stand in the eighth: the native dies in his own bed.
- [`DEATH-0008`] If those places and significators, or most of them, are impeded, or a malefic stands in the eighth: a bad, horrible, strange death.
- [`DEATH-0009`] Abu 'Ali: a benefic in the eighth or with its Lord, or in the fourth or with its Lord: a smooth death. A malefic in those places: a bad death. Mars: by iron or fire. Saturn: by poison, ruin, falling, a stormy inundation of the sea, or other submersion.
- [`DEATH-0010`] Death against nature: Mars and Saturn both in the place signifying death, or ruling it, or aspecting it by opposition or square, or ruling the place of the Sun or Moon or aspecting those places by those aspects. Other planets aspecting those malefics promote the death according to their own nature and the sign they aspect from.

### 2.15.5. Step 3: Kind of Death by the Sole Significator

[`DEATH-0011`] No planet can be the sole significator of death without the Lord of the bound into which it falls participating.

#### 2.15.5.1. Saturn

- [`DEATH-0012`] Stronger alone in the aforesaid places and al-mubtazz over the place of death: death from cold and dry humors.
- [`DEATH-0013`] Impeded: active or unnatural cold and moisture (snow, ice, drowning), chronic infirmity, catarrh, excessive weakness or destruction of the body, a long (false) quartan fever, pain of the spleen, dropsy. A woman: illness of the womb or its orifice and illnesses from great cold.

#### 2.15.5.2. Jupiter

- [`DEATH-0014`] Good condition: liver complaint, inflammation of the lungs, or stomatica (an ailment of the mouth).
- [`DEATH-0015`] Bad condition: death mandated by a king, authority, or the people's judgment; or tertian fever, tonsillitis or other throat suffering, heart ailment, bile, the ilium, or illnesses from obstructed windiness or excess of blood (synocha).

#### 2.15.5.3. Mars

- [`DEATH-0016`] Good condition: tertian or quotidian fever, maniacal behavior, emoptoica (spitting of blood), or sudden or accidental death.
- [`DEATH-0017`] Bad condition: by the sword or a bellicose instrument.

#### 2.15.5.4. Sun

- [`DEATH-0018`] Good condition: fever, overflowing heat, or any infirmity from overflowing blood.
- [`DEATH-0019`] Bad condition: because of his parents, the king, an authority, or a prince; a heart attack; heat of the stomach. Abu 'Ali: he dies in horrible places.

#### 2.15.5.5. Venus

- [`DEATH-0020`] Good condition: pain of the belly, intoxication, or drunkenness.
- [`DEATH-0021`] Impeded: poison given through women, excess of venereal experience consuming him, illness of the stomach or liver, heart complaint, excessive bloodletting, fistulas or blisters from bloody material, or a poisonous potion.

#### 2.15.5.6. Mercury

- [`DEATH-0022`] Good condition: true frenzy or diverse pains from an overflowing mixture of humors.
- [`DEATH-0023`] Impeded: indeterminate, practically imperceptible pains.
- [`DEATH-0024`] Joined to another planet: he yields to his partner's nature; manic passion, loss of senses, swooning, wasting; Ptolemy: superabundance of phlegm, jaundice, or illness from excess dryness.

#### 2.15.5.7. Moon

- [`DEATH-0025`] Good condition: superabundant venereal experience, gluttony, or an inordinate way of taking food.
- [`DEATH-0026`] Impeded by a malefic: according to what the impeding planet signifies.
- [`DEATH-0027`] Impeded otherwise: sailing, hunting, excessive fatigue, or repeated change of place.

### 2.15.6. Step 4: Place, Manner, and Circumstances of Death

#### 2.15.6.1. Place of Death (Abu 'Ali)

- [`DEATH-0028`] The authors of death in their own domiciles or exaltations, free from malefics: among his parents and close kin.
- [`DEATH-0029`] Impeded by malefics and peregrine: on a journey.
- [`DEATH-0030`] Cadent: a fall from a high place.
- [`DEATH-0031`] In their own descension: in wells, pits, caverns, or deep waters.
- [`DEATH-0032`] If the significators of the nativity are so disposed: death by killing or stoning.
- [`DEATH-0033`] Above the earth, or in airy signs, or Mars in the fourth or tenth as Lord of the quality: open and public death, or in a yoke or piece of wood like a yoke. Below the earth and in an earthy sign: hidden death, or under some ruin. In fiery signs: burnt, or by another kind of fire.
- [`DEATH-0034`] The Lord of the triplicity of the angle of the earth, or the Ascendant degree and its Lord, or the Sun (diurnal) or Moon (nocturnal) impeded: a strange or foreign death.
- [`DEATH-0035`] Killing planets in the third or ninth, more if the Moon stands in the journey places or aspects them by square or opposition: not among blood relatives but among foreign or strange peoples.

#### 2.15.6.2. Manner by Saturn

- [`DEATH-0036`] Saturn in a fixed sign, not in his own sect or the Sun's, in the square aspect or opposition of the Sun: trampled by a rumor of the people, strangled, or killed outright by a member of the populace. The same if the Moon approaches him while he is setting and he is Lord of the place of death.
- [`DEATH-0037`] Saturn in Leo or Scorpio: bites of wild beasts. In Aries, Taurus, the last half of Sagittarius, or Capricorn: domesticated animals. In Cancer or Pisces: fish or water animals. In Scorpio: poisonous animals, terrestrial or aquatic.
- [`DEATH-0038`] Jupiter impeded and joined to Saturn: strengthens Saturn's badness; the native is killed likewise by wild beasts but on a festival or religious day.
- [`DEATH-0039`] The Sun or Moon in the Ascendant and Saturn in opposition: death by reason of prison.
- [`DEATH-0040`] Mercury joined to Saturn (more if in Leo or Scorpio or with the South Node): poisonous or rapacious animals. With Venus adding her powers: a poisonous potion given by women.
- [`DEATH-0041`] Saturn in Gemini, Virgo, Libra, the first half of Sagittarius, Aquarius, or (Ptolemy) Pisces, with the Moon united to him: drowning.
- [`DEATH-0042`] The Moon in Leo with the South Node: poison given with purgative medicines.
- [`DEATH-0043`] Saturn from the fourth degree of Sagittarius to the fifteenth of Capricorn, or from the twentieth of Cancer to the fifteenth of Leo, or in Aries or Taurus corporally joined to the Sun, or Mars in opposition to him, or Saturn in opposition to the Sun: a fall from some ruin.
- [`DEATH-0044`] Saturn in the tenth and Mars in the fourth or corporally joined to him, with Mars Lord of the quality of death (Lord of the domicile or bound of the degree signifying death): falling down.

#### 2.15.6.3. Manner by Mars

- [`DEATH-0045`] Mars in the fourth from the Ascendant, as Lord of the quality of death, or a luminary opposing him, outside his own sect, in Gemini, Virgo, Libra, the first half of Sagittarius, or Aquarius: a quarrel or altercation, contingent death among blood relatives, or another war; he will not avoid being beheaded.
- [`DEATH-0046`] Ptolemy: the native kills himself by his own hand because of a woman, or is killed by women, if Venus testifies to Mars.
- [`DEATH-0047`] Mercury united to Mars: torn to pieces by robbers, pirates, or those lying in ambush, by cutting off of limbs. Mars in the Head of Algol or in signs of incomplete forms or with the North Node, as Lord of the quality: the head is cut off, or undone by mutilation of another limb.
- [`DEATH-0048`] The signification of death appearing in Taurus or Scorpio, with Mars there: burning, cauterization, amputation, puncturing, the cutting of doctors (by a remedy given), or convulsion.
- [`DEATH-0049`] Mars in the Descendant or seventh and al-mubtazz over one of them, with Saturn testifying from a fiery sign: the native is sent alive into fire and burned.
- [`DEATH-0050`] Ptolemy: Mars in quadrupedal signs: crushed by falling.
- [`DEATH-0051`] Jupiter testifying to Mars, Jupiter being unfortunate: a judgment of death because of a king or authority, public, not hidden.

#### 2.15.6.4. Severity and Burial

- [`DEATH-0052`] Mars and Saturn joined in the place signifying death, or opposite each other, or with dignity there, or one of them al-mubtazz over it: the severity is double what it would otherwise be. The corpse is not buried, more truly if no benefic aspects the malefics or has dignity in the place of death. The corpse becomes bait for ravenous four-footed animals and plundering birds, more if the malefics are in Leo or Scorpio or in other places where those birds' forms are depicted.
- [`DEATH-0053`] If benefics aspect those places or malefics, and the benefics are below the earth: a meet and proper death.

#### 2.15.6.5. Fixed Stars in the Place of Death (Ptolemy)

- [`DEATH-0054`] The al-mubtazz over the place of death (or the Moon) impeded at the place called the Bold One (near the head of Scorpio): death by a serpent's bite, a poisoned sword, or poison offered by a trick.
- [`DEATH-0055`] Impeded near the Falling Vulture (in Capricorn) or the Flying Vulture (at the end of Capricorn): the corpse is not buried and is food for crows, vultures, kites, and similar birds.
- [`DEATH-0056`] Impeded near the Head of Algol (in Taurus): the native is beheaded.
- [`DEATH-0057`] Joined to the Sun, Moon, or Jupiter in those places, and they impeded: the worst death. If opposed: death at the hand of kings or other authorities.

## 2.16. Ninth House: Religion, Knowledge, and Journeys

### 2.16.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: separate religion/faith/knowledge from pilgrimage and long-journey judgment, then add planetary aid/danger modifiers.
- Requires: House 9/ruler, Jupiter/Sun/Mercury where specified, Moon, Part of Faith/Journeys when available, aspects, dignity, and sign conditions.
- Outputs: faith/knowledge profile, travel propensity/direction/profit/danger, and service/social-class manifestations.

### 2.16.2. Part A: Religion and Faith

#### 2.16.2.1. Required Inputs for Part A: Religion and Faith

- [`RELIG-0001`] The Lord of the Ascendant and the Moon (or the stronger of them) in the ninth or joined to its Lord; Mercury (chief significator of faith and knowledge); the Part of Faith and the planet in whose domicile it stands; the third and ninth houses and their Lords; the Lord of the triplicity of the sign of the authority luminary.

#### 2.16.2.2. Step 1: Which Religion

- [`RELIG-0002`] The significator of religion (Lord of the Ascendant or the Moon, stronger of them, in a good place) a benefic and well disposed: adherence to a fitting, proper, or lawful religion.
- [`RELIG-0003`] By the planet that is significator:
    - [`RELIG-0004`] Saturn: a severe religion full of labors, whose followers consider themselves better and more worthy to God than others; especially wearing black vestments.
    - [`RELIG-0005`] Jupiter: a religion of secular clerics (bishops, archbishops, and others who govern the Church).
    - [`RELIG-0006`] Sun: a bountiful and noble religion of people spending time between spiritual and temporal things.
    - [`RELIG-0007`] Venus: a religion in which he could be in charge of women.
    - [`RELIG-0008`] Mercury (sole significator, good condition): a religion of young men, lettered men, or the wise.
    - [`RELIG-0009`] Moon: a religion of unstable men who change quickly and do not observe their religion well.
- [`RELIG-0010`] The significator of knowledge or religion (al-mubtazz over the ninth) joined to Jupiter or the Sun by trine or sextile with reception, being any planet besides Mars, and in the first house: religion comes casually and unexpectedly, without his knowing why, almost inevitably.

#### 2.16.2.3. Step 2: Depth of Faith and Knowledge

- [`RELIG-0011`] Mercury oriental, fortunate, strong, and free: good faith, adheres willingly to the sciences and is profound in them, keeps company with and loves the religious.
- [`RELIG-0012`] The Lord of the Part of Faith sound; the third and ninth houses and their Lords free from impediments, combustion, retrogradation, cadence, and malefic aspects: religious, very profound in the sciences, distinguished, with few like him. Contrary: the contrary.
- [`RELIG-0013`] Mercury (free, fortunate, strong) by sign and aspect:
    - [`RELIG-0014`] In Capricorn or Aquarius, aspected by a well-disposed Saturn by trine or sextile: religious, good faith, profound in the sciences, good memory, loves reading and study, not seeking monetary advantage, solitary, flees temporal delights (jokes, games, worldly joys), humble, endures adversity, difficulties, tribulations, and labors in peace.
    - [`RELIG-0015`] In Sagittarius or Pisces, aspected by a well-disposed Jupiter by trine or sextile: adherence to civil and canonical law; praise, honors, reputation, high clerical dignities; gives plentifully; good mind and faith, unless Mars aspects (then he despises and transgresses his law).
    - [`RELIG-0016`] In Leo, aspected by a well-disposed Sun by trine or sextile: wise, humble, discerning, good faith, loves religion, profound in matters of faith, keeps company with religious people.
    - [`RELIG-0017`] In Taurus or Libra, aspected by a well-disposed Venus by trine or sextile: adheres to a religion he will hardly keep without leaving; not studious; good belief; delights in lively things.
    - [`RELIG-0018`] In Gemini or Virgo, sole significator and good: good faith, religious, blessed with knowledge, understands books of the sciences well, expounds both divine and other books wondrously; praise follows; more if a well-disposed Jupiter regards him.
    - [`RELIG-0019`] In Cancer, aspected by a well-disposed Moon: good condition, good faith, good belief, strives for a good reputation.

#### 2.16.2.4. Step 3: Modality of the Ninth (Abu 'Ali)

- [`RELIG-0020`] Ninth a common sign: unstable in his faith. More so if Mars aspects it by trine or sextile: he derides and despises the law he assumed. Mars unfortunate and weak aspecting by square or opposition: takes all goodness from the native, makes him a shedder of a stranger's blood, inflicting injuries, after he has "gnawed off the collar" of his religion. Mars free when aspecting: the native fashions many lies even within religion, which never seem credible nor known to be invented.
- [`RELIG-0021`] Ninth a movable sign with its Lord in a movable sign: not following any faith well; changes easily and quickly from opinion to opinion; does not persevere; cannot choose the better.
- [`RELIG-0022`] Ninth a fixed sign: constancy and firmness in his faith and religion; he does good in it and is firm in counsel and proposals, even in a strange religion whose truth he perceives, unless Mars works to the contrary.

#### 2.16.2.5. Step 4: Additional Indications

- [`RELIG-0023`] Abu 'Ali: the Lord of the ninth or third in the Ascendant or Midheaven, free from malefics: rulership over partners, good sense, best morals, complete in faith; more if Jupiter is Lord of the ninth or the Lord of the ninth is in the Ascendant in Jupiter's aspect.
- [`RELIG-0024`] Mercury rising (pertaining-to-arising): he observes his faith and law visibly and manifestly. Setting (pertaining-to-sinking): he hides and conceals his law and faith.
- [`RELIG-0025`] Mercury in the ninth in Gemini, Cancer, or Virgo with the Moon and the Part of Faith or Part of Knowledge with them: profound in knowledge and wisdom, practically a prophet. If Jupiter aspects them by the noted aspects or is corporally joined: appears true and lawful, experienced in profound and exalted matters, a witness and trusted counselor whose advice people stand by.
- [`RELIG-0026`] The North Node in the ninth in diurnal nativities, or in the third in nocturnal: good memory, firm in proposals, observes his faith and law well; more so with Jupiter, the Sun, and Mercury aspecting that place: his goodness and reputation fly through many provinces.
- [`RELIG-0027`] Abu 'Ali: the ninth a domicile of Jupiter and the Moon in it in nocturnal nativities: a wise astronomer and announcer of divinations and things to come. The same if Mercury is Lord of the ninth or a star of Mercury's nature is in it.
- [`RELIG-0028`] Abu 'Ali: the Moon in the Ascendant with the Ascendant a sign of human form: a horrible, bad mind. Likewise the Part of Fortune in the Ascendant or fourth (diurnal or nocturnal).
- [`RELIG-0029`] The Part of Faith with:
    - [`RELIG-0030`] Saturn: an inquirer into profound and subtle things, grave in speech, full of opinions.
    - [`RELIG-0031`] Jupiter: an observer of a good law, good faith, beautiful and honest words.
    - [`RELIG-0032`] Mars: bad faith, bad opinion, a shameful character.
    - [`RELIG-0033`] Sun (fortunate, good condition): great appearance (more than the truth), good faith and law, extols good religions.
    - [`RELIG-0034`] Venus: good will, a lover of games and joys.
    - [`RELIG-0035`] Mercury: excellent in measuring, number, and merchant activities.
    - [`RELIG-0036`] Moon: abundance of mind and elegance.
- [`RELIG-0037`] The ninth Aries, Cancer, or Pisces, and the Sun, Jupiter, or Venus (whichever is the Lord of the triplicity of the authority luminary's sign) in a good place: through his way of life in faith or law he is good and honorable and gains notice, praise, and love. More if a benefic is in the third or ninth; more if the Lord of the ninth or third is sound.
- [`RELIG-0038`] 'Umar: Mercury Lord of the ninth and agreeing with the Lord of the Ascendant: contends in faith, a disputer, instructed in words. Mercury fortunate and oriental: knowledge, substance, good, praiseworthy condition. Impeded and occidental: evil.
- [`RELIG-0039`] Abu 'Ali: Saturn Lord of the ninth: wise, especially in benefic aspects, not retrograde, nor under the rays.
- [`RELIG-0040`] Bernardus: a planet combust in the nativity signifies laziness, idleness, and illegality. Retrograde: a liar. Also: the condition of the Lords of the triplicity of the Part of Faith shows in which third of life the native's faith and law are best.
- [`RELIG-0041`] Remigius: look at the third and ninth signs, their Lords, the Part of Faith, and the Lord of its sign. All free: good faith, law, and religion. Impeded by malefic conjunction, square, or opposition (especially in the ninth or third): bad faith, a bad law, corrupt insincerity, commingled faith, no religion.
- [`RELIG-0042`] Vettius Valens: Cancer the third or ninth, the Moon or Mercury in one of them, and Jupiter or Venus in the Ascendant or tenth, free and strong: great dignity or preferment through his faith, law, and religion.
- [`RELIG-0043`] 'Umar: look from the ninth, the third, planets in them, the Part of Faith and its Lord, and the al-mubtazz over these. If it is Saturn (safe from malefics, combustion, retrogradation) or Jupiter, Mars, or the Sun (free from malefics): a worshiper of one God without a divided intention, saved because of that faith, observing it, and not changing to another.

### 2.16.3. Part B: Pilgrimages and Long Journeys

#### 2.16.3.1. Required Inputs for Part B: Pilgrimages and Long Journeys

- [`TRAVEL-0001`] The ninth sign from the Ascendant, its Lord, and planets in it; Mars; the Part of Pilgrimage (also called the Part of Journeys) and the Lord of the domicile where it stands; the al-mubtazz over these places; how they relate to the Lord of the Ascendant or its al-mubtazz.

#### 2.16.3.2. Step 1: Whether and How the Native Travels

- [`TRAVEL-0002`] Those places in good condition, well applied or corporally joined, or aspecting by the noted aspects (more with reception): the native gladly makes pilgrimages and long journeys, especially to far, remote regions. More if the Moon is setting or removed from the tenth, or in the ninth from the Ascendant.
- [`TRAVEL-0003`] Mars in the ninth, eighth, or seventh, in the opposition or square of the Sun or Moon: a similar judgment, with less fervor.
- [`TRAVEL-0004`] A benefic in the ninth, joined with its Lord, or the Lord of the ninth a benefic, or a benefic aspecting those places or Mars, the Sun, or the Moon: safe, useful, beneficial journeys, a prompt return in good health with wealth.
- [`TRAVEL-0005`] The contrary: burdensome, useless, laborious, fearful journeys with delayed return.
- [`TRAVEL-0006`] None of these: he avoids pilgrimages and seeks his wealth at home.
- [`TRAVEL-0007`] The Lords of the triplicity of the domicile in which Mars stands: the stronger and better disposed indicates the period of life in which pilgrimages are better and more profitable (and the reverse).
- [`TRAVEL-0008`] A benefic united with the significators increases good and decreases evil; malefics do the contrary: harm, evil, and decrease of substance because of journeys; he appears of little faith.
- [`TRAVEL-0009`] Direction of travel: the Sun and Moon facing toward the Ascendant from the angle of the tenth through the Ascendant up to the fourth (eastern side): journeys mostly toward the east and south. From the tenth toward the west up to the fourth, or in the seventh: toward the west and south (as stated in the source).
- [`TRAVEL-0010`] Modality: the third or ninth houses fixed, their Lords benefics in good places from the Ascendant: little use of journeys; if he goes, intermittently. Common: he makes use of journeys.
- [`TRAVEL-0011`] The places of the Sun and Moon being Taurus, Cancer, Libra, Sagittarius, or Pisces: journeys and pilgrimages prosperous, certainly safe, as the native desired.

#### 2.16.3.3. Step 2: Additional Indications (Abu 'Ali)

- [`TRAVEL-0012`] The Moon on the third day of the nativity applied to Mars, or in his domicile or bound with him aspecting: many pilgrimages and journeys.
- [`TRAVEL-0013`] The Lord of the Ascendant contrary to the Ascendant, the Lord of the Moon's domicile contrary to the Moon, or the Lord of the Ascendant in his own descension: livelihood from foreign regions.
- [`TRAVEL-0014`] The Lord of the Sun's domicile contrary to the Sun: many journeys. A benefic: good and profit from them. A malefic: evil.
- [`TRAVEL-0015`] The Moon applied to Mercury on the third day, impeded by Mars: horrible things on his journeys.
- [`TRAVEL-0016`] The Moon or the Lord of her domicile in the angle of the seventh: loves journeys.
- [`TRAVEL-0017`] The Lord of the Ascendant in the ninth, or the Lord of the ninth in the Ascendant: desire to travel and change place from region to region.

### 2.16.4. Part C: Which Planets Aid Journeys

#### 2.16.4.1. Direction and Service

- [`TRAVEL-0018`] Saturn and the Sun, good condition: help journeys toward the east. Impeded: the contrary.
- [`TRAVEL-0019`] Jupiter: journeys toward the north. Venus: toward the south. Mars and the Moon (toward the west): journeys toward the west. Mercury: according to the nature of the planet he is joined to.
- [`TRAVEL-0020`] When the significator is well disposed, the native serves:
    - [`TRAVEL-0021`] Saturn: great prelates (especially in black vestments), old men, or Jews.
    - [`TRAVEL-0022`] Jupiter: great men, the wealthy, nobles, great and famous jurists, or their friends.
    - [`TRAVEL-0023`] Mars: armies of bellicose soldiers and generals.
    - [`TRAVEL-0024`] Sun: great kings and the wealthy fit for a kingdom.
    - [`TRAVEL-0025`] Venus: great ladies and their friends.
    - [`TRAVEL-0026`] Moon: the mass of common and low-class people.
    - [`TRAVEL-0027`] Mercury: those to whom he is applied; the lettered; young men.
- [`TRAVEL-0028`] Jupiter or Venus assisting the significators, with Mercury applied, well disposed: great good and usefulness from journeys, honor and contributions.

#### 2.16.4.2. Dangers

- [`TRAVEL-0029`] The Sun and Moon helping the significators in Aries, Scorpio, Capricorn, or Aquarius, with Mars or Saturn in opposition: great inconveniences and impediments.
- [`TRAVEL-0030`] Mars in Cancer or its triplicity: inundation of seas or other waters, insupportable journeys, robbery, cutters of roads, submersion. In Gemini or its triplicity: strong winds. In Taurus or its triplicity: ruins. In Aries or its triplicity: falls from a height or unexpected falls.
- [`TRAVEL-0031`] Ptolemy: Saturn and Mars in solstitial or equinoctial signs: want through revolt and loss of their men, and corrupt air bringing illness. In signs of human form: cutters of roads, aggression, insults, traitors, plunderers. In signs of wild or forest animals: wolves, earthquake, or something falling on him.

#### 2.16.4.3. Additional Indications (Abu 'Ali)

- [`TRAVEL-0032`] The Moon in the third sign on the nativity day, applied to benefics in a good place: progress or profit on journeys. Contrary: the contrary.
- [`TRAVEL-0033`] A benefic in the ninth, or in its square or opposition: profit from journeys, especially if the Lord of the Ascendant is a benefic or benefics aspect him. The contrary if the Lord of the ninth is a malefic or a malefic aspects him.
- [`TRAVEL-0034`] The Lord of the ninth in the Ascendant or tenth: love of journeys. By planet: Venus (Lady of the ninth) in the Ascendant: joy and betrothal on the journey. Jupiter: praise and a good reputation. Sun: knowledge and the things of nobles. Saturn (in Jupiter's aspect): substance from watery and earthy things and beasts. Mars: substance in journeys from bellicose soldiers, those who start wars, and an army.
- [`TRAVEL-0035`] The Lord of the Sun's domicile not aspecting the Sun, the Lord of the Moon's domicile not aspecting the Moon, the Lord of the Ascendant not aspecting the Ascendant, or Mars in the third or ninth, with the Lord of the Part of Journeys contrary to its own domicile: a multitude of journeys with labor, dread, and loss of substance.
- [`TRAVEL-0036`] The Part of Journeys in an angle, joined to the Lord of the Ascendant and the Moon: loves journeys and journeying.

## 2.17. Tenth House: Profession, Force, Kingdom, and the Mother

### 2.17.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: select professional significator, judge work and standing, judge force/rank/authority, and treat mother as its own branch.
- Requires: Midheaven/House 10/ruler, professional candidate planets, solar/lunar orientation rules, dignity, angularity, Part of Kingdom/Work when available, and relevant timing factors.
- Outputs: professional significator, kind of work, professional standing, rank/authority testimony, timing/hindrance, and mother testimony.

### 2.17.2. Part A: Profession and Work

#### 2.17.2.1. Step 1: Find the Significator of the Profession (Ptolemy, via Bonatti)

[`PROF-0001`] Take the significator from the first test that yields a planet. Significators should be oriental from the Sun and occidental from the Moon.

1. [`PROF-0002`] A planet in the Ascendant. If several, prefer the one with dignities of greater authority, or more of them.
2. [`PROF-0003`] If none, a planet in the tenth.
3. [`PROF-0004`] If none, a planet in the fourth or seventh (weaker; the seventh and fourth signify laziness of the native in his work, as the source corrects the text to read).
4. [`PROF-0005`] If none in any of those, the al-mubtazz (or Lord) over the Ascendant, tenth, fourth, or seventh.
5. [`PROF-0006`] Also consider:
    - [`PROF-0007`] The planet to which the Moon first joins after her corporal separation from the Sun (diurnal nativity), or the planet first joined with the Part of Fortune (nocturnal nativity).
    - [`PROF-0008`] A planet newly appearing from under the Sun's rays, not more than 20 degrees from him (a superior planet must be oriental from him; an inferior planet occidental).
    - [`PROF-0009`] Whether the planet in the first, tenth, fourth, or seventh has al-'ittisal with the Moon.
6. [`PROF-0010`] If one planet meets two of these conditions, consider only that planet. If only one planet is so disposed, use it, especially if it is Mars, Venus, or Mercury in the Ascendant or tenth, and more if it has rulership, exaltation, bound, or triplicity there (the face signifies much less).
7. [`PROF-0011`] One of Mars, Venus, or Mercury in a noted aspect with the Sun (lacking that, with the Moon), especially with reception: the native can adhere to any work or duty and do it easily, and pursue wealth that pleases him.
8. [`PROF-0012`] If none of the above applies: in a diurnal nativity, the planet joined with the Sun; in a nocturnal one, the planet joined with the Moon. If the Moon is joined to none, the planet from which she last separated, or the Lord of the domicile where the Part of Fortune stands (whichever is better disposed).

#### 2.17.2.2. Step 2: Judge the Profession by the Significator's Condition

- [`PROF-0013`] The significator fortunate and strong, especially with Mercury fortunate and aspecting him by a friendly aspect: a good profession, good mechanical works, progress and wealth from it; learned in numbers; a subtle writer; good character and intellect.
- [`PROF-0014`] Saturn aspecting the significator by a praiseworthy aspect (Saturn good): success in cultivating land, trees, and planting. From or in the tenth: he approaches great rulerships, duties, and burdens.
- [`PROF-0015`] Jupiter aspecting: honest, wise, a writer, distinguished above others, in the household of princes (kings and great men).
- [`PROF-0016`] Mars aspecting or being the significator: proven in medicine (especially surgery) and in theology; a mind applying itself without difficulty to what he wishes; clever and ingenious.
- [`PROF-0017`] Abu 'Ali: the Sun aspecting or in the same sign (not burning): a high profession, great loftiness, a writer for kings, of great value among them.
- [`PROF-0018`] Venus aspecting or as significatrix: commingled with the women of kings and nobles; often has power among them and profits from them.
- [`PROF-0019`] Mercury testifying: proven in writing, number, and mercantile exchange.
- [`PROF-0020`] The Moon aspecting: knowledge and complete fortune in things that end quickly.
- [`PROF-0021`] A malefic aspecting by a bad aspect: labor and exertion in the profession.
    - [`PROF-0022`] Mars of bad condition aspecting, or Mars in the Ascendant or tenth by day: harm and danger because of the profession: whipped, put in chains, beaten, or convicted.
    - [`PROF-0023`] Saturn of bad condition in the first or tenth by night: bound and fettered with strong fetters, incarcerated, hanged, or tortured like a hanged martyr.
- [`PROF-0024`] Abu 'Ali: in the year when the Ascendant of the root (annual profection) arrives at the sign of the Midheaven, with a profession-significator in the Midheaven, the native renews his profession according to the substance of the planet there.

#### 2.17.2.3. Step 3: Kind of Work (Ptolemy)

[`PROF-0025`] Ptolemy: do not read the profession from the tenth alone (the native would be idle). Read it principally from Mars, Venus, and Mercury and the signs they occupy, and secondarily from the other planets and places.

- [`PROF-0026`] Mars sole significator, in his own dignities: work perfected by iron or fire; splitting rocks, sculpting images.
- [`PROF-0027`] Mars in the dignities of Saturn with Saturn testifying (good condition): building ships, especially pirates' and plunderers' ships; a navigator, swimmer, painter; lingers in great waters and baths.
- [`PROF-0028`] Mars in the dignities of Jupiter with Jupiter testifying (one well, one badly disposed): military work and inflicting punishments on guilty and innocent; pretends to host travelers and pilfers from them; a buyer of captives.
- [`PROF-0029`] Mars in the dignities of the Sun with the Sun testifying and weak: kindling fire and work with fire, especially founding metals and minerals.
- [`PROF-0030`] Mars in the dignities of Venus with Venus testifying: women's ornaments, gold and silver, games, inventing songs, building musical instruments.
- [`PROF-0031`] Mars in the dignities of Mercury or the Moon with one testifying: hollowing out coin-molds, making rings and necklaces, sculpting precious gems.
- [`PROF-0032`] Venus and Mercury together in the profession: music, games, songs. Interchanged in each other's dignities: a joker or actor, a composer and maker of stringed instruments, drums, organs, and other instruments; deflowers and deceives women but does not marry them; a painter; a predictor or preacher who mixes flattery and lies.
    - [`PROF-0033`] Saturn testifying: merchant activities selling women's adornments.
    - [`PROF-0034`] Jupiter testifying: if in Mercury's dignities, a pleaser who stays where men congregate; in his own dignities, around royal doors, teaching boys; weak, the affairs of the vulgar.
- [`PROF-0035`] Mars and Mercury ruling the work: makes images and arms; sculptor for divine houses; makes images of animals; a wrestler, doctor, surgeon, evildoer, fornicator, falsifier of papers. With Saturn testifying: a killer, strips clothing, cuts roads. With Jupiter testifying: loves arms and duels, a regent or estate manager, crafty, meddles with strangers and earns by it.
- [`PROF-0036`] Venus as significatrix, with Saturn and Mars (or at least Saturn) testifying, in a dignity of the Sun, Moon, or Saturn, Saturn in good condition: a buyer and seller of gold and silver goods. Saturn not in good condition (but not otherwise unfortunate): a dyer, a merchant of lead and iron, a sacrificer to the divine will, a lamenter for the dead, dressing and burying bodies, lay funeral chants, hidden places, divination by tyrisia (source: a communing of diviners).
- [`PROF-0037`] Venus in the dignities of Jupiter with Jupiter testifying: frequents houses of religion, stays with the religious, handles marriage wisely, an augur.
- [`PROF-0038`] Venus in the dignities of Mars with Mars testifying: competent in medical science; delights in bearing arms more than using them.

#### 2.17.2.4. Step 4: Sign Modifiers for the Profession (Ptolemy)

- [`PROF-0039`] Significator in signs likened to human figures: all his professions are aided.
- [`PROF-0040`] In quadrupedal signs (especially domestic), with a profession in minerals or metals (gold, silver, copper ore, lead, iron, construction, pickaxe): he knows them perfectly.
- [`PROF-0041`] Equinoctial and solstitial signs aid translation and variation of interpretation, geometry, and the matters of oration.
- [`PROF-0042`] Signs likened to wild beasts and aquatic animals aid fishing, sailing, moistening agents and fresh presses, herb expertise (garden and harvest custodians), shipbuilding, and salted goods (salting fish, making salt).
- [`PROF-0043`] The Moon ruling near the place of profession (with dignity in the Ascendant or tenth), leaving the Sun's rays, first joining Mercury, and in Capricorn, Taurus, or Cancer: wise in subordinate sciences (augury, haruspicy, geomancy, hydromancy, chiromancy, spatulomancy, enchanting, conjuring, sacrificing).
    - [`PROF-0044`] Significators with the Sun and Moon conjoined in Taurus: a soothsayer or augur. In Capricorn: a sacrificer. In Cancer: a hydromancer. In Sagittarius or Pisces (Ptolemy): divines by the dead and moves malign spirits by incantations. In Virgo or Scorpio: an astrologer and necromancer who judges hidden things. In Aries, Leo, or Libra: a prophet or wise man and interpreter of dreams.

#### 2.17.2.5. Step 5: Standing in the Profession

- [`PROF-0045`] Significators fortunate and strong, oriental, direct, in angles (especially the tenth or first), or in their own dignities: professions from dignities, strengths, and rulerships.
- [`PROF-0046`] Outside their dignities, occidental, or cadent: subordinated to others; more so if a malefic aspects them or is elevated over them: low-class, contemptible, insecure, despised in and because of the work.
- [`PROF-0047`] A malefic Saturn of the same triplicity as the significator: from idleness, apathy, and a cold badly complexioned disposition. Mars in a suitable sign of his own nature: from timidity, vileness, and faint-heartedness, with evil and destruction following.
- [`PROF-0048`] Both malefics impeding the significators: works displeasing to nearly everyone always.
- [`PROF-0049`] Multitude or scarcity of works, and whether he is called to them, follows the condition of the significators. Benefics aspecting or elevated over them: suitable, favorable works and commendation, security, honor, and usefulness, more if Jupiter and Venus aspect; he is raised up and called a master.

### 2.17.3. Part B: Force, Prosperity, Duties, and Kingdom

#### 2.17.3.1. Required Inputs for Part B: Force, Prosperity, Duties, and Kingdom

- [`RANK-0001`] The Sun (diurnal nativity) or the Moon and Saturn (nocturnal); the tenth and its Lord; the Part of the Kingdom (also called the Part of the Native's Work and His Kingdom) and the planet in whose domicile it stands; the Ascendant; the al-mubtazz over these.

#### 2.17.3.2. Step 1: Whether a King

- [`RANK-0002`] The luminaries (or either) in angles, fortunate and strong, joined to benefics or other well-disposed planets with reception, with the oriental planets aspecting the Sun and the occidental ones aspecting the Moon and Saturn: undoubtedly a king. (The source notes this derives from Ptolemy's bodyguard doctrine, with differences from Ptolemy's text.)
- [`RANK-0003`] If not, look at the Lord of the tenth, the planet in whose domicile the Part of the Kingdom falls, the tenth, the Ascendant, and their al-mubtazz: if the testimonies above (or some of them) are present, a king or a prince like a king, with a long-lasting dignity.
- [`RANK-0004`] Benefics aspecting the luminaries in angles, or aspecting a well-disposed significator in the tenth (more if the benefics are above the earth, more if corporally joined in the tenth, more with reception) with the luminaries in masculine signs: a great name, great force and power; a king or like a king.
- [`RANK-0005`] If the Lord of the Ascendant and the al-mubtazz do not aspect each other: little power and force; little interaction with kings and great men.
- [`RANK-0006`] Other planets (not the luminaries) in the angles or joined to planets in the angles, with the Sun in a masculine sign and the Moon in a feminine sign and only one in an angle: not a king, but holds commands in which he may shed the blood of the wicked and guilty, hang, and decapitate; such persons are kings' deputies with kings ratifying their acts.
- [`RANK-0007`] The luminaries not in angles nor planets testifying to them, nor the angles belonging to their hayz: renowned, but force exceeding that of a man without command; rulership like a great lord's.
- [`RANK-0008`] The luminaries not in angles but planets in angles testifying to them or mingling with them: not such great force but force in commanding cities, and middling skill in ordering his house and life.
- [`RANK-0009`] 'Ali: luminaries not in angles but many stars surrounding or uniting with them: middling force. If the luminaries are there and the surrounding stars are in their own dignities: middling in matters of cities. By planet: Mars (giver of substance), middling in acquisition and in harmonizing the city's weights and measures. Jupiter, middling in practicing justice. Saturn, middling in building. Venus, middling in religion. Mercury, middling in writing. The luminaries and surrounding stars not in their own dignities: middling in his condition, as in merchant activities and other duties.
- [`RANK-0010`] Ptolemy: all stars surrounding the luminaries holding no angle: miserable and unlucky in works. The luminaries neither in angles nor in masculine signs and no benefics surrounding them: extreme wretchedness and lack of prosperity.
- [`RANK-0011`] Dispositors: if they are the Lords of the sect of the Sun or Moon, or benefics: lasting force. If contrary to the sect, or malefics: weak force, quickly ended.

#### 2.17.3.3. Step 2: Source of Future Force (Ptolemy)

- [`RANK-0012`] Saturn dispositor, good condition: inheritances falling to him and another's accumulation of substance. Weakly disposed: much below that.
- [`RANK-0013`] Jupiter or Venus: pleasant and lively things, gifts given to him, honors conferred, his own magnanimity.
- [`RANK-0014`] Mars: victory over enemies or opponents, and those subject to him who fear and respect him with cause.
- [`RANK-0015`] Mercury: raised up because of his intellect, instruction, and arranging of matters, and held to be forceful.

#### 2.17.3.4. Step 3: Relationship With Kings and Authorities

- [`RANK-0016`] The Lord of the first joined to the Lord of the tenth (the Lord of the first lighter than the Lord of the tenth) by trine or sextile (with or without reception) or by square with reception: good, usefulness, and profit because of kings and from kings, but not without his own inquiries and petition.
- [`RANK-0017`] The Lord of the seventh lighter and joined to the Lord of the first by those aspects: he achieves it without his own inquiries or petition; more with reception, not cadent or unfortunate.
- [`RANK-0018`] Abu 'Ali: the application from angles, especially from the Ascendant or Midheaven: the dignity is great and given a surname.
- [`RANK-0019`] The Lord of the Ascendant in an angle and the Lord of the Midheaven cadent: a great name and a low-class work. The Lord of the Midheaven in angles and the Lord of the Ascendant cadent: a great work and a low-class native. Both cadent: both low.
- [`RANK-0020`] The Lord of the Ascendant in the Midheaven: born of a family of kings or commingled with them. A good aspect between them: friendship with the king; a bad aspect: enmity and severity.
- [`RANK-0021`] If there is no application between the Lord of the Ascendant and the Lord of the Midheaven, use the application between the Lord of the Ascendant and the Sun. The Lord of the Ascendant conjoined to the Sun: an intimate of the king, faithful, knowing his secrets, received in his words.
- [`RANK-0022`] A superior planet Lord of the Ascendant in the Midheaven, applied to its Lord: commingled with nobles and kings, at the ready, taking his place around their dignity. An inferior planet in that role: an office or duty of the king below that.
- [`RANK-0023`] The Lord of the Ascendant in application with a luminary: commingling with kings; with reception, the greatest good.

#### 2.17.3.5. Step 4: Level of Force by the Dignity of the Lord of the Part

[`RANK-0024`] Take the planet applying with the Lord of the Ascendant, or the Lord of the domicile in which the Part of the Work and Kingdom falls:

- [`RANK-0025`] In his exaltation: force, greatness, the title of force, and commingling with kings and great men.
- [`RANK-0026`] In his domicile: something below this, with commingling with those below the above.
- [`RANK-0027`] In his bound: below this. In his triplicity: below again. In his face: very much less.
- [`RANK-0028`] The Lord of the Part void in course: much ferality, solitude, love of solitary places according to the sign.
- [`RANK-0029`] The Lord of the Part in a good place from the Ascendant, free, or he and the Lord of the Ascendant in angles, free: much work and little rest.

#### 2.17.3.6. Step 5: Timing and Hindrance ('Umar)

- [`RANK-0030`] The Sun in the eastern quarters: honor, sublimity, and a kingdom in youth. In the western quarters: in old age and at the end of life.
- [`RANK-0031`] The Lords of the triplicity of the Sun: all three strong: a kingdom and honor for the whole of life. All weak: detriment and weakness for the whole life. First weak: misfortunes and a fragile memory in the first third; fortunate in the same third: prosperous things; likewise for the second and third.
- [`RANK-0032`] Saturn in an angle at night, or Mars by day, especially in the Ascendant or Midheaven: no association, work, or kingdom until the lesser years of the planet are satisfied; beyond those, by the ascension of the sign in which the planet stands.
- [`RANK-0033`] Mars in the angles (especially Ascendant or Midheaven) by day: the native is endangered because of his work, his body is whipped, and he dies.
- [`RANK-0034`] The Sun in opposition to the Moon: he will not direct a kingdom, profession, or chief place; if directed, the wealthy and great men of the region act against him.
- [`RANK-0035`] The nature of the work or kingdom follows the al-mubtazz over the Midheaven, the Sun, and the Part of Work or Kingdom. Sun as al-mubtazz: a prince or king and a wise arranger of matters. Combine the work of planets aspecting the al-mubtazz with its work.
- [`RANK-0036`] Ptolemy: he will have a profession if an oriental planet in the morning is in the Midheaven with the Moon, or the al-mubtazz over the Midheaven is oriental. If this al-mubtazz does not aspect so, most such natives have no profession.
- [`RANK-0037`] 'Umar: the al-mubtazz over the Midheaven commingled with the al-mubtazz over the Ascendant, or agreeing, will not lack a profession; better if oriental from the Sun and Ascendant. The ancients read the substance of the profession from Mars, Venus, and Mercury toward one another in aspect (square, sextile, or in one sign).
- [`RANK-0038`] Certain sages: the Midheaven falling in the eleventh increases the dignity of the divisor; falling in the ninth subtracts from it. Places moved toward the receding places (sixth, second, eighth, twelfth) are bad. [Uncertainty] The source's own editor notes the statement is ambiguous between whole-sign and quadrant house readings.

### 2.17.4. Part C: The Mother

#### 2.17.4.1. Required Inputs for Part C: The Mother

- [`MOTHER-0001`] The tenth house is used for the mother (the seventh from the fourth, which is used for the father).
- [`MOTHER-0002`] The hilaj of the mother is sought from the tenth and its Lord, the Moon, Venus, the Part of the Mother and the planet in whose domicile it stands, and the al-mubtazz over any of those places.

#### 2.17.4.2. Years of the Mother's Life

- [`MOTHER-0003`] Find the significator of the years, then find whether another planet adds or subtracts.
- [`MOTHER-0004`] A benefic aspecting the significator by trine or sextile, fortunate and strong, in angles: adds its lesser years and so many months as its middle years; more if it receives him. In succeedents: months in place of years. Not receiving him: its lesser years, no months. Impeded benefic: months in place of years.
- [`MOTHER-0005`] A malefic aspecting by square or opposition: subtracts its lesser years. If fortunate and strong: only one third of its lesser years.
- [`MOTHER-0006`] Also see section 2.11.9.2. for the direction method to date the mother's death.

#### 2.17.4.3. Status, Force, and Relations of the Mother

- [`MOTHER-0007`] The mother's dignity and fortune from the dasturiya of planets from the Moon: Mars or Venus in the dasturiya of the Moon, or Mercury if joined with one of them, all well disposed: increase of the mother's dignity, exaltation, greatness of value and honor.
- [`MOTHER-0008`] Direct the hilaj of the mother (and the planet from which you took it) to the places of the benefics and malefics. Arrival at benefics: good in the matters signified by that house. Arrival at malefics: the contrary. 'Umar: if the Moon and the Part of the Mother are not in the place of the hilaj, direct from the degree of the Moon: each arrival at a malefic signifies danger and the death of the mother.
- [`MOTHER-0009`] Concord between the mother and the native: the al-mubtazz over the Ascendant and the al-mubtazz over the place of the mother. Harmonious and loving: love between them. Hating: the contrary.
- [`MOTHER-0010`] Harmony between the native's father and mother: from the harmony of their significators.
- [`MOTHER-0011`] Dorotheus: the death of the mother, near or remote, is signified by the entrance of the al-mubtazz of the mother below the earth. (The source's editor notes that Dorotheus is concerned with which parent dies first and reads it by the primary motion of the heavens: the Sun going below the earth first means the father dies first; the Moon, the mother.)
- [`MOTHER-0012`] Abu 'Ali (life of the mother): by day, Venus: if she aspects the Ascendant, direct her to the bodies and rays of the malefics by degrees of ascension, one year per degree. If not, use the Moon; if not, the degree of the Midheaven. By night, begin with the Moon, then Venus, then the Midheaven degree. If the years signified by the hilaj equal the years signified by the al-mubtazz over the degree in which Venus stands (or the Lord of her domicile) by day, or the Moon (or the Lord of her domicile) by night, and in both the al-mubtazz over the Midheaven degree (or its Lord): the source says the mother's death is signified before the completion of one year from the nativity.
- [`MOTHER-0013`] Condition of the mother from the Lords of the triplicity of the sign the Moon occupies. All of good condition: good for the whole life. Badly disposed: evil. The first Lord governs the beginning of her life, the second the middle, the third the last part.
- [`MOTHER-0014`] Manner of the mother's death (easy, burdened, or unusual): from the Moon and the Lord of her domicile, the Part of the Mother and its Lord, and the Part of the Death of the Mother and its Lord. Good and well disposed: a common and praiseworthy death. Impeded and badly disposed: a bad and strange death. The significator of her death in her own nativity interposes its share.
- [`MOTHER-0015`] Which parent dies first: the one whose significator first felt the misfortune of combustion, or first approached the angle of the fourth house of the native's nativity, predeceases the other (compare section 2.11.7.).

## 2.18. Eleventh House: Friends, Good Fortune, and Hope

### 2.18.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: choose the friendship significator and judge number, quality, kind, durability, harmony, sorrow/joy, and profit.
- Requires: House 11/ruler, Jupiter where called, relevant planetary relationships, modality, and inter-nativity significators for friendship between two natives.
- Outputs: friend network, durability, harmony/conflict, and profit testimony.

### 2.18.2. Required Inputs for Eleventh House: Friends, Good Fortune, and Hope

- [`FRIEND-0001`] The eleventh sign and its Lord; the Part of Friends and its Lord; Venus (natural significator of friends); planets in the eleventh.
- [`FRIEND-0002`] The domicile where the Lord of the eleventh stands and its Lord; the domicile where the Part of Friends stands and its Lord (and the planet in whose domicile that Lord stands); the planet in whose domicile Venus stands.
- [`FRIEND-0003`] The luminaries and their Lords: the Sun by day, the Moon by night.

### 2.18.3. Step 1: Choose the Significator

[`FRIEND-0004`] Find the al-mubtazz over these places and use the better-disposed one. Test in this order: the eleventh and its Lord; a planet in the eleventh; Venus; the Part of Friends and its Lord; the Lord of the domicile in which Venus stands; the luminary holding authority by sect; lastly the Lord of the domicile in which that luminary stands.

### 2.18.4. Step 2: Number and Quality of Friends

- [`FRIEND-0005`] Benefics in the eleventh, and a friendly commingling between the Lord of the eleventh and the Lord of the Ascendant (conjunction, or a friendly aspect, especially with reception by domiciles, exaltations, or two lesser dignities): many friends who love him. More if the eleventh is Cancer, Scorpio, or Pisces.
- [`FRIEND-0006`] The eleventh Aries, Taurus, Libra, Sagittarius, Capricorn, or Aquarius: the number of friends is diminished by one fourth. Gemini, Leo, or Virgo: diminished by one third.
- [`FRIEND-0007`] No benefics in the eleventh but benefics aspecting it by the noted or praiseworthy aspects, of good condition: practically the same.
- [`FRIEND-0008`] Otherwise, judge friendship toward the native by the condition of the Lord of the eleventh and the planet in whose domicile it stands.
- [`FRIEND-0009`] The Part of Friends and its Lord (or either) well disposed: good comes to the native because of friends.
- [`FRIEND-0010`] Venus of good condition and aspecting the Ascendant, its Lord, the eleventh, or its Lord by a friendly aspect: many friends, mostly of the feminine sex, from whom usefulness and good follow; the friends are themselves made fortunate. The Lord of the domicile where Venus stands assists.
- [`FRIEND-0011`] The luminaries and their Lords well disposed: the same. The Sun of good condition: most of the friends are wealthy and noble, fit for a kingdom.
- [`FRIEND-0012`] 'Umar: if the al-mubtazz over the Ascendant is a malefic and harms the al-mubtazz over the house of friendship, evil comes to the friends from the native (the contrary if not). If these significators make each other fortunate: good, respect, and profit.
- [`FRIEND-0013`] 'Umar: the Lord of the eleventh not aspecting the eleventh, Venus not aspecting the Lord of her domicile, and the Lord of the Part of Friends not aspecting the Part: the native has no commingling with friends, is not sociable, and lives solitary, gladly.
- [`FRIEND-0014`] Benefics in the eleventh: the friends are good, suitable, of good morals, and rich; more if a benefic is in the twelfth. A malefic in it: bad friends, much discord and want.

### 2.18.5. Step 3: Kind of Friends by the Planet Owning the Eleventh

[`FRIEND-0015`] If the eleventh domicile belongs to a planet, the friends follow that planet's substance:

- [`FRIEND-0016`] Saturn: old men, slaves, Jews, and other low-class persons.
- [`FRIEND-0017`] Jupiter: nobles, bishops, and those like Jupiter.
- [`FRIEND-0018`] Mars: princes and the bellicose.
- [`FRIEND-0019`] Sun: nobles, kings, and the wealthy.
- [`FRIEND-0020`] Venus: women and effeminate men.
- [`FRIEND-0021`] Mercury: the wise, merchants, and writers.
- [`FRIEND-0022`] Moon: according to the Moon's nature, being, and image.

### 2.18.6. Step 4: Durability by Modality

- [`FRIEND-0023`] All or most of the significators in fixed signs: friends love him; the friendship and delight are firm, constant, and lasting.
- [`FRIEND-0024`] In bicorporeal (common) signs: middling quality and durability.
- [`FRIEND-0025`] In movable signs: friends leave his friendship quickly, become contrary and inimical to him.

### 2.18.7. Step 5: Kinds of Friendship Between Two Natives (Ptolemy)

[`FRIEND-0026`] Ptolemy: friendships and enmities are of three kinds: from harmony of spirits, from profit, and from joy or sorrow drawing people together.

#### 2.18.7.1. Harmony of Spirits

- [`FRIEND-0027`] The Sun and Moon crossed between their natal places (the Sun in the sign or place of the other's Moon, and the Moon in the place of the other's Sun), or their significators or luminaries in trine or sextile (more with reception): friendship constant and naturally durable. More if a benefic aspects the significators or luminaries without a malefic's aspect.

#### 2.18.7.2. Joy or Sorrow

- [`FRIEND-0028`] Their Ascendants the same sign, or the ascending sign of one aspects the ascending sign of the other by trine or sextile, and benefics aspect each nativity's sign by trine or sextile, with the malefics' aspects removed.

#### 2.18.7.3. Profit

- [`FRIEND-0029`] The Part of Fortune in the same sign in both nativities (or its triplicity, or its trine or sextile): concord; they earn from the same matter or merchant activity and each is eager for profit; friendship comes from this.
- [`FRIEND-0030`] Or something unlucky happens to them from the same cause; each is in pain and they have compassion for each other and become friends. This occurs if benefics aspect the Ascendants of their nativities or their significators, without a malefic's aspect.

#### 2.18.7.4. Aspects Between the Significators

- [`FRIEND-0031`] The al-mubtazz of each nativity aspecting the other by the noted aspects: friends who love each other; more with mutual reception.
- [`FRIEND-0032`] Square or opposition, especially without reception: evil wills for one and the same reason. More if a malefic aspects those significators, more again if the aspect is without reception, more if by square or opposition, more again if the conjunction is corporal.
- [`FRIEND-0033`] Saturn as the malefic in a sign that is a dignity (domicile, exaltation, bound, or triplicity) of the significator of one native and of the other, by trine or sextile (more with reception): friendship by reason of waters, lands, other estates, old men or old age, fathers, or other suitable familiarities. By opposition, square, or corporal conjunction (more without reception): enmities, discords, and contentions for the same reasons.
- [`FRIEND-0034`] Mars: the above by reason of the matters signified by Mars.
- [`FRIEND-0035`] Jupiter (aspecting as benefic): friendships and agreements by reason of substance, acquisition, money.
- [`FRIEND-0036`] Sun: lay dignity, profession, duty, office, or raw gold.
- [`FRIEND-0037`] Venus: marriages or a delightful matter.
- [`FRIEND-0038`] Mercury: writing, sculpture, merchant business, money-changing, or the sciences.
- [`FRIEND-0039`] Moon: legates, mandates, or another distinguished function, read by her condition in the quarters of the lunation.
- [`FRIEND-0040`] Judge also the condition of the benefics.

#### 2.18.7.5. The Four Greater Places

- [`FRIEND-0041`] The four greater places for friendship are the place of the Sun, the place of the Moon, the place of the Lord of the Ascendant, and the place of the Part of Fortune. If all (or most) of them are in one sign in the two nativities, or exchange with each other (the Sun of one in the Moon's place of the other, or the Lord of the Ascendant of one in the place of the Part of Fortune of the other), and there are 7 degrees or fewer between them: love fixed, unfailing, and inseparable.
- [`FRIEND-0042`] If the Lords of those places aspect each other by trine or sextile: friendship, but less true.
- [`FRIEND-0043`] The al-mubtazz of the Ascendant with the al-mubtazz of the eleventh or seventh, aspecting each other by trine or sextile (especially with reception), not otherwise impeded: indubitably a future friendship by joy and gladness.
- [`FRIEND-0044`] A planet transferring light or virtue between the significators of the two nativities, of good condition: friendship happens, though it lasts only for a time, not very short.
- [`FRIEND-0045`] Jupiter or Saturn as significator of the friends, one crossing over from his own domicile into the other's (or from his place to the other's): friendship by reason of estates or another durable matter (or agriculture if the significators are fit).
- [`FRIEND-0046`] Saturn and Venus as hilajes, one striving to occupy the other's place: friendship because of blood kinship, but terminated in a short time (one is a benefic and the other a malefic).
- [`FRIEND-0047`] Saturn significator of the native and Mercury significator of friends, joined: friendship by merchant activities, giving and taking (their domiciles aspect by trine).
- [`FRIEND-0048`] Jupiter and Mars as hilajes: by reason of riches or some rulership (their domiciles aspect by trine).
- [`FRIEND-0049`] Jupiter significator with Venus, commingling with the al-mubtazz of the seventh or eleventh: by reason of women or another delightful matter, divine obedience or religion, or building houses for the religious.
- [`FRIEND-0050`] Jupiter as hilaj with Mercury, with the al-mubtazz of the seventh or eleventh applying: they love each other by their own will for the trivium, quadrivium, and philosophy.
- [`FRIEND-0051`] Mars and Venus as hilajes with those al-mubtazzes: delight between them because of venereal activity (fornication, adultery, or sodomitical foulness), not lasting long (one is a malefic and the other a benefic).
- [`FRIEND-0052`] Venus and Mercury as significators of the nativity (or the al-mubtazz over the Ascendant) with those significators: commingling because of women, music, books, or victuals; friendship is confirmed.
- [`FRIEND-0053`] Judge all of these by the good condition of the significators and their good aspects with the Sun and Moon, the Ascendant or its al-mubtazz, and the Part of Fortune. If they do not aspect those four places, what they signify wholly disappears.

## 2.19. Twelfth House: Hidden Enemies and House-Wide Judgments

### 2.19.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: identify hidden/jealous enemies and preserve the writings' general method for judging all twelve houses and planet-in-domicile readings.
- Requires: House 12/ruler/al-mubtazz, malefic/benefic conditions, aspects, and the general significator-of-nativity procedure where determinable.
- Outputs: hidden-enemy quantity/type/outcome plus reusable house-wide judgment material.

### 2.19.2. Part A: Hidden and Jealous Enemies

#### 2.19.2.1. Required Inputs for Part A: Hidden and Jealous Enemies

- [`ENEMYHID-0001`] The twelfth sign and its al-mubtazz, compared with the al-mubtazz of the Ascendant; Saturn; the Part of Enemies and its Lord.

#### 2.19.2.2. Many Hidden Enemies

- [`ENEMYHID-0002`] The al-mubtazz over the twelfth (or over the domicile where the Part of Enemies or Saturn stands) of bad condition and badly disposed, or a malefic impeding one of them (more if it impedes the Lord of the Ascendant, its al-mubtazz, or the Moon; more if from opposition or square; or the al-mubtazz of the twelfth is in the Ascendant or in the opposition of a luminary): the native has many hidden and jealous enemies who can secretly harm him much and strive and succeed in harming.
- [`ENEMYHID-0003`] More if the malefic has a dignity in the twelfth, and more if the planet impeding the al-mubtazz of the Ascendant is the Lord of the twelfth.

#### 2.19.2.3. Few Hidden Enemies

- [`ENEMYHID-0004`] The al-mubtazz over the twelfth not aspecting the al-mubtazz of the Ascendant or the Moon, or a benefic aspecting them, or one of them being the unimpeded al-mubtazz over the twelfth: few hidden and jealous enemies.

#### 2.19.2.4. Who the Hidden Enemies Are (by the al-mubtazz of the Twelfth)

- [`ENEMYHID-0005`] Saturn: old men, Jews, low-class people of the crowd, religious men wearing black vestments, uncultured men, men from the forest.
- [`ENEMYHID-0006`] Jupiter: men who appear wise, jurists, secular clerics, middle and lesser nobles.
- [`ENEMYHID-0007`] Mars: bellicose men, evildoers, whisperers, speakers of evils.
- [`ENEMYHID-0008`] Sun: nobles and magnates; more if the al-mubtazz of the twelfth is in an angle or succeedent where it has some dignity.
- [`ENEMYHID-0009`] Venus: more often women and effeminate men, drunks, gourmands.
- [`ENEMYHID-0010`] Mercury: literate men, young men, writers.
- [`ENEMYHID-0011`] Moon: unstable men, common and low-class persons.

#### 2.19.2.5. When the Native Prevails

- [`ENEMYHID-0012`] The al-mubtazz of the twelfth retrograde, combust, besieged by the malefics, peregrine, cadent from an angle, in its own fall or descension, cadent from the Ascendant, or in the second, sixth, or eighth; or the al-mubtazz of the Ascendant impeding him; or a malefic in the twelfth that is itself impeded by the malefics: the native prevails over his hidden and jealous enemies and tramples them; they can harm him little or not at all, and he impedes them.
- [`ENEMYHID-0013`] The Lord of the Ascendant a benefic impeding the Lord of the twelfth or its al-mubtazz: they suffer harm and detriment from him.
- [`ENEMYHID-0014`] Saturn or Mars (or either) in the twelfth, of bad condition and badly disposed, or a malefic in the twelfth impeding the Lord of the twelfth or its al-mubtazz: the native sees in his hidden enemies what they are inclined to see from him.

### 2.19.3. Part B: General Method for Judging All Twelve Houses

#### 2.19.3.1. Method for Part B: General Method for Judging All Twelve Houses

1. [`HOUSEJUDGE-0001`] After erecting the figure, look at every house and at how the planets stand in it and aspect it.
2. [`HOUSEJUDGE-0002`] A benefic in a house, or aspecting it by a friendly aspect (trine or sextile), free (fortunate and strong, not impeded), with no malefic in the place it aspects and no malefic aspecting that place, with the superior benefics oriental and the inferior ones occidental, and the Part of Fortune in good condition and free of malefic conjunction and aspect: good, benefit, and prosperity come from the matters signified by those houses.
3. [`HOUSEJUDGE-0003`] The same significators fortunate in the weaker sense (not made unfortunate, but not made fortunate): still good and benefit, but much less.
4. [`HOUSEJUDGE-0004`] If they are impeded: some benefit, but little, mixed with many contrary things.
5. [`HOUSEJUDGE-0005`] Malefics aspected by benefics, in their own dignities, strong, not otherwise impeded: again some good, from the houses they stand in or aspect well, but with such fatigue, complication, and burden that the native hardly seems to profit.
6. [`HOUSEJUDGE-0006`] Malefics impeded: all evils, contrary things, unlucky things, harms, and misfortunes from what is signified by those houses.

#### 2.19.3.2. Scope of the Planet-in-Domicile Readings

- [`HOUSEJUDGE-0007`] The readings in section 2.19.4. apply to the planet that is the significator of the nativity. [Uncertainty] The source does not specify whether the significator of the nativity means the al-mubtazz of the Ascendant, the hilaj, or another planet; its own editor notes the ambiguity. Report which one was used.
- [`HOUSEJUDGE-0008`] Each reading is indexed by the planet, the sign (by the planet that rules the sign as domicile), and the sect of the nativity.

### 2.19.4. Part C: Significator of the Nativity in a Planet's Domicile

[`HOUSEJUDGE-0009`] Where a line names a condition (for example "good condition"), it is the source's condition. Entries marked "any nativity" hold for diurnal and nocturnal. Mercury and other planets' entries follow the source's ordering.

#### 2.19.4.1. Saturn

- [`HOUSEJUDGE-0010`] In Capricorn, Aquarius, or Libra (as stated), diurnal, good condition, in the Ascendant: nobles, magnates, and the wealthy willingly befriend him; sound body and mind; a great accumulator of substance, more if Saturn is joined to the Part of Fortune or Part of Substance in the Ascendant, second, or another praiseworthy place. Contrary disposition: many illnesses of body and mind and the contrary of the above.
- [`HOUSEJUDGE-0011`] In Sagittarius or Pisces: diurnal, a beautiful body and stature, a child of truth, an accumulator of substance by just, suitable, licit means. Nocturnal: stays with nobles, great men, and the wealthy; sends his father to death before him.
- [`HOUSEJUDGE-0012`] In Aries or Scorpio: strong proposals, a hard heart, little or no pity, no compassion, very prone to anger; nocturnal: doubly worse and cruel.
- [`HOUSEJUDGE-0013`] In Leo: diurnal, the native and his father are fortunate unless the father's own nativity works against it. Nocturnal: the contrary and depression.
- [`HOUSEJUDGE-0014`] In Taurus or Libra (any nativity): passes time in venereal acts, especially with low-class women, is harmed because of them, badly complexioned, often half-sick, of bad faith.
- [`HOUSEJUDGE-0015`] In Gemini or Virgo (any nativity): endowed with investigation of the sciences and books, lays open their secrets; his tongue impeded by much study; labor and study overflow to his harm and reproach; unfortunate with men (especially those he serves), who find pretexts to speak ill of him; a bad conscience, bad thoughts, and a bad soul.
- [`HOUSEJUDGE-0016`] In Cancer (the sixth sign from his domicile Aquarius): often burdened by infirmities; his mother incurs a bad illness on the occasion of his birth, or he destroys her goods while she lives, disperses her substance, or kills her.

#### 2.19.4.2. Jupiter

- [`HOUSEJUDGE-0017`] In Capricorn or Aquarius (significator, free from impediments): anxious, gasping, distressed about making money, always showing himself needy, a low-class and miserable life, bad thoughts, an imbecile in all things by which men have force; many inconveniences follow.
- [`HOUSEJUDGE-0018`] In Sagittarius or Pisces: diurnal, wealthy and fortunate in substance, accumulates it in great quantity, discerning, succeeds among nobles, great men, and the wealthy. Nocturnal: fortunate but much less; in the household of the religious and those worshiping God.
- [`HOUSEJUDGE-0019`] In Aries or Scorpio (any nativity): fortunate among kings, nobles, magnates, and bearers of arms; of great stability and constancy (more if in angles or succeedents and in a masculine sign); a good warrior and combatant; produces armies, especially great and famous ones.
- [`HOUSEJUDGE-0020`] In Leo, diurnal: noted, famous, wise, deeply skilled; stays with kings; loved, even if not much, when serving them; loved by great men and the common people. Abu 'Ali: in angles or succeedents, free from malefics and impediments: more fortunate, a king or like a king, his lineage having been considered, transcending it more than expected. Nocturnal: the same but much less.
- [`HOUSEJUDGE-0021`] In Taurus or Libra: diurnal, clings to noble, wealthy, financially endowed women and marries them and is enriched by them. Nocturnal: lives with the religious, good faith, and makes money and becomes rich by it.
- [`HOUSEJUDGE-0022`] In Gemini or Virgo (free, any nativity): a great accumulator of substance, preferred to many others, seems almost a king.
- [`HOUSEJUDGE-0023`] In Cancer (fortunate and strong, well disposed), diurnal: a man made fortunate practically beyond measure, more if in angles or succeedents. Nocturnal: much below; a great name and reputation, but he does not pursue the profitable benefit of that reputation.

#### 2.19.4.3. Mars

- [`HOUSEJUDGE-0024`] In Capricorn or Aquarius (significator, good condition): magnanimous, bold, overbearing with arms, perfects what he begins, exalted reputation, a royal manner; if of a fitting stock, he becomes king, his reputation flies far; a great disperser of his own and others' substance; if he has older brothers, he sends them to death before his own or causes it, especially if the Lord of the eighth aspects their significators or is corporally joined with them.
- [`HOUSEJUDGE-0025`] In Sagittarius or Pisces (fortunate and strong, any nativity): commingling with kings, magnates, and the wealthy, loved by them, preferred over their tradesmen and army generals; more if Jupiter appears in Aries or Scorpio, fortunate and free.
- [`HOUSEJUDGE-0026`] In Aries or another of his domiciles, especially nocturnal: a master of instruments of war (trebuchets, war machines), very clever, acute in geometrical reason. Diurnal, oriental in the world or from the Sun, no benefic aspect: bad, diabolical, a whisperer, an injurer of men, sick with hidden illnesses (hidden cancers); in Aries, falls from a height and injures the body part of the ascending sign. In Scorpio, his malice is lessened.
- [`HOUSEJUDGE-0027`] In Leo (any nativity): inconveniences and destruction of his person and matters; illnesses of the eyes (especially the right) and stomach; professions in iron and fire; sudden or unexpected death, decapitation or hanging (more if Mars is in the tenth), or killed by men. Abu 'Ali: he or his father dies on pilgrimage.
- [`HOUSEJUDGE-0028`] In Taurus or Libra: wanton, fornicating, a sodomite, wicked in all venereal abuses, a deceiver and deceived by women; betrothed to commit adultery with them; harm and detriment follow. Abu 'Ali: Taurus: a traitor, false, malign, a maker of threats, a fornicator. Libra: wounds in hidden places and private parts, or burned in some part of his body.
- [`HOUSEJUDGE-0029`] In Gemini or Virgo (any nativity): neglectful but "carnal who is occupied with temporal things"; clever, not very legal, earns money by furtive and illicit means; a good writer if he takes to it; learns foreign languages; understands books of diverse discourses; a very good mind, perceptive in the sciences beyond his fellow students.
- [`HOUSEJUDGE-0030`] In Cancer: inconstant, changes from proposition to proposition; a profound mind in all sciences and progresses in them; eager and willing to commit bad acts. Abu 'Ali: evil or impediment in hidden parts of his body; an unexpected death; dissipates his mother's goods; his mother suffers a long infirmity because of his birth.

#### 2.19.4.4. Sun

- [`HOUSEJUDGE-0031`] In Capricorn or Aquarius, diurnal: good quality, benevolent, eager, good commerce and social contacts, delights in some burden and delights others, perfect in administrative functions or mechanical arts. Nocturnal: unstable, quickly changing from every matter he begins.
- [`HOUSEJUDGE-0032`] In Sagittarius or Pisces, diurnal: the most excellent of his relatives and neighbors, very famous, mingles freely with nobles and magnates; excessive venereal experience, called a fornicator, commits something unclean, does not avoid his neighbors' wives or his own stepmother.
- [`HOUSEJUDGE-0033`] In Aries, diurnal, good condition: fortunate and exalted, a great name among kings, nobles, and great men who like war, lasting as long as he lives unless a Lord of the triplicity of the Ascendant works against it (which can diminish it). Nocturnal: one third below. In Scorpio, diurnal: not fortunate unless the triplicity Lords support; illness of the joints and liver complaints. Abu 'Ali: his father dies the worst death. Nocturnal: the aforesaid is weighed or increased according to the triplicity Lords.
- [`HOUSEJUDGE-0034`] In Leo (good condition, in an angle, chiefly the tenth, or a succeedent, especially to the tenth): a great, strong, and exalted king if the native is of a stock fitting for it. If of middling stock: the greatest honors, dignities, riches, unexpected appointments. If of a low-class progeny: great offices and dignities that amaze men, but inconveniences are feared. Abu 'Ali: nocturnal, the father's stupidity, a sudden death, and good in pilgrimages.
- [`HOUSEJUDGE-0035`] In Libra or Taurus (any nativity): good, truthful, an interpreter of dreams and secret things and a discoverer of hidden things; sins in shameful sexual intercourse.
- [`HOUSEJUDGE-0036`] In Gemini or Virgo, diurnal: very proven in the sciences, a perfect teacher beyond all teachers of his time, of good morals and works. Abu 'Ali: a noted astronomer loved by kings and nobles. Nocturnal: needy, unfortunate, gladly does bad things; Abu 'Ali: a pauper in youth, abounding in riches if he reaches middle age; pains in a hidden body part; an exorciser who frees men from demonic works.
- [`HOUSEJUDGE-0037`] [Uncertainty] The source gives no reading for the Sun in Cancer (the Moon's domicile) among these entries.

#### 2.19.4.5. Venus

- [`HOUSEJUDGE-0038`] In Capricorn or Aquarius (any nativity, any condition): desires low-class women and does not abhor ugly ones; easily acquires and marries them; sends his first wife to the grave before him.
- [`HOUSEJUDGE-0039`] In Sagittarius or Pisces: nocturnal: his parents hate him without just cause; riches through noble women, wives or marriage, his mother-in-law or aunt. Diurnal: the same but weaker.
- [`HOUSEJUDGE-0040`] In Aries or Scorpio (any nativity, any condition): unyielding toward women, lives with them badly, uses low-class, foul, unsuitable women with much harm, hardly or never marries; if he marries, difficulties, contentions, quarrels, suspicion of his wife, and possibly killing her on that suspicion.
- [`HOUSEJUDGE-0041`] In Leo: burns in love of women, abounds in venereal experience, tastelessly wanton, inclined to abuse boys.
- [`HOUSEJUDGE-0042`] In Taurus or Libra (any nativity, any condition): inclined to wicked women, callers-out, those gladly whoring, and procurers; he is defamed and publicly infamous. Abu 'Ali: he will be made fortunate, and good follows him all his life.
- [`HOUSEJUDGE-0043`] In Gemini or Virgo: diurnal, good condition: a painter of diverse paintings, a writer, makes women's and effeminate men's ornaments, lives under false sanctity with the religious, oppressed by the vice of luxury. Nocturnal, bad condition: none of the good things; acts more willingly on the bad.
- [`HOUSEJUDGE-0044`] In Cancer (any nativity, any condition): unstable, quickly changing from thing to thing and place to place, full of vices, earns money shamefully, shamefully wanton.

#### 2.19.4.6. Mercury

- [`HOUSEJUDGE-0045`] In Capricorn or Aquarius (sole significator, any nativity, any condition): bad suspicion and a grave tongue, but gladly commingles with the religious and the wise.
- [`HOUSEJUDGE-0046`] In Sagittarius or Pisces, diurnal, good condition: commingling of kings and disposing their matters; handles men's legal cases; wise in judgments. Nocturnal: the same, much below.
- [`HOUSEJUDGE-0047`] In Aries or Scorpio (any nativity): a thief, wooer, false, liar, clever, surrounded by malice, with many evil things following.
- [`HOUSEJUDGE-0048`] In Leo, good condition: friendship of magnates and nobles, gladly among them. Badly disposed: appears a wooer and inept.
- [`HOUSEJUDGE-0049`] In Taurus or Libra (any nativity): lively, humorous, knows all sciences and matters in which men delight.
- [`HOUSEJUDGE-0050`] In Gemini or Virgo (his own, good condition): proven and perfect in all the sciences, in trades and in theory.
- [`HOUSEJUDGE-0051`] In Cancer (good condition): knows well how to prepare banquets and food, good will, not delighting in venereal experience, faithful and benevolent.

#### 2.19.4.7. Moon

- [`HOUSEJUDGE-0052`] In Capricorn or Aquarius (well disposed, nocturnal, in the decrease of her light): illnesses of the eyes and pains of the kidneys, often. Diurnal: troubled less. In each nativity: not commended by men; they strive to blame him and speak evil even if he does and says good.
- [`HOUSEJUDGE-0053`] In Sagittarius or Pisces (any nativity): prevails among his blood relatives, seen as practically a king over them; his reputation is exalted; defiled with wantonness with prohibited women.
- [`HOUSEJUDGE-0054`] In Aries or Scorpio (any nativity, any condition): a wooer, a thief, avoids good works, eager for bad, stays with robbers and other wicked men.
- [`HOUSEJUDGE-0055`] In Leo (any nativity): commingling with kings, the wealthy, and great men; more if the Moon is in the first or last bound of Leo.
- [`HOUSEJUDGE-0056`] In Taurus or Libra (not impeded): burns in love of women and enjoys fun with them; good and usefulness follow.
- [`HOUSEJUDGE-0057`] In Gemini or Virgo: benevolent, a good life, eager to harm no one, good understanding and character, gladly wanton with girls and young women.
- [`HOUSEJUDGE-0058`] In Cancer (good condition): commingling with kings and magnates, and profit from them. Abu 'Ali: conjoined or applied to malefics: diverse illnesses; to benefics: soundness of body and good temper.

## 2.20. Timing Techniques

### 2.20.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: provide executable timing modules without importing later systems into the corpus.
- Contains: Firdaria, eminence, opening of the gates, twelve hours, profections, directions of the seven significators, twelfth-parts, ninth-parts, Lord of the Orb, and al-Qabisi's direction method.
- Execution rule: establish natal/topical promise first; then apply the timing technique and evaluate the active ruler or directed contact through its natal offices and condition.
- Output: dated/periodized activation testimony only to the precision justified by the method.

### 2.20.2. Firdaria (Planetary Periods)

#### 2.20.2.1. Definitions for Firdaria (Planetary Periods)

- [`FIRD-0001`] Firdariah (Persian-derived transliteration; translation as used in the source: disposed years, meaning years of disposition). The firdariah years are not the greater, middle, or lesser years of the planets.
- [`FIRD-0002`] The firdariah periods together are 75 years, which are rarely all given to a native. They are not the years given by the al-kadukhadah; the al-kadukhadah may be too weak to give that many. An astrologer who does not check this can be deceived about the native's span of years.

#### 2.20.2.2. Period Lengths

- [`FIRD-0003`] Sun: 10 years.
- [`FIRD-0004`] Venus: 8 years.
- [`FIRD-0005`] Mercury: 13 years.
- [`FIRD-0006`] Moon: 9 years.
- [`FIRD-0007`] Saturn: 11 years.
- [`FIRD-0008`] Jupiter: [Uncertainty] the source text omits the number for Jupiter. [Inference] The stated total is 75, and the other eight periods sum to 63 (10 + 8 + 13 + 9 + 11 + 7 + 3 + 2), so the arithmetic gives 12 years for Jupiter.
- [`FIRD-0009`] Mars: 7 years.
- [`FIRD-0010`] North Node: 3 years.
- [`FIRD-0011`] South Node: 2 years.

#### 2.20.2.3. Sequence for Firdaria (Planetary Periods)

1. [`FIRD-0012`] The sequence starts from the luminary that holds authority by sect: the Sun in a diurnal nativity, the Moon in a nocturnal one.
2. [`FIRD-0013`] Diurnal sequence as the source states it: Sun, Venus, Mercury, Moon, Saturn, Jupiter, Mars, North Node, South Node, then back to the Sun, continuing to the end of life.
3. [`FIRD-0014`] Nocturnal: the source says the disposition begins from the Moon and proceeds "in all and by all" as for the Sun, in the order of the circles. [Uncertainty] The source does not list the nocturnal sequence; do not infer it without stating the assumption.

#### 2.20.2.4. Sub-Periods

- [`FIRD-0015`] Each of the seven planetary periods is divided into seven equal parts. The period ruler holds the principal place, especially in the first seventh. The other planets participate in order, one per seventh, in the order of the circles:
    - [`FIRD-0016`] In the Sun's period: first seventh, Sun; second, Venus; third, Mercury; fourth, Moon; fifth, Saturn; sixth, Jupiter; seventh, Mars.
    - [`FIRD-0017`] The same pattern applies to each other planetary period, each planet participating according to its own one-seventh (following the order of the circles from the period ruler).
- [`FIRD-0018`] The source gives no sub-periods for the North Node and South Node periods.

#### 2.20.2.5. Judgment for Firdaria (Planetary Periods)

- [`FIRD-0019`] Each period ruler and sub-ruler disposes the native's life according to its own condition. Well disposed: increases good fortune and diminishes misfortune. Badly disposed: increases misfortune and diminishes good fortune.
- [`FIRD-0020`] The source stresses this is labor-intensive but should be observed.

### 2.20.3. Eminence of Planets (al-Qabisi)

#### 2.20.3.1. Purpose of Eminence of Planets (al-Qabisi)

[`EMIN-0001`] Decide which of two planets is "elevated over" (goes above) the other, which affects whose signification is stronger and nearer in conjunction.

#### 2.20.3.2. Method A: Epicycle Position

1. [`EMIN-0002`] For a superior planet, compare its mean (average) course with its equated (true) place.
    - [`EMIN-0003`] Equated place less than the mean course: ascending from the middle of its epicycle to its summit, approaching the farther distance.
    - [`EMIN-0004`] Equated place greater than the mean course: descending from the middle of the epicycle to the lower part, toward the nearer distance.
    - [`EMIN-0005`] Equal: in the middle of the epicycle, between the farther and nearer distance.
2. [`EMIN-0006`] Quantity of ascent or descent: subtract the lesser from the greater of the mean course and equated place, multiply the remainder by 7, divide by 22. The quotient is the quantity of ascending or descending in its circle.
3. [`EMIN-0007`] For Venus and Mercury: take the distance between the Sun's place and the planet's place, subtract the lesser from the greater, multiply by 7, divide by 22, to see which is stronger. If they are oriental and the equated place of one is less than the Sun's place, take the remainder between the Sun's place and its place and proceed as for the superiors.
4. [`EMIN-0008`] Their signification is stronger and nearer as they go above each other in conjunction; weaker and less apparent in opposition and square.
5. [`EMIN-0009`] Between two planets: the ascending one goes over the descending one. If both descend, the one with the lesser descension goes over the one with the greater. If both ascend, the one with the greater ascension goes over the one with the lesser.

#### 2.20.3.3. Method B: Ecliptic Latitude (Stronger Than Method A)

1. [`EMIN-0010`] One northern and the other southern in ecliptic latitude: the northern goes above the southern.
2. [`EMIN-0011`] Both northern: the more northern goes above.
3. [`EMIN-0012`] Both southern: the less southern goes above.
4. [`EMIN-0013`] The Moon goes above all the planets by these two ways, and any planet goes above all others in these two ways.
5. [`EMIN-0014`] A planet in the middle of its epicycle or in its jawzahirr: the ascending one goes above one in the farther or nearer distance; the northern over the southern and over the descending one and over one in its own jawzahirr; the one in its jawzahirr goes above the southern one, the descending one, and the one in the nearer distance.

#### 2.20.3.4. Uncertainties and Limitations for Eminence of Planets (al-Qabisi)

- [`EMIN-0015`] [Blocked Step] Method A requires the planet's mean course and equated place in the Ptolemaic sense. Swiss Ephemeris does not return Ptolemaic mean longitudes or epicycle anomaly for the planets, and the project forbids substitute ephemerides. Method A can be evaluated only if a project-approved Swiss Ephemeris-derived definition is supplied.
- [`EMIN-0016`] Method B is computable directly from ecliptic latitudes returned by Swiss Ephemeris.

### 2.20.4. Opening of the Gates (al-Qabisi)

- [`GATES-0001`] Two planets whose domiciles are opposed (Saturn and the luminaries; Jupiter and Mercury; Mars and Venus) are joined together.
- [`GATES-0002`] When the lighter one joins a heavier one of those and finds him in his own domicile, exaltation, or two of his other lesser dignities, he receives him. This is called the opening of the gates, like one who honors an enemy found in his own house (provided it is not a mortal enemy).
- [`GATES-0003`] The source's editor notes that in other literature the term occurs in weather prediction; this delineation use is an extension.

### 2.20.5. The Twelve Hours of the Sun and Moon (al-Qabisi)

#### 2.20.5.1. Structure of The Twelve Hours of the Sun and Moon (al-Qabisi)

- [`HOURS-0001`] After the Moon separates from the corporal conjunction with the Sun, 12 hours are applied to the Sun, then 12 to each of the other planets in turn, for a cycle of 84 hours, which then reverts to the Sun and repeats until the next conjunction.
- [`HOURS-0002`] Each 12-hour block is divided into three equal parts of four unequal hours. The Lords of the triplicity hold those parts: the first four hours to the first Lord of the triplicity, the second four to the second Lord, the last four to the third Lord.
- [`HOURS-0003`] For the Sun's block, the triplicity is the Sun's sign at the hour of the conjunction with the Moon; the first four hours belong to the Sun. Venus, Mercury, the Moon, Saturn, Jupiter, and Mars follow in that order, each with the Lords of its own triplicity.
- [`HOURS-0004`] The ancient sages judged by how those Lords were disposed.

#### 2.20.5.2. Combust Hours

- [`HOURS-0005`] Some people say the "bust" is this: after the conjunction of the Sun and Moon there are 12 unequal hours called "combust" in which no work should begin. Then 72 incombust hours, then another 12 combust hours, and so on until the next conjunction.
- [`HOURS-0006`] Dividing the combust 12 hours into three groups of four: beginning a war in the first four hours risks the loss of one's soul; in the second four, detriment to the body without loss of the soul (beginning to plow in them risks great detriment in all he possesses and in his body, without loss of the soul, and ruin for his people); in the last four, detriment to substance.
- [`HOURS-0007`] [Uncertainty] The source's wording for which division applies to plowing is ambiguous; it attaches plowing to the second four.

### 2.20.6. Profections

#### 2.20.6.1. Definitions for Profections

- [`PROFECT-0001`] Profection (advancement): the sign reached by advancing one complete sign per solar year from the Ascendant of the nativity, following the succession of the signs. It advances by one sign each year and never skips.
- [`PROFECT-0002`] Salkhuday (Persian-derived transliteration; translation as used in the source: participator or co-helper in the accidents of each year): the Lord of the profected Ascendant sign. It helps the significator of the solar revolution of the year (the Lord of the Ascendant of that revolution), for good and bad, sometimes increasing and sometimes decreasing.
- [`PROFECT-0003`] The profection is "another revolution": it alters the revolution.

#### 2.20.6.2. Procedure for Profections

1. [`PROFECT-0004`] Establish the year, day, month, and hour of the nativity and the number of solar years the native has completed.
2. [`PROFECT-0005`] Count one sign for each completed solar year, beginning from the Ascendant sign at the hour of the nativity and following the order of the signs. The sign reached is the Ascendant sign of the profection for the year that follows.
3. [`PROFECT-0006`] The profected degree in that sign equals the degree of the natal Ascendant in its sign. Every profection (of any point) holds the same degree in its new sign as the point had in its natal sign; it changes sign each year by one complete sign.
4. [`PROFECT-0007`] The planet that is the Lord of the profected sign is the salkhuday.
5. [`PROFECT-0008`] Planets that are al-mubtazz over the profected place, stand in it, or project rays to it are co-helpers of the significator of the revolution with the salkhuday. The other planets are not called the salkhuday except the Lord of that sign.
6. [`PROFECT-0009`] To date an event when the profection reaches a planet (or its ray): take the distance in degrees and minutes between the degree the profection has reached and the planet; multiply by 12 and one sixth of a day (12 1/6 days per degree, as al-Qabisi states). The result is the number of days into that year.
7. [`PROFECT-0010`] After twelve signs the profection returns to the first sign and continues to the end of the native's life. For example: Aries rising at 10 degrees gives Taurus 10 degrees the next year, Gemini 10 degrees the next, and so on.

#### 2.20.6.3. Profecting Other Points for Specific Topics

- [`PROFECT-0011`] Annual honors and dignities: profect from the Sun (one complete sign per year).
- [`PROFECT-0012`] Condition of the body and soul: from the Moon.
- [`PROFECT-0013`] Professions and offices: from the Midheaven sign.
- [`PROFECT-0014`] Wealth and prosperity: from the Part of Fortune and from the sign of the house of substance.
- [`PROFECT-0015`] Siblings: from the house of siblings. Fathers: the house of fathers. Children: the house of children. Slaves: the house of slaves. Wives, partners, and enemies: the house of wives. Wives' substance: the house of the substance of wives. The religious: the house of the religious. Kings: the house of kings. Friends: the house of friends. Hidden enemies: the house of hidden enemies.

#### 2.20.6.4. Combining Profection With the Revolution

- [`PROFECT-0016`] Good indicated by the revolution and good by the profection: the good of the revolution is increased.
- [`PROFECT-0017`] Good by the revolution and the contrary by the profection: the good is decreased.
- [`PROFECT-0018`] Evil by the revolution and evil by the profection: the evil is increased.
- [`PROFECT-0019`] Evil by the revolution and good by the profection: the evil is decreased.
- [`PROFECT-0020`] For a mundane revolution with multiple charts in a year, the source's editor notes the salkhuday is a partner to the Lord of the Ascendant of each chart; for natives, no medieval writer is known to recommend multiple revolution charts in a year.

#### 2.20.6.5. Worked Example From the Source (Regression Fixture)

[`PROFECT-0021`] Regression fixture: the writings supply a worked nativity used to test the profection procedure. Historical date reconstruction and editorial dating are intentionally omitted as non-operational; the operative chart values follow.

[`PROFECT-0022`] Source chart values:

- [`PROFECT-0023`] Ascendant: Capricorn 13 degrees. Mars in it, 6 degrees 5 minutes. Sun in it, 12 degrees 10 minutes.
- [`PROFECT-0024`] Second house: Aquarius 20 degrees. Third house: Aries 2 degrees.
- [`PROFECT-0025`] Fourth house: Taurus 12 degrees, Moon in it at 5 degrees 5 minutes. Part of Fortune: 6 degrees 5 minutes (sign not stated).
- [`PROFECT-0026`] Fifth house: Gemini 4 degrees, South Node in it at 1 degree 31 minutes. Sixth house: Gemini 24 degrees 15 minutes.
- [`PROFECT-0027`] Seventh house: Cancer 13 degrees, Saturn in it at 4 degrees 15 minutes. Eighth house: Leo 20 degrees, Jupiter in it at 23 degrees 20 minutes.
- [`PROFECT-0028`] Ninth house: Libra 2 degrees. Tenth house: Scorpio 12 degrees. Eleventh house: Sagittarius 4 degrees, North Node in it at 1 degree 31 minutes, Mercury in it at 6 degrees 55 minutes. Venus: 22 degrees 16 minutes (sign stated as Sagittarius by the arithmetic of the example).
- [`PROFECT-0029`] Twelfth house: Sagittarius 23 degrees.

[`PROFECT-0030`] Profection after five completed solar years, as the source states:

- [`PROFECT-0031`] Ascendant profected to Gemini, 13th degree. Sun profected likewise. Mercury is the salkhuday.
- [`PROFECT-0032`] Mars to Gemini, 7th degree. Moon to Libra, 6th degree. Part of Fortune to Libra, 7th degree. Saturn to Sagittarius, 5th degree. Jupiter to Capricorn, 24th degree. Mercury to Taurus, 6th degree. Venus to Taurus, 13th degree. Tenth house to Aries, 12th degree.

[`PROFECT-0033`] Verification by the project's conventions (new calculation):

- [`PROFECT-0034`] Five signs from Capricorn is Gemini. Five signs added to each natal position keeps the degree.
- [`PROFECT-0035`] Most of the source's ordinal degrees (for example "7th degree" for 6 degrees 5 minutes) are ordinal counts (the next degree), consistent with adding 5 signs.
- [`PROFECT-0036`] [Discrepancy] Mercury: natal Sagittarius 6 degrees 55 minutes plus five signs is Taurus 6 degrees 55 minutes (the 7th degree), but the source states "sixth degree of Taurus."
- [`PROFECT-0037`] [Discrepancy] Venus: natal Sagittarius 22 degrees 16 minutes plus five signs is Taurus 22 degrees 16 minutes (the 23rd degree), but the source states "thirteenth degree of Taurus."
- [`PROFECT-0038`] [Discrepancy] The tenth house: natal Scorpio 12 degrees plus five signs is Aries 12 degrees (source: "twelfth degree"), while other items use ordinal counting; the source mixes cardinal and ordinal forms.
- [`PROFECT-0039`] [Inference] The Part of Fortune's natal sign is not stated; the source's profection to Libra implies Taurus (five signs earlier), which fits the Moon in Taurus.
- [`PROFECT-0040`] [Uncertainty] The source describes counting "the sixth sign from Capricorn" (inclusive counting) for the fifth profection year.
- [`PROFECT-0041`] Report these in the output; do not reconcile them.

#### 2.20.6.6. Mundane Profection (Not Used for Natives)

- [`PROFECT-0042`] Profection of the years of the world is taken from the first minute of Aries, or from the beginning of another great matter (a kingdom, empire, sect, or religion). The source cites examples (kingdoms of Nebuchadnezzar, Ptolemy, Philip, Alexander, Yazdigird, and the Romans; the religions of Saint Augustine and Saint Benedict; the Minor Brothers beginning in the 609th year of the Arabs, 1211 of Christ). The profection interposes its portions by adding or diminishing.
- [`PROFECT-0043`] Al-Qabisi (as reported): between the year of the conjunction that signified the sect of the Saracens and the first year of the Arabs (Hijra) there were 51 complete solar years. The Ascendant of the conjunction year (571) was Gemini with its profection at Virgo. Project one sign per year from Virgo. The profection from the sign of the conjunction begins from Scorpio. Abu Ma'shar's followers add years of Yazdigird and begin from Libra. The profection from the ascension of the Abbasid kingdom subtracts 118 complete years of Yazdigird and begins from Virgo. From the change of the conjunctions from the watery to the fiery triplicity: subtract 176 years from the complete years of Yazdigird and begin from Leo.
- [`PROFECT-0044`] [Uncertainty] The source's editor notes several numerical and historical points in this passage are doubtful (for example an interval stated as 3,124 days and the Franciscan date conversion). Bonatti refers the reader to al-Qabisi's Introduction for further profection techniques (angularity of significators, right-circle and oblique-circle significators). [Blocked Step] Those techniques are not given in this source.

### 2.20.7. Directions of the Seven Significators

#### 2.20.7.1. The Seven Significators and What Each Shows

1. [`DIR-0014`] The degree of the Ascendant: accidents in the native's own person (good, bad, or middling). Arrival at good planets: good accidents of the body. At malefics: the contrary. At bicorporeal or convertible planets, or those of middle disposition: mediocre accidents.
2. [`DIR-0015`] The degree of the Sun: dignities, exaltations, honor, and lay reputation. Sun well disposed and directed to well-disposed benefics: great and famous honors. Mediocre: some dignities, not very famous.
3. [`DIR-0016`] The degree of the Moon: the disposition of the body, the quality of the soul, and marriage. Well disposed, directed to well-disposed benefics: a good and praiseworthy body and soul, and a good marriage if the Lord of the seventh is well disposed and in good aspect with the Lord of the Ascendant, the Moon, or the Lord of the Part of Marriage.
4. [`DIR-0017`] The degree of the Part of Fortune: wealth, advancement, acquisition. Well disposed and directed to well-disposed benefics: acquires and accumulates much money by good means. If the benefics are impeded: acquires but dissipates after acquiring.
5. [`DIR-0018`] The degree of the Midheaven: works, arts, and professions (and all particular dispositions and their nature), duties, offices, and lay work-projects. Direct it by the right circle.
6. [`DIR-0019`] The degree of the conjunction: general foreknowledge of all the above up to the middle of the native's life, if the nativity is conjunctional.
7. [`DIR-0020`] The degree of the prevention: the same after the middle of life, if the nativity is preventional.

#### 2.20.7.2. Judgment for Directions of the Seven Significators

- [`DIR-0021`] A well-disposed directed point increases the significations of the good significators and decreases those of the evil ones. A badly disposed one increases the evil and subtracts from the good.
- [`DIR-0022`] Join the aspects of benefics or malefics with the al-mubtazz over those degrees and their significators, because they add or subtract according to their nature and disposition.
- [`DIR-0023`] The source says the significators are to be considered in nativities generally and at the beginnings of other matters.
- [`DIR-0024`] [Uncertainty] The source's editor notes that, in al-Qabisi's text, the syzygy is not directed; Bonatti's restriction to half of life for the conjunction or prevention is his own or his sources'.

#### 2.20.7.3. Directions in Annual Revolutions

- [`DIR-0025`] For the year of the world: direct the degree of the Ascendant of the revolution, one day to every 59 minutes 8 seconds, by the oblique circle, to know the condition of the common people.
- [`DIR-0026`] For kings: direct the degree of the Midheaven by the right circle, one day to every 59 minutes 8 seconds; the kings' personal affairs are read as for any individual.
- [`DIR-0027`] For a native's revolution: consider the nativity's Ascendant and the Ascendant of the revolution.
- [`DIR-0028`] Arrival at benefics: good; at malefics: bad; at mediocre planets: mediocre.
- [`DIR-0029`] [Uncertainty] [PROJECT_CONVENTION] This step moves the directed point by a daily-arc unit inside a revolution year. The wider project excludes secondary progressions by default; this source-stated unit is retained as a distinct historical procedure and should be activated only when requested or required by controlling project material.

### 2.20.8. Twelfth-Parts of the Signs

#### 2.20.8.1. Method (Project Convention)

1. [`DODEC-0001`] Take the degrees from the beginning of the sign up to the degree in question (D).
2. [`DODEC-0002`] Multiply by 12.
3. [`DODEC-0003`] Project that number from the beginning of the same sign, giving 2 degrees 30 minutes to each sign (equivalently, each sign has twelve 2 degrees 30 minute divisions). The sign in which the projection ends is the nature (sign) of that degree's twelfth-part.
4. [`DODEC-0004`] This agrees with the project's default convention for the dodecatemorion (12 times D, projected from 0 degrees of the natal sign, modulo 360 degrees). Use it.

#### 2.20.8.2. Alternative Recorded

- [`DODEC-0005`] [Discrepancy] Some modern sages (as the source reports) take the degree of the Ascendant (or any house cusp), multiply by 12, add the degrees of the ascending sign (or of the house), and project the sum by 30 degrees per sign from the Ascendant or the house from which they begin. The source reports this without adopting it. Report it only if requested; the project convention governs.

#### 2.20.8.3. Judgment for Twelfth-Parts of the Signs

- [`DODEC-0006`] Find in the twelfth-part of which sign the Ascendant (or house cusp) degree falls. That sign and its Lord help the Ascendant (or house) and its Lord.
- [`DODEC-0007`] Sign and Lord both well disposed: they add something to the good and subtract from the evil, by one twelfth of each.
- [`DODEC-0008`] Both badly disposed: they add to the evil and subtract from the good, by one twelfth.
- [`DODEC-0009`] One well disposed and the other badly: they add or subtract by one twenty-fourth.
- [`DODEC-0010`] One well or badly disposed and the other mediocre: neither adds nor diminishes.

### 2.20.9. Ninth-Parts of the Signs

#### 2.20.9.1. Method for Ninth-Parts of the Signs

1. [`NOV-0001`] Find how many degrees and minutes the planet has traveled in its sign (or how many degrees of the house have ascended).
2. [`NOV-0002`] Divide the sign into nine divisions of 3 degrees 20 minutes each, beginning from the beginning of that sign.
3. [`NOV-0003`] The Lord of the first ninth-part is the Lord of the movable sign of the triplicity of the sign being examined (Aries for the fire signs, Capricorn for the earth signs, Libra for the air signs, Cancer for the water signs). The following ninth-parts belong to the Lords of the successive signs from that movable sign, one sign per ninth-part through nine signs.
4. [`NOV-0004`] Find the ninth-part in which the degree falls and identify its Lord.

#### 2.20.9.2. Tables for Ninth-Parts of the Signs

- [`NOV-0005`] Fire signs (Aries, Leo, Sagittarius), as the source states: Mars (Aries), Venus (Taurus), Mercury (Gemini), Moon (Cancer), Sun (Leo), Mercury (Virgo), Venus (Libra), Mars (Scorpio), Jupiter (Sagittarius).
- [`NOV-0006`] Earth signs (Taurus, Virgo, Capricorn), as the source states: Saturn (Capricorn), Saturn (Aquarius), Jupiter (Pisces), Mars (Aries), Venus (Taurus), Mercury (Gemini), Moon (Cancer), Sun (Leo), Mercury (Virgo).
- [`NOV-0007`] Air signs (Gemini, Libra, Aquarius): [Inference] by applying the source's rule from Libra: Venus (Libra), Mars (Scorpio), Jupiter (Sagittarius), Saturn (Capricorn), Saturn (Aquarius), Jupiter (Pisces), Mars (Aries), Venus (Taurus), Mercury (Gemini).
- [`NOV-0008`] Water signs (Cancer, Scorpio, Pisces): [Inference] by applying the source's rule from Cancer: Moon (Cancer), Sun (Leo), Mercury (Virgo), Venus (Libra), Mars (Scorpio), Jupiter (Sagittarius), Saturn (Capricorn), Saturn (Aquarius), Jupiter (Pisces).
- [`NOV-0009`] The source states only the fire and earth tables and says to proceed likewise for the third and fourth triplicities. Project material on the novenarium governs mapping if it differs.

#### 2.20.9.3. Worked Example From the Source

- [`NOV-0010`] A planet or house cusp at 21 degrees Taurus: the divisions end at 3 degrees 20 minutes (Saturn), 6 degrees 40 minutes (Saturn), 10 degrees (Jupiter), 13 degrees 20 minutes (Mars), 16 degrees 40 minutes (Venus), 20 degrees (Mercury), 23 degrees 20 minutes (Moon). The degree 21 degrees falls in the ninth-part of the Moon.

#### 2.20.9.4. Judgment for Ninth-Parts of the Signs

- [`NOV-0011`] According to how the ninth-part's Lord is disposed, it supports the Ascendant and its Lord (or the house from which you began) or takes from them.
- [`NOV-0012`] Both well disposed: it supports by approximately one seventh in the good. Both badly disposed: it takes away a like portion. One well and one badly: neither adds nor diminishes.
- [`NOV-0013`] [Uncertainty] The source states "one seventh" for a ninth-part; a divisor of nine would be expected. Report the source's figure and flag it.
- [`NOV-0014`] Always also consider the Lords of the triplicities and the bounds, because they remain in their own condition and signification.
- [`NOV-0015`] The source does not treat the ad-darijan (Persian-derived transliteration; translation: the decan or face division) here and refers to the discussion of the faces in the first treatise. Project convention: Chaldean faces in 10 degree divisions.

### 2.20.10. Lord of the Orb (Planetary Hours and Houses by Year)

#### 2.20.10.1. Procedure for Years 1 to 12

1. [`ORB-0001`] Take the Lord of the Ascendant of the nativity and the Lord of the hour of birth (the first planetary hour). Give them to the first year of the native's life. They signify the native's condition and body in that year.
2. [`ORB-0002`] Take the Lord of the second house and the Lord of the second planetary hour (the next hour in sequence). Give them to the second year: the native's substance.
3. [`ORB-0003`] Take the Lord of the third house and the Lord of the third hour. Give them to the third year: the condition of the siblings.
4. [`ORB-0004`] Continue through the twelfth house and twelfth hour: house n and hour n govern year n, with the significations of house n.
5. [`ORB-0005`] Judge each pair:
    - [`ORB-0006`] Both well disposed: good in that year.
    - [`ORB-0007`] Both badly disposed: the contrary.
    - [`ORB-0008`] One well and one badly: mediocre, unless the Moon or the Lords of the triplicities or bounds work against it.

#### 2.20.10.2. The Leftover Hours (Years Continue)

1. [`ORB-0009`] The thirteenth hour and its Lord are given to the first house and the Lord of the first hour. They support the Ascendant and its Lord: if the hour Lord, the Ascendant, and its Lord are well disposed, good is increased by one twenty-fourth.
2. [`ORB-0010`] If the Ascendant and its Lord are badly disposed, the thirteenth hour's Lord subtracts from their malice by one fourth (as the source states).
3. [`ORB-0011`] If the Lord of the thirteenth hour is badly disposed, it subtracts one twenty-fourth of the good and increases the evil by the same amount in the first year.
4. [`ORB-0012`] Proceed the same way: the fourteenth hour and its Lord to the second house, and so on in order.
5. [`ORB-0013`] Every Lord of these houses and hours is a Lord of the orb (al-Qabisi), with signification for every year over what it is deputed to, as the salkhuday has. Each disposes the native's significations according to whether it is well or badly disposed, by the above portions.
6. [`ORB-0014`] Al-Qabisi: some astrologers make the Lord of the Ascendant of the root the Lord of the orb in the first year and, in the second year, the planet that succeeds him (as with the hour Lord). Bonatti says this can be upheld appropriately, as co-helpers and not Lords of the orb simply.

#### 2.20.10.3. Uncertainties and Limitations for Lord of the Orb (Planetary Hours and Houses by Year)

- [`ORB-0015`] [Discrepancy] The support portion for the thirteenth hour is stated as one twenty-fourth for the good and one fourth for the subtraction from malice in the same passage; the source does not reconcile the two fractions.
- [`ORB-0016`] [Uncertainty] The source does not define the ordering of planetary hours beyond "the Lord of the hour"; use the project's planetary-hour convention and state it.

### 2.20.11. Direction of a Significator (al-Qabisi's Method)

#### 2.20.11.1. Purpose of Direction of a Significator (al-Qabisi's Method)

[`DIRQAB-0001`] Compute the arc of direction (one year per degree) between a significator and a target place, with more exactness than the simpler direction in section 2.6.11. Bonatti recites al-Qabisi briefly and refers the reader to al-Qabisi for the full account.

#### 2.20.11.2. Units

- [`DIRQAB-0002`] One year is taken for each degree of the direction. Those degrees are degrees of the equatorial day (right ascension).
- [`DIRQAB-0003`] The degrees directed, and the place directed to, are taken in the oblique circle (oblique ascensions of the region), except where the procedure states the right circle.

#### 2.20.11.3. Procedure by Position of the Significator

1. [`DIRQAB-0004`] Significator in the Ascendant: subtract the oblique ascensions (of the region) of the degree where the significator stands from the oblique ascensions of the degree to which you direct it. The remainder is the degrees of direction.
2. [`DIRQAB-0005`] Significator in the degree opposite the Ascendant: subtract the oblique ascensions of the opposite degree (where the significator stands) from the oblique ascensions of the opposite degree of the target, in that region. (The setting of a sign agrees with the rising of its opposite sign.)
3. [`DIRQAB-0006`] Significator in the tenth or fourth: subtract the right ascensions of the significator's degree from the right ascensions of the target degree. The remainder is the degrees of direction.
4. [`DIRQAB-0007`] Significator not in an angle: find which of the tenth or fourth it is nearer, and compute the "hours of the length from the angle":
    - [`DIRQAB-0008`] Between the Ascendant and the tenth: subtract the right ascensions of the tenth house degree from the right ascensions of the significator (right circle).
    - [`DIRQAB-0009`] Between the seventh and the tenth: subtract the right ascensions of the significator from those of the tenth.
    - [`DIRQAB-0010`] Divide the remainder by the parts of the hours of that day for the significator's degree. The quotient is the "hours of the length from the angle."
    - [`DIRQAB-0011`] Between the Ascendant and the fourth: subtract the right ascensions of the significator from those of the fourth house degree. Between the fourth and the seventh: subtract the right ascensions of the fourth house degree from those of the significator. Divide the remainder by the parts of the hours of the night for the significator's degree.
    - [`DIRQAB-0012`] This applies when the significators are in one quarter of the circle.
5. [`DIRQAB-0013`] Significator in the middle of the eastern half (the circle from the tenth to the fourth, in the signs that follow the Ascendant):
    1. [`DIRQAB-0014`] Subtract the right ascensions of the significator's degree from the right ascensions of the target degree. The result is the "significator of the right circle." Save it.
    2. [`DIRQAB-0015`] Subtract the oblique ascensions (of the region) of the significator's degree from the oblique ascensions of the target degree. The result is the "significator of the region."
    3. [`DIRQAB-0016`] Take the difference between the two. Take one sixth of it, multiplied by the "hours of the length from the angle" (one sixth of the difference for each hour of length). The result is the "equation."
    4. [`DIRQAB-0017`] If the "significator of the right circle" is less than the "significator of the region," add the equation to the "significator of the right circle." If it is greater, subtract the equation. The result is the degrees of direction.
6. [`DIRQAB-0018`] Significator in the middle of the western half: the source defers to al-Qabisi's full method.

#### 2.20.11.4. Uncertainties and Limitations for Direction of a Significator (al-Qabisi's Method)

- [`DIRQAB-0019`] [Blocked Step] The western-half procedure is not stated in this source. A project source for al-Qabisi's Introduction (Book 4) must supply it.
- [`DIRQAB-0020`] [Assumption] "Ascensions of the right circle" are right ascensions of the ecliptic degrees; "ascensions of the region" are oblique ascensions at the explicitly supplied birth latitude. Compute them from Swiss Ephemeris astronomical inputs with the required spherical formulas and state the method and precision. If the birth latitude is absent for a non-Natus chart, mark this calculation [Blocked Step].
- [`DIRQAB-0021`] [Assumption] The "parts of the hours" are the seasonal hour length in equatorial degrees for the day or night arc of the significator's degree.
- [`DIRQAB-0022`] The source's editor notes that much of this chapter quotes al-Qabisi almost verbatim and that Bonatti rushes the arithmetic.

## 2.21. Synthesis and Output Template

### 2.21.1. Scope, Required Inputs, Outputs, and Blocked Dependencies
- Objective: convert individual rules into a testimony network rather than a list of placements.
- Requires: principal significators first, then corroboration, counter-testimony, timing activation, status labels, and blocked dependencies.
- Output: technical judgment first, concrete manifestations second, with Weight and Relation where predictive.

### 2.21.2. Synthesis Method

#### 2.21.2.1. Execution Steps for Synthesis Method

1. [`SYNTH-0001`] State sect, the luminaries' condition, the Ascendant and its Lord, the Midheaven and its Lord, and the principal significators.
2. [`SYNTH-0002`] For each topic asked, give the holistic technical judgment first, then concrete manifestations that the testimony supports.
3. [`SYNTH-0003`] State corroborating and contradicting testimony and its weight.
4. [`SYNTH-0004`] For timing statements, combine the period rulers (firdaria, profection, bound direction, directions, Lord of the orb) and state where they converge. A single isolated indicator is not enough for a substantive prediction if other indicators exist.
5. [`SYNTH-0005`] Classify each testimony as confirming, contradicting, or uncertain, with Weight and Relation for each prediction.
6. [`SYNTH-0006`] List every source conflict and every blocked step that touches the judgment.

### 2.21.3. Output Template

#### 2.21.3.1. Sections of a Delineation

1. [`SYNTH-0007`] Holistic judgment (lead paragraph): the integrated conclusion for the question.
2. [`SYNTH-0008`] Chart facts: inputs, conventions, and computed values used (Swiss Ephemeris), with precision.
3. [`SYNTH-0009`] Testimony by topic: each module's tests, results, and labels.
4. [`SYNTH-0010`] Counter-testimony and limits.
5. [`SYNTH-0011`] Timing: the period rulers and directions and their convergence, with Weight and Relation.
6. [`SYNTH-0012`] Conflicts, assumptions, and blocked steps.

- [`SYNTH-0015`] Present source data, new calculations, doctrine, and inference as separate information classes whenever the distinction affects judgment or reproducibility.

## 2.22. Discrepancy and Gap Register

### 2.22.1. Discrepancies Within the Source

- Alkadukhadah selection: proximity by aspect or conjunction (first chapter of the life-span part) versus a fixed order bound, domicile, exaltation, triplicity, face (second chapter). See section 2.6.7.4.
- Benefics and malefics: the Sun, Moon, North Node, and South Node appear in both lists under different conditions; Mars and Saturn joined make a benefic. See section 2.6.9.
- Prevention degree for the hilaj and rectification: the luminary above the earth (Ptolemy) versus the Moon's degree ('Umar). See section 2.6.4.5.
- Sterile signs: the third-house list and the fifth-house list differ. See section 2.12.7.1.
- Substance increases: the fractions (half, one third, one fifth, one seventh, one twelfth) may attach to the significator or to the aspecting planet. See section 2.9.3.3.
- Third house: the number of "ways of effecting" is given as 14 in one place and 16 in the same sentence's parenthetical; the list itself is not in the source.
- Ninth-part support is stated as about one seventh. See section 2.20.9.4.
- Thirteenth-hour support fractions (one twenty-fourth and one fourth). See section 2.20.10.3.
- Saturn's "own domicile" entry names Libra alongside Capricorn and Aquarius (Libra is Saturn's exaltation). See section 2.19.4.1.
- The profection example's Mercury, Venus, and tenth-house degrees. See section 2.20.6.5.
- Twelfth-part method: the source gives two methods. See section 2.20.8.2.

### 2.22.2. Uncertainties and Gaps

- The treatise says Jupiter's firdariah length is missing from the text; 12 years is an inference from the stated total of 75. See section 2.20.2.2.
- The nocturnal firdaria sequence is not listed. See section 2.20.2.3.
- The Sun in Cancer has no entry in the planet-in-domicile readings. See section 2.19.4.4.
- The "three inferior planets" are not named in the soul chapter. See section 2.8.4.3.
- The gestation steps are ambiguous in the below-the-earth case. See section 2.6.5.4.
- The direction units within a revolution year conflict with the project's exclusion of secondary progressions. See section 2.20.7.3.
- The "significator of the nativity" in the planet-in-domicile readings is not defined. See section 2.19.3.2.
- The source has no separate chapter 12 among the twelfth-house technique chapters: the material on the ninth-parts follows the twelfth-parts inside one chapter, and the chapter numbering skips from 11 to 13. [Verification Limitation]

### 2.22.3. Blocked Steps

- Planetary year tables (section 2.3.3.).
- Lot formulas other than the Part of the Mother (section 2.3.2.1.).
- The list of "ways of effecting and detriment" (section 2.10.4.).
- Al-Qabisi's western-half direction (section 2.20.11.4.).
- The Ptolemaic mean-course method for eminence (section 2.20.3.4.).
- Mundane profection techniques from al-Qabisi's Introduction (section 2.20.6.6.).

## 2.23. Runtime Retrieval Indexes

### 2.23.1. Topic Index

Use these aliases as direct routing terms. Retrieve the named module first, then follow its explicit dependencies. Each record below lists the query aliases, the primary route, and the common supporting routes for one topic.

- Query aliases: life, vitality, longevity, life span, Hilaj, Hyleg, alcochoden, al-kadukhadah. Primary route: Sections 2.6.6-2.6.9. Common supporting routes: 2.6.4-2.6.5, 2.6.10-2.6.11, 2.20.7, 2.20.11.
- Query aliases: appearance, body, physique, complexion, form. Primary route: Section 2.7. Common supporting routes: 2.6.4, 2.8, 2.21.
- Query aliases: soul, character, manners, intellect, faculties. Primary route: Section 2.8. Common supporting routes: 2.7, 2.21.
- Query aliases: wealth, money, substance, prosperity, possessions, resources. Primary route: Section 2.9. Common supporting routes: 2.20.6-2.20.11, 2.21.
- Query aliases: siblings, brothers, sisters. Primary route: Section 2.10. Common supporting routes: 2.20, 2.21.
- Query aliases: father, mother, parents. Primary route: Section 2.11; mother also 2.17.4. Common supporting routes: 2.20, 2.21.
- Query aliases: children, fertility, sterility, offspring. Primary route: Section 2.12. Common supporting routes: 2.20, 2.21.
- Query aliases: servants, domestics, employees, small animals. Primary route: Sections 2.13.2-2.13.3. Common supporting routes: 2.21.
- Query aliases: illness, infirmity, disease, mutilation, eyes, health. Primary route: Sections 2.13.4-2.13.5. Common supporting routes: 2.6.6-2.6.9, 2.20, 2.21.
- Query aliases: marriage, spouse, wife, husband, partnership. Primary route: Sections 2.14.2-2.14.3. Common supporting routes: 2.20, 2.21.
- Query aliases: open enemies, opponents. Primary route: Section 2.14.4. Common supporting routes: 2.19.2, 2.21.
- Query aliases: death, manner of death, violent death. Primary route: Section 2.15. Common supporting routes: 2.6.6-2.6.9, 2.20.7, 2.20.11, 2.21.
- Query aliases: religion, faith, knowledge. Primary route: Section 2.16.2. Common supporting routes: 2.20, 2.21.
- Query aliases: travel, journeys, pilgrimage. Primary route: Sections 2.16.3-2.16.4. Common supporting routes: 2.20, 2.21.
- Query aliases: profession, work, vocation, occupation, career. Primary route: Section 2.17.2. Common supporting routes: 2.17.3, 2.20, 2.21.
- Query aliases: rank, authority, kingdom, honours, force. Primary route: Section 2.17.3. Common supporting routes: 2.17.2, 2.20, 2.21.
- Query aliases: friends, allies, hope, good fortune. Primary route: Section 2.18. Common supporting routes: 2.20, 2.21.
- Query aliases: hidden enemies, secret enemies, jealousy. Primary route: Section 2.19.2. Common supporting routes: 2.14.4, 2.21.
- Query aliases: general house judgment, planet in domicile. Primary route: Sections 2.19.3-2.19.4. Common supporting routes: relevant topical module, 2.21.
- Query aliases: Firdaria. Primary route: Section 2.20.2. Common supporting routes: natal topic module, 2.21.
- Query aliases: eminence. Primary route: Section 2.20.3. Common supporting routes: 2.17.3, 2.21.
- Query aliases: opening of the gates. Primary route: Section 2.20.4. Common supporting routes: 2.21.
- Query aliases: twelve hours, combust hours. Primary route: Section 2.20.5. Common supporting routes: 2.21.
- Query aliases: profections. Primary route: Section 2.20.6. Common supporting routes: natal topic module, 2.21.
- Query aliases: directions, primary-style direction procedures. Primary route: Sections 2.6.10-2.6.11, 2.20.7, 2.20.11. Common supporting routes: natal topic module, 2.21.
- Query aliases: twelfth-parts, dodecatemoria. Primary route: Section 2.20.8. Common supporting routes: relevant natal topic.
- Query aliases: ninth-parts, novenaria. Primary route: Section 2.20.9. Common supporting routes: relevant natal topic.
- Query aliases: Lord of the Orb. Primary route: Section 2.20.10. Common supporting routes: natal topic module, 2.21.

### 2.23.2. House Index

Each record below lists one house, its primary operational route, and its principal topics.

- House: 1. Primary operational route: Sections 2.6-2.8. Principal topics: life, body, soul, Ascendant and its ruler.
- House: 2. Primary operational route: Section 2.9. Principal topics: substance, prosperity, acquisition.
- House: 3. Primary operational route: Section 2.10. Principal topics: siblings.
- House: 4. Primary operational route: Section 2.11. Principal topics: parents, especially father in the source's procedures.
- House: 5. Primary operational route: Section 2.12. Principal topics: children.
- House: 6. Primary operational route: Section 2.13. Principal topics: servants, small animals, infirmities.
- House: 7. Primary operational route: Section 2.14. Principal topics: marriage, partners, open enemies.
- House: 8. Primary operational route: Section 2.15. Principal topics: death.
- House: 9. Primary operational route: Section 2.16. Principal topics: religion, knowledge, journeys.
- House: 10. Primary operational route: Section 2.17. Principal topics: profession, force/rank, mother.
- House: 11. Primary operational route: Section 2.18. Principal topics: friends, good fortune, hope.
- House: 12. Primary operational route: Section 2.19. Principal topics: hidden enemies and general house-wide judgments.

### 2.23.3. Planet Reverse Index

#### 2.23.3.1. Sun

- Sections with operative mentions: 2.6.4.3, 2.6.6.2, 2.6.6.5, 2.6.7.2, 2.6.7.3, 2.6.7.4, 2.6.8.2, 2.6.9.1, 2.6.9.2, 2.6.10.3, 2.7.3, 2.7.3.3, 2.7.3.4, 2.7.4.1, 2.7.4.2, 2.7.4.3, 2.7.4.5, 2.7.4.6, 2.7.4.7, 2.7.5.1, 2.8.2.1, 2.8.3, 2.8.4.1, 2.8.4.4, 2.8.7.2, 2.8.8.1, 2.8.8.2, 2.9.2.2 ....
- Fast rule-ID hits: `RECT-0013`, `RECT-0021`, `LIFE-0011`, `LIFE-0042`, `HILAJ-0006`, `HILAJ-0007`, `HILAJ-0008`, `HILAJ-0009`, `HILAJ-0010`, `HILAJ-0015`, `HILAJ-0016`, `HILAJ-0017`, `HILAJ-0022`, `HILAJ-0038`, `HILAJ-0039`, `HILAJ-0042`, `HILAJ-0044`, `KILL-0003`, `KILL-0004`, `KILL-0005`, `VALENCE-0002`, `VALENCE-0007`, `VALENCE-0012`, `DIRBOUND-0014`, `BODY-0007`, `BODY-0015`, `BODY-0018`, `BODY-0020`, `BODY-0032`, `BODY-0039`, `BODY-0044`, `BODY-0061`, `BODY-0066`, `BODY-0067`, `BODY-0071`, `BODY-0074`, `SOUL-0002`, `SOUL-0010`, `SOUL-0011`, `SOUL-0012`, `SOUL-0013`, `SOUL-0021` ... (206 rule hits).

#### 2.23.3.2. Moon

- Sections with operative mentions: 2.6.4.1, 2.6.4.4, 2.6.4.5, 2.6.5.3, 2.6.6.2, 2.6.6.4, 2.6.6.5, 2.6.6.6, 2.6.7.2, 2.6.7.3, 2.6.7.4, 2.6.7.6, 2.6.8.2, 2.6.9.1, 2.6.9.2, 2.6.10.3, 2.7.3.4, 2.7.4.1, 2.7.4.2, 2.7.4.3, 2.7.4.4, 2.7.4.5, 2.7.4.6, 2.7.5.2, 2.7.6, 2.7.7.1, 2.8.2.1, 2.8.4.1 ....
- Fast rule-ID hits: `RECT-0003`, `RECT-0032`, `RECT-0034`, `GEST-0005`, `GEST-0007`, `GEST-0008`, `GEST-0009`, `GEST-0010`, `GEST-0011`, `GEST-0012`, `GEST-0013`, `GEST-0014`, `LIFE-0011`, `LIFE-0022`, `LIFE-0039`, `LIFE-0043`, `LIFE-0048`, `HILAJ-0010`, `HILAJ-0011`, `HILAJ-0013`, `HILAJ-0017`, `HILAJ-0018`, `HILAJ-0019`, `HILAJ-0022`, `HILAJ-0044`, `HILAJ-0063`, `KILL-0004`, `KILL-0005`, `KILL-0011`, `VALENCE-0003`, `VALENCE-0007`, `VALENCE-0012`, `DIRBOUND-0014`, `BODY-0020`, `BODY-0035`, `BODY-0037`, `BODY-0042`, `BODY-0047`, `BODY-0052`, `BODY-0057`, `BODY-0062`, `BODY-0078` ... (253 rule hits).

#### 2.23.3.3. Mercury

- Sections with operative mentions: 2.6.6.4, 2.6.7.6, 2.6.8.2, 2.6.9.1, 2.6.9.2, 2.7.4.1, 2.7.4.2, 2.7.4.3, 2.7.4.4, 2.7.4.5, 2.7.4.7, 2.8.2.1, 2.8.4.1, 2.8.4.4, 2.8.6.1, 2.8.6.2, 2.8.7, 2.8.7.2, 2.8.7.4, 2.8.7.6, 2.8.7.8, 2.8.8.2, 2.9.4.1, 2.9.4.2, 2.9.5, 2.12.2, 2.12.3.1, 2.12.4 ....
- Fast rule-ID hits: `LIFE-0023`, `HILAJ-0061`, `KILL-0009`, `VALENCE-0002`, `VALENCE-0008`, `BODY-0034`, `BODY-0041`, `BODY-0046`, `BODY-0051`, `BODY-0056`, `BODY-0073`, `SOUL-0001`, `SOUL-0004`, `SOUL-0014`, `SOUL-0021`, `SOUL-0026`, `SOUL-0028`, `SOUL-0030`, `SOUL-0034`, `SOUL-0041`, `SOUL-0046`, `SOUL-0050`, `SOUL-0052`, `SOUL-0053`, `SOUL-0054`, `SOUL-0055`, `SOUL-0056`, `SOUL-0068`, `SUB-0058`, `SUB-0067`, `SUB-0076`, `CHILD-0002`, `CHILD-0011`, `CHILD-0021`, `CHILD-0034`, `CHILD-0035`, `CHILD-0038`, `SERVANT-0001`, `SERVANT-0004`, `SERVANT-0006`, `SERVANT-0007`, `SERVANT-0010` ... (122 rule hits).

#### 2.23.3.4. Venus

- Sections with operative mentions: 2.6.6.2, 2.6.6.5, 2.6.9.1, 2.6.9.2, 2.7.4.1, 2.7.4.2, 2.7.4.3, 2.7.4.4, 2.7.4.6, 2.7.4.7, 2.8.4.1, 2.8.4.4, 2.8.7.2, 2.8.7.4, 2.8.7.6, 2.8.7.8, 2.9.3, 2.9.4.1, 2.9.4.2, 2.9.5, 2.9.6.4, 2.9.6.5, 2.10.3, 2.10.5, 2.10.7, 2.11.2, 2.11.6, 2.11.7 ....
- Fast rule-ID hits: `LIFE-0011`, `LIFE-0041`, `VALENCE-0005`, `VALENCE-0007`, `VALENCE-0011`, `BODY-0033`, `BODY-0040`, `BODY-0045`, `BODY-0050`, `BODY-0067`, `BODY-0072`, `SOUL-0014`, `SOUL-0021`, `SOUL-0040`, `SOUL-0045`, `SOUL-0049`, `SOUL-0052`, `SOUL-0053`, `SUB-0012`, `SUB-0057`, `SUB-0066`, `SUB-0075`, `SUB-0096`, `SUB-0101`, `SIB-0008`, `SIB-0023`, `SIB-0024`, `SIB-0025`, `SIB-0034`, `PARENT-0002`, `PARENT-0003`, `PARENT-0021`, `PARENT-0028`, `PARENT-0034`, `PARENT-0040`, `PARENT-0042`, `PARENT-0048`, `PARENT-0053`, `PARENT-0054`, `PARENT-0055`, `PARENT-0056`, `CHILD-0002` ... (151 rule hits).

#### 2.23.3.5. Mars

- Sections with operative mentions: 2.6.6.6, 2.6.7.6, 2.6.8.1, 2.6.8.2, 2.6.9.1, 2.6.9.2, 2.7.4.1, 2.7.4.2, 2.7.4.3, 2.7.4.4, 2.7.4.5, 2.7.4.6, 2.7.4.7, 2.8.7.2, 2.8.7.4, 2.8.8.2, 2.9.4.1, 2.9.4.2, 2.9.5, 2.9.6.4, 2.10.2, 2.10.3, 2.10.4, 2.10.7, 2.11.6, 2.11.7, 2.11.8, 2.12.2 ....
- Fast rule-ID hits: `LIFE-0047`, `HILAJ-0060`, `KILL-0001`, `KILL-0002`, `VALENCE-0001`, `VALENCE-0002`, `VALENCE-0009`, `VALENCE-0011`, `BODY-0031`, `BODY-0038`, `BODY-0046`, `BODY-0055`, `BODY-0060`, `BODY-0065`, `BODY-0070`, `SOUL-0039`, `SOUL-0044`, `SOUL-0066`, `SUB-0055`, `SUB-0064`, `SUB-0073`, `SUB-0096`, `SIB-0003`, `SIB-0009`, `SIB-0014`, `SIB-0016`, `SIB-0017`, `SIB-0018`, `SIB-0020`, `SIB-0035`, `PARENT-0022`, `PARENT-0025`, `PARENT-0026`, `PARENT-0028`, `PARENT-0029`, `PARENT-0032`, `PARENT-0048`, `CHILD-0003`, `CHILD-0008`, `CHILD-0013`, `CHILD-0021`, `ANIMAL-0001` ... (160 rule hits).

#### 2.23.3.6. Jupiter

- Sections with operative mentions: 2.6.6.2, 2.6.6.5, 2.6.9.2, 2.7.3.5, 2.7.4.1, 2.7.4.2, 2.7.4.3, 2.7.4.4, 2.7.4.5, 2.7.4.6, 2.7.4.7, 2.8.7.2, 2.8.8.2, 2.9.2.2, 2.9.3, 2.9.3.1, 2.9.4.1, 2.9.4.2, 2.9.5, 2.9.6.4, 2.9.6.5, 2.9.7.5, 2.10.3, 2.11.6, 2.11.7, 2.11.8, 2.12.2, 2.12.3.1 ....
- Fast rule-ID hits: `LIFE-0011`, `LIFE-0041`, `VALENCE-0007`, `VALENCE-0011`, `BODY-0022`, `BODY-0030`, `BODY-0039`, `BODY-0049`, `BODY-0054`, `BODY-0059`, `BODY-0064`, `BODY-0069`, `SOUL-0038`, `SOUL-0065`, `SUB-0004`, `SUB-0012`, `SUB-0013`, `SUB-0014`, `SUB-0024`, `SUB-0028`, `SUB-0054`, `SUB-0060`, `SUB-0063`, `SUB-0072`, `SUB-0096`, `SUB-0101`, `SUB-0124`, `SUB-0131`, `SIB-0008`, `PARENT-0021`, `PARENT-0028`, `PARENT-0042`, `CHILD-0002`, `CHILD-0005`, `CHILD-0010`, `CHILD-0016`, `CHILD-0021`, `CHILD-0031`, `CHILD-0033`, `CHILD-0034`, `CHILD-0035`, `CHILD-0039` ... (115 rule hits).

#### 2.23.3.7. Saturn

- Sections with operative mentions: 2.6.6.6, 2.6.8.1, 2.6.8.2, 2.6.9.1, 2.6.9.2, 2.7.2.1, 2.7.4.1, 2.7.4.2, 2.7.4.3, 2.7.4.4, 2.7.4.5, 2.7.4.6, 2.7.4.7, 2.7.5.1, 2.8.7.3, 2.8.8.2, 2.9.4.1, 2.9.4.2, 2.9.5, 2.9.6.4, 2.10.3, 2.10.4, 2.10.6, 2.10.7, 2.11.2, 2.11.3, 2.11.4, 2.11.5 ....
- Fast rule-ID hits: `LIFE-0047`, `KILL-0001`, `KILL-0002`, `VALENCE-0001`, `VALENCE-0002`, `VALENCE-0009`, `VALENCE-0011`, `BODY-0002`, `BODY-0033`, `BODY-0036`, `BODY-0037`, `BODY-0043`, `BODY-0048`, `BODY-0053`, `BODY-0058`, `BODY-0063`, `BODY-0068`, `BODY-0074`, `SOUL-0043`, `SOUL-0064`, `SUB-0053`, `SUB-0060`, `SUB-0062`, `SUB-0071`, `SUB-0096`, `SIB-0008`, `SIB-0009`, `SIB-0016`, `SIB-0028`, `SIB-0034`, `PARENT-0003`, `PARENT-0005`, `PARENT-0006`, `PARENT-0007`, `PARENT-0013`, `PARENT-0014`, `PARENT-0018`, `PARENT-0019`, `PARENT-0021`, `PARENT-0022`, `PARENT-0023`, `PARENT-0024` ... (157 rule hits).

#### 2.23.3.8. North Node

- Sections with operative mentions: 2.6.7.4, 2.6.7.6, 2.6.8.1, 2.6.8.2, 2.6.9.1, 2.6.9.2, 2.6.11.2, 2.7.3.1, 2.7.3.3, 2.7.3.4, 2.7.3.5, 2.7.3.6, 2.7.4.1, 2.7.4.2, 2.7.4.3, 2.7.4.4, 2.7.4.5, 2.7.4.6, 2.7.6.2, 2.7.6.3, 2.7.6.4, 2.9.3, 2.10.7, 2.11.3, 2.13.4.7, 2.13.4.8, 2.15.6.3, 2.15.6.5 ....
- Fast rule-ID hits: `HILAJ-0040`, `HILAJ-0063`, `KILL-0001`, `KILL-0002`, `KILL-0006`, `VALENCE-0004`, `VALENCE-0010`, `VALENCE-0012`, `DIR-0009`, `BODY-0008`, `BODY-0009`, `BODY-0011`, `BODY-0015`, `BODY-0017`, `BODY-0021`, `BODY-0024`, `BODY-0026`, `BODY-0030`, `BODY-0031`, `BODY-0032`, `BODY-0033`, `BODY-0034`, `BODY-0041`, `BODY-0043`, `BODY-0044`, `BODY-0045`, `BODY-0048`, `BODY-0050`, `BODY-0055`, `BODY-0056`, `BODY-0063`, `BODY-0067`, `BODY-0090`, `BODY-0091`, `BODY-0092`, `SUB-0024`, `SIB-0040`, `PARENT-0008`, `HEALTH-0031`, `HEALTH-0044`, `HEALTH-0046`, `DEATH-0045` ... (51 rule hits).

#### 2.23.3.9. South Node

- Sections with operative mentions: 2.6.7.6, 2.6.8.1, 2.6.8.2, 2.6.9.1, 2.6.9.2, 2.6.11.2, 2.10.7, 2.13.2.2, 2.13.4.4, 2.13.4.8, 2.15.6.2, 2.20.2.2, 2.20.2.3, 2.20.2.4, 2.20.6.5.
- Fast rule-ID hits: `HILAJ-0063`, `KILL-0001`, `KILL-0002`, `KILL-0006`, `VALENCE-0004`, `VALENCE-0010`, `VALENCE-0012`, `DIR-0009`, `SIB-0040`, `SERVANT-0014`, `HEALTH-0018`, `HEALTH-0039`, `HEALTH-0044`, `DEATH-0040`, `DEATH-0042`, `FIRD-0011`, `FIRD-0013`, `FIRD-0018`, `PROFECT-0026` (19 rule hits).

### 2.23.4. Condition Index

Use this index when the query begins from a condition rather than a topic. The rule IDs are direct retrieval anchors.

- **combustion / combust / under beams:** `LIFE-0049`, `HILAJ-0038`, `HILAJ-0049`, `VALENCE-0002`, `BODY-0005`, `BODY-0076`, `SOUL-0021`, `SOUL-0062`, `SUB-0007`, `SUB-0071`, `SUB-0128`, `SIB-0016`, `SIB-0017`, `SIB-0018`, `CHILD-0016`, `CHILD-0033`, `CHILD-0035`, `SERVANT-0010`, `HEALTH-0015`, `MAR-0014`, `MAR-0027`, `MAR-0036`, `MAR-0043`, `MAR-0045`, `MAR-0046`, `MAR-0059`, `MAR-0073`, `ENEMYOPEN-0020`, `DEATH-0007`, `RELIG-0012`, `RELIG-0039`, `RELIG-0040`, `RELIG-0043`, `MOTHER-0015`, `ENEMYHID-0012`, `HOURS-0005`, `HOURS-0006` (37 rule hits)
- **retrograde / station / motion:** `GEST-0012`, `LIFE-0049`, `HILAJ-0042`, `HILAJ-0048`, `BODY-0005`, `BODY-0075`, `BODY-0077`, `SOUL-0012`, `SOUL-0013`, `SOUL-0014`, `SOUL-0015`, `SOUL-0018`, `SOUL-0019`, `SOUL-0020`, `SOUL-0021`, `SUB-0007`, `SUB-0071`, `CHILD-0035`, `SERVANT-0010`, `SERVANT-0012`, `ANIMAL-0001`, `HEALTH-0043`, `MAR-0014`, `MAR-0036`, `MAR-0043`, `MAR-0045`, `DEATH-0007`, `RELIG-0012`, `RELIG-0039`, `RELIG-0040`, `RELIG-0043`, `MOTHER-0011`, `ENEMYHID-0012`, `SYNTH-0002` (34 rule hits)
- **oriental / occidental:** `RECT-0021`, `HILAJ-0037`, `HILAJ-0038`, `HILAJ-0042`, `HILAJ-0045`, `HILAJ-0046`, `BODY-0007`, `BODY-0008`, `BODY-0009`, `BODY-0012`, `BODY-0013`, `BODY-0015`, `BODY-0016`, `BODY-0019`, `BODY-0021`, `BODY-0022`, `BODY-0025`, `BODY-0026`, `BODY-0027`, `BODY-0028`, `BODY-0030`, `BODY-0038`, `BODY-0062`, `BODY-0063`, `BODY-0064`, `BODY-0065`, `BODY-0066`, `BODY-0067`, `BODY-0074`, `BODY-0085`, `SOUL-0010`, `SOUL-0011`, `SOUL-0012`, `SOUL-0016`, `SOUL-0017`, `SOUL-0046`, `SOUL-0064`, `SUB-0084`, `SUB-0089`, `SUB-0115`, `SUB-0156`, `SIB-0014`, `PARENT-0013`, `PARENT-0022`, `CHILD-0015`, `CHILD-0038`, `CHILD-0039`, `CHILD-0040`, `CHILD-0042`, `CHILD-0043` ... (85 rule hits)
- **angularity:** `MASTER-0044`, `MASTER-0046`, `MASTER-0048`, `RECT-0021`, `RECT-0024`, `RECT-0028`, `RECT-0029`, `LIFE-0009`, `LIFE-0017`, `LIFE-0020`, `LIFE-0021`, `LIFE-0022`, `LIFE-0026`, `LIFE-0028`, `LIFE-0029`, `LIFE-0030`, `LIFE-0032`, `LIFE-0033`, `LIFE-0034`, `LIFE-0036`, `LIFE-0037`, `LIFE-0038`, `LIFE-0040`, `LIFE-0046`, `LIFE-0047`, `LIFE-0049`, `LIFE-0050`, `HILAJ-0010`, `HILAJ-0018`, `HILAJ-0020`, `HILAJ-0021`, `HILAJ-0022`, `HILAJ-0034`, `HILAJ-0035`, `HILAJ-0045`, `HILAJ-0046`, `HILAJ-0047`, `HILAJ-0048`, `HILAJ-0050`, `DIR-0006`, `SOUL-0009`, `SOUL-0010`, `SOUL-0011`, `SOUL-0022`, `SOUL-0046`, `SOUL-0058`, `SUB-0006`, `SUB-0016`, `SUB-0030`, `SUB-0062` ... (154 rule hits)
- **reception:** `LIFE-0048`, `HILAJ-0055`, `HILAJ-0077`, `KILL-0009`, `VALENCE-0002`, `VALENCE-0008`, `VALENCE-0009`, `DIR-0010`, `BODY-0003`, `SOUL-0032`, `SUB-0006`, `SUB-0031`, `SUB-0032`, `SUB-0087`, `SUB-0106`, `SUB-0124`, `SUB-0125`, `SUB-0133`, `SUB-0144`, `SIB-0027`, `PARENT-0021`, `PARENT-0022`, `PARENT-0027`, `PARENT-0029`, `PARENT-0031`, `CHILD-0008`, `CHILD-0010`, `CHILD-0030`, `ANIMAL-0003`, `HEALTH-0004`, `HEALTH-0022`, `HEALTH-0029`, `MAR-0005`, `MAR-0006`, `MAR-0020`, `MAR-0042`, `MAR-0043`, `MAR-0052`, `RELIG-0010`, `TRAVEL-0002`, `PROF-0011`, `RANK-0002`, `RANK-0004`, `RANK-0016`, `RANK-0017`, `RANK-0021`, `RANK-0023`, `MOTHER-0004`, `FRIEND-0005`, `FRIEND-0027` ... (55 rule hits)
- **application / separation:** `MASTER-0038`, `MASTER-0045`, `ORDER-0006`, `RECT-0025`, `RECT-0033`, `LIFE-0015`, `LIFE-0016`, `LIFE-0039`, `HILAJ-0032`, `HILAJ-0055`, `VALENCE-0012`, `BODY-0006`, `BODY-0029`, `BODY-0037`, `SOUL-0002`, `SOUL-0058`, `SOUL-0063`, `SOUL-0067`, `SOUL-0068`, `SUB-0087`, `SUB-0088`, `SUB-0113`, `SUB-0114`, `SUB-0122`, `SUB-0123`, `SUB-0124`, `SUB-0130`, `SUB-0131`, `SIB-0016`, `SIB-0034`, `SIB-0039`, `SIB-0044`, `SIB-0046`, `PARENT-0013`, `CHILD-0016`, `CHILD-0032`, `SOULIMP-0008`, `MAR-0013`, `MAR-0049`, `MAR-0066`, `MAR-0071`, `PARTNER-0006`, `PARTNER-0008`, `PARTNER-0009`, `PARTNER-0010`, `ENEMYOPEN-0016`, `TRAVEL-0002`, `TRAVEL-0012`, `TRAVEL-0015`, `TRAVEL-0027` ... (71 rule hits)
- **besiegement:** `LIFE-0043`, `HILAJ-0048`, `SOUL-0039`, `SUB-0112`, `SOULIMP-0005`, `ENEMYHID-0012` (6 rule hits)
- **sect / hayz:** `MASTER-0007`, `LIFE-0011`, `LIFE-0020`, `HILAJ-0045`, `BODY-0005`, `SOUL-0002`, `SOUL-0031`, `SUB-0005`, `SUB-0006`, `SUB-0010`, `SUB-0060`, `SUB-0112`, `SUB-0156`, `DEATH-0036`, `DEATH-0045`, `RANK-0007`, `RANK-0011`, `FRIEND-0004`, `HOUSEJUDGE-0008`, `FIRD-0012`, `PROFECT-0042`, `PROFECT-0043`, `SYNTH-0001` (23 rule hits)
- **dignity / peregrine / fall / detriment:** `MASTER-0001`, `MASTER-0028`, `MASTER-0030`, `MASTER-0041`, `MASTER-0044`, `MASTER-0048`, `BEGIN-0001`, `BEGIN-0003`, `BEGIN-0005`, `ORDER-0007`, `ORDER-0009`, `RECT-0004`, `RECT-0013`, `RECT-0015`, `RECT-0016`, `RECT-0017`, `RECT-0018`, `RECT-0020`, `RECT-0022`, `RECT-0023`, `RECT-0032`, `GEST-0001`, `GEST-0002`, `GEST-0005`, `GEST-0008`, `GEST-0009`, `GEST-0012`, `GEST-0013`, `LIFE-0008`, `LIFE-0011`, `LIFE-0014`, `LIFE-0018`, `LIFE-0021`, `LIFE-0023`, `LIFE-0025`, `LIFE-0041`, `LIFE-0042`, `LIFE-0046`, `LIFE-0047`, `LIFE-0049`, `HILAJ-0009`, `HILAJ-0010`, `HILAJ-0015`, `HILAJ-0023`, `HILAJ-0024`, `HILAJ-0026`, `HILAJ-0027`, `HILAJ-0028`, `HILAJ-0029`, `HILAJ-0030` ... (356 rule hits)
- **fixed stars:** `HILAJ-0073`, `KILL-0008`, `SUB-0038`, `CHILD-0008`, `CHILD-0010`, `HEALTH-0039`, `MAR-0070`, `DEATH-0047`, `DEATH-0056` (9 rule hits)
### 2.23.5. Technique Index

[Inference] The section numbers in each record below were recomputed for this merged file from the rule codes printed in the same record, by taking the section of section 2 in which each printed rule code stands. They replace section numbers that the source had inherited from an earlier numbering and that did not match its own headings. Where a record ends with "..." and a hit count larger than the number of printed codes, the source printed only part of the rule codes, so the section list covers only the printed codes. The rule codes themselves are unchanged.

- **Hilaj / Hyleg:** sections 2.5.2.4, 2.6.3.1, 2.6.3.2, 2.6.4.5, 2.6.6.7, 2.6.6.8, 2.6.7.1, 2.6.7.2, 2.6.7.3, 2.6.7.4, 2.6.7.7, 2.6.8.2, 2.6.11.1, 2.6.11.2, 2.11.4; rule anchors `MASTER-0012`, `ORDER-0003`, `ORDER-0009`, `RECT-0034`, `LIFE-0049`, `LIFE-0054`, `HILAJ-0001`, `HILAJ-0009`, `HILAJ-0011`, `HILAJ-0012`, `HILAJ-0014`, `HILAJ-0015`, `HILAJ-0016`, `HILAJ-0017`, `HILAJ-0019`, `HILAJ-0020`, `HILAJ-0021`, `HILAJ-0022`, `HILAJ-0023`, `HILAJ-0024`, `HILAJ-0025`, `HILAJ-0040`, `HILAJ-0042`, `HILAJ-0044`, `HILAJ-0066`, `HILAJ-0068`, `HILAJ-0069`, `HILAJ-0072`, `HILAJ-0077`, `KILL-0003`, `KILL-0004`, `KILL-0005`, `KILL-0006`, `KILL-0009`, `KILL-0010`, `KILL-0011`, `DIR-0001`, `DIR-0003`, `DIR-0004`, `DIR-0007`, `DIR-0008`, `DIR-0009`, `DIR-0010`, `PARENT-0010` ... (58 hits)
- **al-kadukhadah / alcochoden:** sections 2.5.2.4, 2.6.3.1, 2.6.3.2, 2.6.6.7, 2.6.6.8, 2.6.7.1, 2.6.7.4, 2.6.7.6, 2.6.7.7, 2.6.8.3, 2.9.7.3, 2.11.4, 2.11.5, 2.20.2.1; rule anchors `MASTER-0012`, `ORDER-0003`, `ORDER-0009`, `LIFE-0049`, `LIFE-0054`, `HILAJ-0002`, `HILAJ-0004`, `HILAJ-0024`, `HILAJ-0042`, `HILAJ-0044`, `HILAJ-0053`, `HILAJ-0063`, `HILAJ-0069`, `HILAJ-0070`, `KILL-0012`, `SUB-0112`, `PARENT-0010`, `PARENT-0017`, `FIRD-0002` (19 hits)
- **al-mubtazz:** sections 2.6.4.1, 2.6.4.3, 2.6.4.5, 2.6.6.2, 2.6.6.4, 2.6.6.6, 2.6.7.4, 2.6.7.5, 2.7.2.1, 2.8.7, 2.9.2.2, 2.9.2.3, 2.9.3, 2.9.4, 2.9.4.1, 2.9.6.1, 2.10.2, 2.10.4, 2.10.6, 2.11.3, 2.11.4, 2.11.5, 2.11.7, 2.12.2, 2.12.3.1, 2.12.3.2, 2.12.4, 2.12.5, 2.13.4.2, 2.13.4.3, 2.13.4.6, 2.13.4.7, 2.13.4.8, 2.13.5.2; rule anchors `RECT-0004`, `RECT-0013`, `RECT-0024`, `RECT-0027`, `RECT-0033`, `LIFE-0014`, `LIFE-0022`, `LIFE-0048`, `HILAJ-0043`, `HILAJ-0045`, `BODY-0001`, `SOUL-0034`, `SUB-0002`, `SUB-0008`, `SUB-0010`, `SUB-0015`, `SUB-0026`, `SUB-0040`, `SUB-0060`, `SUB-0084`, `SIB-0004`, `SIB-0013`, `SIB-0029`, `PARENT-0007`, `PARENT-0011`, `PARENT-0017`, `PARENT-0028`, `PARENT-0029`, `PARENT-0030`, `PARENT-0031`, `CHILD-0004`, `CHILD-0016`, `CHILD-0018`, `CHILD-0025`, `CHILD-0040`, `HEALTH-0003`, `HEALTH-0004`, `HEALTH-0005`, `HEALTH-0006`, `HEALTH-0007`, `HEALTH-0029`, `HEALTH-0030`, `HEALTH-0046`, `SOULIMP-0006` ... (94 hits)
- **almudabit:** sections 2.6.6.5; rule anchors `LIFE-0025`, `LIFE-0026` (2 hits)
- **Firdaria:** sections 2.5.2.7, 2.20.2.1, 2.21.2.1; rule anchors `MASTER-0032`, `FIRD-0001`, `FIRD-0002`, `SYNTH-0004` (4 hits)
- **profections:** sections 2.5.2.7, 2.6.6.6, 2.6.7.7, 2.11.4, 2.12.6, 2.14.2.3, 2.17.2.2, 2.20.6.1, 2.20.6.2, 2.20.6.4, 2.20.6.5, 2.20.6.6, 2.21.2.1; rule anchors `MASTER-0032`, `LIFE-0045`, `LIFE-0047`, `HILAJ-0071`, `PARENT-0012`, `CHILD-0045`, `MAR-0018`, `PROF-0024`, `PROFECT-0001`, `PROFECT-0003`, `PROFECT-0005`, `PROFECT-0006`, `PROFECT-0009`, `PROFECT-0010`, `PROFECT-0016`, `PROFECT-0017`, `PROFECT-0018`, `PROFECT-0019`, `PROFECT-0021`, `PROFECT-0030`, `PROFECT-0039`, `PROFECT-0040`, `PROFECT-0042`, `PROFECT-0043`, `PROFECT-0044`, `SYNTH-0004` (26 hits)
- **directions:** sections 2.5.2.7, 2.6.2.1, 2.6.3.2, 2.6.4.2, 2.6.4.3, 2.6.6.7, 2.6.7.7, 2.6.8.2, 2.6.8.3, 2.6.10.2, 2.6.10.3, 2.6.11.1, 2.6.11.2, 2.6.11.3, 2.11.8, 2.11.9.1, 2.11.9.2, 2.14.2.3, 2.15.3, 2.16.3.2, 2.17.3.6, 2.17.4.2, 2.20.7.1, 2.20.7.2, 2.20.7.3, 2.20.11.1, 2.20.11.2, 2.20.11.3; rule anchors `MASTER-0030`, `MASTER-0031`, `MASTER-0034`, `BEGIN-0005`, `ORDER-0009`, `RECT-0006`, `RECT-0008`, `RECT-0030`, `LIFE-0053`, `HILAJ-0067`, `HILAJ-0073`, `KILL-0011`, `KILL-0012`, `DIRBOUND-0005`, `DIRBOUND-0008`, `DIRBOUND-0014`, `DIR-0003`, `DIR-0004`, `DIR-0006`, `DIR-0008`, `DIR-0009`, `DIR-0010`, `DIR-0012`, `DIR-0013`, `PARENT-0037`, `PARENT-0049`, `PARENT-0053`, `MAR-0018`, `DEATH-0006`, `TRAVEL-0009`, `RANK-0034`, `MOTHER-0006`, `DIR-0015`, `DIR-0016`, `DIR-0017`, `DIR-0021`, `DIR-0024`, `DIR-0029`, `DIRQAB-0001`, `DIRQAB-0002`, `DIRQAB-0003`, `DIRQAB-0004`, `DIRQAB-0005`, `DIRQAB-0006` ... (53 hits)
- **twelfth-parts:** sections 2.5.2.7, 2.20.8.1, 2.20.8.3; rule anchors `MASTER-0032`, `DODEC-0003`, `DODEC-0004`, `DODEC-0006` (4 hits)
- **ninth-parts:** sections 2.5.2.7, 2.20.9.1, 2.20.9.2, 2.20.9.3, 2.20.9.4; rule anchors `MASTER-0032`, `NOV-0003`, `NOV-0004`, `NOV-0009`, `NOV-0010`, `NOV-0011`, `NOV-0013` (7 hits)
- **Lord of the Orb:** sections 2.5.2.7, 2.20.10.2, 2.21.2.1; rule anchors `MASTER-0032`, `ORB-0013`, `ORB-0014`, `SYNTH-0004` (4 hits)
- **Lots / Parts:** sections 2.5.2.2, 2.6.5.3, 2.6.6.2, 2.6.6.5, 2.6.6.6, 2.6.7.2, 2.6.7.3, 2.6.7.4, 2.6.10.3, 2.9.2.1, 2.9.2.2, 2.9.3, 2.9.3.1, 2.9.3.2, 2.9.3.3, 2.9.4.1, 2.9.4.2, 2.9.5, 2.9.6.3, 2.9.6.4, 2.9.6.5, 2.9.7.3, 2.9.7.4, 2.9.7.5, 2.9.7.8, 2.10.2, 2.10.4; rule anchors `MASTER-0009`, `GEST-0007`, `GEST-0008`, `LIFE-0012`, `LIFE-0042`, `LIFE-0046`, `HILAJ-0011`, `HILAJ-0012`, `HILAJ-0019`, `HILAJ-0020`, `HILAJ-0021`, `HILAJ-0022`, `HILAJ-0043`, `DIRBOUND-0014`, `SUB-0001`, `SUB-0002`, `SUB-0009`, `SUB-0010`, `SUB-0011`, `SUB-0015`, `SUB-0022`, `SUB-0023`, `SUB-0028`, `SUB-0029`, `SUB-0030`, `SUB-0060`, `SUB-0061`, `SUB-0070`, `SUB-0094`, `SUB-0095`, `SUB-0097`, `SUB-0101`, `SUB-0102`, `SUB-0110`, `SUB-0112`, `SUB-0118`, `SUB-0125`, `SUB-0127`, `SUB-0128`, `SUB-0129`, `SUB-0131`, `SUB-0157`, `SIB-0002`, `SIB-0019` ... (125 hits)
- **rectification:** sections 2.6.2.1, 2.6.3.2, 2.6.4.2, 2.6.4.3, 2.20.10.1; rule anchors `BEGIN-0002`, `BEGIN-0004`, `ORDER-0009`, `RECT-0005`, `RECT-0029`, `ORB-0001` (6 hits)
- **revolutions:** sections 2.6.7.6, 2.6.7.7, 2.6.8.2, 2.11.3, 2.11.4, 2.12.6, 2.14.2.3, 2.20.6.1, 2.20.6.2, 2.20.6.4, 2.20.7.3; rule anchors `HILAJ-0065`, `HILAJ-0071`, `KILL-0005`, `KILL-0006`, `PARENT-0009`, `PARENT-0012`, `CHILD-0045`, `MAR-0018`, `PROFECT-0002`, `PROFECT-0003`, `PROFECT-0008`, `PROFECT-0016`, `PROFECT-0017`, `PROFECT-0018`, `PROFECT-0019`, `PROFECT-0020`, `DIR-0025`, `DIR-0027`, `DIR-0029` (19 hits)
- **planetary hours:** sections 2.20.10.1, 2.20.10.3; rule anchors `ORB-0001`, `ORB-0002`, `ORB-0016` (3 hits)

## 2.24. Fast Execution Recipes

### 2.24.1. Atomic factual lookup

1. Identify the topic or technique in section 2.23.
2. Retrieve the smallest subsection containing the requested rule.
3. Retrieve the required primitive or input definition from sections 2.2-2.4 only if needed.
4. Apply the rule exactly; do not broaden into a whole-chart judgment unless asked.

### 2.24.2. Topical natal delineation

1. Establish birth-time usability and sect through sections 2.3 and 2.5.3.
2. Retrieve the topic module.
3. Identify its principal significators and selection hierarchy.
4. Evaluate `PLANET_CONDITION` only to the extent required by the module.
5. Apply every directly relevant rule, preserving variants and exceptions.
6. Record each result in the testimony ledger: Rule ID, inputs, result, Relation, Weight, and status label.
7. Synthesize through section 2.21, explicitly preserving material counter-testimony.

### 2.24.3. Predictive delineation

1. Establish natal promise through the topical natal procedure first.
2. Retrieve the requested timing technique in section 2.20.
3. Determine the active ruler, directed point, profected place, or other operative timer.
4. Join that timer back to its natal offices, condition, and topic significators.
5. Apply timing-specific modifiers and exceptions.
6. Prefer repeated activation across applicable traditional timing systems when the wider project provides them; keep non-corpus systems separately attributed.
7. Report timing only to justified precision and include Weight and Relation.

### 2.24.4. Variant-sensitive procedure

1. Search section 2.22 and the local operative module for `[Discrepancy]` or `[Uncertainty]`.
2. Run each materially different source branch separately.
3. State the branch-dependent result separately.
4. Do not merge the branches into a synthetic rule.

### 2.24.5. Blocked procedure

1. Identify the exact missing table, formula, or source step.
2. Mark only the dependent result `[Blocked Step]`.
3. Continue all unaffected rules.
4. Never substitute a convenient external method silently.

# 3. The 146 Considerations of Guido Bonatti

## 3.1. Document Identity and Navigation

Original source anchor: `bonatti_146_considerations`.

### 3.1.1. Document Scope and Provenance

The following block reproduces the source document's root metadata record exactly.

```yaml
document:
  id: bonatti_146_considerations
  title: The 146 Considerations of Guido Bonatti
  scope: Historical traditional-astrology considerations for horary, elections, and nativities, including proem, necessary premises, original citations, and 146 individually indexed considerations.
  version: "27-10-2026 20:13:24 +02:00"
  date: "27-10-2026"
  source_file: Bonatti_146_Considerations.md
  source_type: md
  project_input_file: bonatti_146_considerations-1.md
  source_original_document_title: "1. The 146 Considerations of Guido Bonatti"
  source_language: English
  text_encoding: UTF-8
  line_endings: LF
  heading_structure: One unnumbered level-1 title and unique sequential decimal-numbered levels 2 and 3.
  anchors: Explicit ASCII anchors for generated sections and unchanged original source heading identifiers.
```

This document preserves the project-supplied English text of the 146 considerations, the introductory material, and the original chapter and consideration identifiers. It is arranged for sequential study and independent retrieval of individual considerations. Source statements remain historical astrological doctrine and are not independently validated astronomical, medical, or predictive facts.

### 3.1.3. Semantic Retrieval and Citation Guide

Retrieve a consideration under section 3.3 by its consideration number, the unmodified `BONATTI_146_C001` through `BONATTI_146_C146` identifier, or its original source anchor. Read section 3.2 for the source's preliminary conditions before judging. The Table of Contents at the start of this merged file is the authoritative navigation table.

For each consideration, keep its `ID` line, qualifications, examples, and entire passage in the same section. A special original marker within Consideration 41 has been retained as a second original source anchor rather than becoming an extra consideration. Numerical section numbers in the table of contents of this merged file represent the current heading hierarchy.

## 3.2. Introductory Matter

### 3.2.1. Overview

Original source anchor: `bonatti_146_considerations__ch01`.

Scope: Aphoristic rules for judgment in traditional astrology, focusing on horary, elections, and nativities.

Notes: Complete English translation of the 146 considerations, re-structured into numbered headings and IDs for querying.

### 3.2.2. Proem

Original source anchor: `bonatti_146_considerations__ch03`.

ID: BONATTI_146_PROEM

Amongst those things that appertain to giving judgment in questions of Astrology, there are six to be considered:

Nations, and their particular kinds

Families, and the constitutions and ordinations of Families and Houses

Rich and potent persons, Dispositions and affairs

the Individuals of human kind

Elections or times proper for the beginning of any Work or Enterprise

Questions as well universal as particular, pertinent and fit to be demanded

### 3.2.3. Necessary Premises

Original source anchor: `bonatti_146_considerations__ch04`.

ID: BONATTI_146_PREMISES

Astrology, having its own rules, aphorisms, and proper precepts, is a true art and science, and its end is to deliver judgments concerning accidents imprinted on inferior things by the motions, qualities, and effects of the superior bodies.

## 3.3. The 146 Considerations

Original source anchor: `bonatti_146_considerations__ch05`.

ID: BONATTI_146_ALL

### 3.3.1. Consideration 1 -- To consider what moves a man to propose a Question ...

Original source anchor: `bonatti_146_considerations__ch05__s001`.

ID: BONATTI_146_C001

The First, is to observe what it is that moves a person to propose or ask a question of an Astrologer; where we must take notice of three motions: the First, of the mind, when a man is stirred up in his thoughts and hath an intent to enquire; a Second, of the superior and celestial bodies; so that they at that time imprint on the thing enquired after, what shall become of it; the Third, of the free will which disposes him to the very act of enquiring; for although the mind be moved to enquire, it is not enough, unless the superior bodies sympathize therewith; nor is such motion of the stars enough, unless by the election of his will the person does actually enquire.

### 3.3.2. Consideration 2 -- The course the Querent should take when he goes to an Astrologer ...

Original source anchor: `bonatti_146_considerations__ch05__s002`.

ID: BONATTI_146_C002

The Second consideration is (what we hinted at before) the method or manner everyone ought to observe that enquires of an Astrologer; which is, that when he intends to take an artist's judgment of things past, present, or to come, he should, first, with a devout spirit, pray unto the Lord, from whom proceeds the success of every lawful enterprise, that he would grant him the knowledge of those things of the truth of which he would be resolved; and then let him apply himself to the astrologer with a serious intent of being satisfied in some certain and particular doubt, and this not on trifling occasions, or light sudden emotions, much less in matters base or unlawful, as many ignorant people used to do; but in matters of honest importance, and such as have possessed and disturbed his mind for the space of a day and night or longer; unless in sudden accidents which admit not of delay. (Lilly's note, not Bonatti: Those that take this sober course, shall find the truth in what they enquire after; but whosoever do otherwise, deceive both themselves and the artist; for a foolish Querent may cause a wise Respondent to err, which brings a scandal upon Art amongst inconsiderable people, whereas the Astrologer is not blameable, but the ignorant silly Querent.)

### 3.3.3. Consideration 3 -- How many ways the Planets operate in Inferiors ...

Original source anchor: `bonatti_146_considerations__ch05__s003`.

ID: BONATTI_146_C003

The Third, is to consider how many ways Planets operate upon Inferior Bodies according to the divers Qualities of their motions: there being Sixteen different ways of such their operations and effects in all things that are either wholly or in part perfected or destroyed.

### 3.3.4. Consideration 4 -- Of the causes assisting to accomplish things ...

Original source anchor: `bonatti_146_considerations__ch05__s004`.

ID: BONATTI_146_C004

The Fourth, is to consider particularly these several Sixteen ways, and what are the assisting causes that help forward things to perfection, and what there are that destroy things after they are perfected.

Now of these:

Profection, or an advance of or in, things, which the philosophers call 'Alchecohol.'

Detriment, which they call 'Aliber.'

Conjunction or Reversion, which they call 'Alitisall.'

Separation, which they call 'Alnichirat.'

Translation of light, which they call 'Annacel.'

Collection, which they call 'Algemei.'

Prohibition, which they call 'Almana.'

Reception, called 'Alcobol.'

Being void of course, called 'Gastalcobal.'

Permission, called 'Galaalocir.'

The restoring or giving of virtue or disposition, called 'Alteat.'

The withdrawing of virtue, called 'Dalpha Alchoa.'

The withdrawer or driver away of disposition, called 'Daffaredbit.'

Fortitude, 'Alcoevah.'

Debility, 'Adirof.'

The 16th is the state of the Moon called 'Gnaymel,' or the Moon ill-affected; which the ancients generally hold to be of ill signification.

### 3.3.5. Consideration 5 -- How many ways such states of the Moon does happen ...

Original source anchor: `bonatti_146_considerations__ch05__s005`.

ID: BONATTI_146_C005

The Fifth, is to consider, how many ways the Moon comes to be so ill-affected, which are generally reckoned to be Ten, but in my opinion Seven more may be added, whereby hindrances and damage happen in all Questions, Nativities, Elections, and actions whatsoever;

the 1st is, where the Moon is combust, that is to say under the Sun's Beams, which is counted from 15 degrees of the body of the Sun as she applies to him to 12 degrees distance from him as she is separating from him; and the impediment is greater when she is going to the Sun than when she is going from him; because as she goes off, when she is got five degrees distant, she is said to be escaped, though not wholly freed. As when a fever hath left a man, he is said to be recovered, although he be weak and faint, because he is secure now that he shall obtain his health again.

The 2nd is when she is in the degrees of her descensions, that is in the 3rd degree of Scorpio, or in any part of Scorpio or Capricorn or injoined with any planet that is in her or its own descensions, as if she be joined with the Sun, who is in Scorpio or Capricorn or in in his proper descension, viz., in Aquary or Libra, viz., in its 19th degree or in any part of Libra; or should be joined with Mars, and he be in Libra or Taurus, or in the 28th degree, or in any part of Cancer; and so with any other Planet or Planets respectively.

The 3rd is when she is posited in any of the combust degrees, of which the worst are: those 12 degrees which are before the degree which is directly opposite to the degree in which the Sun is, wherever she shall happen to be, The 4th is when she is in conjunction, opposition, or square to either of the Infortunes, Saturn or Mars, without a perfect reception; for with one it hinders but little, but in all other places it is a grand impediment, both in the said aspect and also in corporal conjunction save only where the Infortune shall have two of his smaller dignities, as with Saturn in the 4 last degrees of Aries or Gemini, in each of which he has a Term and a Triplicity; or with Mars in the last 10 degrees of Pisces, where he has a Face and a Triplicity; and so in any other sign or place.

The 5th is when she is with the North Node or with the South Node, that is, within twelve degrees of either of them, because that is the place where she is eclipsed.

The 6th is when she is in Gemini, which is the twelfth from her own House.

The 7th is when she is in the end of Signs, which are all Terms of the Infortunes, except the last 6 degrees of Leo, which belong to Jupiter; but in the first eight she is weakened because they are the Terms of Saturn. If it be objected by the same reason she must be impedited likewise in the first 6 degrees of Cancer, since they are terms of Mars, I answer no, because Cancer is her own House and greatest Fortitude.

The 8th is when she is in the 6th, 8th, 9th or 12th Houses (not in reception with the Ascendant), or joined to any Planet that is in any of them or posited in the Third House, because it is cadent from angles; yet because the same is said to be her joy (or that she delights therein), she is not afflicted there so much as in other Cadent Houses.

The 9th is when she is between the 15th degree of Libra and the 15th degree of Scorpio, which 30 degrees are called Combust Way.

The 10th when she is void of course, that is, not joined to any planet by body or aspect, or in that condition when they call her Feral or Desart, that is, in a place where she has not any dignity.

The 11th when she is slow of course, because then she may be compared to a Planet Retrograde.

The 12th when she is in want of light, so that no part or very little of her is seen, which happens about the end of the lunar month.

The 13th when she is besieged by the two Infortunes impediting her.

The 14th if she be in Azimene degrees.

The 15th if in Pitted degrees.

The 16th if in Smoky Degrees.

The 17th and last is when she is posited in those degrees which are called Dark.

### 3.3.6. Consideration 6 -- Another way of the Planets being debilitated not much different ...

Original source anchor: `bonatti_146_considerations__ch05__s006`.

ID: BONATTI_146_C006

The Sixth Consideration, is to regard another manner whereby planets are debilitated or weakened and afflicted, not much different from the former, which comes to pass Ten ways. The 1st, when a planet is Cadent from Angles or from the Ascendant, so that he does not behold the same. The 2nd, when the Planet is Retrograde. The 3rd, if they be combust, that is, within 15 degrees before or after the Sun; the lower Planets are more debilitated, being behind the Sun, and the less before him, when they are direct; but when retrograde the contrary. 4. When any of them is in Opposition, Corporal Conjunction, or Square of either or both the Infortunes without Reception. 5. When they are besieged by the Infortunes, so as to separate from one and be joined to another, without perfect reception of House, Exaltation, or two of the smaller Dignities, which are Term, Triplicity and Face. When a Planet is joined to another in his Declension or Fall, that is, in Opposition to its own House or Exaltation. 7. When it is joined to a Planet Cadent from the Ascendant, or separates from a Planet that did receive him, and is joined to another that doth not. 8. When a Planet is Peregrine, that is, in a place where he hath not any Dignity; or being one of the Superiors is followed by the Sun, or being of the Inferiors when it follows the Sun. 9. When a Planet is with the North Node or South Node, without Latitude. 10. When a planet weakens itself, that it, when it is in the seventh house from its own, Feral, or not in Reception. These are the Impediments of the Planets, that cause Hindrances, delays, and mischiefs in Nativities, Questions, Elections, etc.; all which thou oughtest to be well acquainted with. There are some more that seem necessary to be known, but to avoid tediousness and confusion I shall at present omit them.

### 3.3.7. Consideration 7 -- To beware of those things that lead an Artist into error ...

Original source anchor: `bonatti_146_considerations__ch05__s007`.

ID: BONATTI_146_C007

The Seventh Consideration, is to beware of those cases wherein the Astrologer is subject to err and mistake; of which the learned have named four:

1. When the Querent is so silly that he knows not how to ask, nor what he would have.

2. When the time for which the figure is erected is mistaken.

3. When the Artist knows not whether the Sun be gone off the line of the Mid-Heaven, or still upon it: or be behind or before it.

4. When the Fortunes and Infortunes shall be of equal strength; at which time thou therefore oughtest not to receive any question.

But, in my opinion, there may well be added yet three ways more, wherein the Astrologer will subject to err:

1. When the Querent comes only to try him, or put a trick upon him, as many do, saying, 'Let us go to such an Astrologer, and ask him such a thing, and see if he can tell us the truth or not.' Just as the Jews propounded questions to our Lord Jesus Christ, not so much to be resolved, as to tempt and ensnare Him.

2. Wherein the Artist will be liable to err, is when the Querent does not ask out of a serious or settled intention, as some do when they meet an Astrologer by chance or go to him on other business: on a sudden they think of something, and so ask, as it were by-the-bye; wherein it is a thousand to one but mistakes happen. But thou mayest be ready to say, 'How shall I know whether the Querent come out of a solid intention, or only to try me?' To which I answer, that it seems a very abstruse and difficult point, perfectly to find out; but this I have often experienced and found true, viz., I observed the hour of the Question, and if the Ascendant then happened very near the end of one sign and beginning of another, so that it seemed as between both; I said they did not ask seriously, or that they came to try me; and I have had many that have thereupon confessed what I said to be true, and began to think that I knew more than before they believed. For in such cases I used to say, 'Pray, friend, do not trouble me unless you ask seriously, for I suspect that you would put a trick upon me, by not proposing this Question as you ought: however, if you will give me trouble for your pleasure, be pleased to give me likewise satisfaction for my pains'; and immediately, if there were any deceit intended, away they went.

3. Wherein the Artist will be liable to err, is when the Lord of the Ascendant and the Lord of the Hour are not the same, nor of the same Triplicity, or be not of the same Complexion with the Ascendant; for then the Question is not Radical, as I have frequently found by experience. And this I have recited, that thou may'st know for what persons thou should'st undertake to give judgment; for as one says, "The issue of the thing is according to the solicitude of the Querent, and as he comes in necessity, as sad, thoughtful, and hoping that thou art able and knowest how to satisfy him the truth of the matter; and in such cases thou may'st securely venture upon the question."

### 3.3.8. Consideration 8 -- To see how many Considerations thou shouldst use ...

Original source anchor: `bonatti_146_considerations__ch05__s008`.

ID: BONATTI_146_C008

The Eighth Consideration is, To mind how many of the aforesaid manners or points necessary to be used and heeded in giving Judgments thou hast to consider; and they are Thirty, that is to say, sixteen impediments of the Moon, ten of the other Planets; as hath been said, and besides all those the Planets' several joys, which are four. Of which the first is the House which each Planet does delight in, as Mercury in the Ascendant, the Moon in the Third, Venus in the fifth, Mars in the sixth, the Sun in the ninth, Jupiter in the eleventh, Saturn in the Twelfth. The second is, when a Planet is in a sign he delights in, as Saturn in Aquarius, Jupiter in Sagittary, Mars in Scorpio, the Sun in Leo, Venus in Taurus, Mercury in Virgo, and the Moon in Cancer. The third is when Diurnal Planets, as Saturn, Jupiter, the Sun, and Mercury, are in Diurnal Houses in the East and Oriental of the Sun near the Horoscope; and the Nocturnal Planets, as Mars, Venus, Luna and Mercury, are in Nocturnal Houses in the West and Occidental of the Sun; especially near the cusp of the seventh. The fourth is when the three Superiors, Saturn, Jupiter or Mars, are in Masculine Quarters; which are counted from the cusp of the Tenth House to the cusp of the Ascendant, and from the cusp of the fourth House to the cusp of the seventh House; and when the Feminines, viz., Venus or the Moon are in Feminine Quarters, which are from the cusp of the Ascendant to the cusp of the fourth House and from the cusp of the seventh to the cusp of the tenth. As for Mercury, he delights when with Masculine Planets in Masculine Quarters, but with Feminine Planets in Feminine.

### 3.3.9. Consideration 9 -- To consider the helpers or hinderers of a business ...

Original source anchor: `bonatti_146_considerations__ch05__s009`.

ID: BONATTI_146_C009

The Ninth Consideration is, To take notice of the several ways, as well secret as manifest, good and evil, whereby things are helped or hindered to be done or not done, and of these there are one and twenty in number.

1. A most strong secret helper.

2. A very strong secret Helper.

3. A strong secret helper.

4. A weak secret Helper.

5. A weak secret Helper.

6. A most weak secret Helper.

7. A most strong manifest Helper.

8. A very strong manifest Helper.

9. A strong manifest Helper.

10. A weak manifest Helper.

11. A weaker manifest Helper.

12. A most weak manifest Helper.

13. A most strong secret Hinderer.

14. A very strong secret Hinderer.

15. A strong secret Hinderer.

16. A weak secret Hinderer.

17. A weaker secret Hinderer.

18. A most weak secret Hinderer.

19. A most strong manifest Hinderer.

20. A very strong manifest Hinderer;

21. A strong manifest Hinderer. All which we shall treat particularly, the same being a secret of secrets. In the judicial part of Astrology which the ancients did not regard, nor have said anything plainly of it that I find, save only that 'Haly' seems to have touched a little upon it in his Exposition of the 23rd of Ptolemy's Centiloquium; nor do I believe they omitted those things out of ignorance, but rather through disuse or fear of being too tedious, or burdening the minds of their Readers or Auditors: For they were wont to judge, according as they found the Planets disposed in Houses and Signs, their Fortitudes and Debilities, together with the Part of Fortune, and some few other things. But thou oughtest to consider in thy judgments, not only what they did, but also all other circumstances that thou canst; for when thou dost erect a figure, thou should'st first find the Significator of the thing enquired after, or to be undertaken, and see if any of the fixed stars of his own Nature be in either of his Houses, or in his Exaltation, or in conjunction with him to a minute; for then such star shall so far help the significator, that the thing shall be accomplished and effected, even beyond the Querent's hopes, and this is a most strong secret Helper: For the Querent may well wonder how it comes to pass. Now, if the same star should be in the same degree with the Significator from one minute to 15 minutes before him or 5 minutes behind him, it will still help him, but not so much: and this we call a very strong secret Helper; but if it be with him in the same degree, but above 16 minutes distance and within 50 minutes, it will somewhat help, yet this less; and this we call in the Positive degree only a strong secret Helper. If it be in the same degree with the Significator, in a place where he has two of his smaller Dignities, in the very same minute, or within 16 minutes, it will help him yet less, and then it is a weak secret Helper; from 16 minutes to 50 minutes still less, and then it is a weaker secret Helper; but if it be with the Significator in a place where he has no dignities at all it will still help, but as it were insensibly; and this we call a most weak secret helper. The like we may say on the contrary of those things that prejudice, frustrate, and hinder business: For if a Planet which is Significator of anything, being in a place where he has not any Dignities, shall be joined with one of the Fixed Stars of a contrary nature, it will weaken him and not suffer the thing to come to pass; although otherwise by the Figure it seemed never so probable; so that, for want of heeding this, the Artist often gets discredit, and raises a scandal on the Art itself amongst the ignorant: and this is a most strong secret Hinderer; whereas if the same Star be remote above 16 minutes from the Significator, it will weaken him, but not altogether so much; whence it may be called only a very strong secret Hinderer. And so downwards through all degrees in the same manner as we said of the Helpers or Assistant Causes respectively.

Of the several 21 Modes aforesaid, which are most strong Helpers, &c. and which strongest obstructs.

The several Modes before mentioned are thus to be known and distinguished: A most strong manifest Helper or Adjuvant cause, is when the Planet which is Significator of a thing, is in his own House; in an Angle on the very minute of the cusp, direct, swift of course, in reception, and free from all affliction and impediment; which most seldom happens.

A very strong manifest Helper, is when the Significator is in his House or Exaltation in an Angle within a degree or two of the Cusp, free from impediment, and in Reception, which very seldom happens.

A strong manifest Helper, is when the Significator is in an Angle in his House or Exaltation, within 3 degrees before the Cusp, or 5 degrees after it.

A weak manifest Helper, is where a Planet is in two of his lesser Dignities in an Angle within 5 degrees before or 15 degrees after it; or is in his House, or Exaltation, in a succedent House free from affliction.

A weaker open Helper, is when the Significator is in his own House or Exaltation, or two of his lesser Dignities, but in a cadent House of the Figure, yet beholding the Ascendant. A most weak open Helper is when the Significator is in some of his greater Dignities, or two of his lesser, not beholding the Ascendant; or in one of his lesser Dignities; only beholding the same, or joined to a Planet that beholds the same, and has some Dignities therein.

A most strong open Hinderer is when the Significator is in a place where he hath no Dignity, no delight, is not received; besieged by the Two Infortunes, Cadent from an Angle, and from the Ascendant: and so much the worse if joined with any of the Fixed Stars, of a mischievous nature, &c.

There may be other both adjuvant and obstructing causes, besides what we have mentioned, both open and secret; proceeding from the conjunctions of Planets and their Aspects, too tedious here to discourse of. Nor shall I here enlarge on all those before mentioned, but most assure thee that this ninth consideration, carefully observed, will be of great use in raising a true and wary judgment; especially if thou hast always a diligent eye to the Moon; for she of all the Planets has the greatest similitude and correspondence with inferior things, both in general and particular: as well the species of the kinds as the individuals of the species; with winds; to pass by her daily effects which she causes in all things here, and frequent revolutions about the Elements and Elementary Bodies by reason of the nearness of her Orb to the Earth, and smaller circle than any other Planet; so that she seems a Mediatrix between Superior and Inferior Bodies.

And as we see that in the New Moon she appears small, thin, and little, but afterwards her light gradually increases, till all that part of her body towards us becomes replenished with lustre: and then again it decays by insensible degrees till she totally disappears: just so do all bodies both of things Rational, Irrational, and Vegetative: as men grow until they are completed to their determinate stature, and then droop and decline continually till their life is ended; and so of all other things. Hence tis necessary to make the Moon concerned in the Signification of every Question, Nativity, Enterprise and Business, and her good condition to show the good issue of the thing: and so on the contrary. For her Virtue and Power is such and so great, that if the Lord of the Ascendant or other Significator of a business be so weak and afflicted that he cannot bring it about and complete it as he ought: if she be but strong it shall, notwithstanding, be accomplished. For she is the School-mistress of all things; the Bringer-down of all the Planets' influences, and a kind of an 'internuncio' between them, carrying their virtues from one to the other, by receiving the disposition of one planet and bearing it to another. And some have thought that she does this at all times, of which opinion was that Tyrant Cylinus de Romano, viz., That when she separates from one Planet, she takes the virtue and carries it to another, committing the same to the first that she can meet with. And some have imagined that "Zael" said the same; but his meaning was not absolutely so; for he believed That the Moon did bear what was committed to her; but if it were not so given or committed to her she could not carry anything to any; to which I assent: for when the Moon is joined to any planet that receives her, then that planet commits its disposition to her, who carries it with her and bestows it on that planet whom she first meets with in any of her dignities, and not to another: according to that Aphorism, -- "A Planet gives nothing in a place, where he has promised nothing."

### 3.3.10. Consideration 10 -- The Fixed Stars that so hinder or help ...

Original source anchor: `bonatti_146_considerations__ch05__s010`.

ID: BONATTI_146_C010

The Tenth Consideration, Is warily to observe what Fixed Stars may either help or hinder the matter in question; for they have oftentimes great power, and lead the Astrologer sometimes into error; and let the Artist be sure to consider the places of the Fixed Stars, as they are in the present age carefully reduced.

### 3.3.11. Consideration 11 -- To consider the Infortunes, what they signify ...

Original source anchor: `bonatti_146_considerations__ch05__s011`.

ID: BONATTI_146_C011

The Eleventh Consideration, Is to take notice of the Malevolent Planets, and what they signify; for Saturn and Mars are naturally bad, Saturn for excess of cold, and Mars for excess of heat; not that either of them is really hot or cold, but virtually so; and these are their effects. And so they signify evil and damage and hindrance, unless they receive the Significator or the Moon by House, Exaltation, or two of their smaller dignities; or shall themselves be Significators; for then they will bridle in their malice, and not weaken or hinder him whom they receive, with what aspect soever they behold him; but if they do not receive, their malice is increased; and so much the more if they be in Opposition or Square; for in Sextile or Trine the mischief is less. Yet 'Zael' seems to say that Infortunes lay aside or restrain their malice, where they are in Trine or Sextile; but his meaning was only that they were not then so violent, and intended not that their malice was wholly abated.

### 3.3.12. Consideration 12 -- What the Fortunes signify ...

Original source anchor: `bonatti_146_considerations__ch05__s012`.

ID: BONATTI_146_C012

The Twelfth Consideration, Is to behold the Fortunes, and see what they signify; for Jupiter and Venus are Fortunes by Nature, and being temperate, are said to be without any malice, because they do hurt to none, unless now and then by accident; which is beside their intention and very seldom for they make their impression temperately and profitably, and always endeavour to help both their own and others, whether they receive them or not; but so much the better if they receive them; and their Trine or Sextile is better and more advantageous than their Square, and their square than their Oppositions.

### 3.3.13. Consideration 13 -- What the Sun signifies ...

Original source anchor: `bonatti_146_considerations__ch05__s013`.

ID: BONATTI_146_C013

The Thirteenth Consideration, is to regard the Sun and his Significators, for he is also called a fortune, and so, whatever aspect he shall be beheld by, unless it be Opposition; but by Conjunction he becomes an Infortune, because then he renders every star that is so in Conjunction with him, combust and unfortunate; unless the same shall be in the heart of the Sun, and there every star is fortified.

### 3.3.14. Consideration 14 -- What Mercury and the Moon signifies ...

Original source anchor: `bonatti_146_considerations__ch05__s014`.

ID: BONATTI_146_C014

The Fourteenth Consideration is to mind Mercury and the Moon, and what Planets they are joined with; because they will have the signification with those with whom they are so joined; being of a convertible nature.

### 3.3.15. Consideration 15 -- How the Planets make their Impressions on Inferiors ...

Original source anchor: `bonatti_146_considerations__ch05__s015`.

ID: BONATTI_146_C015

The Fifteenth Consideration, is to regard the several ways in general whereby Planets make impressions on these inferior things, which are two, one good and the other bad; for the Fortunes have power of imprinting good naturally, and the Infortunes as naturally shower down ill impressions; whence thou mayest, wherever thou seest the Fortunes, hope for good; and when thou beholdest the Malevolents, fear mischief, unless the same be restrained as aforesaid.

### 3.3.16. Consideration 16 -- Whether the Significator be afflicted by either of the Infortunes ...

Original source anchor: `bonatti_146_considerations__ch05__s016`.

ID: BONATTI_146_C016

The Sixteenth Consideration is to take notice whether the Planet that is Significator of anything, be afflicted by either of the Malevolents; which is when one of them casts his rays upon the rays of such Significators, according to the quantity of their Orbs; And Whilst he so continues with his rays or light under those of the Malevolent, such Significator is said to be impedited, hindered or afflicted, till the Malevolent have passed him; and 'Zael' says, "After the ill Planet has passed the Planet he did afflict, one whole degree, the Planet shall be said to be freed of him." But I rather think that after the Malevolent is passed him one minute, he may be said to be free and excepted;(Later footnote, not Bonatti: this applies only in horary astrology) for afterwards he can only frighten him. True it is he raises a greater fear when he is passed him only one minute, than when he is gone by a whole degree; but yet even then it is such a kind of fear as is not altogether without some glimmering of hope. As thus, One intending to go into a Battle, inquires whether he shall return from thence safe and sound or not? And the Ascendant is Gemini 13 degrees, and Mercury in the 7th degree and 54 minutes of Aquary, in the 9th joined with Saturn, who is likewise in 7 degrees 53 minutes of Aquary, so that Mercury is now separated from Saturn, who was Lord of the House of Death, one minute; whence it appears that he should have died in that engagement by reason of the Conjunction, and was in peril of death and a kind of desperate fear that he should be slain by his enemies and shall be pursued by

them so that shall seem not able to escape, and they shall often lay hands on him, but at last he shall get away from them and make his escape; even beyond his own hopes; and all because Mercury is separated from Saturn; and 'Zael" saith, "That if a Malevolent planet that would hinder any business be cadent from the Ascendant so that he cannot behold it, he cannot really hinder the matters; but only puts the persons concerned into terrors and frights about it."

### 3.3.17. Consideration 17 -- Whether the Planet be free from Impediment ...

Original source anchor: `bonatti_146_considerations__ch05__s017`.

ID: BONATTI_146_C017

The Seventeenth Consideration, is to view whether the Planet that is Significator, be safe and prosperous, that is free from any affliction from the Infortunes; and one of the Fortunes casts his beams or light on the beams of such Significator; for then shall that Planet be said to be safe and guarded till the Fortune is passed by the space of one minute, and signifies the perfection of the thing. But after he has passed him one minute, it will not be perfected or accomplished; for it only raises hopes; as (we said) the Malevolent in the like case could do nothing, but create fear. Yet is such a hope as the Querent will believe and fancy himself as it were certain; yet not without something of doubt: as for example, A Question is proposed of some weighty and difficult business, whether it will be done and brought to pass or not? And 17 degrees of Scorpio Ascends, and Mars is 12 degrees 13 minutes of Taurus, and Venus in 12 degrees and 14 minutes of Capricorn, so that Venus is joined to Mars by a Trine, and receives him in her House, who likewise receives her in his Exaltation; so that the Querent thinks, and all others concerned verily believe, that it would be accomplished by that aspect of perfect friendship; in which flattering hopes they continue till Venus hath passed the Aspect of Mars one whole degree; but at last the business comes to just nothing at all, because Venus was past Mars one minute at the time of the question proposed: Yet may a thing possibly in such a case be brought to pass, but not without extraordinary labour and trouble. And here likewise 'Zael' affirms, "That if the Fortune be cadent from the Ascendant, so that it cannot behold the same, it only flatters with splendid hopes, but never completes the business."

### 3.3.18. Consideration 18 -- Whether a Planet is in the Angles of the Inferiors ...

Original source anchor: `bonatti_146_considerations__ch05__s018`.

ID: BONATTI_146_C018

The Eighteenth Consideration, Is to take notice when a planet is in the Angles of the Infortunes, for unless these receive him there, he shall be said to be in an ill condition, and in straits and troubles; as a man on whom some have made an assault; who has many to combat with and none to assist and take his part; or like one that strives against the stream, or falls into a deep pool, and knows not how to swim; and yet by thrusting out his hands and feet, may obtain the bank and escape; though this seldom happens. Now a planet is said to be in the Angles of a Malevolent, when the Malevolent or Infortune, viz., Saturn or Mars, is in one sign, and the other Planet in the fourth, seventh or tenth from him: as if Mars be in Aries, and Mercury in Cancer, Libra, or Capricorn, he is said to be in his Angles: understand the like of their Corporal Conjunction. But if there be Reception, he does not afflict; for reception abates all malice, as we have said elsewhere.

### 3.3.19. Consideration 19 -- Whether the Moon be Void of Course ...

Original source anchor: `bonatti_146_considerations__ch05__s019`.

ID: BONATTI_146_C019

The Nineteenth Consideration is, To behold the Moon if she be 'void of course,' for then it signifies an impediment to the thing in question, it will not come to a good end, nor be accomplished; but the Querent shall be forced to desist with shame and loss.

### 3.3.20. Consideration 20 -- Whether the Moon or Significator be joined to any of the Planets ...

Original source anchor: `bonatti_146_considerations__ch05__s020`.

ID: BONATTI_146_C020

The Twentieth Consideration is, To observe whether the Moon or Significator be joined to any of the Planets, for thence you must derive your judgment of what is like to happen in business. Take notice therefore whether the planet to which the Moon or Significator joins, receives them; for then there will be good laudable end; and the matter will be accomplished with success, if the receiver be a Fortune. But if there be no reception, yet if the Moon or Significator shall give virtue to that planet, the thing will still come to pass. But if it be an Infortune, though they do not give him virtue, yet without a reception it will not do; but with a reception, if he be not afflicted, it signifies a good end of the matter, though not without much labour and tediousness.

### 3.3.21. Consideration 21 -- From what Planet the Moon separates ...

Original source anchor: `bonatti_146_considerations__ch05__s021`.

ID: BONATTI_146_C021

The Twenty-first Consideration is, To see from what planet the Moon separates: for that signifies what is past of the business: as from a Fortune the good, from an Infortune the ill that hath been.

### 3.3.22. Consideration 22 -- Whom she next applies to ...

Original source anchor: `bonatti_146_considerations__ch05__s022`.

ID: BONATTI_146_C022

The Twenty-second Consideration is, To note which of the planets the Moon is now joined to, for that signifies what is now present; and from thence we must judge of the present state of the matter.

### 3.3.23. Consideration 23 -- Her condition as joined ...

Original source anchor: `bonatti_146_considerations__ch05__s023`.

ID: BONATTI_146_C023

The Twenty-third Consideration is, To behold to whom the Moon is now joining or by applying Aspect, so as her Conjunction is not yet completed: for that signifies what is to come: wherefore if thou wouldst judge of a thing, which as yet is not, but it is hoped will hereafter be brought to pass, it is necessary then thou shouldst see to whom the Moon will next join; and according to her Significations judge whether good or evil.

### 3.3.24. Consideration 24 -- Whether a Planet be in his declension ...

Original source anchor: `bonatti_146_considerations__ch05__s024`.

ID: BONATTI_146_C024

The Twenty-fourth Consideration is, To note whether the planet who is Significator be in his Declension, for then it causes a hindrance to everything thereby signified, and trouble and grief about it; and if the Question be about a prison wherein the Querent fears he shall be put, it signifies he shall be cast into the same together with disgrace and prejudice; and if the Question concerns one already in prison, it signifies a tedious confinement and more affliction than he believes.

### 3.3.25. Consideration 25 -- Whether a Planet be Retrograde or Stationary ...

Original source anchor: `bonatti_146_considerations__ch05__s025`.

ID: BONATTI_146_C025

The Twenty Fifth Consideration is, Whether the Planet that is Significator be Retrograde, or Stationary to Retrogradation: for then it signifies mischief and damage, discord, contradiction, and going backward with damage; yet being stationary, is not so bad, as being Retrograde. For the last notes the mischief to be, as it were, present and in being. But being Stationary notes that it is past and over.

### 3.3.26. Consideration 26 -- Whether Stationary or Retrogradation or Direction ...

Original source anchor: `bonatti_146_considerations__ch05__s026`.

ID: BONATTI_146_C026

The Twenty Sixth Consideration is, Whether the Significator be in his Second Station, that is towards Direction; for that signifies also hinderance and evil, which already hath been and is past; yet some say that this Second Station is as good as direction: but this is only a way of speaking, as when one hath been sick and begins to grow well, we say he is recovered and sound, which is not simply true, but somewhere near it; for as the First Station is not so bad as Retrogradation, so the Second Station is not so good as direction.

### 3.3.27. Consideration 27 -- Whether the Infortunes be Significators ...

Original source anchor: `bonatti_146_considerations__ch05__s027`.

ID: BONATTI_146_C027

The Twenty Seventh Consideration is, Whether the Infortunes are the Significators of anything; for if they signify ill, the evil will be much augmented, and if good it will be much diminished, abated, imperfect, and with difficulty; so that the party will scarce think his business done, unless by chance they be in a very good condition and excellently disposed.

### 3.3.28. Consideration 28 -- Whether the Significator be slow ...

Original source anchor: `bonatti_146_considerations__ch05__s028`.

ID: BONATTI_146_C028

The 28th Consideration is, Whether the Significator be slow of Course, for then it delays the effect; and if it be in the beginning of anything, retards it, so that it will be scarce ever be finished: besides, things proceed slowly, where Significators are pointed in Sagittary, Capricorn, Aquary or Pisces: or who are the Lords of them, whether they be slow of course; in Aries or Scorpio they are not quite so dilatory. In Leo they hasten business; more in Taurus or Libra; but most of all in Gemini or Virgo.

### 3.3.29. Consideration 29 -- Whether the Moon be in Corporal Conjunction with any Planet ...

Original source anchor: `bonatti_146_considerations__ch05__s029`.

ID: BONATTI_146_C029

The 29th Consideration is, Whether the Moon be joined to any planet by body or aspect exactly to a minute; for that signifies the present state of things; and from that minute observe what planet she joins next, for he shall be Significator of all that shall happen of that thing; as the planet she was last before with, was of what has already passed as aforesaid.

### 3.3.30. Consideration 30 -- Whether the Significator or Moon be past 29 degrees of the Sign they are in ...

Original source anchor: `bonatti_146_considerations__ch05__s030`.

ID: BONATTI_146_C030

The 30th Consideration is, To observe when a planet that is Significator, or the Moon, shall have past the 29th degree of the Sign wherein it is, and touches the 30th , and especially if it have passed one minute of that degree; for then it shall have no strength in that Sign, but in the next; so that if in the first it signified any evil, it shall hurt the person or thing threatened no more than the fall of a house shall one that is just got out of it; or being with one foot upon the threshold, has one behind him that throws him out; and then the building falls. And if it signified any good, it shall profit no more than he that hath spread a net for birds, and just touches the feathers of their tails, but never catches their bodies; and therefore 'Zael' says, "If a planet or the Moon be in the 29th degree of any Sign, its virtue is yet in that Sign wherein he is; because he has not yet wholly past the 29th degree." etc.

### 3.3.31. Consideration 31 -- When one Planet applies to the Conjunction of another ...

Original source anchor: `bonatti_146_considerations__ch05__s031`.

ID: BONATTI_146_C031

The 31st Consideration is, To look when one planet applies to the Conjunction of another, if he be near the end of the same Sign wherein he is himself, or that other to whom he applies; so that he will pass out of that Sign before the Conjunction is perfected; and to see if he be joined with him in the following Sign to which he is changed, because then the cause is perfected; if that planet confers anything on him in that Sign wherein he is so joined to him; that is, if any reception happen, unless the said planet, or he to whom he applies, be first joined to another; for then the business comes to nothing, and will not be perfected, though he be joined again to the first after he is separated from him to whom he would have joined when he changed from said sign; since the other interposed before the first Conjunction is accomplished. Nor must it be forgotten that a Corporal Conjunction forbids an Aspect and cuts it off, but an Aspect cannot do so by a Conjunction.

### 3.3.32. Consideration 32 -- If an Infortune be Significator, his condition ...

Original source anchor: `bonatti_146_considerations__ch05__s032`.

ID: BONATTI_146_C032

The 32nd Consideration is, If an Infortune be the Significator, what his condition is; for if it be good, there will good come of the thing; if bad, rather evil; as 'Sarviator' says in "Pentadera," "An ill-planet strong in his own Home or Exaltation, not joined with any other Infortune to impede or weaken him, is better than a Fortune Retrograde afflicted."

### 3.3.33. Consideration 33 -- Whether an Infortune be Significator ...

Original source anchor: `bonatti_146_considerations__ch05__s033`.

ID: BONATTI_146_C033

The 33rd Consideration is, To see whether either of the Infortunes be the Significator of anything, and be joined to another Infortune impeding him, or has joined to him the Lord of the Ascendant or the Moon, by a Square or Opposition; for then this Infortune will perfect the business, but the business will not be good, or rather it will be destroyed after it seems perfected. But if the Infortune that Impedes be the lighter of the two, so that he apply to a Conjunction, with the Significator, it will hinder less than if the Significator apply to the other.

### 3.3.34. Consideration 34 -- On what to ground Judgment ...

Original source anchor: `bonatti_146_considerations__ch05__s034`.

ID: BONATTI_146_C034

The 34th Consideration is, To mind in Questions or Nativities, whether the Significator of the business be an Infortune and Lord of the Ascendant, and in the Ascendant; direct, not vitiated, and in good condition; for then he would both affect the same and bring it to a good conclusion; nay, although he be not Significator nor Lord of the Ascendant, but only be in the Ascendant, and that the same be his Exaltation; he lays aside all his malice, and is restrained from mischief; but if he be weak and afflicted, his malice and contrariety is increased so as to destroy the business wholly.

### 3.3.35. Consideration 35 -- Whether a Planet be in Signs agreeable ...

Original source anchor: `bonatti_146_considerations__ch05__s035`.

ID: BONATTI_146_C035

The 35th Consideration is, To look whether an Infortune be in Signs like him, or of his own nature, for that abates his ill effects; like a cross fellow when he is pleased and has what he will, as Saturn in Capricorn, Aquary, or Libra, or in a cold Sign, especially if he have any Dignities there: and so Mars in Aries, Scorpio, Capricorn, or a hot Sign, &c. But if Saturn be in a hot Sign, or Mars in a cold Sign, out of their dignities, it will be bad, and the business be no more completed, than oil will mix with water; but if strong and well disposed, they will mix in good, like water and wine, or milk with honey.

### 3.3.36. Consideration 36 -- When the Infortunes signify Impediment ...

Original source anchor: `bonatti_146_considerations__ch05__s036`.

ID: BONATTI_146_C036

The 36th Consideration is, To observe when the Infortunes are the obstructors of a business, whether the Fortunes behold them with a Trine or Sextile aspect; for then their ill-nature will be allayed and mitigated; but much more if these receive them.

### 3.3.37. Consideration 37 -- Whether Fortunes are Significators ...

Original source anchor: `bonatti_146_considerations__ch05__s037`.

ID: BONATTI_146_C037

The 37th Consideration is, To look if the Fortunes are the Significators? Whether the Infortunes behold them with Oppositions or Squares; for that will much lessen their kind effects, and diminish the good they otherwise promised.

### 3.3.38. Consideration 38 -- If Significators are Cadent ...

Original source anchor: `bonatti_146_considerations__ch05__s038`.

ID: BONATTI_146_C038

The 38th Consideration is, To consider if the Fortunes are Significators, whether they are Cadent from Angles, or from the Ascendant, so as not to behold the same, and be Retrograde; for under these Impediments they will be almost as bad as the Infortunes themselves, unless they be in reception.

### 3.3.39. Consideration 39 -- Whether the Significator be in Reception ...

Original source anchor: `bonatti_146_considerations__ch05__s039`.

ID: BONATTI_146_C039

The 39th is, To consider if the Significator be in Reception; for if it be a Fortune, its signification will thereby be much bettered, and its impediment and mischief much lessened if it be an Infortune.

### 3.3.40. Consideration 40 -- If an Infortune be Peregrine ...

Original source anchor: `bonatti_146_considerations__ch05__s040`.

ID: BONATTI_146_C040

The 40th is, To consider if an Infortune, whether he be Significator or not, be Peregrine; that is, not in any of his Dignities, for then his malice is increased; but when in his Dignities it somewhat abates it; that is in his House, Exaltation, or Terms; but in his Triplicity or Face very Little, and in Hayz least of all.

### 3.3.41. Consideration 41 -- Whether an Infortune be Significator ...

Original source anchors: `bonatti_146_considerations__ch05__s041`, `bonatti_146_considerations__ch05__s042`.

ID: BONATTI_146_C041

The 41st is, If an Infortune, being Significator, be in his own House or Exaltation, or in his own Terms or Triplicity, or in Angles or Succedent Houses; for by all these means he is fortified, and shall be counted strong as a Fortune.

### 3.3.42. Consideration 42 -- Whether a Fortune be Significator ...

Original source anchor: `bonatti_146_considerations__ch05__s043`.

ID: BONATTI_146_C042

The 42nd is, If a Fortune be Significator, or give virtue or assistance to any of the Planets, and be in a House where he has none of the Lordly Dignities, then his good signification will be lessened and abated; and so on the contrary.

### 3.3.43. Consideration 43 -- If Fortunes and Infortunes be in Malignant Places ...

Original source anchor: `bonatti_146_considerations__ch05__s044`.

ID: BONATTI_146_C043

The 43rd is, If the Fortunes and Infortunes be together ill-posited, that is, in some of the said Impediments, as Houses where they have no Dignities, Combust or the like; then whatever they signify it is but weakly; according to that Aphorism of the Philosopher, "A Planet Retrograde and Combust, has no strength in signification. The Fortunes when Combust and under the Sun's beams, signify none or very little good; and the Infortunes in like case have little or no virtue to signify ill". (Later footnote, not Bonatti: An Infortune should be regarded as having very evil signification under the circumstances.)

### 3.3.44. Consideration 44 -- If the Significator be in his own House ...

Original source anchor: `bonatti_146_considerations__ch05__s045`.

ID: BONATTI_146_C044

The 44th is, To consider if the Significators, Fortune or Infortune, be in his own House, Exaltation, Triplicity, Terms or Face (but the latter being not of that virtue with the rest, it is necessary it should be assisted with another Dignity, which is Hayz or Light); for in such case the Infortune loses his sting; and being reined in like a wild horse from doing mischief, his malice is converted into good, and though this seems strange, yet the ancients affirm and I myself have often found it true by experience.

### 3.3.45. Consideration 45 -- Whether Infortunes are in Angles of the Ascendant ...

Original source anchor: `bonatti_146_considerations__ch05__s046`.

ID: BONATTI_146_C045

The 45th is, To consider if the Infortunes are in angles of the Ascendant, that is, in such signs as are in Square or Opposition to the Ascendant, when they afflict any Planet by Square or Opposition; for then they assist so much the worse, and do more mischief, especially if they be in a stronger place than such afflicted Planet; but if they cast only a Trine or a Sextile, it is lessened and the Impediment mitigated.

### 3.3.46. Consideration 46 -- Whether the Significator be a Fortune or Infortune ...

Original source anchor: `bonatti_146_considerations__ch05__s047`.

ID: BONATTI_146_C046

The 46th is, To see whether the Significator be a Fortune or Infortune, the first naturally signifies good and prosperity, the last naturally evil by its malignity; therefore consider the Planets' places from the Ascendant where they are; for if a Planet be in his Light, or his Hayz in any of his Dignities, or in a good place from the Ascendant, it signifies good; and if it be a good planet the better.

### 3.3.47. Consideration 47 -- Whether the Significator be in his proper Light ...

Original source anchor: `bonatti_146_considerations__ch05__s048`.

ID: BONATTI_146_C047

The 47th is, To consider whether the Significator be in his Light or no, that is a Diurnal Planet in the day, above the earth, and in the night under the earth; and a Nocturnal Planet in the night above the earth, and in the day under it; for this renders such Planet more strong. But if a Nocturnal Planet be Significator of anything in the day above the earth, or a Diurnal Planet in the night, the same is thereby weakened and under a kind if impediment, that he can scarce accomplish what he signifies.

### 3.3.48. Consideration 48 -- Whether if an Infortune be Significator, the evil shall be avoided ...

Original source anchor: `bonatti_146_considerations__ch05__s049`.

ID: BONATTI_146_C048

The 48th is, To consider, when an Infortune is Significator and his ill effects are mitigated, whether Jupiter behold him, or is joined corporally to him? For that will wholly destroy his malignity and turn his nature into good, how bad soever he be; so that if Saturn in that place of himself would not bestow some good or perform what he seems to promise, Jupiter will make him do it, provided he be not afflicted himself, as in his fall, Combust or Retrograde (yet even then he helps, but not so powerfully). On the other side Venus takes off the fury of Mars, by reason of that endearing intimacy which is between them, unless the thing be very difficult, as wars and bloodshed, etc. But she cannot so well divert the mischief of Saturn without the help of Jupiter (and then she can do it as well as at other times that of Mars). The reason is, there is no such sympathy between Saturn and she, in any respect; for he is slow, she swift; he heavy, she light; he delights in melancholy, she in mirth.

### 3.3.49. Consideration 49 -- Whether one of the Infortunes be Significator ...

Original source anchor: `bonatti_146_considerations__ch05__s050`.

ID: BONATTI_146_C049

The 49th is to consider, Whether one of the Infortunes being Significator, be joined to another, for if he signified a good of himself, this will destroy or frustrate it; but if any evil, it will augment and double it, or change it into some worse mischief of another of another kind; as when the pain near the navel turns into a dry Dropsy; but if joined to a Fortune with a Reception on either side, the evil will be converted into good; but without a Reception it will only be allayed and abated, according to the strength of such Fortune.

### 3.3.50. Consideration 50 -- To consider the Ascendant or Moon ...

Original source anchor: `bonatti_146_considerations__ch05__s051`.

ID: BONATTI_146_C050

The 50th is, To observe the Lord of the Ascendant and the Moon, whether they or either of them are afflicted by the Infortunes, by Conjunction, Opposition, or Square, the business will be spoiled without the aspect of a Fortune, but if the Fortune, that is, Jupiter, Venus, the Sun or Moon shall behold them, it slackens and dissolves the rigours of such Infortune, and the party signified shall be freed from the danger impending, although the aspect be a Square, provided it be with Reception: but if a Fortune without Reception, by a Square or Opposition, or an Infortune with a Trine or Sextile without Reception, shall behold the said Lord of the Ascendant, it is possible the party maybe delivered from the present danger; but it will be turned into another as great: so that it will not profit him.

### 3.3.51. Consideration 51 -- Whether the Significator be Cadent ...

Original source anchor: `bonatti_146_considerations__ch05__s052`.

ID: BONATTI_146_C051

The 51st is, To see whether the Significator be cadent from an angle or from the Ascendant, and in none of his Dignities, nor in his Joy; for then he signifies nothing but doubts and mischief, and there are no hopes of good or profit from a planet so disposed.

### 3.3.52. Consideration 52 -- When the three Inferior Planets come from under the Sun's beams ...

Original source anchor: `bonatti_146_considerations__ch05__s053`.

ID: BONATTI_146_C052

The 52nd is, When the three Inferiors, Venus, Mercury, and Luna, come from under the rays of the Sun, and appear in the evening after his setting, for before (viz., till they are got from him 12 degrees) they, or any other planet, are weak, so that a Fortune can advantage little, and an Infortune prejudice as much. Now if the Fortune come forth slow in motion, as with labour, then will not the good expected be obtained without much pains and trouble; and if it be an Infortune, his signification will appear slowly. But in the Superiors, as Saturn, Jupiter, and Mars, these things happen when they come from under the Sun beams, that they rise in the morning before the Sun, and shine before his rising.

### 3.3.53. Consideration 53 -- Whether the Significator be under the Sun's Beams ...

Original source anchor: `bonatti_146_considerations__ch05__s054`.

ID: BONATTI_146_C053

The 53rd Consideration is, Whether the significator be under the Sun beams, for then he will be of small efficacy in anything as aforesaid; yet the Malevolents will be something more strong in evil than the Benevolents in good. (Lilly's note, not Bonatti: a planet is properly said to be under the Sun beams, when they are only 12 degrees or less, or above, or 16 minutes' distance between it and the Sun; for when there is only 16 minutes' distance, it is said to be strong, being in Cazimi, or the heart of the Sun; but when there are more than 12 degrees and less then 15 degrees, it is said to be going from under the Sun's beams.)

### 3.3.54. Consideration 54 -- Whether one of the Superior Planets in 12 degrees distant from the Sun ...

Original source anchor: `bonatti_146_considerations__ch05__s055`.

ID: BONATTI_146_C054

The 54th is, To consider whether a superior planet be removed 12 degrees from the Sun, going to his morning rising, or an Inferior is so much, and direct, going to his evening rising, for then he is said to be fortified; but when he is got 15 degrees, so that he appears, he is more fortified in everything: like one coming out of a battle rejoicing having destroyed and routed all his enemies. But when the Sun follows the three Superiors, and there shall be between them and him less than 15 degrees, their weakness is said to be increased, until there shall be only 7 degrees between them and afterwards, until they shall be in the heart of the Sun, they are said to be in extreme debility; but the debility of the Inferiors is contrary to them, for it is said to be increased when they follow the Sun, and that there is between them and the Sun from 15 degrees to 7 degrees, and from 7 degrees till they are in the heart of the Sun, they are said to be in their greatest debility.

### 3.3.55. Consideration 55 -- Whether the Significator be Peregrine ...

Original source anchor: `bonatti_146_considerations__ch05__s056`.

ID: BONATTI_146_C055

The 55th is, To consider whether the significator be Peregrine, for then the person whom he signifies, either in a Nativity or Question, etc., will be subtle, crafty, malicious, one that shall know how to act both good and evil, but more inclinable to the latter.

### 3.3.56. Consideration 56 -- Whether the Significator give virtue to any of the other Planets ...

Original source anchor: `bonatti_146_considerations__ch05__s057`.

ID: BONATTI_146_C056

The 56th is, To consider if the significator of anything shall commit his disposition or virtue to any other planet? Whether it be to one that is Oriental or Occidental? For if he be Oriental and one of the Inferiors and direct, or if he be Occidental and one of the Superiors, and that there be not above 20 minutes between him and the Sun, he will be weak, says 'Sarcinator,' and not perform what he shows, but hinders many things; under that impediment like a sick man whose disease has prevailed so far, that he is forced to lie by it, and cannot help himself; or a falling house which none can preserve from ruin; and so much further as such planet shall be from the Sun, so much less shall he be afflicted. And if it be Oriental, and one of the Superiors, or Occidental, and one of the Inferiors, and not Retrograde, he shall be strong and fit to perfect what he promises; as one that hath been ill, but is more perfectly recovered, or a building which fell and is repaired, and so of all other planets so disposed.

### 3.3.57. Consideration 57 -- Whether the Significator be in the 8th from the Ascendant ...

Original source anchor: `bonatti_146_considerations__ch05__s058`.

ID: BONATTI_146_C057

The 57th is, To consider whether the significator be in the Eighth from the Ascendant? For if he be there, and a Fortune, though he do not harm, he will do no good; and if he be an Infortune he will do greater mischief than in any other place of the Figure; and if the Question be of going to War, advise not the Querent to go there, although it be a Fortune; for always some evil is to be suspected, that is death, or at least captivity, for it is a place of darkness and death; but if it be an Infortune, judge death, unless he separate then from the Lord of the Eighth; for then it may be only a wound, or bruise, or a fall, wherein he was in danger of death, although he may escape; and if it be a journey, especially a long one, he will be taken prisoner, or in great dread of it; understand still if he separate from the Lord of the Eighth; and also remember that an Infortune so disposed always does more mischief than a Fortune.

### 3.3.58. Consideration 58 -- Whether a Significator be settled in the Sign wherein he is ...

Original source anchor: `bonatti_146_considerations__ch05__s059`.

ID: BONATTI_146_C058

The 58th is to consider, Whether the Significator be fixed in that Sign where he is found? Now "Zael" saith "That a Planet is not said to be fixed in a Sign till he hath passed 5 degrees thereof". But I am of the opinion that when he hath passed one whole degree of a sign he is firmly therein, but he said it for more certainty. So likewise he says: "That a Planet is not said to be cadent from the Ascendant, unless he be removed from thence 5 degrees; as, for example, the Ascendant in 9 degrees of Aries, and a Planet was in the 5th degree thereof, 'Ptolemy,' and many other sages affirm, That Planet to be in an angle, with whom I agree; yet some would have it, that a Planet should be said to be in an angle, when he is in the very degree of the Ascendant, or one degree before it or two after it; but they meant in Revolutions, and that they might be so certain as not to be in the least deceived. But I have experienced that a Planet is in an Angle to the space of 5 degrees beyond the cusp; for as once I sought the Revolution of a year, I found Mars in the 5th degree beyond the cusp of the Angle of the earth in Capricorn, South Latitude, which signified the killing of the Roman Emperor; and acquainted him with it, for his court was at 'Grossietti' and I at 'Forlirii'; and it was found that 'Pandulfus de Farsenella' and 'Theobaldus Franciscus', and divers others of the secretaries had conspired to slay him, and none of his own Astrologers observed it, because they did not believe that Mars was in an Angle, for he was 4 degrees beyond the cusp and 58 minutes in their opinion; however, after a Planet shall be removed from the cusp or line of any angle full 5 degrees or more, he is to be counted cadent from that angle".

### 3.3.59. Consideration 59 -- Whether the Significator be 15 degrees behind the cusp of an Angle ...

Original source anchor: `bonatti_146_considerations__ch05__s060`.

ID: BONATTI_146_C059

The 59th is to consider, whether the significator be behind the cusp of an angle 15 degrees and no more; for he shall be said to be in an Angle as well as he that is exactly there, as "Zael" affirms; whence he said before that it was not in an Angle, nor had any strength there beyond the 15th degree after the cusp of the Angle: For example, the Ascendant is 4 degrees of Taurus, and the end thereof was behind the Angle, whatever planet is posited from the 4th to the 19th degree thereof is in the angle, but what is beyond that is not; but Ptolemy seems to intimate, though he says not expressly, "that every planet who shall be 5 degrees before, or 25 degrees after the cusp, is in the Angle." Now "Zael" would clear the doubt, lest that great distance of the planet from the Angle should hinder the business. (Lilly's note, not Bonatti: Ptolemy seems to assert, That no part of any House remains void of virtue; and myself am of the opinion, I think not idly, that every planet that is in any House shall be said to be in that House where he is found, from the beginning of the House, even to the end thereof; and therefore I say in the House, not in the Sign, because sometimes the same House comprehends more than one Sign and sometimes less; for it seems ridiculous that any part of any House should continue idle, and be left void of virtue.)

### 3.3.60. Consideration 60 -- Whether the Significator be in a Fixed, Moveable, or Common Sign ...

Original source anchor: `bonatti_146_considerations__ch05__s061`.

ID: BONATTI_146_C060

The 60th is to consider, Whether the significator be in a Sign fixed, common, or moveable; because in a fixed Sign he signifies stability and countenance of the thing begun, or to be undertaken, or enquired of. In a common Sign, a change with a return or repeating of it, that the same will once be broken off, and afterwards begun again, or something added, or other alteration happen; for which reason in things that require alteration, as buying, selling, or the like, we should put the Significator and Moon, or one of them, into a common sign, but in a moveable Sign it signifies a sudden change, a quick dispatch or end whether good or evil. And therefore in matters where we desire a sudden conclusion, we ought to put the Significator in moveable Signs; but in things that we desire should be fixed and endure, we ought to place them in fixed Signs, where we would have a mean, let them be in common Signs, understand the same always of the nature of the Moon, if at any time thou canst observe it.

### 3.3.61. Consideration 61 -- Whether the Lord of the Ascendant and Moon be with North Node or South Node ...

Original source anchor: `bonatti_146_considerations__ch05__s062`.

ID: BONATTI_146_C061

The 61st is to behold, Whether the Lord of the Ascendant or Moon, be with the North Node or South Node; for that is an impediment in all affairs, and the hindrance or mischief will proceed from a cause signified by that House in which such conjunction happens. But no conjunction of the North Node or South Node hurts, unless it be corporal for they have no Aspect or Opposition. And it is worse when the Significator or Moon goes towards them, than when they go from them; for in the first case is signified the mischief in its full height, like a man in a ship that is split in the sea, when there is no hope. But in the last, it is like a ship that is only in danger, but has hopes and probabilities of escaping. And note that when the significator or Moon goes to the North Node, its malice is augmented, for its nature is to increase, and when they go to the South Node, the mischief is not absolutely at the worst, as it is when they go from it, that is, within one degree; for from one degree forwards it is not so great as in that degree, although much; and from 1 degree to 3 degrees less, and from 3 degrees to 5 degrees yet less, and from 5 degrees to 7 degrees very small; from 7 degrees to 9 degrees smaller, and from thence to 12 degrees little or nothing at all.

### 3.3.62. Consideration 62 -- Whether the Moon be void of course ...

Original source anchor: `bonatti_146_considerations__ch05__s063`.

ID: BONATTI_146_C062

The 62nd is to consider,Whether the Moon be void of course? for that signifies that the thing enquired after shall scarce ever come to a good end, or not without much labour, sorrow, and trouble, unless the Lord of the Ascendant or significator of the thing shall be in very good condition, and then it may be hindered, but not wholly frustrated; yet 'tis a good time then for drinking, bathing, feasting, etc., and to use ointments for taking away of hair, especially if she be in Scorpio.

### 3.3.63. Consideration 63 -- Whether she be far from joining with the Infortunes ...

Original source anchor: `bonatti_146_considerations__ch05__s064`.

ID: BONATTI_146_C063

The 63rd is to consider, Whether the Moon be far from the Conjunction of the Infortunes, so as not to cast her beams on theirs, for then the event will be good, but rather if she touch with her beams those of the Fortunes. And yet better, if besides this the Lord of the Ascendant, or of the business, be in good condition; for if they be not well disposed, it may impair the good promised, but not wholly prevent it.

### 3.3.64. Consideration 64 -- Whether she be in Cancer, Taurus or Pisces ...

Original source anchor: `bonatti_146_considerations__ch05__s065`.

ID: BONATTI_146_C064

The 64th is to consider, Whether the Moon be in Cancer, Taurus, Sagittarius, or Pisces; for it signifies good in the business, although she be joined to the Infortunes and not to the Fortunes; nor does she, being void of course, prejudice so much in those places as elsewhere, provided she be not Combust, for then they will advantage her little or nothing.

### 3.3.65. Consideration 65 -- Whether the Lord of the 7th be afflicted ...

Original source anchor: `bonatti_146_considerations__ch05__s066`.

ID: BONATTI_146_C065

The 65th is to consider, Whether the Lord of the Seventh is afflicted or not? for that will be an impediment to the business. And you ought to defer judgment if you can, and warily search always whence such impediment shall arise, as well by the Conjunction of the Lord of the Seventh with the Planets, as by their separation, and also of the Moon; so may'st thou find whence it will proceed, and afterwards give judgment with more safety.

### 3.3.66. Consideration 66 -- When the Infortunes threaten ill ...

Original source anchor: `bonatti_146_considerations__ch05__s067`.

ID: BONATTI_146_C066

The 66th is to consider, When the Infortunes threaten mischief, whether the place on which their threats fall, be the Dignity of any of the Fortunes? And whether such Fortune behold the same place by Trine or Sextile? For then it will take away the mischief and annul it wholly. If by a square, it will only lessen it; if by an Opposition, take away some part of it; but if it cast no aspect at all, the mischief will happen; but it will proceed from honest, just persons, and it may be the Querent suffers rightfully, being cast in a just cause before a Judge, or the like. But if the aforesaid place be the Dignity of an Infortune, the prejudice will come from unjust men, false witnesses, a corrupt Judge, or some sentence unjustly given through a mistake, etc.

### 3.3.67. Consideration 67 -- Whether any Eclipse be near ...

Original source anchor: `bonatti_146_considerations__ch05__s068`.

ID: BONATTI_146_C067

The 67th is to consider, Whether there by any Eclipse near, which is less than 12 degrees from the significator? For the same will bring damage and mischief to the Querent or business, unless there be a Fortune which hath Dignities in the same place, for then the same is abated; but if there be no such, thou oughtest to look what Planet beholds the said place of the Eclipse and how. For if the Fortunes behold it, they do but augment the evil; and if they are Infortunes, they lessen and abate it, which seems a kind of riddle or wonder in Art.

### 3.3.68. Consideration 68 -- In questions of sickness whether the Lord of the 7th be free ...

Original source anchor: `bonatti_146_considerations__ch05__s069`.

ID: BONATTI_146_C068

The 68th is to consider, In questions relating to sick people, or Decumbitures, Whether the Lord of the Seventh, and Seventh House itself, be free from Impediments? For if they be, the sick may safely trust himself to the care of the Physicians, for medicines will do very well. But if the Seventh House and its Lord shall be Afflicted, Ptolemy saith "The Physician must be changed, for neither his physic nor care will do any good"; for the seventh signifies the medicine as "Zael" saith; or at least the disease grows chronical and lasting. The like is to be expected if the same positions happen at the beginning of any cure.

### 3.3.69. Consideration 69 -- In Journeys whether the Significators be equal ...

Original source anchor: `bonatti_146_considerations__ch05__s070`.

ID: BONATTI_146_C069

The 69th is to consider, Whether the significators of the Ascendant, and of the House signifying the thing enquired, be of equal strength and debility? For then thou canst not safely give judgment: but in such case thou must mind the Lord of the Conjunction or Prevention (as the thing is either conjunctional or preventional) which was last before, and by that judge. But if the Lord of the Conjunction or Prevention, and of the thing, be still equal, thou must then turn to the Moon, and see to whom she first applies, and thence deduce judgment. If she join not to any in or from the Sign in which she is, take that with whom she joins first in the next Sign, and this is very considerably useful.

### 3.3.70. Consideration 70 -- Whether the Lord of the New or Full Moon preventional, be in any of the Angles ...

Original source anchor: `bonatti_146_considerations__ch05__s071`.

ID: BONATTI_146_C070

The 70th Consideration is, To mind another secret; not well searched into by Astrologers, but often times doing them much prejudice; that is, see in all Questions, etc., whether the Lord of the New or Full Moon, preventional last before, be in any of the Angles of the thing enquired after; if it be, it denotes that the business will be accomplished, unless it be the Querent's own fault (or that God overrule against it), though perhaps by other significations it seemed not likely. But if it shall not happen so, but only the same is in the Ascendant; and the other significators that is, The Lord of the Ascendant of the thing enquired of, and the Moon, or any of them assist, the thing will be done with ease. If it be in Cadent Houses, it will scarce ever be, though other significators seem never so favourable; and if two at least of them be not so, take it for certain it will never be done.

### 3.3.71. Consideration 71 -- Whereabout the Significator happens in the Figure ...

Original source anchor: `bonatti_146_considerations__ch05__s072`.

ID: BONATTI_146_C071

The 71st is to consider, Whether the Significators falls between the Ascendant and the Twelfth, for that signifies continuance or length of time, when a thing will be done; or if done already, how long it will continue in days or hours. If between the twelfth and the tenth, it notes half-weeks; between the tenth and seventh, months or weeks; between the seventh and fourth, years; and between the Fourth and the Ascendant, half years. (Later footnote, not Bonatti: With regard to the measure of time, the late Commander Morrison, R.N. writes, "The most difficult thing in all questions is to judge of time with accuracy. I should advise extreme caution in giving any judgment on this head, unless where it is the chief point desired to be known. In this case if the figure be very radical, and if the planet which is applying to the other be taken, the following rule will hold good: Each Degree gives: In Moveable Signs and Angles: Days In Common Signs and Angles: Weeks In Fixed Signs and Angles: Months Succedent Houses give weeks and years, as the sign is moveable, common or fixed, and cadent houses give months in moveable signs, years in common signs, and an indefinite time in fixed signs." Dr. Simmonite, whose astrological works are well known, writes "It is generally very difficult to judge of time with accuracy. The limitation of time is taken either by house and sign, or by aspect. To ascertain the number of days, weeks, months, or years consider the degrees and minutes between the body or aspect of the significators, and according to the number of degrees which are between their aspect, even so many days, weeks, months, or years will it be before the matter enquired after is accomplished or destroyed. Observe in what house or sign the applying significator falls. Succedent houses give weeks, months or years, as the sign is moveable, common or fixed, and cadent houses give months in moveable signs, years in common, and unknown in fixed signs. Great south latitude prolongs the time; great north latitude often cuts it shorter: if the significators have no latitude, the exact time is made simply by the aspects. Degrees and minutes of latitude, if it be south, should, it is said, be added to the time, but if north subtracted from it; as north latitude shortens the time of an event and south latitude lengthens it, but I have not much opinion of this. Transits show the progress of the matter and point out the most probable time in which the matter may be terminated; and that is the time to judge of. The good or evil days are those on which transits are good or evil. Mixed application gives, instead of years say months; for months weeks ; and for weeks say days.")

### 3.3.72. Consideration 72 -- Whether the Question be of a Journey ...

Original source anchor: `bonatti_146_considerations__ch05__s073`.

ID: BONATTI_146_C072

The 72nd is to observe, That if the question be of a journey, and the Moon afflicted, it is not safe to undertake it; but if it cannot be put off, make the Planet that afflicts her, Lord of the Ascendant at the time of the Querent's setting forth.

### 3.3.73. Consideration 73 -- Whether it signify good or ill ...

Original source anchor: `bonatti_146_considerations__ch05__s074`.

ID: BONATTI_146_C073

The 73rd is to mind, Whether the Questions signify good or evil? If good, whether the Fortunes beheld the Significator of the Question, or the Moon? For then the good Fortune thereof will be increased: but if the Infortunes cast in their beams, as much or more diminished. But if it originally signify evil, and the Infortunes behold the Significator or Moon, as aforesaid, the evil threatened will be increased and becomes much worse.

### 3.3.74. Consideration 74 -- Whether a Planet be Stationary to Retrogradation ...

Original source anchor: `bonatti_146_considerations__ch05__s075`.

ID: BONATTI_146_C074

The 74th is to consider, Whether the Significator be in his first station, going to be Retrograde? For that signifies crossness and disobedience, and that the matter, though never so probable, will not be accomplished. If any work or building be then begun, it will not be finished. And if such Significator, so asserted, be then under the earth, such building shall not be raised to any purpose in thirty years, and then not finished; and if it be raised a little then, it will be a raising thirty years more. And if not then completed, it will not be completed till ninety years after its first; and if not then, it will never be finished, unless the property be altered, and come into the possession of strangers from its former owners. But if the Significator be in his second station, going to be direct, it notes that the affair will be done, but slowly, intricately, and with pains and trouble. And if an edifice be then begun, it will be finished; but not so soon as was first believed, provided the Significator be not under the earth; for then he that begins it shall never make an end of it, nor raise it very high above the earth. (Lilly's note, not Bonatti: A Planet in his second station signifies an aptness, and the renewing and strength of everything; but in his first station, dissolution and destruction. Remember and understand these things well, for they will often come in practice.)

### 3.3.75. Consideration 75 -- Whether the Moon be afflicted ...

Original source anchor: `bonatti_146_considerations__ch05__s076`.

ID: BONATTI_146_C075

The 75th is to Consider, Whether the Moon be afflicted by any Planet? For then, whatever the question be, the same will suffer impediment. But if the Moon be in a good place from the Ascendant, so as to behold it with a Trine or Sextile, or if the Planet that afflicts her do behold the same, either of these Aspects will mitigate the mischief intended, and it may be, wholly take it away, as the said afflicting Planet is disposed; so that he be not Cadent from Angles, nor from the Ascendant, nor in his fall; that is with the seventh from is own House. "Zael" seems to say "That if an Infortune afflicting be cadent from the Ascendant, or Retrograde, it causeth fear in the Querent; but I always fear the affliction of the Moon above all other Impediments, and scarce Remember that I ever saw a good end of anything where she was afflicted: and in journeys, if to war, was apprehensive of the Querent's care and person; if for traffic, of straits, quarrels, sadness in his travels, and loss of money, etc."

### 3.3.76. Consideration 76 -- From what Planet the Moon separates and to whom she is joined ...

Original source anchor: `bonatti_146_considerations__ch05__s077`.

ID: BONATTI_146_C076

The 76th is to consider, From what Planet the Moon separates, and which she is joined to; he whom she separates from signifies what hath been, the other what is to come, as we have said. And therefore, if she separates from an Infortune, and applies to a Fortune, the worst is past; and what hitherto has been had, will end happily to the Querent's content. But if she separates from a Fortune, and goes to an Infortune, understand the contrary; the thing was good in the beginning, but proves naught in the end. If from a Fortune to a Fortune, is was and is good, and will have a laudable end. If from an Infortune to an Infortune, it will be an ugly conclusion. (Later footnote, not Bonatti: This Consideration is in the doctrine of 'Translation.' Translation of the light and nature of a planet when a planet separates from one that is slower than itself, and overtakes another either by conjunction or aspect. In horary astrology it is a good omen if the aspect be good; but if by an evil aspect, it is said to denote evil or difficulty when the event comes to pass. Thus, if in a question of marriage a light planet translates the light of the lord of the 7th House to the Lord of the Ascendant, it is a good omen, if it be by good aspect, and denotes that a person answering the description of such translating planet will bring the parties together, and they will be eventually happy. If it be by evil aspect, it will be done either from ill motives or will be attended with much trouble and disappointment.)

### 3.3.77. Consideration 77 -- Whether the Significator or the Moon be in opposition to their own Houses ...

Original source anchor: `bonatti_146_considerations__ch05__s078`.

ID: BONATTI_146_C077

The 77th is to consider, Whether the Lord of the Ascendant or Moon be in Opposition, that is, whether the Moon be in Capricorn, Mercury in Sagittarius or Pisces, or Venus in Scorpio or Aries, the Sun in Aquarius, Mars in Taurus or Libra, Jupiter in Gemini or Virgo, Saturn in Cancer or Leo; for then such Lords of the Question abhor the business; nor does he love it should be accomplished, but is rather against it.

### 3.3.78. Consideration 78 -- To observe the Sign signifying the thing enquired about ...

Original source anchor: `bonatti_146_considerations__ch05__s079`.

ID: BONATTI_146_C078

The 78th is to consider, The House that signifies the thing whereof the Question is asked. For the First signifies the Person, the second, substance, the third, brethren, etc., as we have before taught, and as it shall appear, so judge; having duly pondered all circumstances.

### 3.3.79. Consideration 79 -- To observe whether the Significator or the Moon be joined to Fortunes or Infortunes ...

Original source anchor: `bonatti_146_considerations__ch05__s080`.

ID: BONATTI_146_C079

The 79th is to consider, Whether the Significator, or Moon, be joined to good or ill planets, by Conjunction or by Aspect, which is diligently to be heeded and distinguished; for a corporal conjunction with the Sun is the greatest misfortune can befall a Planet.

### 3.3.80. Consideration 80 -- In what Sign the Significator of the thing enquired after is ...

Original source anchor: `bonatti_146_considerations__ch05__s081`.

ID: BONATTI_146_C080

The 80th is to consider, How the Significator is posited in respect of his own House, whether in the second, third, or fourth, etc., sign, from it, according to the Signification of that sign shalt thou judge, as thou wouldest judge of any Planet in such an House from the Ascendant.

### 3.3.81. Consideration 81 -- Whether the Significator be in an Angle, Succedent, or Cadent House ...

Original source anchor: `bonatti_146_considerations__ch05__s082`.

ID: BONATTI_146_C081

The 81st is to consider, Whether the Significator be in an Angle or in a Succeedent or Cadent House? For how much any Planet is near to the cusp of any Angle so much is he the stronger: how much farther so much the weaker; and by how much sooner he shall be nearer the cusp of a Cadent House, so much shall he be the weaker; how much the farther, so much the less weak.

### 3.3.82. Consideration 82 -- Whether the Significator receive virtue from any Planet ...

Original source anchor: `bonatti_146_considerations__ch05__s083`.

ID: BONATTI_146_C082

The 82nd is to consider, Whether the Significator receive disposition or virtue from any Planet, Fortune or Infortune. If from a Fortune it signifies good; and the better if such Fortune be in a good condition. If from an Infortune, to the contrary; and so much the worse by how much the more weak and afflicted he is.

### 3.3.83. Consideration 83 -- Whether the Fortunes and Infortunes be equally strong ...

Original source anchor: `bonatti_146_considerations__ch05__s084`.

ID: BONATTI_146_C083

The 83rd is to consider, Whether the Fortunes and Infortunes are equally strong in the Question: for that signifies no positive judgment, either good or ill; but a kind of indifferency, and that the business will bring neither gain or loss.

### 3.3.84. Consideration 84 -- Whether the Fortunes be strongest ...

Original source anchor: `bonatti_146_considerations__ch05__s085`.

ID: BONATTI_146_C084

The 84th is to consider, Whether the Fortunes or Infortunes are strongest; for if both be strong, and the Fortunes prevail in strength, it signifies a kind of mediocrity of good; if the Infortunes in such a case are strongest, a mediocrity of evil not in excess on either side.

### 3.3.85. Consideration 85 -- Whether Part of Fortune fall well or ill ...

Original source anchor: `bonatti_146_considerations__ch05__s086`.

ID: BONATTI_146_C085

The 85th is to consider, Whether the Part of Fortune fall in a good or bad place of the Figure; that is in an Angles, or in a Succeedent or in a Cadent House; and how the same is aspected, and by whom, a Fortune or an Infortune? And whether it be in reception of that Planet by whom it is aspected? For questions may sometimes seem good but the Part of Fortune happening in an untoward Place, weakens it much and renders it less profitable so as to deceive the Querent's hopes. And on the contrary a question may seem ill, yet the Part of Fortune happening luckily, joined with a good Planet that receives it, etc., lessens the evil, and not so much happens to the Querent as the Figure otherwise seems to threaten.

### 3.3.86. Consideration 86 -- Whether an Infortune behold the Significator ...

Original source anchor: `bonatti_146_considerations__ch05__s087`.

ID: BONATTI_146_C086

The 86th is to consider, Whether either of the Infortunes behold the Significator both Retrograde, Cadent, Peregrine, and in signs contrary to their respective natures? For then they bring such an absolute mischief as cannot be avoided, nor averted by anything but God alone. And if any shall be born under such positions, he will always be a beggar, let him do what he can; or if any House be built then, no man shall ever live happily, or get money in it; but by losses and crosses his estates and goods shall moulder away, and come to nothing; and his most probable designs strangely frustrated and destroyed, unless the Divine Goodness in mercy interpose.

### 3.3.87. Consideration 87 -- To observe the Novenary of the Moon ...

Original source anchor: `bonatti_146_considerations__ch05__s088`.

ID: BONATTI_146_C087

The 87th is to consider, Novenarium Lunae, which is a thing much to be heeded, for it often hinders the Astrologer from discovering the truth, and leads him into error, not knowing the cause that makes him deceive.

### 3.3.88. Consideration 88 -- What Planet the Moon separates from ...

Original source anchor: `bonatti_146_considerations__ch05__s089`.

ID: BONATTI_146_C088

The 88th is to Consider, The Planet from whom not only the Moon separates, how he is disposed, etc., but the next to whom she is joined, so that there be not above 51 minutes distance between them, the first signifying what is past, the second what is now present, as we have already said, and also look to whom she will next be joined after separation from him with whom she is at present; for he will signify (according as he is disposed) the issue, or what is to come.

### 3.3.89. Consideration 89 -- To observe the Duodenary of the Moon ...

Original source anchor: `bonatti_146_considerations__ch05__s090`.

ID: BONATTI_146_C089

The 89th is to consider, The Duodenariam Lunae, a thing that is observable in many cases, even more than divers things that we have said; for there is greatest danger of mistakes in abstruse considerations, and such as Astrologers, rather through sloth than ignorance, do not regard; whereby they often fall into disgrace and contempt of the rabble, rather than take a little pains.

### 3.3.90. Consideration 90 -- Whether the Lords of the House where the Sun and Moon are, etc., are oriental ...

Original source anchor: `bonatti_146_considerations__ch05__s091`.

ID: BONATTI_146_C090

The 90th is to consider, Whether the Lord of the House in which the Sun is, and of that wherein the Moon is, and also the Lord of the Ascendant be all oriental and in Angles (though that rarely happens), and mutually behold each other from good places with friendly Aspect; for these positions shall signify the greatest good, and most superlative future imaginable. If they shall not be all so disposed the remaining part shall signify prosperity and felicity proportionally as far as they are able, though not in so vast a measure.

### 3.3.91. Consideration 91 -- Whether Mars be in an Angle ...

Original source anchor: `bonatti_146_considerations__ch05__s092`.

ID: BONATTI_146_C091

The 91st consideration is, To observe in Questions or Nativities, whether Mars be in any of the Angles of the Figure, especially in Fixed Signs; or when Scorpio Ascends, for then he destroys all the good signified by that question, or at least much impedes and diminishes it; Unless Jupiter behold him with a Trine or Sextile; for then his malice is mitigated; but yet as Jupiter is either strong or weak.

### 3.3.92. Consideration 92 -- Whether the Significator of death apply to the Native's Significator ...

Original source anchor: `bonatti_146_considerations__ch05__s093`.

ID: BONATTI_146_C092

The 92nd is to observe in Nativities and Questions especially of death, whether the Lord of the House of Death, or Significator of Death, or Lord of the House in which the Lord of the Eighth is posited, applies to the Significator of the Native or Querent, or he to them; because a Planet so affected becomes the destroyer of Life, and kills as well if it be a Fortune as an Infortune, and that whether there be a Reception or not.

### 3.3.93. Consideration 93 -- Of what kind of thing the Question is ...

Original source anchor: `bonatti_146_considerations__ch05__s094`.

ID: BONATTI_146_C093

The 93rd is to consider, If the Question concerns a thing that one would desire of another, or that one would get out of a secret hidden place, whether the Significator of the Querent, or thing inquired after, behold Saturn or is corporally joined to him; or whether Saturn be in the house of the thing inquired after? For then the business will hardly be done, or not without much labour and trouble, and more tediousness than the Querent can imagine.

### 3.3.94. Consideration 94 -- Whether the Significator be Cadent ...

Original source anchor: `bonatti_146_considerations__ch05__s095`.

ID: BONATTI_146_C094

The 94th is to consider, In Questions, etc. whether the Significator of the thing inquired about be Cadent from the Ascendant, or other Angles, or from the house that signifies the thing or business sought after, or its Lord? Or whether he be Retrograde, or in a bad condition with the Sun; or whether there be in the said house, signifying the thing inquired after, a Planet Cadent, or Retrograde, or in such ill condition with the Sun, or in an ill place from him, or ill aspected by him; for any of these things signify a hindrance to the thing, although otherwise the Question seems good and probable.

### 3.3.95. Consideration 95 -- Whether the Planets signifying the thing enquired, joined mutually ...

Original source anchor: `bonatti_146_considerations__ch05__s096`.

ID: BONATTI_146_C095

The 95th is Whether the Planets signifying the thing sought, join mutually with each other; for that signifies it will be done; yet, be not too confident to judge so, till thou hast well weighed the nature of the sign wherein they are joined, whether it be of their own nature; for then it will be easy, otherwise difficulty; or scarce at all.

### 3.3.96. Consideration 96 -- Whether the Significator and Moon be in Angles ...

Original source anchor: `bonatti_146_considerations__ch05__s097`.

ID: BONATTI_146_C096

The 96th is to consider in Questions which seem to show, that what is enquired after shall be perfected, whether the Significator of the thing, and the Moon are in Angles; for if they both be above 25 degrees from Angles, it will not be accomplished; but if one shall and the other shall not be so far off, then it may be done but with difficulty, unless it be a journey; which will speed well enough if the significator be remote from Angles.

### 3.3.97. Consideration 97 -- In what climate before the Question is proposed ...

Original source anchor: `bonatti_146_considerations__ch05__s098`.

ID: BONATTI_146_C097

The 97th is to consider, In what climate thou receivest the Question; for judgment must be varied as the ascensions of countries and climates differ, there being not the order in the ascensions or elevations of signs, in one climate as in another, nor the same Ascendant in one region as in another. (Lilly's note, not Bonatti: Beware therefore of a mistake here, for it will be very unhandsome and blameworthy; for whatever part thou travellest towards, from one region to another, whether from the East to the West, from the North to the South, or contrarily, your Ascendant will be changed from one degree from East to West in Longitude and e contra, and from the North to South, and the contrary. But some jocund fools or monks, in their cups, may arise and say, If your judgments are changed according to the situation of Nations they are false. But there is no talking to such brutes, they neither understand nor believe, nor is anything probable to them: Yet there are some very learned men amongst them, such as 'Conradus Brixiensis, 'a preaching Friar, who excellently understands Art and practiseth it honestly. Want of heeding what I have said hath made Astrologers to err, and I doubt doth so still, for right judgments cannot be given but by the Ascendant and other Houses, and therefore, if these vary, those must do so too. Therefore you should have Tables of Elevation for every Climate and Region; yet it is more difficult to find out the difference of one climate from another, than of one Region or country from another, according to the Longitude; for if thou hast tables of the elevation of the signs in any region from East to West, thou mayst by guess find the elevation in another, which way thou pleasest, either towards the East or West, according to the same climate, by taking the difference, but in divers climate thou canst not so easily conjecture.)

### 3.3.98. Consideration 98 -- Whether the meaning of the Question be signified by conjunction or aspect ...

Original source anchor: `bonatti_146_considerations__ch05__s099`.

ID: BONATTI_146_C098

The 98th is to observe, Whether if what appears by the sign likely to be effected, be signified by the planets by corporal conjunction, or aspect or translation of Light? If by either of the two first the thing will be effected by the Querent, and the party enquired of, without any third person intermeddling; but if by the last it shall be done by ambassadors, friends, or some person interposing himself; and it shall be brought to pass by a person or thing signified by that House whose Lords translate the lights as aforesaid. Thus if it be the Lord of the second, it will be done by expenses, or a piece of money; and if by the third, by some brother or the like; if by the fourth, by the Father, etc., according to the respective signification of each House.

### 3.3.99. Consideration 99 -- What the issue of the Question will be ...

Original source anchor: `bonatti_146_considerations__ch05__s100`.

ID: BONATTI_146_C099

The 99th is to consider well In Questions, Nativities, etc., what will certainly come of them; for sometimes by the Figure, a thing seems likely to be absolutely done; but is not wholly, but in part; sometimes it is wholly perfected, and sometimes neither wholly nor in part: upon which account astrologers are often blamed, and scarce know how to excuse themselves, not knowing how this comes to pass, being a difficult point, and of a most subtle disquisition; so that the ancients would not meddle with it, save only the most honoured "Albumazar" said something more than the rest, whose judgments I have found more efficacious and correct than others, though 'Ptolemy', the great explainer of this science, must be acknowledged more curious than the rest. Now that which I say is the consideration of certain Fixed Stars: (Coley's note, not Bonatti: Note that these fixed stars are now removed many degrees forwards in the Ecliptic than they were in the time of Bonatus; in respect of Longitude, which ought to be carefully considered by the industrious Astrologer, which I shall name, whereof some are of the nature of the Fortunes, and perfect those things with them not like to be perfected by the significations of the Planets; others are of the nature of the Infortunes, which suffer not things to be perfected according to the Planets' significations: of which latter there are some in every sign, as in Bonatus's time there were two in the Head of Aries that is one, in 13 degrees 45 minutes the other in 14 degrees 45 minutes, and [these] are southern, and of the nature of Saturn and Mars. In Taurus are six stars, the first in 9 degrees 55 minutes; the Pleiades, which yet are called and counted but as one, and are of the nature of Mars and the Moon; another in 13 degrees 02 minutes another in 14 degrees 45 minutes called the Devil, another in 15 degrees, called the Devil's Head, another in the belly of Taurus, 19 degrees 15 minutes called Aldebaran, which are all of the nature of Mars and Mercury. In Gemini there is one in 8 degrees, called the "Shoulder of the Dog," of the nature of Mars and Saturn; another in 10 degrees 15 minutes of the nature of Mars, called the "Warrior"; another in 17 degrees 55 minutes; another in 18 degrees 52 minutes, called "the Witch," of the nature of the Sun and Mars. In Cancer, there is one in 2 degrees 03 minutes, called the Camel, of the nature of Saturn and Moon; another in 7 degrees 55 minutes; another in 13 degrees, called the Western Camel, of the nature of Sun and Moon; another in the same degree, called the "Foot of the Dog," of the nature of Saturn; and another in 17 degrees 55 minutes of the same nature. In Leo there is one in 15 degrees 55 minutes of the nature of Saturn. In Virgo two, one in 7 degrees 11 minutes of the nature of Mars, and the other in 15 degrees, of the nature of Saturn. In Libra one in 26 degrees, of the nature of Saturn. In Scorpio three, one in 1 degrees 03 minutes; another in 8 degrees 07 minutes, another in 9 degrees, all of the nature of Mars. In Sagittarius two small ones, one in 19 degrees 02 minutes the other in 21 degrees 02 minutes of the nature of Saturn. In Capricorn two, one in 27 degrees 02 minutes, the other in 29 degrees 05 minutes, both of the nature of Saturn. In Aquarius one in 9 degrees 04 minutes of the nature of Mars and Saturn. In Pisces one in 4 degrees 07 minutes of the nature of Mars and Mercury. All these stars are hurtful and malevolent, hindering and destroying things after they seem probable to be accomplished, and therefore to be avoided as much as possible. Here 'twill not be superfluous but very convenient to insert a table of the fixed stars that have small latitude, as they are now placed, or rectify them for some succeeding years.)

### 3.3.100. Consideration 100 -- To observe the Benevolent Fixed Stars ...

Original source anchor: `bonatti_146_considerations__ch05__s101`.

ID: BONATTI_146_C100

The 100th Consideration is, To observe the Fixed Stars assisting and promoting the accomplishment of things, which are thus situated. In Aries there are two, one in 5 degrees 06 minutes, of the nature of Jupiter and Venus, another in 26 degrees 01 minutes of the nature of Jupiter. In Taurus three, one in the 1 degrees 03 minutes, another in 8 degrees 07 minutes, and the last in 9 degrees 01 minutes, all of the nature of Venus. In Gemini are two stars one in 19 degrees 02 minutes, the other in 21 degrees 08 minutes, both of the nature of Jupiter and of the second magnitude. In Cancer likewise two, one in 2 degrees 02 minutes, the other in 29 degrees 05 minutes, both of the nature of Jupiter. In Leo one in 9 degrees 04 minutes, of the nature of Jupiter and Venus. In Virgo one in 4 degrees 07 minutes, of the nature of Jupiter and the Moon. In Libra two, both of the nature of Jupiter and Venus, one in 13 degrees 45 minutes, the other in 14 degrees 45 minutes. In Scorpio four, one in 9 degrees 55 minutes, another in 13 degrees 01 minutes, a third in 14 degrees 45 minutes, the last in 19 degrees 15 minutes, all of the nature of Jupiter. In Sagittarius two, one in 10 degrees 15 minutes, the other in 7 degrees 55 minutes, both of the nature of Jupiter. In Capricorn three, one in 2 degrees 03 minutes, another in 7 degrees 55 minutes, both of the nature of Jupiter. In Pisces two, one in 7 degrees 11 minutes of the nature of Venus, the other in 14 degrees 59 minutes of the nature of Jupiter. Wherefore always when thou findest the signification in a corporal conjunction with any of these, thou mayst pronounce happiness and a good end. (Merge note: the planet names Jupiter, Venus, and the Moon in this consideration replace the letters V, T, and R, which are the astrological symbols for those planets printed in a symbol font.)

### 3.3.101. Consideration 101 -- Which is the Killing Planet or destroyer of Life, etc.

Original source anchor: `bonatti_146_considerations__ch05__s102`.

ID: BONATTI_146_C101

The 101st Consideration is, To mark in Nativities or Questions, which Planet is the cutter-off of life or years, or hinderer of a thing from being done; for he it is who destroys the life of the Native, etc., who is strongest in testimonies of dignities or power. Yet Messahala concealed this, and discovered the secret only to a certain scholar of his, who out of pride appropriated the same to himself. Now after thou hast found who is this destroyer, etc., then see to whom the Lord of the Ascendant or the Moon is joined (who participates in signification of everything, as we have said before), or the Lord of the thing enquired after, and Lord of the house of the Moon, or one or more of them; for if it be joined to a planet Retrograde or Combust, or cadent from the Ascendant, or any other Angle, or to any of the Infortunes who doth not receive him; or is afflicted by an Infortune, which cuts off the light of the significator: the thing is destroyed, and so the years of the Native are diminished and he lives not long. Further, If the Lord of the Ascendant, or the Moon, or the Lord of the thing enquired after, be joined to a Planet who is free from the conjunction of the Infortunes, and so is safe as to himself, but is joined to another Planet afflicted, some of the aforesaid ways, the matter shall be brought to nought, even after it seems accomplished, and the Native's life shall be suddenly cut off, when there is all the probability that may be of the contrary: and this will also happen though there be no conjunction with the killing Planet, if only the significator or Moon be afflicted in manner aforesaid.

### 3.3.102. Consideration 102 -- How to find what it signifies ...

Original source anchor: `bonatti_146_considerations__ch05__s103`.

ID: BONATTI_146_C102

The 102nd Consideration is, Of things signified, how they shall be found or known, and from what significator they are to be taken? Which must be from the significators of the querent, and of the thing Questioned or enquired after: which two significators, if they shall be joined together with the Moon it signifies wholly and absolutely the effect of the thing; if not joined, then the contrary. And from the conjunction of the significators we ought to know why, or by what the question is made. And by the Lord of the House in which such conjunction happens, we know of what the question will be, or the end thereof; for if that be a Fortune it will be good, according to the condition and signification of such Fortune, and the House wherein he is, and signification of the Lord of that House and of the place in which the Lord is posited of that House wherein itself is. But if it be an Infortune, it will be bad, according to the signification of the Infortune, and such other positions as aforesaid. If the Lord of the House or Exaltation, or of any two smaller Dignities, casts an aspect, or there be a translation of Light, you may know by that the question shall be brought to pass: but if there be none of these it cannot be precisely known, but it will be by or from a cause not yet discovered: and by the aspects of the Fortunes or Infortunes may be known what will be the effects.

### 3.3.103. Consideration 103 -- In what House the Part of Fortune is ...

Original source anchor: `bonatti_146_considerations__ch05__s104`.

ID: BONATTI_146_C103

The 103rd Consideration is, To mind in Nativities and general Questions in what House the Part of Fortune happens; for from the things signified by that House will the Fortune or gain of the Native or Querent arise, if the same be well disposed, otherwise the same will be cause of his misfortune and loss.

### 3.3.104. Consideration 104 -- Whether the significator be in his 7th House ...

Original source anchor: `bonatti_146_considerations__ch05__s105`.

ID: BONATTI_146_C104

The 104th Consideration is, To observe in Nativities and general Questions whether the significator of the Native or Querent be posited in the Seventh from his own House, or in Opposition to the Lord of the Ascendant; for he will not in such case signify gain from the things signified by that House, but rather expense and loss. (Later footnote, not Bonatti: In horary questions should the Querent be unmarried an infortune in the Seventh house would then of course affect him through or by means of his open enemies, partners, or other matters or things ruled by that house.)

### 3.3.105. Consideration 105 -- Whether the Infortune unfortunate be in the 7th ...

Original source anchor: `bonatti_146_considerations__ch05__s106`.

ID: BONATTI_146_C105

The 105th Consideration is, To observe in Nativities or general Questions, whether that an Infortune, unfortunate be in the Seventh? for that signifies that the Native or Querent shall not live in peace or any delight with his wives, sweethearts, or companions, but will perpetually have brawls and quarrels with them: .it seldom happens otherwise from such a position.

### 3.3.106. Consideration 106 -- Whether a Fortune fortunate be there ...

Original source anchor: `bonatti_146_considerations__ch05__s107`.

ID: BONATTI_146_C106

The 106th Consideration is, To consider in Nativities and general Questions, it a Fortune fortunate, and in no way afflicted be in the Seventh? for then the Native or Querent shall be happy in good wives and associates, yet shall have many rivals and persons that hate him, but rather out of envy than cause, so that he shall seldom bring his enterprises and designs to pass, without much labour and trouble.

### 3.3.107. Consideration 107 -- Whether Mars be in the 2nd or 10th ...

Original source anchor: `bonatti_146_considerations__ch05__s108`.

ID: BONATTI_146_C107

The 107th is, To consider in Nativities and general Questions, whether Mars be in the 2nd or in the 10th, and well disposed; for it denotes that the Native or Querent shall gain a Fortune or Estate by those persons that deal or work in Iron and Fire, as Smiths, Furnacemen, Glassmen, etc.: or in Victualling or keeping Inns, Taverns, etc.: but if Mars be weak or afflicted, loss and damage from all those.

### 3.3.108. Consideration 108 -- Whether any Planet behold two Houses ...

Original source anchor: `bonatti_146_considerations__ch05__s109`.

ID: BONATTI_146_C108

The 108th is, To consider, If neither of the Planets beholds two Houses? For his virtue and fortitude shall be in that wherein he hath most dignities, and which is most proper for him, and the thing he signifies.

### 3.3.109. Consideration 109 -- Whether the Lord of the 5th, be in the 7th, afflicted ...

Original source anchor: `bonatti_146_considerations__ch05__s110`.

ID: BONATTI_146_C109

The 109th is, To consider whether the Lord of the Fifth be in the Seventh afflicted? For then the Native will never be happy at Feasts or Banquets; either be averse from or slighted at such meetings, or some affront put upon him; nor will he ever go neat in his clothes, nor get any credit by them.

### 3.3.110. Consideration 110 -- Whether Scorpio ascend ...

Original source anchor: `bonatti_146_considerations__ch05__s111`.

ID: BONATTI_146_C110

The 110th is, To consider in Nativities, whether Scorpio ascends? for such a Native is never like to get any great preferment in the Roman Church: because Cancer (the Exaltation of Jupiter, natural significator of Clerks (priests, parsons, etc., etc.)), will then be in the 9th House, which signifies the Church, and Jupiter is an enemy to Mars, who is Lord of the Ascendant.

### 3.3.111. Consideration 111 -- Whether South Node be in the 7th ...

Original source anchor: `bonatti_146_considerations__ch05__s112`.

ID: BONATTI_146_C111

The 111th is, To consider in Nativities and Questions especially of Lawsuits and controversies, whether the South Node be in the Seventh? For that signifies damage or overthrow to the Native's enemies and prosperity to the Native or Querent, because the North Node will then be in the Ascendant. If it be in the 8th it denotes the decay and loss of their estate or substances, and increase of the Native's. In the third, prejudice to the Native's Brethren. In the fourth, to his Parents. In the fifth, to his children. In the sixth, to his servants. In the ninth, to his journeys. In the tenth, to his preferment. In the eleventh, to his Friends. In the twelfth, to his cattle of the greatest sort, etc. And so to all other things signified by each House respectively: so do Saturn and Mars also, but not so much. Likewise it is observable that other ill positions may make void the said significations, but not so much as Saturn and Mars, unless they themselves are significators of the mischief, and then much of their malice is abated.

### 3.3.112. Consideration 112 -- If Virgo ascend ...

Original source anchor: `bonatti_146_considerations__ch05__s113`.

ID: BONATTI_146_C112

The 112th is strictly to examine and regard in every Nativity or Question, the Ascendant; for whosoever shall have Virgo ascend and Mercury in good condition, or at least not afflicted; if he study and practice Physic he shall have success and do great cures, but shall be unhappy in his salary or profit thereby; not being able to get his fees of most of his Patients; and besides, shall be unhappy in Lawsuits. But if he follow the Law, he shall be unfortunate in all his business, and slighted; his words, though never so prudent, not regarded, no not by them for whose advantage he speaks, but a fool's discourse preferred, and whatever he meddles in shall turn out untoward, and people be his enemies without cause, and asperse and scandalize him, they know not why. But far otherwise will it be if Sagittarius, Taurus, or Pisces ascend and Jupiter, Venus and Mercury, shall be in the Ascendant, or if Jupiter and Venus shall happen to be in "Zaminium", or the heart of the Sun, whatever the Ascendant be the native shall be admired as a Prophet, and all his words received as Oracles, or the dictates of destiny.

### 3.3.113. Consideration 113 -- Whether any of the Infortunes be in the 9th afflicted ...

Original source anchor: `bonatti_146_considerations__ch05__s114`.

ID: BONATTI_146_C113

The 113th Is To consider, Whether either of the Infortunes be in the 9th House, and without Dignity? for then the Native or Querent shall be often blamed and accused, and that without cause, as much as for one, But if a Fortune be there well affected (especially having Dignity there) he shall on the other side be praised, applauded, and honoured, whether there be cause or reason for it or no.

### 3.3.114. Consideration 114 -- Whether a Fortune be Lord of the 8th ...

Original source anchor: `bonatti_146_considerations__ch05__s115`.

ID: BONATTI_146_C114

The 114th Is To consider, Whether the Lord of the Eighth be a Fortune, and in the Second? for then the Native or Querent shall gain considerably by the goods of people deceased, of his enemies, and by his wives, especially if such planet shall be free from Impediment or have Dignities there. But if an Infortune be there, it signifies loss and decay of the Native's estate, unless he have dignities there and be otherwise well affected, and in good condition, for then it will be little or no prejudice; but without dignities, and in an ill state, it wholly and totally destroys and ruins all hopes of estate.

### 3.3.115. Consideration 115 -- Whether the 8th or its Lord be afflicted ...

Original source anchor: `bonatti_146_considerations__ch05__s116`.

ID: BONATTI_146_C115

The 115th is To consider, Whether the Eighth House, or its Lord be afflicted? For then shall the Querent or Native be damnified, and lose an estate by the death of a wife, which she enjoyed for life or the like.

### 3.3.116. Consideration 116 -- Which of the Houses are afflicted ...

Original source anchor: `bonatti_146_considerations__ch05__s117`.

ID: BONATTI_146_C116

The 116th is, To consider which of the Houses, or their Lords are afflicted, or under impediment? For that signifies that hurt and damage will accrue to the Native, by reason of the things signified by that House: and so on the contrary, if they are Fortunes, good and advantage from the same things.

### 3.3.117. Consideration 117 -- In which House the South Node is ...

Original source anchor: `bonatti_146_considerations__ch05__s118`.

ID: BONATTI_146_C117

The 117th is to consider, If the South Node be in the Fourth; for that signifies, that whatever the Native or Querent shall get shall be squandered away, and come to nothing; and wherever it is, it signifies damage to the Native in and from that House represented.

### 3.3.118. Consideration 118 -- In which House a Fortune fortunate is ...

Original source anchor: `bonatti_146_considerations__ch05__s119`.

ID: BONATTI_146_C118

The 118th is, to consider in what House a Fortune shall be fortunate and strong, well disposed, and not afflicted; for in and by these persons or things by that House signified, shall the Native or Querent gain profit, and make his fortune; and so on the contrary of a House that is afflicted.

### 3.3.119. Consideration 119 -- If the Lord of the 2nd be in the 7th ...

Original source anchor: `bonatti_146_considerations__ch05__s120`.

ID: BONATTI_146_C119

The 119th is to consider, If the Lord of the second be in the seventh, and the Seventh be in Aries, Scorpio, Capricorn or Aquarius; for then the Native's enemies shall easily take away his goods and right: and if he associate himself with persons, they shall rob him: and his wife or mistress shall cheat him, and steal whatever she can from him: unless the Lord of the Ascendant be in Trine or Sextile to the Lord of the Seventh, or in other Aspects with reception.

### 3.3.120. Consideration 120 -- Whether any of the Lords of the 3rd, 4th, 5th, 6th, 9th, 10th, 11th or 12th be in the 7th ...

Original source anchor: `bonatti_146_considerations__ch05__s121`.

ID: BONATTI_146_C120

The 120th Consideration, is to observe whether the Lords of any of these Eight Houses, viz., the 3rd, 4th, 5th, 6th, 9th, 10th, 11th, or 12th, be in the 7th? for which soever of them is there, the person by him signified will prove the Native's enemy, unless a perfect reception, with some good aspect as Trine or Sextile intervene. Yet a Square or Opposition with Reception will abate the enmity, but not wholly prevent it. Thus if it be the Lord of the 3rd, his Brethren will prove his enemies; if of the 4th, his Parents; if of the 5th, his Children, etc., nor shall he gain of or by them so much as he shall lose another time; or if any of them sometimes appear kindly, it will be but from the teeth outward, and for their own ends, etc.

### 3.3.121. Consideration 121 -- Whether the Moon be in the 8th ...

Original source anchor: `bonatti_146_considerations__ch05__s122`.

ID: BONATTI_146_C121

The 121st is, Whether the Moon be in the 8th and the Lord of the Ascendant in the Ascendant; 2nd, or 12th, Retrograde? For then the Native or Querent will not be Fortunate, nor have any luck at playing at dice or any other gaming.

### 3.3.122. Consideration 122 -- Whether the Part of Fortune be in the first 10 degrees of the 4th house ...

Original source anchor: `bonatti_146_considerations__ch05__s123`.

ID: BONATTI_146_C122

The 122nd is, Whether the Part of Fortune be in the first 10 degrees of the 4th House, with the North Node, the Moon, Venus and Jupiter, and they direct? -- for that signifies that the Native shall be lucky in discovering and finding out hidden treasure. If it be in the second 10 degrees, or but with two of the said Planets, he shall find some, but not in so great quantity. In the last 10 degrees, and with but one less, and yet a considerable parcel; and if only the Part of Fortune be there not afflicted, then a small quantity. If the Sun behold it with a Trine or Sextile, it will be Gold uncoined; if the Moon, Silver; if Jupiter, a mixture of Gold and Silver, etc. If Venus, precious stones, Lockets, and for the most part Women's Ornaments. But if they be Retrograde, he shall discover the treasure, but not for himself, another shall get the profit. If the Lord of the 8th behold the Lord of the Ascendant with a square or Opposition, the finder shall die by reason of it; but if it be with a Trine or Sextile, he shall only catch some small disease or sickness. If the South Node be there instead of the North Node, he shall find it, but it shall be taken from him; he shall find it, but it shall be taken from him; or being ignorant what it is, he shall give it away almost for nothing; and if the Moon be then separated from the Lord of the Ascendant and joined to an Infortune that afflicts her, he to whom it is so given shall have little profit by it. If Mars or the Lord of the Eighth behold the Lord of the Ascendant, they that take it from him shall kill him. But if Mars and Saturn shall be in the place of Jupiter and Venus, the business will be only brass or copper or lead, and if the Lord of the Ascendant be with them, the discoverer is wearied with it, whatever it be, whether vile or precious.

### 3.3.123. Consideration 123 -- Whether the Sun and Moon be in conjunction ...

Original source anchor: `bonatti_146_considerations__ch05__s124`.

ID: BONATTI_146_C123

The 123rd Consideration is, to observe in Nativities or Questions: Whether the Sun and Moon are in Conjunction in one and the same minute, both according to Longitude and Latitude, and any of the Fortunes in the Ascendant that is within 15 minutes above the cusp thereof, or 24 minutes below it; for that signifies that the Native shall be happy in getting a great estate and heaping up of money; but if they be only in exact Conjunction to Longitude, and not according to Latitude, and their distance one from the other be within 15 minutes; he will still be fortunate in acquiring substance; but so much the less, by how much the further such distance is and so proportionately. If they happen to be above 15 minutes distance, the same thou mayst conclude if the Moon shall be ill the very minute of Opposition to the Sun, and a Fortune be in the seventh, which signifies the estate of the Querent or Native in respect of his wives, companions, or enemies. And if at that time of birth Taurus ascend, and the Moon be there, or the very minute ascending, or Leo ascending, and the Sun in the minute ascending, and not afflicted by if either of the Infortunes, it signifies that the Native shall get much money, and come to great preferment and honour; but either of the Infortunes be in the said places instead of the Fortune, it denotes loss and destruction of estate to the Native or Querent by or on the occasions aforesaid.

### 3.3.124. Consideration 124 -- To observe the Significator of substance ...

Original source anchor: `bonatti_146_considerations__ch05__s125`.

ID: BONATTI_146_C124

The 124th Consideration is, to regard in Nativities and Questions, the Significators of the Querent's and Native's estate and also of his preferment, calling or profession; which thou mayest take to be the Lord of the Tenth, or of the Ascendant, if the other shall not be fit to signify the same; for if the Lord or Almuten of the l0th, be with the Light of Time or erect and tall from it, and distant 60 degrees or upwards even to 90 degrees: if it be one of the Superiors, or 30 degrees if it be one of the Inferiors, and in the Angle of the Tenth, or in the Ascendant within 30 minutes above the cusp, or a degree and a half below it, and not afflicted; it signifies that the Native shall attain to the Dignity and profession of his Ancestors, and not exceed it, yet shall be more skilful, excellent, and perfect therein than any of them; but if there be in either of the said Angles any of the aforesaid helping and fortunate Fixed Stars with the Planet of Fortune or any of the Planets, he will far surpass his forefathers in dignity. And if such Fixed Stars shall be of the first Magnitude and sole Significators, the Native or Querent shall be raised to vast honours and riches, almost inestimable: which if beheld by the Lord of the Ascendant, then his fame and honour lies in his own person; if by the Lord of the 2nd, in his riches; if by the Lord of the 10th in his offices, command, or empire; and this though in never so poor and vile people; the meaner their condition was, to so much the greater height shall they arrive. But this shall not endure long, for they seldom go beyond 27 or 30 years. And look, how much the more sublime was their fortune, by so much the more grievous, miserable, and calamitous shall be their fall: for they shall die an ignoble filthy death, or if they escape it, the same shall happen to their next successor.

### 3.3.125. Consideration 125 -- To note what sign ascends ...

Original source anchor: `bonatti_146_considerations__ch05__s126`.

ID: BONATTI_146_C125

The 125th Consideration, is to observe in Nativities or Questions what sign ascends: if it be the sign of a Planet that hath two Houses, the exercise or troubles of the Native or Querent shall be chiefly in those things signified by the other House of the said Planet, which shall lightly happen to him and for the most part through his own means. As if the Ascendant be in Aries, he shall be excused in those things as shall be in the cause of his own death or fall because Scorpio the other House of Mars will be then in the Eighth House: but if Mars be well disposed and the Part of Fortune happen in the Eighth he shall be very fortunate in all things signified by that House. If Taurus ascend he shall be exercised in those things as shall cause his own weakness, because Libra which is the other House of Venus will be then the Sixth House. But if Venus be well disposed, and Part of Fortune in the Sixth, he shall be most lucky in things appertaining to the Sixth House. If the Ascendant be in Gemini he shall be exercised in such things as shall occasion his being taken; because Virgo, Mercury's other House, will be on the fourth; but if Mercury be well disposed and Part of Fortune in the fourth, he will be prosperous in things belonging to the Fourth House. If Virgo ascend, he will be exercised in things that will gain him honour and power, because Gemini, Mercury's other House, is in the tenth. If Mercury be then in Conjunction with the Part of Fortune and in the Ascendant, he shall acquire as it were a king's revenue. But if Mercury be in the tenth with the Part of Empire, fortunate and strong, he shall undoubtedly obtain a Kingdom or supreme command; and if this Part of Fortune and the Moon be also in the Tenth, he will be a mighty Prince infallibly. If Libra ascend, he shall be exercised in things that shall hasten his own death, because Taurus the other House of Venus will be then in the Eighth. But if Venus be well disposed and the Part of Fortune in the Eighth he will be lucky in things represented by the Eighth House: and so of any other sign. Scorpio ascending the Native or Querent shall bring diseases on himself because Aries is the sixth. Sagittarius ascending, he shall fool himself into captivity because Pisces is on the Fourth. Capricorn ascending, he shall gain much by his industry, for Aquarius is then on the Second House. But if Saturn be ill disposed he shall squander away and waste his own substance idly. If Aquarius ascend he shall procure himself many secret enemies. Because Capricorn will be then in the Twelfth House. If Pisces ascend, he shall raise himself to honour, etc.

### 3.3.126. Consideration 126 -- Whether Mercury be Significator in a Nativity ...

Original source anchor: `bonatti_146_considerations__ch05__s127`.

ID: BONATTI_146_C126

The 126th consideration is, to take notice in Nativities and Questions, whether Mercury be significator wholly or in part, fortunate and strong and in Capricorn or Aquarius? For then the Native shall be of profound and piercing wit, and great understanding; one that shall dive into the bottom of things, and see from the beginning what the issue will be; and so much the more if Saturn fortunate shall behold Mercury with a good aspect, especially if Mercury be in Aquarius, which is the delight of Saturn; and still more if a Fortune shall be with Mercury, and he with one of the propitious Fixed Stars. But if Mercury be in Aries or Scorpio, the Native will be bold, Perfidious, inconstant, arrogant, and yet quick of apprehension; rather nimble to repeat or find out things said by others than invent them himself.

### 3.3.127. Consideration 127 -- Whether the Lord of the Ascendant at Birth be an Infortune ...

Original source anchor: `bonatti_146_considerations__ch05__s128`.

ID: BONATTI_146_C127

The 127th Consideration is, to observe in Nativities, if the Lord of the Ascendant be Saturn or Mars, and sole Lord of the Nativity, without any Fortune partaking in the dominion, the taste or smelling of the native or his complexion shall not be like those of other men, for if it be Saturn he shall delight in sour or insipid things, as 'Halion Ptolemy' avers; if it be Mars, in sharp and bitter, flesh half stinking, wine dead, and pallid aloes, snuffs of candles, dung, etc., as also with filthy, dirty, unhandsome women; more than in others; or if it be a woman, in the homeliest men, etc.

### 3.3.128. Consideration 128 -- Whether the Ascendant be a Sign resembling man ...

Original source anchor: `bonatti_146_considerations__ch05__s129`.

ID: BONATTI_146_C128

The 128th Consideration is, in Nativities, whether the Ascendant be a human sign or the Lord of it in a human sign? For that signifies the native an honest, sociable, and neighbourly man, more especially if both happen together. But if the Ascendant carry the similitude of some creatures which men use to labour with, as Aries, Taurus, the last part of Sagittarius and Capricorn, the Native is very submissive and humble to men, yet very sociable. But if it be a sign half-feral, as Cancer and Pisces, he will be yet less sociable; but if it be a feral, furious or savage sign, as Leo and Scorpio, he will be of a brutish temper, delighting in the woods, hunting and living upon spoils and rapine; caring not to associate himself with men, so that he seldom remains long with his own Parents or nearest Relations.

### 3.3.129. Consideration 129 -- Whether the Moon be in opposition to Sun and with nebulous stars ...

Original source anchor: `bonatti_146_considerations__ch05__s130`.

ID: BONATTI_146_C129

The 129th Consideration is, to observe in Nativities, whether the Moon be in Opposition to the Sun, with any of the stars called "cloudy" which are 'Althazaic', and the "Head of Gemini,' or in a place called 'The Place of Falling into the Water,' which Aquarius spouts forth, or the drops of the Lion, said to be near his heart, and others which by reason of their mixture with each other do not shine distinctly (nebulous stars). For when the Moon shall not be above 10 minutes' distance from them, according to Longitude and Latitude, it seems unavoidable that the native shall have diseases in his eyes; not to be remedied by any human help or medicine. If the Moon be then Occidental in an Angle and Mars and Saturn likewise Occidental, not far distant from her, or opposing the Sun in any of the Angles: it signifies that the native shall be blind of both eyes at his death; nor does there appear any way whereby it may be prevented; but if it be not of luminaries, but only one, he shall lose but one eye, and if it be the Sun and a man the right eye, if a woman the left eye: but if it be the Moon and a man, the left eye; but if a woman, the right eye.

### 3.3.130. Consideration 130 -- Whether the Moon be with Mercury ...

Original source anchor: `bonatti_146_considerations__ch05__s131`.

ID: BONATTI_146_C130

The 130th Consideration is, to regard in Nativities whether the Moon be joined with Mercury by Body or Aspect, or there be a translation of light by any planet between them? If there be nothing of this and the sign ascending be neither of the nature of Mercury or the Moon; and Saturn in a diurnal nativity and Mars in a nocturnal, and one be in an Angle, the native will be mad, distracted, troubled with fits, a fool or at least exceedingly forgetful, unless a Fortune very strong shall at the same time behold the Ascendant, Mercury, or the Moon: and so much the worse if the Angle wherein such Infortune is, happen to be Cancer, which is the exaltation of Jupiter, or Virgo the exaltation of Mercury, or Pisces the exaltation of Venus. The reason is because the Moon in Nativities is the general Significatrix of the native's Person; and the Planet with whom she is joined of his faculties and powers; and therefore if she be corporally joined or applying to such Planet, the native will prove of good understanding, and very well retain his senses and intellectuals. And if Mercury be in Capricorn or Aquarius, not afflicted, but in good condition, the native will be of an exceeding wit, and a great Philosopher, and if Jupiter and Venus be in (Zamini Solis) he will prove a Hermit or kind of Prophet, whose words shall be received as Oracles beyond those of other men.

### 3.3.131. Consideration 131 -- Whether in a Man's Nativity the Luminaries be in Masculine Signs ...

Original source anchor: `bonatti_146_considerations__ch05__s132`.

ID: BONATTI_146_C131

The 131st Consideration is, To take notice of the Nativity of a man, whether the Sun and Moon be both in Masculine Signs, or both in one Masculine Quarter or one Masculine Sign; for if so, it signifies that the native's acts and temper shall be naturally such as belong to men. But in a woman's Nativity, the Luminaries so disposed, make a kind of Virago, one that shall despise men, and obtrude herself into their affairs; and such a one, if she marry, will be sure to wear the breeches. If Venus and Mars shall be both in Masculine signs, the native will be moderately affected towards the delights of Venus, and use them according to nature and law; but if they happen to be Oriental, he will be more fallacious and immoderate, inclinable to incest, sodomy, etc. But if they be Occidental and in Feminine Signs, his spirits will be nasty and brutish; and so much the more, if Saturn cast any Aspect to them. But if it be a Woman, and Mars and Venus Oriental and in Masculine Signs, she will abhor men's embraces, and take no delight therein, but rather please herself with some little wantonness with persons of her own sex. But if Mars and Venus be in Feminine Signs and Occidental, she will love and take delight in men's kindness. And Ptolemy in his Centiloquium affirms, That if Venus be joined with Saturn in a Nativity, and have Dignities in the Seventh, the Native shall be somewhat faulty and untoward in his venereal caresses.

### 3.3.132. Consideration 132 -- Whether Mars be corporally joined to a Fixed Star of his own nature ...

Original source anchor: `bonatti_146_considerations__ch05__s133`.

ID: BONATTI_146_C132

The 132nd is to mark in Nativities, Whether Mars be corporally joined with a certain Fiery star of his own nature in Taurus, called 'Algol' (Later footnote, not Bonatti: CAPUT ALGOL (Beta Persei), a star of the 2nd magnitude, now in 24 degrees 17 minutes of Taurus of the nature of Saturn and Jupiter. It is held to be the most unfortunate, violent and dangerous fixed Star in the heavens), so that they are not above 16 minutes asunder, Mars applying thereunto and the Lord of the House wherein the Luminary, for the time ruling is pointed, which is called the Lord 'Anaubae'; or of its Exaltation, and two others of its Dignities, and shall be in Opposition or Square of Mars, and neither of the Fortunes shall behold the Ascendant, nor be pointed in the 8th House; it undoubtedly signifies the native shall be beheaded. And if Mars shall not be distant from it in Latitude above 6 minutes, it will infallibly happen so; not to be avoided but by God alone.

And though a Fortune, Retrograde, or Combust should behold the Ascendant, yet it will scare preserve him from beheading: only in such cases it may happen not to be occasioned by his own fault: for a Fortune in such a case not impedited, may save him from such an ill death, and permit him to die in his bed, but then it will be of some capital disease, proceeding from a hot house, and this before he comes to be fifty years of age. But if Mars shall not be thus affected, yet if an Infortune be in the 8th, the Native shall come to an untimely or ignominious end; but if a Fortune be there in good state, he shall expire naturally; but if such Fortune be afflicted, he shall die of some mischance coming upon him. (Lilly's note, not Bonatti: Ptolemy in his 'Centiloquium' tells us, "That if the Light of the Time shall happen to be in the Mid-heaven (I say in the conditions aforesaid) such native shall be hanged. If either of the Infortunes be in Gemini, and the other in Pisces, his hands or feet shall be cut off according to the signification of the sign wherein the Planet is posited which is most malevolent. If Mars be in conjunction with the Lord of the Ascendant in Leo, and hath no Dignities in the Ascendant, nor neither of the Fortunes in the 8th, the native shall be burnt to death; and if Mars be then Retrograde, Combust, or in his Fall, it will be for some crime, otherwise by mischance or unjustly. Ptolemy saith that, If Saturn, in a Nativity, be in the mid-heaven and the Planet to which he is "Anauba" (a Dispositor) be in opposition to him, and a dry sign on the cusp of the Fourth, the native shall be knocked on the head, or die by some ruins falling on him; but if a moist sign be there he shall be drowned; but if it be an human sign, he will be strangled. If Mars or Saturn be in the Ascendant at birth, and Peregrine, the native shall have a scar or mark on his head or face; if the Infortune be afflicted, Combust or Retrograde, the same will be very deformed, and much disfigure him, otherwise not.")

### 3.3.133. Consideration 133 -- Whether Gemini or Sagittarius ascend ...

Original source anchor: `bonatti_146_considerations__ch05__s134`.

ID: BONATTI_146_C133

The 133rd consideration is, To mark in Nativities, whether Gemini or Sagittarius ascend, and whether its Lord be well disposed, that is, fortunate and strong, and likewise the Moon; for that signifies that if the native live, he will get great riches. If Virgo or Pisces ascend and its Lord or the Moon be well affected, he shall get money and lay the same out well, and live splendidly, being beloved for his generosity and bounty. But in the other case where the Ascendant is Gemini or Sagittarius, he will not be so liberal, but very frugal and sparing; besides, he who hath Gemini or Virgo for his Ascendant may lose his estate and come to want; but he that hath Sagittarius or Pisces shall never lose his means, nor fall into poverty. If Aries, Scorpio, Capricorn, or Aquarius ascend, the native will be miserably covetous. If Jupiter behold the Ascendant, he may somewhat mitigate the sordid humour, but will not wholly prevent or take it away.

### 3.3.134. Consideration 134 -- Whether Mars and Venus be in the 6th ...

Original source anchor: `bonatti_146_considerations__ch05__s135`.

ID: BONATTI_146_C134

The 134th is, to mind in Nativities, whether Mars or Venus be in the Sixth, and likewise well disposed? for that signifies that the native shall be not really fit for Physic, and grow a perfect doctor in every part of the Art. If Mercury be in conjunction with Venus and she Retrograde, he will make naturally a good singer; but if Mercury be in the Twelfth not afflicted, he will be studious and famous in most sciences, especially Philosophy.

### 3.3.135. Consideration 135 -- Whether the Lord of the Ascendant and the Moon, Jupiter, or Venus be in the ascendant ...

Original source anchor: `bonatti_146_considerations__ch05__s136`.

ID: BONATTI_146_C135

The 135th consideration is, To consider in Nativities, whether the Lord of the Ascendant and the Moon, and Jupiter, and Venus, are either all in the Ascendant, or whether Jupiter and Venus behold the Lord of the Ascendant, and the Moon in the Ascendant by a trine or Sextile, and free from affliction? for then the native will prove very strong and courageous; and none will dare to disobey his commands.

### 3.3.136. Consideration 136 -- Whether the Sun and Moon are in their Exaltations ...

Original source anchor: `bonatti_146_considerations__ch05__s137`.

ID: BONATTI_146_C136

The 136th consideration is, To note in the Nativities of Kings and rich men, and such grandees as are fit to bear rule, whether both Luminaries are in the Degrees of their Exaltations, or in their own Houses, in the dame degree one with the other, and free from affliction? for this signifies that the native shall obtain great honours; for he shall be made Emperor, or something like it; so that he shall be as it were monarch of the world, which shall continue to the fourth generation of his posterity. But if all the Planets below Jupiter shall be disposed of by him and he shall receive virtue from every one of them, notwithstanding the condition aforesaid, and afterwards commit both them, and himself to Saturn, and both be Oriental from the Sun and in Angles, the native will be a person of great renown and power, although perhaps not with the title of king; but his fame shall endure for a long time, that is to say, all his lifetime; and after his death for three revolutions of Saturn, or longer.

### 3.3.137. Consideration 137 -- Whether Mercury be with Saturn ...

Original source anchor: `bonatti_146_considerations__ch05__s138`.

ID: BONATTI_146_C137

The 137th is, To see whether Mercury be in conjunction with Saturn in the Ascendant? For that signifies that the native is a foolish talkative fellow, that would be counted wise; he shall speak ill of both men and women; the greatest wit he hath is to invent many lies; nor doth he ever open his mouth, but something of untruth appears intermixed with his discourse: so natural it will be for him to tell lies, Saturn give him a foul tongue, and Mercury a sharpness of malice to employ it.

### 3.3.138. Consideration 138 -- Whether in a Nativity the two Infortunes are in term of the 4th house ...

Original source anchor: `bonatti_146_considerations__ch05__s139`.

ID: BONATTI_146_C138

The 138th is to see in Nativities, Whether the two Infortunes are in the Fourth House, or whether the Angles are possessed with moveable signs, and Mars and Saturn in them? For then the native will be poor, wretched, and unfortunate, above all others, all his lifetime, unless Jupiter, of the Lord of the Triplicity ascending prevent.

### 3.3.139. Consideration 139 -- In what House the South Node is ...

Original source anchor: `bonatti_146_considerations__ch05__s140`.

ID: BONATTI_146_C139

The 139th is, To be careful, both in Nativities and Questions, where the South Node is? For that signifies the wasting and destruction of the thing signified by that House, especially if it relates to gain, for in the first it signifies expenses, and loss of gain to the Querent, from or by reason of his person: in the 2nd, destruction and loss by means of money and substance; in the 3rd, loss by means of Brethren, Sisters, Neighbours, etc.: in the fourth, damage that one shall sustain by one's Grandfather, Father-in-law, and such things relating to Inheritances; and that the Native shall change Houses often, and get little by it; in the 5th, damage from or by reason of children, in the 6th, losses by servants or small cattle; in the 7th, loss by Women, Companions, or open Enemies: in the 9th, loss by Religious Men, and on the account of religion; in the 10th, by or in his preferments, honours, etc.: in the 11th, loss by his friends, or for their sakes: and in the 12th, damage sustained by great Cattle, or by means of hidden enemies. (Later footnote, not Bonatti: The effect of the South Node in the Eighth house would be to entail loss on the Native or Querent's wife's money, goods, etc., it would also prejudice the money, goods, chattels, etc., of his partners, open enemies, and opponents in law suits, and would be generally unfavourable to such matters or things as are ruled by the eighth house, having due regard to other testimonies shown in the figure. It must be remembered that with the South Node in the 8th house the Querent or Native has the North Node in the 2nd House (that of wealth) and therefore but little damage could accrue to the Querent or Native through loss of his or her actual personal money, goods, chattels, etc., according to this single testimony.)

### 3.3.140. Consideration 140 -- Whether the Significator be weak ...

Original source anchor: `bonatti_146_considerations__ch05__s141`.

ID: BONATTI_146_C140

The 140th consideration is, to see whether the Significator of the thing in question, or the Moon be so weak that it cannot bring the matter to perfection? And if they be, take the Significator of the Querent and thing inquired after, and subtract the lesser from the greater, and add to the remainder the degrees of the sign Ascending, and project what they amount unto from the Ascendant, and observe where it happens; for the Lord of that sign signifies what was enquired of and according to his conditions shalt thou give judgment, as thou findest him fortunate and strong, or unfortunate and weak. For if the business concern a man's estate, and he be placed in the Second, as he is; so shall the Querent's estate prove; if in the Third, the Brethren, Neighbours, etc., etc., will be disposed accordingly; in the fourth, those of greatest Relations; in the Fifth the Children; in the Sixth, Servants; in the Seventh, Wives; in the 8th Wives' portions; in the 9th, Long journeys; in the 10th his preferments; in the 11th his Friends; in the 12th, his secret Enemies.

### 3.3.141. Consideration 141 -- What gifts are bestowed by the Fixed Stars ...

Original source anchor: `bonatti_146_considerations__ch05__s142`.

ID: BONATTI_146_C141

The 141st Is to consider in Nativities the gifts and properties bestowed on men by the fixed Stars, and how long they continue, together with the reason why they prove, not lasting as those which proceed from the Planets, since it seems a little probable that they should continue longer than those; of which I do not remember to have met with anything in the Ancients, save only that "Ptolomy" in his Centiloquium says, The fixed Stars sometimes confer exceeding great benefits; but oftentimes they end ill. And 'Almansa' in his Treatise to the Great King of the Saracens, says that the Fixed Stars bestow notable gifts, and raise from poverty to happiness and high degree more than any of the seven planets: Now the reason that the gifts of the Fixed Stars to men, abide less with them than those given by the Planets is, because the fixed stars being the Agents, and the men the Patients; the subject on which they are to operate are not agreeable to them, nor are born to be able to receive their impression; for it is requisite that there should be some conformity and likeness, or agreeableness between the Agent and the Patient; but the fixed stars are most slow in motion; and consequently in mutation, whence it comes to pass that their impressions require subjects and patients of the same nature; that is to say, such as are the most lasting, and carry a conformity with them to prefect or accomplish their effects: For the Revolution of the Fixed Stars is finished, but in six and thirty thousand years, but the "Viventhipolis" or life of man, generally exceeds not three revolutions of Saturn: that is to say, the space of ninety years; very few exceed that age, thought possibly some may by the addition of the years of some Planets to the years of the "Alcocoden" in their Nativities, which bears no conformity or proportion with 36,000 years to complete the effects of their influences. And therefore as an Eagle cannot exercise the complement of her flight or power on a Fly, nor a Stone coming forth (a Sundra trabathi) do any great execution (in Musciovem) no more can the Fixed Stars complete the effects of their impressions; and therefore their gifts or the good promised by them continue no longer with men, because men are of so small a duration, and subject to a swift mutability in respect of their Motion. And upon this is that Aphorism grounded, that Advises to make use of Fixed Stars in the foundation of Cities, but of Planets in the erection of Houses; because Cities are generally of the longest continuance amongst corruptible things, and far more durable than particular Houses: for these in respect of their individuals do not endure always, whereas Cities remain by a successive building and rebuilding of Houses; and therefore though Castles are very lasting, yet are they not equal in this respect to Cities; so that although we may use the superior planets in elections for building Castles, it is better to take Fixed Stars; yet still because Cities are of longer continuance than Castles, they are more appropriated to the fixed Stars, whose Subjects they are. For the impression which a solid thing makes in a more solid thing, continues much longer than that which it makes on a less solid thing; and far less in a thing not solid, than a thing somewhat solid; and yet less in a very slippery transient thing, than in a thing less lubricous or changeable. Hence the impressions which the Fixed Stars make on Cities are more correlative to them in length of time, and accordingly those of Castles more durable than those of Houses, for the same reason proportionally. But bodies of men are more remote from those fixed stars than Houses themselves, and so more corruptible; and for that cause their Significations apply less to them, or if they happen, abide but little; the Significations of the fixed Stars being so great and noble, so high and free from corruption and mutability, that they cannot easily take upon them a variable commixture with things quickly corruptible and suddenly changeable, unless it be as oil on water; for though it may enter into it, yet such impression will not long continue; for the fixed Lights operate with so much nobleness, that by reason of their long distance from those vile corruptible changeable bodies, and neighbourhood to the Supreme Light, their effects cannot remain in or with them, when they are lightly or suddenly changed and corrupted; especially in base people and mean spirits; for they seldom transcend his person to whom they happen, and oftentimes leave him whilst he lives, and that to his damage, so great that God alone can prevent; as I affirm for the most part; though it is possible they may sometimes terminate in good and continue long: As it hath sometimes happened that some have lived to the greatest years of the Alcocoden, of whom I never say but one in my time, who was named Richard, who affirmed himself to have been a Courtier under Charles the Great, King of France, and that he had lived 500 years. At what time there was a report of one that had continued alive ever since our Saviour's days called 'Johan Buttadeus' because he had impulissed the Lord as he was led to be crucified, Who said to him, "Thou shalt expect, or wait for me, till I come." The aforesaid Richard I saw at Ravenna in the year 1223, and the said John is said to have passed through Florilivium, in his journey to St. James's at Compostella, in the year 1267. Nor could the Significations of the Fixed Stars be applied; or adhere to men nor sensibly remain in them, unless there were some Medium by which they might Act upon them which are the Planets, which are secondary Agents, as the first are principal; for whenever there are divers actions in order, attributed to several Agents, the principal act ought to be referred to the principal Agent, which in respect of the effects on corruptible things, was the Primary Cause. And the Planets as Secondary: for that corruption which those inferiors suffer, happens by reason of their too great distance from the incorruptible superiors; yet their effects sometime continue long in Grandees, and persons very rich, who are apt for Empire, magnanimous, and of brave and excellent spirits; such as in my time was the Emperor Frederick the Second, who when he was indigent and in great necessity, was arrived to the Imperial Dignity, and brought under his obedience all Apulia, the Kingdom of Sicily, Jerusalem, Crocovia, Italy and the whole Roman Empire (except Lombardy) subduing all Enemies, Traitors and Rebels, and remained in that illustrious flourishing condition; yet at last died miserably, being poisoned by his domestics, and all his family extirpated so that scarce any of them remained. Such an other was Ecilinus de Romano, who when he was but mean, was far exalted above all other Italians, for he ruled and, as it were, tyrannized over the Marquisate of Treves even to Almaine and Trent, and within four or five miles of Venice, and his Tyranny continued twenty-six years; but at last all these glories were overcast with calamity, for when it seemed impossible to suppress him, he fell into the hands of his enemies at a battle in the Country of Mediolanensi apud Cassianum, and died wretched, and all his posterity was destroyed, not one of them remaining. In the same manner there was one in the Kingdom of Apulias of base descent, called Peter de Vinea: who when he was a scholar at Bononia was forced to beg for his living, and had not bread to eat, yet was made a notary, and after that Protonotary of the Court of the Emperor Frederick the Second; he became a Judge and climbed to such grandeur, that he was happy that could obtain the least of his favour, for whatever he did the Emperor would confirm; but himself would often set aside what had been established by the Emperor, who made him Lord of Apulin; whereby he grew so rich, that he had 10,000 pounds of Gold besides other Treasures almost inestimable; yet in the end he fell, and was reduced to such misery, that the Emperor ordered his eyes to be put out; enraged at which out of mere indignation he struck out his own against a wall, as it was then commonly reported. Another was at Pysa called Smerolus one of the dregs of the vulgar, who came to be, as it is said, Lord of that Province: nor durst any of the nobility for a while contend with him; yet at last he came to nothing. After whom one Oddo Gualduzius, a mean fellow, tapered up so high that he did as it were, sway the whole city and none would contradict him, till Galyver, a Judge, caused him to be chopped all to pieces. The same happened at Florylycium. One called Simon Mustaguere the son of obscure Parents, who mounted so high that all the people adored him: nor durst any oppose him, save only myself, who knew him thoroughly; and what mischief he could, he did at his pleasure for three years' space: but at last down he came being banished from the City which happened for the odiousness of his person and cowardice. Another being a Friar of the Preaching Order, by name John by Nation Vicentinus, was admired as a Saint by all the Italians that acknowledged the Roman Church; but I ever thought him an Hypocrite; he grew so high that he was reported to have raised 18 from the Dead (though never one of them could be seen), and to cure all diseases, fright Devils, etc., yet could I not perceive anybody freed by him, though I made much enquiry into his Miracles; however the whole world seemed to run after him, and he thought himself happy that could get a thread of his Cap, which they esteemed equal with the relics of the Saints; and in his preaching he would publicly boast, that he had Converse with Jesus Christ, the Virgin Mary, and Angels when he list. By which tricks, the Friars of his order at Bononia got more than 20,000 marks. And his power was so great that by his own will he released a Soldier as he was going to Execution for murder, Nor durst the Magistrates deny him, nor speak ill of him but myself, who knew all his wheadles and cozenages: for which the rabble, merely out of fear of him, reported me an Heretic. In which esteem and pomp he continued above a year, but at last went out like the snuff of a candle, with a stink, his devices and hypocrisies being discovered, so that he became as generally: and everybody was ashamed to be seen in his company.

### 3.3.142. Consideration 142 -- What gifts are bestowed by the Planets ...

Original source anchor: `bonatti_146_considerations__ch05__s143`.

ID: BONATTI_146_C142

The 142nd Consideration is, To observe in Nativities and general questions, the gifts and good advantages bestowed on men by the Planets: because those are applied more easily to them, and continue longer extended to their successors, according as they are well disposed in the Radices of their Nativities; but they are seldom exceeding great, unless when applied by fortunate Fixed Stars; because being of a more swift mutability they have a closer affinity with them, especially if proceeding from the inferior Planets; for their conformity with men, their correlative subjects. Those of the Superiors last not so long with men but in building of houses they are much better than the other. (Lilly's note, not Bonatti: Of the Good given by Saturn and Other Planets -- Saturn Oriental and well disposed, that is strong and in Reception, gives great fortune in building, planting trees requiring a long growth, in manuring ground, erecting waterworks and the like. Jupiter gives good luck in Sciences such as the Law; and Dignities, being made a Bishop, a Judge, or the like. Mars in leading forth of Armies, etc. the Sun in Lay Preferments, as Kingdoms, Governments, etc. But the Lower Planets bestow their gifts inherent to men and more durable: as Venus, in the attempts of women, their ornaments, courting them, etc. Mercury in trading, writing, etc. The Moon in navigation, planting vines, using drinks, selling wine, etc. All these, I say are excellently well bestowed by the Planets advantageously posited, and endure longer, that is to say, The prosperities given by the Moon may continue to the seventh year or generation, because she is the seventh planet reckoning downwards: and if they pass the seventh age or generation they cannot exceed the eight as suppose from the 42nd year to the 45th year including those of Mercury may endure to the sixth age, being the sixth from Saturn, but will scare hold out the seventh. Those of Venus to the fifth age, she being the fifth Planet from Saturn: but will not exceed the sixth. Those of the Sun to the fourth age. Those of Mars to the third age. Those of Jupiter to the second age. Those of Saturn only for one age, and cannot transcend; nay seldom reach the third. And though I say they may continue so long, yet do I not say that they shall not be finished before, for as Aristotle says, There are terms that cannot be passed over: yet he does not say but that they may be prevented and come short off: so in these cases; and further, when I say that they cannot continue longer, I mean without vanishing wholly, or so depressed, that it will be no more like what was before, than green or russet to a perfect white unless by chance something from another cause happens anew; which seldom chances, nor can truly be said to be the same, but quite another thing from the first. Hence comes perhaps the common observation; that goods or possessions ill got, never abide to the 5th or 3rd age: many that use that proverb not knowing whence it comes to pass but only because they have heard others say so or seen it often happen thus. But from what we have here laid down, some reason may be given; for ill gotten goods count such as are got by way of usury, lies, deceit, theft, repine, and the like.)

### 3.3.143. Consideration 143 -- To observe the Method of Judging ...

Original source anchor: `bonatti_146_considerations__ch05__s144`.

ID: BONATTI_146_C143

The 143rd Consideration, Is to understand the true method of judging, and by what ways thou mayest come to some result, that thou mayst examine and rightfully discuss the same, and discover the truth of what the stars shall show thee? And herein there are 14 points to be considered and heeded: Whether the Querent proposes the question really and intentively or not? For if the Lord of the Ascendant and the Lord of the hour be the same or the Signs wherein those Significators are placed be of the same Triplicity or complexion the Question is serious; but otherwise, if the Ascendant shall be the end of any Sign, the Question is not Radical.

Behold the Ascendant and his Lord, the Moon and the Planet from which she separates and assign them for Significators of the Querent; the Seventh and the Planet with which the Moon is joined, shall represent the person enquired after; but if it be necessary, descend to the persons, as the things are signified by the Houses, from the first to the twelfth.

Consider the nature of the thing enquired about, the House and Sign whereby it is signified.

The Aspects of the Planets both good and malevolent to the Significators of the things sought after.

In what place from its own House each of the Significators are: viz., Whether in his own or the second, third, or fourth, etc., or in the Combust way or the like places.

Whether they are found in Angles Cadent or Succedent Houses.

Diligently see where the Querent's Assistants must come, viz., whether from a Father, a Son, a King, a Kinsman, or a Friend, etc.

By the mirth of the Querent, as if the Lord of the Ascendant shall be in the fifth, or elsewhere joined with its Lord; free from being afflicted by the Infortunes. Or by his sadness; as if his Significator happen in the 6th, 7th 8th, or 12th; unless the question be of things signified by those Houses; and as thou findest so judge.

By the Fortunes and Infortunes, according as thou findest them in places signified, the things about which the Querent is moved; and if the benevolents are more, it is good, if otherwise the contrary; if the testimonies are equal, then indifferent.

Whether the Lord of the Ascendant be in the House of the thing enquired after, or with its Lord.

In what House the Lord of the first is joined with the Significator of the things looked after; for by the Significator of that House, or his occasion, thou mayst judge the matter will be brought about.

If the Significators are not joined there, whether there be any Translation of Light between them by any Planet, or receives their description, thou shalt judge the same thing.

By the natures of the Significators themselves, agreeing in their natures and significations with each other.

According as the receiver of the Significators' virtue or disposition shall be a Fortune or Infortune strong or weak, and does behold the Significator, or the Moon, or any with Aspect of love or enmity, so shalt thou pronounce judgment.

### 3.3.144. Consideration 144 -- When the Significators show their intent obscurely ...

Original source anchor: `bonatti_146_considerations__ch05__s145`.

ID: BONATTI_146_C144

The 144th Consideration is, To observe in Questions, Nativities, or Elections, when the Significators shall not clearly show thee what thou wouldst know but the signification remains dubious, so that the mind is in suspense, take the place of the Lord of the Ascendant, and the place of the Lord of the House of the Moon, and see the distance of degrees between them, beginning from Aries, of which make signs, and add the degree of the sign ascending: and project from the Ascendant as well by day as night, and where the number falls, the Lord of that House shall be Significator and from him take the Signification of the business enquired, for according to his disposition thou mayest judge.

### 3.3.145. Consideration 145 -- Whether in a Diurnal Nativity Cor Leonis be in the Ascendant ...

Original source anchor: `bonatti_146_considerations__ch05__s146`.

ID: BONATTI_146_C145

The 145th Consideration is, That thou see in Diurnal Nativities, whether Cor Leonis be in the Ascendant, that is to say in the Oriental Line or above it one degree or below it three degrees; or whether it be in the tenth in like degrees, without the Conjunction or Aspect of any of the Fortunes; for this alone signifies that the Native shall be a person of great note and power, too much exalted, and attain too high preferment and honours, although descended from the meanest parents. And if any of the Fortunes behold that place also, his glory shall be the more increased: but if the Nativity be nocturnal, his fortune will be somewhat meaner, but not much; but if the Infortunes cast their aspects there it will still be more mean; but if the Fortunes behold it also they will augment the good promised a fourth part, and mitigate the evil as much; yet still whatever of all this happens, it signifies that the Native shall die an unhappy death; or at least that all his honours, greatness, and power, shalt at last suffer an eclipse, and set in a cloud. (Later footnote, not Bonatti: REGULUS, (Alpha Leonis), of the nature of Mars; it is said to give glory, wealth and great honours, chiefly by military preferment; but the glory promised by such stars as Aldebaran, Hercules, Bellatrix, Antares, etc., and all which are of the nature of Mars is said to be transient.)

### 3.3.146. Consideration 146 -- To observe who shall partake in the dominion with the Significators ...

Original source anchor: `bonatti_146_considerations__ch05__s147`.

ID: BONATTI_146_C146

The 146th consideration is, That thou take the place of the Lord of the Ascendant, and the place of the Lord of the 12th, and subtracting the lesser from the greater add to the remainder the degrees of the sign ascending and project from the Ascendant; and where the number falls the Lord of the sign shall be partner with the Lord of the Question, and shall be called the Principal Partner. Again, take the place of the Lord of the said sign, and the place of the Lord of the Part of Fortune, and subtracting the lesser from the greater add the degrees of that sign ascending ; and where the number falls, the Lord of the Sign shall be another Partner, and be called the Secondary Partner; which if it happen to be the same Planet, regard only that; but if different, then take both and subtract the lesser from the greater and add the degrees of the sign ascending, and the planet on whose House the number falls shall be the third Partner; and which of those three is the strongest shall be the chiefest sharer in the significations of the thing enquired after. If all the remainders, or two of them, shall happen on the House of one Planet; that shall be preferred. If the Question seem good, and those Partners are ill disposed, they will diminish of the good signified by the Question, and so on the contrary; but if the Question seem evil, and they are well disposed, they will allay and mitigate the evil signified by the Question, and so likewise on the contrary.

END OF FILE: Bonatti_On_Natal_Astrology_And_The_146_Considerations_14-11-2026_04-09-24_+02-00.md
