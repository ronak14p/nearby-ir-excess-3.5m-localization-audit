# Localizing mid-infrared excesses around 3,504,340 nearby Gaia DR3 sources

Ronak Patel · Avon Labs

### Abstract

A red infrared counterpart can mark a star, a neighbor or a bright patch of sky. We screened 15 disjoint Gaia DR3 draws within a nominal 300 pc, using AllWISE at 12 and 22 μm. Seventy fields survived localization and catalog checks. Through Sample 13, all 63 survivors from 3,254,340 sources received detailed image review. Two remain priorities for resolved imaging. Neither has a confirmed stellar excess. The seven Sample 14 survivors await that review. One independent recovery, Gaia DR3 4404112795931977984, ranks second by W3 flux ratio in an earlier catalog. Our one-sided 95% binomial upper limit is 0.921 new confirmations per million raw sources under this selection. It constrains the yield of the search, with unknown sensitivity to the underlying population.

![Cumulative selections](fig1-census-funnel.png)

Figure 1. Cumulative counts through the two endpoints. The Pilot enters the first three rows. Stage 2 covers the large draws alone. “Inside 3″” requires both peaks to pass. “Localized” includes the subsequent population and companion checks. The seven controls lie outside all counts.

### The question of ownership

Contardo & Hogg (2024) examined infrared outliers among FGK stars. Suazo et al. (2024) selected seven Hephaistos fields. Radio work by Ren, Garrett & Siemion (2024, 2025) and archival tests by Ren et al. (2026) illustrate the difficulty of excluding galaxies. JWST resolved background galaxies in fields D and E (Zackrisson et al. 2026), both missed by the Pilot warning tests. We ask how often apparent excesses withstand an explicit test of where the light falls.

---

## 1   A census of distinct sources

Patel (2026a, b, c) reported the Pilot, Sample 1 and Samples 2–3. We add eleven draws, ten with completed native-image follow-up. The table gives inclusive selection envelopes. Gaps are allowed. The Pilot and Sample 1 start at query boundaries. Sample 2 proceeds downward from high indices. The remaining large samples proceed upward.

| Draw | Inclusive random_index | Raw | Strict parent | Eligible | Strict eligible |
| --- | --- | --- | --- | --- | --- |
| Pilot | 0–1,999,999 | 4,340 | 4,340 | 2,412 | 2,412 |
| Sample 1 | 2,000,000–53,512,994 | 250,000 | 112,036 | 95,861 | 63,426 |
| Sample 2 | 1,760,201,809–1,811,709,498 | 250,000 | 112,283 | 63,864 | 63,864 |
| Sample 3 | 53,513,012–104,999,683 | 250,000 | 111,871 | 96,027 | 63,753 |
| Sample 4 | 105,000,129–156,458,611 | 250,000 | 111,895 | 96,102 | 63,602 |
| Sample 5 | 156,459,210–208,051,590 | 250,000 | 112,134 | 95,819 | 63,573 |
| Sample 6 | 208,051,631–259,853,701 | 250,000 | 111,886 | 95,724 | 63,346 |
| Sample 7 | 259,853,792–311,745,677 | 250,000 | 112,041 | 96,212 | 63,869 |
| Sample 8 | 311,745,841–363,391,638 | 250,000 | 112,398 | 96,084 | 63,889 |
| Sample 9 | 363,391,707–415,155,882 | 250,000 | 112,021 | 95,464 | 63,370 |
| Sample 10 | 415,155,910–466,802,914 | 250,000 | 111,825 | 96,093 | 63,680 |
| Sample 11 | 466,802,947–518,317,168 | 250,000 | 111,608 | 96,226 | 63,764 |
| Sample 12 | 518,317,589–570,121,740 | 250,000 | 111,706 | 96,288 | 63,655 |
| Sample 13 | 570,122,166–621,589,364 | 250,000 | 112,137 | 95,874 | 63,618 |
| Sample 14 | 621,589,842–673,227,323 | 250,000 | 112,501 | 96,197 | 64,163 |

### Two unions with the same size

The archived identifier comparison found zero overlap across the Pilot and Samples 1 and 3–14. These 13 large draws contain 3,250,000 unique identifiers. Adding the Pilot gives 3,254,340. This comparison includes Sample 14 and omits Sample 2. The audited tier has the same size because it swaps those two draws.

