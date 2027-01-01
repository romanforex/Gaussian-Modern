# Validation record

**Release 0.108 · 18 October 2026**

## Unreleased serif and alignment review

The [enlarged comparisons and reading proof](docs/serif-alignment-proof.pdf)
show the original OTF outlines at `lowercase-corrections` commit
`6987019`, the preceding build with squared ends, and the rounded
revision. The table compares this revision with the original commit.
Counts include the missing glyph and unencoded forms.

| Face | Glyphs | Revised outlines | Exports |
| --- | ---: | ---: | --- |
| Regular | 312 | 69 | OTF, TTF, Type 1 |
| Italic | 311 | 15 | OTF, TTF, Type 1 |
| Semibold | 312 | 51 | OTF, TTF, Type 1 |
| Semibold Italic | 311 | 12 | OTF, TTF, Type 1 |
| Math | 3,723 | 420 | OTF, TTF |

Relative to the preceding alignment proof, this pass changes 38 Regular,
30 Semibold and 175 Math outlines. The six italic exports are identical
to that proof. All advances, kerning and OpenType layout tables are
unchanged from that pass.

- Both upright m drawings retain every point above 50 units in the
  original masters. In the Semibold OTF the middle foot formerly dipped
  0.953125 unit below the baseline. Its lowest point is now zero. All
  54 feet in the 18 upright text and Math m exports, including script
  sizes, meet zero with a horizontal tangent at both ends. The checks
  also reject square replacements of rounded terminals.
- `source/validate.py` and `scripts/check_type1.py` call
  `source/alignment.py`. The checks cover every contour, including its
  closing edge. They flag loops in a single curve and shallow straight
  segments at least 55 units wide with a rise of up to 6 units and a
  slope of at most 8%. Reviewed calligraphic strokes and summation bevels
  have explicit exceptions. An additional 1,002 glyph checks across the
  exports test the level, length and count of specific horizontal strokes.
- Checked all 11,184 glyph entries. Compared with the branch, the only
  advance changes are upright Ĳ, ĳ and the unencoded SS alternate in
  Regular and Semibold, plus their seven Math copies. The strokes on
  Ł and ł are integrated into each contour, preserving the original
  advances. The OpenType character maps, GSUB, GDEF and MATH tables are
  unchanged where present. The vertical extrema of nonempty source
  outlines agree with the compiled outlines within 0.5 unit.
- JSON and UFO builds agree on geometry and metrics. A redundant closing
  line can be encoded differently in CFF. Both math generators reproduce
  the edited sources. The four Type 1 fonts pass `t1lint`.
- Run `python scripts/check_spacing.py` with the optional `uharfbuzz`
  dependency to repeat the spacing test. It covers all 41,209 ordered
  letter and number pairs in each of 12 text files. HarfBuzz shapes
  the OTF and TTF pairs. The Type 1 check uses AFM kerning and ligatures.
  Ligature substitutions are counted separately. No two-glyph pair
  had an ink intersection above 0.1 square unit with kerning enabled.
  The check excludes punctuation, combining sequences and Math layout.
- Compared with the branch, 1,370 text pair values changed. This includes
  replacing four obsolete 322-unit adjustments after the Regular Ĳ.
  The spacing check covers Unicode letters and numbers, while the
  master changes also include matching rules for unencoded forms.
- The lowercase, native Unicode, dot accent, math addition and Semibold h
  proofs pass in XeLaTeX and LuaLaTeX. The pdfLaTeX Type 1 smoke test
  passes with the same 1.21603 pt overfull line as the original build.

## Unreleased lowercase corrections and Th ligature · 21 November 2026

- In the upright Regular and Semibold, 12 base letters changed outline
  (d g h j k m n p q r s u) together with their 16 accented forms (ń ň ñ ŕ ř
  ś š ş ú û ü ù ű ů ď ğ), 28 glyphs per style. The new `T_h` ligature brings
  both styles to 312 glyphs. Unicode mappings and every advance width are
  unchanged. Left side bearings change only where ink used to reach further
  left: the Semibold p's looped tip (+9 units) and the s's bulging lower
  terminal (+6 Regular, +2 Semibold); u and the Semibold k move by 1–2 units.
  Italic and Semibold Italic are byte-identical to the previous build.
