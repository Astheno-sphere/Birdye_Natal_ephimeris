# Correspondence Graph — claims index + checker report

Round 6 ingestion, 2026-12-04. Full text pushed verbatim to
`inbox/shared--planetary-node-correspondences.md` (614 KB,
6,958 lines, sha256 bd55fc67…). Project operational KB,
27-10-2026 edition; 4,686 CORR records, 9 bodies, 45 audit
categories (44 with rows; one empty per §5.1), 8 authorities.

## Checker results (recomputed)

- **Census exact:** 4,686 unique IDs; per-authority counts match
  §4 router to the record (Lilly 1419, al-Biruni 983, Ramesey 578,
  Picatrix 457, Abu Ma'shar 399, Valens 343, Bonatti 276,
  Ptolemy 231). Five not-located records present as flagged.
- **Recurrence recomputed mechanically:** 214 wordings attested by
  ≥2 authorities with identical normalized wording. Strongest:
  Sun–gold (6 authorities); Saturn–masculine, Saturn–spleen,
  Sun–hot, Moon–cold (5 each). Per source rule: repetition is
  evidence of transmission, **not** proof of doctrine.
- **Neural weave:** 28 authority pairs weighted by shared
  wordings; strongest Lilly↔Ramesey (45), Lilly↔al-Biruni (35),
  Abu Ma'shar↔al-Biruni (32) — the graph now quantifies which
  streams actually share vocabulary vs merely coexist.
- **System links:** Valens→western-hellenistic-valens,
  Ptolemy→greek-ptolemy (both migrated, loci checkable against
  full texts now in inbox/); Bonatti→Zoller loci; al-Biruni and
  Picatrix point at islamic-manazil's owed extractions. Lilly,
  Ramesey, Abu Ma'shar have no system yet — null, not invented.
- **Next checker task:** spot-verify CORR loci against the Valens
  and Ptolemy full texts already pushed (both now on git).

## Verdicts

- VERIFIED: census, parse integrity, recurrence arithmetic.
- PARTIAL: locus accuracy (inherited from source research pass;
  spot-check owed). Negative-evidence matrix (405 rows) preserved
  in full text; not-located ≠ absent.
- REFUTED: none.