Gaia assigns each DR3 source one random_index. The ascending envelopes end at 673,227,323. Sample 2 contains 250,000 distinct identifiers with indices from 1,760,201,809 to 1,811,709,498. A repeated identifier would require the same index in two disjoint intervals. Thus the full union contains 3,504,340 identifiers. All 105 interval pairs are separated, including the adjacent Pilot and Sample 1.

The compact tables preserve bounds, counts and digest receipts. Full parent lists are external to this analysis. Unresolved binaries and shared WISE beams prevent treating these identifiers as a census of independent physical systems.

---

## 2   Which fields reached the images?

Eligibility uses Gaia RUWE < 1.4 and the nearest AllWISE source within 1.5″ of the J2016.0 position propagated linearly to J2010.5. We require cc_flags 0000, ext_flg 0, nb 1, na 0 and W1 and W2 signal-to-noise ratios (S/N) ≥ 10. Stage 1 adds W1−W3 ≥ 1 mag, W3 S/N ≥ 5 and W4 S/N ≥ 3. The strict column counts Stage 1 within the Pilot parent cuts.

| Draw | Stage 1 | Strict 1 | Stage 2 | Inside 3″ | Localized | Deep | Controls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Pilot | 1 | 1 | — | 0 | 0 | 0 | 7/7 |
| Sample 1 | 135 | 90 | 44 | 6 | 5 | 5 | 7/7 |
| Sample 2 | 113 | 113 | 45 | 5 | 5 | 5 | 7/7 |
| Sample 3 | 130 | 91 | 41 | 6 | 4 | 4 | 7/7 |
| Sample 4 | 138 | 90 | 55 | 5 | 4 | 4 | 7/7 |
| Sample 5 | 107 | 83 | 28 | 5 | 4 | 4 | 7/7 |
| Sample 6 | 151 | 105 | 47 | 8 | 7 | 7 | 7/7 |
| Sample 7 | 132 | 99 | 47 | 13 | 13 | 13 | 7/7 |
| Sample 8 | 115 | 83 | 39 | 9 | 8 | 8 | 7/7 |
| Sample 9 | 128 | 92 | 46 | 2 | 2 | 2 | 7/7 |
| Sample 10 | 142 | 104 | 47 | 2 | 1 | 1 | 7/7 |
| Sample 11 | 122 | 87 | 42 | 1 | 1 | 1 | 7/7 |
| Sample 12 | 148 | 110 | 38 | 4 | 3 | 3 | 7/7 |
| Sample 13 | 143 | 111 | 56 | 8 | 6 | 6 | 7/7 |
| Sample 14 | 126 | 90 | 52 | 8 | 7 | 0 | 7/7 |

### Selection differences

Large draws require parallax significance > 5. Parallax thresholds in mas are 3.3333 for Samples 1–3, 1000/300 for Sample 4, 3.33333334 for Samples 5–7 and 3.333333333 thereafter, with strict inequalities. The inverse-parallax boundary is approximate. The strict parent requires parallax > 3.33333334 mas, significance > 10, 8 ≤ G ≤ 18 and measured BP−RP. Only the Pilot and Sample 2 impose these before eligibility.

Stage 2 removes catalog warnings before displacement tests. Sample 2 checks radio sources within 12″, optical neighbors at 2–6″ and selected classes within 6″. Eight of its 45 passes lack usable Pan-STARRS or Legacy detections. Other large draws additionally require optical coverage, CatWISE and unWISE matches, a spectral fit and at least ten visits spanning eight years. Color anomaly searches are separate. The Pilot used individual warnings and has no Stage 2 count.

Additional flags in the broader screen cover extended Legacy sources and secondary infrared matches within 6″, low unWISE flux fractions, variability and background catalog entries. Missing required evidence keeps a field outside Stage 2. A clear catalog search remains limited by survey depth and footprint.

---

## 3   What a ten-point score measures

