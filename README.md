# Localizing mid-infrared excesses around 3,504,340 nearby Gaia DR3 sources

Ronak Patel · Avon Labs

[Read the paper](Manuscript.pdf) · [Text and tables](Manuscript.md) · [Verification record](RUN_RECEIPT.md) · [Rights](LICENSE)

The Pilot and Samples 1–13 contain 3,254,340 distinct source identifiers. Detailed image review covered all 63 surviving fields in those draws. Two justify resolved imaging, with zero new confirmed stellar excesses or technosignatures. Sample 14 adds 250,000 identifiers and seven survivors awaiting review. The zero-count bounds quantify the yield of this selection. Physical occurrence rates require additional assumptions about completeness and confirmation.

## Verify an unchanged copy

Run from the package root with Python 3.11 or later, standard library, Poppler (pdfinfo and pdftotext) and GNU coreutils. Keep environments and logs outside the directory. The verifiers check the exact inventory, apart from Git metadata. Leave assertions enabled.

```sh
sha256sum -c SHA256SUMS.txt
python3 verify_primary.py
python3 verify_independent.py
```

To rebuild, use an external Python environment with [the pinned packages](requirements.txt) already installed. Run these commands in a copy. No build or verification command requires an internet connection. Different fonts, platforms or libraries can change binary hashes.

```sh
python3 analyze.py
python3 figures.py
python3 paper_pdf.py
sha256sum -c SHA256SUMS.txt
```

The primary verifier replays the analysis, checks positions against the Galactic pole, compares printed tables and reference links, and tests the published rates. The independent verifier reads the tables separately. It orders the inclusive intervals, counts failed rubric tests, evaluates the published endpoints with decimal arithmetic, and checks PDF page dimensions and word bounds. Both alter parsed data in memory after checking file hashes. An undetected mutation is an error.

## Data guide

Read source identifiers as decimal strings. Coordinates are ICRS degrees at J2016.0, Galactic latitude b is in degrees and distance is inverse parallax in pc. Offsets, fitted widths and radii are arcseconds relative to the propagated J2010.5 position. East and north are positive. Photometry is in Vega magnitudes. W3 and W4 are the 12 and 22 μm bands.

- [Census](data/census_15_draws.csv) gives inclusive random-index envelopes. The Pilot and Sample 1 use their selection floors. Strict columns impose the Pilot cuts. Stage 2 is blank for the Pilot. Both-inside counts precede population checks. Localized counts follow them. Deep counts are numbers of fields that underwent detailed review. Controls repeat the same seven benchmarks in each draw, outside the denominators.
- [All 82 localizations before final checks](data/inside_three_arcsec.csv) include signed grid positions, parent-cut inputs and subsequent vetoes. Seven companion flags and five previously catalogued disks account for the entire difference between 82 and 70. Disk matches use Luhman (2022), AJ 163, 25. A blank veto denotes passage. A blank color means no measured BP−RP. Parallax is in mas rounded to five decimals. This retains every strict membership decision here.
- [Audited survivors](data/forensic_survivors_s1_s13.csv) give both screen offsets and the fixed-width neighbor fit. A blank fit means zero central amplitude. When amplitude is zero the numerical fit coordinates have no localization meaning. Amplitudes are native image coefficients. Free radii and FWHM belong to the separate variable-width fit. The gt3 and frames columns count exposures above S/N 3 and total exposures in the catalog. Contrasts are scaled by local sky scatter. The masked correlations for 90″ and 300″ squares are rounded to ten decimals.
- [Sample 14](data/sample14_stage2_survivors.csv) lists only screening results. The quality code is AllWISE ph_qual. Td in K and the dimensionless fractional luminosity gamma are gray-model medians conditional on a common host. Visits and baseline in years describe the available time series. The initial CatWISE motion discrepancy is in nominal standard deviations. The literature warning is provisional.
- [Controls and literature](data/benchmarks_and_rediscoveries.csv) distinguishes positive infrared identifications, a published rejection, and other relevant catalog context. Many-to-one matches are intentional. W1−W3 is supplied for the controls only. Repeated S/N columns identify the same AllWISE detections. Catalog membership alone conveys no infrared classification.
- [Receipts](data/receipts.json) preserve archived per-draw counts and identifier digests. Null overlap for Sample 2 denotes a range-only comparison and for Sample 14 denotes self-comparison. The screen digests identify the Pilot hit record, the earlier census for Sample 2 and the per-draw result summaries elsewhere. The first four draws of 250,000 share one uniform measurement digest. The thirteen report digests identify the detailed assessments. These hashes document upstream provenance. The root manifest covers the files distributed here.
- The same receipts include the two leads’ parallax and parent-cut inputs, DR5 equivalent-width triples (Å, formal error in Å, pixels), DR11 parameters, alternative W4 radii and recovery trials. Trial radii and 50th, 90th, 95th and 99th percentiles are rounded to five decimals. Null trials rank last, and null percentiles are unbounded. For the Sample 13 comparison, the other 372 W3 flux ratios come from the Mizuki table preserved in Fomichev’s record 24047564. Rounding them to five decimals leaves the rank unchanged.
- [Summary](data/summary_metrics.json) gives all rates as fractions. Multiply by one million for the paper. Stage 2 totals sum the large draws alone. The direct identifier union excludes Sample 2 and includes Sample 14. It has the same size as the audited tier, with different members.

## Interpreting the dispositions

The categories summarize the archived judgments for this synthesis. They are mutually exclusive for counting. Several physical explanations can coexist. Earlier work on Samples 1–3 used differing field assessments, including a host score in Sample 3. The rescore rows use the common remeasurement made with Sample 4. All 63 scores use the ten criteria in Section 3. The image score alone never determines the disposition.

| Code | Principal evidence |
|---|---|
| lead | Retained for resolved imaging. Priority 1 or 2 gives the observing order. |
| prior | Earlier excess or disk report, or an explicit earlier rejection for contamination. |
| close | A Gaia source within 2″ offers an alternative. Physical association is uncertain unless separately supported. |
| radio | A radio position competes with the star. This includes LoTSS and MeerKAT associations. |
| optical | Resolved neighbors, crowding, a historical double or a coincident optical residual. |
| diffuse | Correlated sky, extended emission, a ridge or poorly isolated structure. |
| unstable | Weak or displaced emission without a decisive identified alternative. |

The package verifies a synthesis of frozen measurements. Parent identifiers in bulk, archive pixels, spectra, catalog query responses and raw injections are outside its scope. It cannot repeat image fitting, independently establish every historical association or re-run the full identifier intersection. The interval proof and compact cross-checks use the archived counts and bounds. The associated earlier releases and linked references are listed in the paper.