- Gaussian Modern Math: the 120 copies of those letters (upright and bold,
  accented, `ssty1`/`ssty2`) take the same outlines, scaled as before.
  `build_native_unicode.py` then rebuilt the 50 native glyphs that use them
  (for example ņ ŗ ũ ư ș ķ ģ ŋ, and the sans and monospace d h k m s u, which
  are fitted to the base letters' heights). The MATH table, cmap and widths
  are unchanged, and the math generators leave the committed sources intact.
- `source/validate.py` now requires every head serif of r n m u p j h k d (and
  the math font's upright and bold copies) to have a level top meeting a
  vertical tip face, and requires `T h` to form `T_h` in `liga`. Both checks
  reject all of the previous outlines and pass the rebuilt OTF, TTF and
  Type 1 fonts. JSON and UFO sources agree, and identity checks pass.
- Before/after shaping of every pair of ASCII and common accented letters
  involving a changed glyph (2,472 pairs per style, with kerning) finds no new
  ink overlaps; one previous overlap per style is gone.
- Type 1 fonts and TeX files were rebuilt with FontForge 20230101 and LCDF
  Typetools 2.110; the unchanged italic faces are byte-identical. Regular and
  Semibold AFMs gain the `T_h` ligature and 55 and 46 kerning pairs; their TFM
  and VF files use a new encoding, `a_7whfjk.enc`, which is T1 with `T_h` in
  the otherwise empty Eng slot. pdfLaTeX sets the ligature for "Th", and
  `T{}h` keeps the letters separate. `t1lint` and `scripts/check_type1.py`
  pass.
- `tests/lowercase-corrections.tex` compiles with XeLaTeX and LuaLaTeX
  without missing characters, warnings or overfull boxes; the existing
  proofs and the pdfLaTeX Type 1 smoke test also pass. See the
  [before/after comparison](docs/lowercase-corrections-comparison.png), the
  [enlarged outlines](docs/lowercase-corrections-outlines.png) and the
  [heading- and reading-size proof](docs/lowercase-corrections-proof.pdf).

## Unreleased Semibold h correction · 27 October 2026

- The inner ascender of upright Semibold `h` is now a straight edge from the
  shoulder to the top, matching its roughly 137-unit stem. The same correction
  is present in `mb.h`, `mb.h.ssty1` and `mb.h.ssty2`. No other master glyphs
  changed. Both JSON and UFO builds pass source, structural and identity checks.
- Before/after comparisons of all OTF and TTF glyphs find only these four
  outlines changed. The cmap, horizontal metrics, GSUB, GPOS and MATH tables
  are unchanged where present. The math generators leave the corrected sources
  intact. The new ascender regression check rejects all four original outlines
  and passes the rebuilt OTF, TTF and Semibold Type 1 font.
- Type 1 fonts and TeX files were rebuilt with FontForge 20230101 and LCDF
  Typetools 2.110. This environment has no writable system temporary directory,
  so FontForge exported PFA and FontTools repackaged the encrypted data as PFB
  with FontForge's standard trailer. The three unchanged faces are byte-identical
  to the committed PFBs; only Semibold `h` changes outline. All four fonts pass
  `t1lint` and `scripts/check_type1.py`; AFM, PFM, TFM and VF files are unchanged.
- `tests/semibold-h.tex` compiles with both XeLaTeX and LuaLaTeX without missing
  characters, warnings or overfull boxes; both rendered pages were inspected.
  The pdfLaTeX Type 1 smoke test also passes. See the
  [before/after comparison](docs/semibold-h-comparison.png) and the
  [enlarged and reading-size proof](docs/semibold-h-proof.pdf).

## Math alphabet selection follow-up

- The usage example now explicitly selects symbol-font math alphabets with
  `unicode-math`. The proof also exercises legacy `\mathsf`, `\mathtt` and
  `\mathbf` commands. Its four-page XeLaTeX PDF embeds only Gaussian Modern
  fonts and reports no missing characters, warnings or overfull boxes.
- No font outlines or binaries changed in this follow-up. The arXiv converter
  is maintained as a separate project and is not included in this repository.

## Unreleased native Unicode expansion · 19 October 2026

- All 1,082 frozen checklist code points are present, plus combining horn U+031B.
  Math has 2,078 mappings and 3,723 glyphs, including 202 new MATH helper glyphs.
  The Latin Modern Math 1.959 cmap comparison has zero remaining gaps.
- All 2,437 pre-expansion math master records are unchanged. New shapes use
  native constructions and original drawings, with no donor outline imports.
- JSON/UFO outline and metric agreement, OTF/TTF validation, font identities,
  equal monospaced advances and existing Type 1 consistency checks pass.
  Both JSON and UFO builds pass validation. Regenerating both math expansion
  scripts leaves the master and glyph source files byte-for-byte unchanged.
- The four-page XeLaTeX proof compiles without missing characters, warnings or
  overfull boxes; rendered pages were visually inspected. Selected alphabet,
  symbol and accented-letter details were revised after inspection.
  LuaLaTeX is included in CI but was not rerun locally for this extension.
- This is a design draft. Coverage is not a complete typographic quality test;
  see [design limitations](docs/native-unicode-design.md). No existing repository
  files are removed. The historical release records below retain their counts.

## Unreleased dot accents and primes · 19 October 2026

- Five new encoded math glyphs: U+20DB, U+20DC, U+2033, U+2034 and U+2057.
  That intermediate math font contained 2,438 glyphs and 995 Unicode mappings. Earlier
  release counts below describe the 0.108 baseline.
- Existing math master glyphs are unchanged. Three/four-dot accents reuse
  the existing diaeresis dot and its 187.0839-unit pitch, have zero advance
  and a MATH top-accent attachment at zero. Multiple primes reuse the single
  prime with a 150.9187-unit pitch (single-prime advance minus 1.5mu).
- JSON and UFO sources pass `scripts/check_sources.py`. The math additions
  generator is idempotent. Built OTF/TTF fonts pass structural, coverage,
  accent-metric and identity checks.
- `tests/dot-accents.tex` compiles with XeLaTeX without missing characters or
  overfull boxes; its rendered page was inspected. It covers Greek, bold,
  italic, superscript and nested superscript contexts, plus both apostrophe
  and Unicode input for primes. The PDF embeds only Gaussian Modern fonts.
  The CI workflow also runs this proof with LuaLaTeX; that engine was not
  rerun locally for this change.
- [Math coverage audit](docs/math-coverage.md): compared the new OTF cmap
  against Latin Modern Math 1.959 and labelled entries with unicode-math.
  This does not test every glyph's visual quality or promise full Unicode coverage.

## Replacement PR verification · 19 October 2026

The replacement branch starts from the intact 0.107 main branch and retains every
tracked file. It applies the additions and modifications from PR #1 without its
file deletions, preserving the complete JSON, UFO and METAFONT sources and the
Type 1/pdfLaTeX distribution.

Checks rerun on this branch:

- `scripts/check_sources.py`: all five JSON/UFO glyph sets, outlines, metrics and
  feature sources agree; all referenced UFO glyph files exist.
- Both JSON and UFO builds complete; all ten fonts pass the structural and
  identity checks. Their cmap, advances, GSUB, GPOS and MATH tables agree.
- The math additions generator leaves its source outputs unchanged when rerun.
- All four supplied Type 1 fonts pass `t1lint` and `scripts/check_type1.py`.
- The math proof compiles with XeLaTeX without missing characters; the Type 1
  smoke test compiles with pdfLaTeX. The proof also exercises the reported
  “Outline” and “Ill-posed” words and Semibold Italic fi/ffi ligatures.

Local Type 1 regeneration could not be completed because the local FontForge
binary crashes. LuaLaTeX was not rerun locally for this replacement branch.
The added GitHub Actions workflow covers both builds, Type 1 regeneration,
pdfLaTeX, XeLaTeX, LuaLaTeX and release packaging in a clean Linux environment;
its result must be checked before merging. The release record below is retained
from PR #1 and includes checks beyond those rerun for this replacement.

## Built files

| Face | Glyphs | Unicode mappings | Formats checked |
| --- | ---: | ---: | --- |
| Regular | 311 | 303 | OTF, TTF |
| Italic | 311 | 303 | OTF, TTF |
| Semibold | 311 | 303 | OTF, TTF |
| Semibold Italic | 311 | 303 | OTF, TTF |
| Math Regular | 2,433 | 990 | OTF, TTF |

The four text styles also exist as Type 1 fonts (310 glyphs each, Adobe Standard Encoding)
and as TeX metrics in the T1 (Cork) encoding.

The math count includes unencoded size variants, assembly components, and script-size alternates; it does not mean 2,433 independently encoded characters.

## Checks completed

- All ten font files opened with checksum checking enabled. All tables and glyph outlines were decoded successfully.
- Printable ASCII is present. Only space and nonbreaking space have empty outlines.
- Each text style has the 13 documented combining marks, equal-width lining digits, `liga` and `ccmp` substitutions, and `kern` and `mark` positioning.
- Shaping confirmed active kerning and ligatures in all four text styles. For example, regular `AV` closes by 99 units with kerning enabled, and `ffi` closes by 40 units with its ligature enabled.
- The mathematics font has an OpenType MATH table and a registered `math` script, 32 vertical constructions with 14 assemblies, and 6 horizontal constructions (the two wide accents, the over- and underbrace, and the two long double arrows) with 4 assemblies. All referenced glyphs and connector-length bounds passed checks.
- Common arithmetic, relation, set, calculus, and arrow characters were checked for Unicode coverage, including not-equal, non-membership, partial derivative, mapping arrow, ratio colon, mathematical lambda, and the nine 0.108 additions.
- Fonts rebuilt from the JSON masters with FontTools 4.61.1 match the committed fonts byte for byte. Fonts built from the UFO masters match them in every table except the CFF outlines of three OTFs (Regular, Semibold, Math), where some contours start at a different point or in a different order; after normalising for that, every glyph draws the same outline. The five TTFs are identical.
- Name records were checked for family, PostScript name, version, copyright and license scope (`scripts/check_identity.py`).
- The three-page specimen compiled with XeTeX and `unicode-math`. PDF font inspection confirmed that only the five Gaussian Modern faces were embedded, with no fallback math font, and the pages were rendered and visually inspected. Every word sits where it did in 0.107; only the version in the footer changed.

## 0.108 changes

- **Semibold i:** the stem is straight and parallel (x = 89 to 225 from 120 to 521 units; the 0.107 right edge bowed out to a control point at x = 286) and measures 136 units, against 137 for n and h. The dot is symmetric, with no join kinked by more than about 3° (up to 26° before). The dotless i and í ì î ï contain the new outline, ij contains the new i, and fi and ffi contain it exactly at offsets of 352 and 704 units; the mark anchor is centred on it.
- **Semibold l:** ink 225 units wide (239 before, −5.9%), centred at x = 154.5 as before; height 730; advance 304. ĺ and ľ contain it exactly, and fl at a 352-unit offset. In ffl it sits within 1 unit, the same rounding offset as in 0.107. The mark anchors for l, ĺ and ľ moved down 15 units with it.
- **Semibold and Semibold Italic fi/ffi:** in both ligatures, the f before the i is unchanged below y = 590 and has its terminal moved left, by 30 units in Semibold and 20 in Semibold Italic, with the arm's curves eased between x = 254 and 330 (upright) or 380 and 440 (italic). Both x ranges are measured from the ligature's origin. The nearest distance from the f to the i dot is now 59 units in Semibold (was 30) and 61 in Semibold Italic (was 41); Regular has 47 and Italic 62. Advance widths, the i, and the AFM and TFM metrics are unchanged.
- **Math bold i/l:** `mb.i` and `mb.l` are identical to the Semibold outlines. Their `ssty1` and `ssty2` forms are horizontal expansions of the base forms (×1.04 and ×1.07, within 1 unit), the same transform as in 0.107. No other existing glyph in the math font changed.
- **Maths additions:** each of the nine new characters was checked in the built OTF against the glyphs it is made from. … is three `mi.period` outlines at a 322.7-unit pitch. ⋯, ⋮ and ⋱ are three `am.centerdot` outlines at a 248.8-unit pitch (horizontal, vertical and diagonal) and centred on the 281-unit axis. ∣ is identical to | and uses the same assembly. ⟸ and ⟹ match ⇐ and ⇒ except that the rules are 423 units longer (advance 1,270). Every ⏞ and ⏟ variant and assembly part is its { or } counterpart turned through 90° (within 2 units of rounding). The brace ink starts at 600, the line of the wide hats and tildes, and ⏟ mirrors it about half the x-height, ending at −85. Re-running `scripts/build_math_additions.py` reproduces the masters and fonts byte for byte. No Latin Modern or other outside outlines remain.
- `tests/math-additions.tex` compiled with XeLaTeX and LuaLaTeX with `\tracinglostchars=2`. Neither run reported a missing character, and both PDFs embed only Gaussian Modern faces. The rendered pages show the nine symbols in context; ∣ through `\bigm` … `\Biggm`, `\middle` and a twelve-row `\right` (the bar's assembly); over- and underbraces from one symbol to a full line (the five turned brace sizes, then the assembly); and, in LuaTeX, ⟸ and ⟹ stretched through their assemblies.

## Type 1 and TeX checks

- Each PFB passed `t1lint` and has the standard three-segment structure; every AFM glyph width matches the OpenType advance exactly, and each AFM carries 2,700–3,500 kerning pairs and the f-ligatures (`scripts/check_type1.py`).
- Rendered without hinting at 120 px, every encoded character of each PFB matches its OTF exactly. With hinting, the median difference is 2.1–2.6%, largest on the small accents. Four glyphs are excluded because FreeType cannot map them to Unicode from their traditional names (`dotlessj`, `asteriskcentered`, `bardbl`, `interrobangdown`); their outlines are present and TeX addresses them by name.
- The test document `tests/type1-pdflatex.tex` (accents, ligatures, kerning, quotes, dashes, guillemets) compiled with pdfLaTeX, and with `latex` + `dvips` + Ghostscript. Both PDFs embed the four Gaussian Modern Type 1 fonts and render identically apart from anti-aliasing.
- A plain TeX file and a PostScript program using the fonts by name (with Latin-1 reencoding), and Ghostscript's PDF output, were checked, including the Semibold i/l forms.
- Rebuilding the Type 1 fonts and TeX files reproduces them byte for byte. The same toolchain (FontForge 20230101, LCDF Typetools 2.110, TeX Live 2023) also reproduced the 0.107 files byte for byte from the 0.107 fonts. With the pinned alignment zones it produces identical charstrings for them; only the Private-dictionary layout and the AFM `Descender` differ.

`source/validate.py` reruns the structural font checks. `source/validation.json` records file hashes and counts. The archive also includes a SHA-256 manifest.

## Limits of these checks

These checks do not certify every kerning pair, every mathematical expression, all target applications, or every screen-rendering environment. They are not a specialist font-engine certification or a controlled readability study. The package remains a working design release, with manual contour finishing, broader language proofing, hinting, and cross-engine math validation still appropriate before a production release.

Points noted during the 0.108 proofs and left as they are:

- … uses the 117-unit square math period, so it is heavier than ⋯ (84-unit centred dots), as `x.y` and `x⋅y` already are.
- The smallest braces are the text-size { turned (890 units wide), so a brace over a single letter overhangs it. Above the Bigg size (2,658 units) braces switch to the heavy assembly (140-unit rule), as the vertical braces do.
- Tall ∣ and | come from the bar's assembly, whose extender is 70 units wide against 48 for the bar itself (unchanged from 0.107).
- The other long arrows (⟵ ⟶ ⟷ ⟺) are not included.
- At 730 units, with a 107-unit stem, the Semibold l is visibly shorter and lighter than b, d, h and k (745 units, about 137-unit stems). Its stem is 78% of n's, against 91% in Regular.