The screen searches a 0.25″ grid with plane-subtracted Gaussian filters. Both radial displacements must be strictly below 3″. Of 82 such fields, seven failed a Gaia companion check and five matched known disks. The 70 remaining fields include 63 with detailed reviews. The archive contains a common remeasurement of all 18 fields in Samples 1–4 on the original Atlas pixels, superseding earlier assessments for Samples 1–3. Samples 5–13 used that rubric directly.

![Disposition and score](fig2-forensic-outcomes.png)

Figure 2. Each field contributes once to each panel. Orange marks prior excess reports or a prior rejection. Teal marks the two follow-up leads. Five fields score ten points. None is a new priority after the checks for blends, displacement and prior work.

### Reconstructing the score

Award a point per band for S/N ≥ 10 and ≥ 5 respectively, another for at least half of W3 exposures above 3σ and another for at least three W4 exposures above 3σ. AllWISE counters can include closely spaced exposures. They measure repeatability over the available frames.

Each band earns a contrast point at ≥ 5 and a compactness point for free radius < 3″ and fitted full width at half maximum in 9–13″ or 14–21″, respectively. Contrast compares the compensated Gaussian response with the median and 1.4826 times the median absolute deviation in a 30–140″ annulus.

The last two points require absolute masked W3–W4 correlation below 0.8 in a 90″ square and both neighbor-fit radii below 2″. Correlation uses a 1.5″ grid, 7.5″ Gaussian smoothing and a central 20″ mask. The tests are correlated and post hoc. The sum has no probability interpretation.

---

## 4   Displacement and competing sources

At the native 1.375″ pixel scale we fit a plane and nonnegative Gaussian amplitudes. The central source moves by up to 5″ per coordinate. W3 and W4 template widths are 11″ and 17″ within 18″ and 26″ fitting radii. The common model includes Gaia and unWISE positions at 2–12″, merging priors within 2.1″. A source inside 2″ can escape that model. A fitted radius is undefined if the central amplitude vanishes.

![Sky and fitted offsets](fig3-sky-parameter-space.png)

Figure 3. Left, 29 of 63 audited fields lie in the shaded region |b| < 10°. Crosses add Sample 14. Right, 60 fields have positive central amplitudes in both bands. Dashed lines mark 2″, dotted lines 3″. The original 3″ cut applies to grid positions, so later fits can cross it. Points may overlap.

We assign one primary reason per field. Diffuse emission accounts for 23, optical confusion for ten, close Gaia pairs for eight, unstable or weak fits for eight, prior reports for seven and radio confusion for five. Two remain leads. These labels summarize the limiting evidence, without identifying a unique physical cause.

### Why a perfect score can fail

For Gaia DR3 5706795309022695680, a second Gaia source 1.56″ southeast can carry most of W3. At 323305381193919744 a 1.09″ southern neighbor can carry all of W3 and a LoTSS component lies 0.75″ away. Both fields earned ten points. At 574265341117366784, also ten, the eastward W3 shift is 3.35 times the local 95th-percentile recovery radius.

Other alternatives require wider searches. A northwest galaxy and southeast radio component flank 2262077159325810816. Near 5327128785694305024, a MeerKAT source 6.946″ away competes with several infrared priors on structured sky. Radio coincidence alone cannot identify the emitter.

---

## 5   Two targets for resolved imaging

The priority order reflects the likely value of a resolved observation. For each star we compare the screen to a common neighbor fit and to isolated artificial sources added to nearby sky. Pairs below give W3 / W4. The 95th percentile is the 132nd ordered radius in 138 trials per band, assigning infinite error to failed or boundary fits.

| Measurement | First priority | Second priority |
|---|---|---|
| Gaia DR3 | 3061588035898344064 | 133847437396606720 |
| AllWISE | J072650.13-020830.4 | J024249.33+330020.5 |
| Distance (pc) | 249.70 | 252.33 |
| S/N | 14.1 / 9.2 | 12.9 / 3.3 |
| Frames above 3σ | 12/13 and 8/13 | 11/11 and 0/11 |
| Grid offsets (″) | 0.56 / 0.90 | 1.35 / 0.56 |
| Neighbor fit (″) | 0.29 / 2.30 | 1.30 / 0.70 |
| Isolated recovery p95 (″) | 1.28 / 1.81 | 1.08 / unbounded |
| Masked correlation at 5′ | 0.654 | 0.347 |
| Image score | 9/10 | 7/10 |

These recovery tests place circular templates on the observed background without fitting neighbors. The sites overlap. Registration errors, profile mismatch and unresolved structure at the target can make the actual displacement larger. A percentile is a local comparison scale, with no direct conversion to a false-match probability.

### Sample 2   /   A K7 dwarf with a southeast W4 shift

LAMOST DR5 spectrum 88601145 gives K7. DR11 observation 939715012 gives 4061 K and log g = 4.61 in cgs units (Cui et al. 2012, Luo et al. 2015, V/162). The DR5 equivalent widths are +0.17 ± 0.17 Å around Hα and −0.10 ± 0.22 Å around lithium, positive for absorption. Six pixels per window and continuum uncertainty limit the age information.

W3 is close to Gaia. W4 shifts 1.84″ east and 1.37″ south. Its radius rises from 1.74″ alone to 2.30″ with a northwest neighbor and 3.18″ with additional optical priors. It exceeds the isolated recovery scale. The Legacy DR10 southern footprint lacks a covering brick. Neither spectroscopy nor repeated W4 detections close this gap.

### Sample 1   /   A quieter field with marginal W4

A smaller W4 radius and weaker wide-field correlation favor this field. Yet seven W4 trials hit the search boundary, leaving no finite p95. The fitted W3 residual points south, 0.39″ east and 1.25″ south, beyond the isolated W3 recovery scale. All W3 frames pass the repeat threshold and no W4 frame does. Stellar ownership remains unconfirmed for both leads.

---

## 6   A blind recovery of an extreme excess

### Gaia DR3 4404112795931977984   /   Sample 13

This field entered the random draw without being supplied as a target. Its photometry and fitted positions make it the clearest test here of whether a previously reported extreme excess can pass the search. The literature comparison followed selection. This is a blind recovery with respect to prior identity, using overlapping survey data.

| Measurement | W3 | W4 |
|---|---|---|
| Catalog S/N | 62.4 | 45.1 |
| Exposures above 3σ | 10/10 | 10/10 |
| Grid radius (″) | 0.71 | 0.56 |
| Neighbor-fit radius (″) | 0.54 | 0.48 |
| Local contrast | 198.56 | 212.11 |
| Isolated recovery p95 (″) | 0.061 | 0.210 |

At 102.46 pc the source has an extreme mid-infrared signal near a late K dwarf. Both fits remain below 0.7″ under six sky choices. The score is 9/10 because the masked 90″ correlation is 0.965. A separate AKARI 18 μm detection lies 0.09″ away with flux 146.2 ± 3.7 mJy. This source passes both the initial selection and the native-image tests for strong, compact emission.

### A comparison with earlier work

Mizuki et al. (2024) list the same EDR3 identifier with W3 flux 34.251 mJy against 3.673 mJy predicted. The ratio of 9.33 ranks second among 373 W3 candidates in that table. Their W4 candidate flag is zero despite a listed flux. The rank is specific to their W3 selection. Fomichev’s all-sky tables and subsequent record on this star both contain its identifier. Skydex also links TIC 187412469 and the same AllWISE counterpart. These records establish prior reporting.

We recover the rank by comparing the unrounded target ratio with the other 372 catalog ratios. Only one exceeds it. The nearest higher and lower ratios are 11.91 and 6.96, well clear of rounding in the comparison table.

### What the recovery tests

The fitted radii exceed those expected for ideal centered Gaussian injections. An empirical W3 template gives 0.23″ within a 0.09–0.42″ range for five comparison stars. W4 lacks an equivalent local calibration. A subarcsecond contaminant or companion remains possible. This example demonstrates recovery of a real infrared signal through the full procedure. One recovery cannot determine completeness or identify the emitting material.

---

## 7   Prior reports and positive controls

The same seven Hephaistos fields pass the photometric cuts separately in every draw. The comparison bypasses the random parent selection. Some controls fail later checks. Reusing the seven measures consistency of implementation and supplies no independent replication of a recovery probability. The controls were specified in advance, unlike the random recovery in Sample 13.

### Prior infrared interpretations

| Gaia DR3 | Sample | Evidence in the earlier record |
|---|---|---|
| 6074647919231574272 | 2 | Luhman (2022), full disk in Lower Centaurus Crux |
| 2729864278282260992 | 6 | Theissen & West (2017), Sgro & Song (2021), M7V excess |
| 1387779494698794112 | 7 | Theissen & West (2014), entry 140, M5 excess |
| 528932957743584000 | 7 | Sgro & Song (2021), Table 3, extended emission rejection |
| 216609185151960576 | 8 | Young et al. (2015), Yao et al. (2018), Class II and disk |
| 4404112795931977984 | 13 | Mizuki et al. (2024), Fomichev (2026), Skydex |
| 3216098140043280000 | 13 | Hernández et al. (2014), Spitzer Class II candidate |

The 10/10 M7V field links through 2MASS J22354702+1142160 and SDSS J223547.06+114215.6. Conversely, the previously rejected field has 17/17 W4 repeats but a free W4 width at the 30″ ceiling. An earlier rejection and six reported excesses or disk candidates account for all seven prior dispositions. Five additional disk matches failed the population check before detailed review.

The full disk in Sample 2 illustrates the difference between catalog passage and physical interpretation. The AllWISE name and photometry match the disk table. The SigMA assignment (Ratzenböck et al. 2023) and SPYGLASS IV (Kerr et al. 2023) support a young environment. Neither association independently measures the disk flux.

### Context that changes the interpretation

El-Badry et al. (2021) pair 2069512953444508928 and 5256984552342920832 with brighter neighbors in separate systems. Luhman (2024) and Žerjal et al. (2023) identify 5324420379321244032 in IC 2391. Its Class III entry has blank W3 and W4 excess fields. Žerjal et al. also list the four magnitudes of Hyades dwarf 3310612404379251840. Published measurements alone do not establish a disk.

The electronic crosswalk separates prior infrared claims from cluster assignments, spectra, activity, catalog pairings and earlier searches. A source can appear in several studies. We count it once. Incomplete indexing, changing identifiers, unsearched aliases and missing survey coverage limit any inference of novelty.

---

## 8   Sample 14 remains a screening result

Of 250,000 sources, 96,197 met the eligibility criteria and 126 passed Stage 1. Stage 2 retained 52. Eight fields placed both peaks inside 3″. Gaia DR3 6116169601448786816 matched a full disk in Luhman (2022), leaving seven. None has a common native-image score or final attribution in this analysis.

| Gaia DR3 | pc | b (°) | W3 / W4 S/N | Grid radii (″) | Caution |
| --- | --- | --- | --- | --- | --- |
| 2236926071361280000 | 268.95 | +13.92 | 9.8 / 4.0 | 0.901 / 0.901 | Optical neighbor |
| 217195985061363072 | 161.26 | -15.84 | 7.0 / 4.6 | 0.559 / 1.118 | Motion tension |
| 5528508845747642496 | 259.80 | +0.13 | 10.7 / 3.5 | 1.031 / 1.803 | Low latitude |
| 2169007142171265664 | 234.96 | +3.23 | 8.7 / 4.2 | 1.601 / 2.000 | Match uncertain |
| 6369814255228361216 | 88.41 | -34.53 | 14.5 / 3.4 | 1.275 / 2.475 | Prior flag |
| 6049353722933481344 | 247.64 | +17.50 | 14.1 / 5.9 | 0.791 / 2.500 | W4 near cut |
| 463148313762333696 | 297.90 | +2.20 | 11.1 / 5.0 | 1.521 / 2.658 | Low latitude |

Temperatures and fractional luminosities in the accompanying table assume a common host and gray dust. They come from a fit to Ks and W1–W4. The adopted 3400 K stellar temperature for two fields is an assumption. The tabulated fits should be revisited after identifying the source of the flux.

### What to check first

The two fields with W4 S/N ≥ 5 have W4 grid offsets of 2.500″ and 2.658″. Both have Gaia neighbors at 6–12″. For 6049353722933481344 the initial CatWISE discrepancy is 6.25σ. For 463148313762333696 the latitude of +2.20° increases concern about structured emission. A shift in a low-resolution grid fit is a reason to examine local recovery and alternative sky models.

The highest-latitude survivor, 6369814255228361216, has marginal W4, an initial motion discrepancy of 6.39σ and a SIMBAD association with Sgro & Song (2021). A reference returned near a source can represent a rejection or a comparison object. We leave that association unclassified pending an exact table-level check.

For 2236926071361280000, equal radial offsets conceal different directions. The W3 peak is 0.75″ east and 0.50″ south, while W4 is 0.75″ west and 0.50″ north. The two peaks are 1.80″ apart. A radial threshold alone discards this information.

### Scope of the cumulative count

The full campaign contains 1,314,247 eligible and 893,984 strict-eligible sources. Stage 1 yielded 1,831 hits including the Pilot. Stage 2 yielded 627 passes in the fourteen large draws. We exclude the last draw from all confirmation and follow-up rates. Counting its unfinished fields as failures would artificially lower those rates.

---

## 9   Limits on the observed yield

Through Sample 13 there are zero confirmed new stellar excesses and zero confirmed technosignatures. For either zero count the one-sided Poisson upper rate is −ln(α)/n and the Clopper–Pearson upper fraction is 1 − exp[ln(α)/n]. We use α = 0.05 or 0.01. Values below are per million sources. The two models differ beyond the first few digits.

| Denominator | n | Poisson 95% | Binomial 95% | Poisson 99% | Binomial 99% |
|---|---|---|---|---|---|
| Raw | 3,254,340 | 0.920535 | 0.920534 | 1.415086 | 1.415085 |
| Eligible | 1,218,050 | 2.459449 | 2.459446 | 3.780773 | 3.780766 |
| Strict eligible | 829,821 | 3.610095 | 3.610088 | 5.549595 | 5.549579 |

![Conditional yields](fig4-upper-limits.png)

Figure 4. Exact binomial limits for zero confirmations at left. At right, two-sided 95% Clopper–Pearson intervals for the two imaging priorities. The horizontal scales differ. Eligibility changes the denominator, and each lead meets the strict cuts.

| Follow-up yield | Count | Per million | Lower 95% | Upper 95% |
|---|---|---|---|---|
| Raw | 2 | 0.614564 | 0.074427 | 2.220014 |
| Eligible | 2 | 1.641969 | 0.198850 | 5.931343 |
| Strict eligible | 2 | 2.410158 | 0.291881 | 8.706293 |

For k = 2 leads the endpoints use the 0.025 quantile of Beta(k, n − k + 1) and the 0.975 quantile of Beta(k + 1, n − k). They describe the frequency of a follow-up decision. They do not measure how many leads are genuine.

---

## 10   Interpretation and next observations

### A conditional experiment

The audited tier contains 1,460,181 strict parents, 1,218,050 primary eligible sources and 829,821 strict-eligible sources. The strict parent and primary eligibility cuts overlap. Of 1,705 Stage 1 hits, 1,259 meet the strict parent conditions. Of 63 audited fields, 55 do. The Pilot’s only hit, 6032351214424816896, failed localization at 6.56″ and 8.00″. The large draws contributed 575 Stage 2 passes and 74 fields inside both radii.

The formulas are exact under an independent constant-probability binomial model or a Poisson exposure model. Selection changes across draws, correlated backgrounds, repeated beams and judgment in ranking violate simple exchangeability. The intervals are conditional reference calculations. They omit uncertainty in detection efficiency, classification, catalog coverage and the effects of searching many fields.

Confirmation requires both convincing stellar localization and evidence against conventional alternatives for any more exotic claim. A survey without complete follow-up can yield zero confirmations even in a population rich in disks. The raw denominator includes stars too faint or too crowded to pass. No population limit on dust, waste heat or the fraction of stars hosting technology follows without a calibrated selection function and an explicit physical model.

### The next discriminating measurement

Obtain subarcsecond 10–15 μm imaging registered to contemporary near-infrared astrometry. Resolve the southern feature near the second target and test the southeast position near the first at 20–25 μm. Compare stellar and stationary sky predictions at a second epoch. A co-moving compact signal would justify modeling ordinary dust and multiplicity. A stationary component could instead account for the observed color.

### Conclusion

The two surviving targets illustrate complementary failure modes. One needs an explanation for displaced, repeatable W4 light. The other requires a secure W4 detection and a test of displaced W3 light. The previously reported extreme excess in Sample 13 shows that a strong nearby source can survive the same review. The observations support a short list for imaging and leave the origin of both new leads open.

### Data availability and acknowledgments

The accompanying tables preserve every retained field, the pre-veto localizations, comparison records and measured inputs to all scores. The scripts reproduce the census, classification totals, intervals and figures. The compact release does not rerun archive queries, pixel fits or literature searches. We acknowledge ESA Gaia and DPAC, NASA/IPAC IRSA, WISE, NEOWISE, 2MASS, unWISE, CatWISE, Pan-STARRS, Legacy Surveys, LAMOST, CDS, the radio surveys and contributing catalog teams.

---

## References and data documentation

### Earlier searches and tests of attribution

- [Patel, R. (2026a). Where is the excess? Zenodo · doi 10.5281/zenodo.25165126](https://doi.org/10.5281/zenodo.25165126)

- [Patel, R. (2026b). Which star owns the infrared excess? Zenodo · doi 10.5281/zenodo.25166661](https://doi.org/10.5281/zenodo.25166661)

- [Patel, R. (2026c). Mid-infrared localization near Gaia DR3 3061588035898344064. Zenodo · doi 10.5281/zenodo.25167858](https://doi.org/10.5281/zenodo.25167858)

- [Contardo & Hogg (2024). Infrared excesses in FGK stars. AJ 168, 157 · doi 10.3847/1538-3881/ad6b90](https://doi.org/10.3847/1538-3881/ad6b90)

- [Suazo et al. (2024). Project Hephaistos II. MNRAS 531, 695–707 · doi 10.1093/mnras/stae1186](https://doi.org/10.1093/mnras/stae1186)

- [Ren, Garrett & Siemion (2024). Hephaistos candidates. RNAAS 8, 145 · doi 10.3847/2515-5172/ad5017](https://doi.org/10.3847/2515-5172/ad5017)

- [Ren, Garrett & Siemion (2025). Candidate G. MNRAS Letters 538, L56 · doi 10.1093/mnrasl/slaf006](https://doi.org/10.1093/mnrasl/slaf006)

- [Ren et al. (2026). Archival diagnostics for potential background contaminants. arXiv 2607.03619](https://arxiv.org/abs/2607.03619)

- [Zackrisson et al. (2026). Project Hephaistos IV. JWST observations of two candidates. arXiv 2607.09460](https://arxiv.org/abs/2607.09460)

### Prior excesses, disk classifications and earlier rejections

- [Mizuki et al. (2024). Frequencies of warm debris disks. AJ 167, 275 · doi 10.3847/1538-3881/ad3df8](https://doi.org/10.3847/1538-3881/ad3df8)

- [Fomichev, M. (2026). All-sky Hephaistos reanalysis, vetting tables v3. Zenodo · doi 10.5281/zenodo.23995362](https://doi.org/10.5281/zenodo.23995362)

- [Fomichev, M. (2026). IRAS F15452-0120, data and scripts. Zenodo · doi 10.5281/zenodo.24047564](https://doi.org/10.5281/zenodo.24047564)

- [Skydex. Gaia 4404112795931977984, TIC 187412469. Source record and cross-identifications.](https://skydex.org/gaia-dr4-4404112795931977984)

- [Theissen & West (2014). M-dwarf infrared excesses. ApJ 794, 146 · doi 10.1088/0004-637X/794/2/146](https://doi.org/10.1088/0004-637X/794/2/146)

- [Theissen & West (2017). Collisions of terrestrial worlds. AJ 153, 165 · doi 10.3847/1538-3881/aa6343](https://doi.org/10.3847/1538-3881/aa6343)

- [Sgro & Song (2021). Nearby Gaia DR2 M dwarfs. MNRAS 508, 3084 · doi 10.1093/mnras/stab2400](https://doi.org/10.1093/mnras/stab2400)

- [Hernández et al. (2014). σ Orionis. ApJ 794, 36, Table 8 · doi 10.1088/0004-637X/794/1/36](https://doi.org/10.1088/0004-637X/794/1/36)

- [Young et al. (2015). Spitzer c2d XII, Perseus. AJ 150, 40. VizieR J/AJ/150/40.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/150/40)

- [Yao et al. (2018). IN-SYNC VIII. ApJ 869, 72. VizieR J/ApJ/869/72.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/869/72)

- [Luhman (2022). Circumstellar disks in Sco-Cen. AJ 163, 25. VizieR J/AJ/163/25.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/163/25)

- [Luhman (2022). Stellar populations in Sco-Cen. AJ 163, 24. VizieR J/AJ/163/24.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/163/24)

---

## References and data documentation   /   continued

### Stellar populations, activity and counterparts

- [El-Badry, Rix & Heintz (2021). A million binaries from Gaia eDR3. MNRAS 506, 2269 · doi 10.1093/mnras/stab323](https://doi.org/10.1093/mnras/stab323)

- [Luhman (2024). Nearby associations, Table 3. AJ 168, 159. VizieR J/AJ/168/159.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/168/159)

- [Žerjal et al. (2023). Young open clusters, Table C.1. A&A 678, A75. VizieR J/A+A/678/A75.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A%2BA/678/A75)

- [Hunt & Reffert (2023). Open cluster census II. A&A 673, A114. VizieR J/A+A/673/A114.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A%2BA/673/A114)

- [Meingast et al. (2021). Coronae of nearby star clusters. A&A 645, A84. VizieR J/A+A/645/A84.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A%2BA/645/A84)

- [Ratzenböck et al. (2023). SigMA clusters in Sco-Cen. A&A 677, A59. VizieR J/A+A/677/A59.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A%2BA/677/A59)

- [Kerr et al. (2023). SPYGLASS IV. ApJ 954, 134. VizieR J/ApJ/954/134.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/954/134)

- [Kounkel & Covey (2019). Local Galactic structure. AJ 158, 122. VizieR J/AJ/158/122.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/158/122)

- [Kounkel et al. (2020). Untangling the Galaxy II. AJ 160, 279. VizieR J/AJ/160/279.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/160/279)

- [Rampalli et al. (2021). Praesepe rotation from K2. ApJ 921, 167. VizieR J/ApJ/921/167.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/921/167)

- [Delfini et al. (2025). Accretion properties within 500 pc. A&A 699, A145. VizieR J/A+A/699/A145.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A%2BA/699/A145)

- [Fratta et al. (2021). Gaia/IPHAS Hα excess. MNRAS 505, 1135. VizieR J/MNRAS/505/1135.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/505/1135)

- [Vioque et al. (2020). Pre-main-sequence stars. A&A 638, A21. VizieR J/A+A/638/A21.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A%2BA/638/A21)

- [Medan et al. (2021). K and M dwarf cross-matching. AJ 161, 234. VizieR J/AJ/161/234.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/161/234)

### Survey references and measurement definitions

- [Cui et al. (2012). The LAMOST telescope. RAA 12, 1197 · doi 10.1088/1674-4527/12/9/003](https://doi.org/10.1088/1674-4527/12/9/003)

- [Luo et al. (2015). The LAMOST regular survey. RAA 15, 1095 · doi 10.1088/1674-4527/15/8/002](https://doi.org/10.1088/1674-4527/15/8/002)

- [LAMOST DR5. Spectrum 88601145, optical classification.](https://dr5.lamost.org/spectrum/fits/88601145)

- [LAMOST DR11. Low-resolution stellar parameters, observation 939715012. VizieR V/162.](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=V/162)

- [Shimwell et al. (2026). LoTSS DR3. A&A 707, A198. Raw components, VizieR J/A+A/707/A198.](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A%2BA/707/A198)

- [Mutale et al. (2026). MeerKAT Galactic Plane survey. MNRAS 546, staf1849 · doi 10.1093/mnras/staf1849](https://doi.org/10.1093/mnras/staf1849)

- [ESA. Gaia DR3 data model, §20.1.1. Source identifiers and random index.](https://gea.esac.esa.int/archive/documentation/GDR3/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html)

- [IRSA. AllWISE Explanatory Supplement, §II.1.a. Photometry and single-exposure counts.](https://irsa.ipac.caltech.edu/data/WISE/docs/release/AllWISE/expsup/sec2_1a.html)
