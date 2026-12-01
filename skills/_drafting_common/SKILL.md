---
name: _drafting_common
description: Shared reference for all 10 MACT / motor-vehicle-litigation drafting skills. Holds the anti-pollution rules, the placeholder-labelling drafting convention (a drafting aid, NOT a privacy control — the AI model sees real names, numbers, and figures), the AI-style-marker blacklist, citation discipline, statutory currency rules (Motor Vehicles Act 1988 as amended 2019 / Central MV Rules 1989 / State MV Rules / Employees' Compensation Act 1923 / BNS / BNSS / BSA 2023 / IPC → BNS section map for rash and negligent driving / CrPC → BNSS / IEA → BSA / old §163A → current §164 / pre-2019 §161 → 2022 Hit-and-Run Scheme), the Sarla Verma multiplier table, the Pranay Sethi future-prospects + conventional-heads framework, the Section 168 award-head map, the Section 147 / 150 (formerly 149) insurer-liability framework, the Section 167 MV Act election-clause discipline, the limitation framework (pre-14 Nov 1994; 14 Nov 1994–31 Mar 2022 no bar; on/after 1 Apr 2022 6-month Section 166(3) limit; Section 173 = 90 days; EC Act = 2 years), and the territorial-jurisdiction rule under Section 166(2). NOT invoked directly — referenced from every case-type skill in this plugin.
allowed-tools: Read
---

# `_drafting_common` — shared MACT drafting infrastructure

## Privacy and placeholder-labelling notice

Motor-accident pleadings contain some of the most sensitive material an advocate handles — deceased identities, post-mortem reports, medico-legal certificates, bereaved-dependant identities, minor children's identities, income-and-tax records, FIR particulars, insurance-policy particulars. Understand clearly how data flows:

1. **The case documents you load are sent to the AI model you use (Claude or Gemini)**, and the model sees real names, numbers, and figures.
2. **Reader** labels parties, vehicles, policy numbers, FIR numbers, hospitals, medical bills, and income figures with structural `[Placeholder]` tokens in `case-facts.md` (with the mapping stored in its header) as a **drafting aid** — NOT a privacy control. **Format / Drafter / Verifier / Overseer / Refiner** all run inside the AI model session and read `case-facts.md` and `case-config.md` directly.
3. If confidentiality requires it, **remove or mask client identifiers before loading documents** into the case folder; the separate `pseudonymisation-gateway` repository can be used by hand for that, as an optional manual step.
4. Keep case folders outside git repositories or create a local `.gitignore` inside each case folder (the plugin's `.gitignore` excludes `case-facts.*`, `format-shell.*`, `draft-v*.*`, `final-draft.*`, `verification-report.*`, `opposing-notes.*`, `case-config.md`, and `state-config.md` within the plugin repo only).

## AI-style-marker blacklist

Stripped by the Refiner before output:

- Em-dash (`—`) used as sentence-internal pause (replaced with semicolon or comma-bounded clause)
- Sentence-final *thereby* / *hereby* / *whereby* without an attached verb
- *Moreover*, *furthermore*, *additionally*, *in addition* as sentence-openers — replaced with *"The Claimants submit that"* / *"The Claimants further submit that"*
- *Navigate*, *delve*, *foster*, *robust*, *seamless* (metaphorical uses)
- *It is important to note that*, *it should be noted that*, *worthy of note* — replaced with direct prose
- Bullet-list-style structure in operative paragraphs (operative paragraphs are numbered, not bulleted)

## Citation discipline

The Drafter does **not** generate case names + citations from training memory. Every case citation in any explanatory note or recital must trace to a user-supplied source. Untraceable citations become `[CITATION NEEDED]` placeholders.

Headline cases the Verifier scans for fabrication:

- *Sarla Verma v. Delhi Transport Corporation* (2009) 6 SCC 121 — multiplier table tied to deceased's age band
- *National Insurance Co. Ltd. v. Pranay Sethi* (2017) 16 SCC 680 — constitution-bench reform on future prospects (**50% / 30% / 15%** for permanent salaried; **40% / 25% / 10%** for self-employed / fixed salary) + conventional heads (funeral ₹15,000; loss of estate ₹15,000; loss of consortium ₹40,000) with 10% triennial revision
- *Reshma Kumari v. Madan Mohan* (2013) 9 SCC 65 — reaffirmation of Sarla Verma multiplier framework
- *Magma General Insurance v. Nanu Ram* (2018) 18 SCC 130 — extension of consortium head to filial and parental consortium
- *National Insurance Co. Ltd. v. Birender* (2020) — refinement on quantification of consortium for dependants
- *Royal Sundaram Alliance Insurance Co. Ltd. v. Mandala Yadagari Goud* (2019) 5 SCC 554 — inference of income where direct evidence unavailable
- *Erudhaya Priya v. State Express Transport Corporation* (2020) — quantification for injury claims with permanent disability
- *Jiju Kuruvila v. Kunjujamma Mohan* (2013) 9 SCC 166 — income proof discipline
- *New India Assurance v. Asha Rani* (2003) 2 SCC 223 — gratuitous passenger and goods-carriage liability
- *National Insurance Co. v. Swaran Singh* (2004) 3 SCC 297 — pay-and-recover doctrine; insurer's primary liability to third party with right of recovery against owner on breach
- *Oriental Insurance v. Meena Variyal* (2007) 5 SCC 428 — insurer's liability for owner-self-driving accidents
- *Ningamma v. United India Insurance* (2009) 13 SCC 710 — gratuitous-passenger liability framework
- *Manjuri Bera v. Oriental Insurance* (2007) 10 SCC 643 — heirship and legal-representative entitlement
- *Jai Prakash v. National Insurance Co.* (2010) 2 SCC 607 — Detailed Accident Report (DAR) framework
- *United India Insurance Co. v. Patricia Jean Mahajan* (2002) 6 SCC 281 — international-comparator on compensation methodology

## Statutory currency rules

Every pleading filed today should cite the operative statute. Common substitution checks:

- **IPC Section 279 (rash driving) → BNS 2023 Section 281** in any prosecution arising from a post-BNS-commencement accident.
- **IPC Section 304A (causing death by negligence) → BNS 2023 Section 106** (verify current sub-section in light of post-enactment notifications on the contested hit-and-run sub-clause).
- **IPC Section 336 (endangering safety) → BNS 2023 Section 282**.
- **IPC Section 337 / 338 (causing hurt / grievous hurt by negligence) → BNS 2023 corresponding sections — verify**.
- **CrPC 1973 → BNSS 2023** in any procedural reference (Section 200 → 223; Section 482 → 528; Sections 467 — 473 limitation → BNSS corresponding sections).
- **IEA 1872 → BSA 2023** (Section 65B → 63 for electronic-record admissibility — e.g. dash-cam footage / CCTV; Section 126 → 132 for advocate-client privilege).
- **Old Section 163A MV Act → current Section 164 MV Act** per the Motor Vehicles (Amendment) Act 2019.
- **Pre-2019 Section 161 hit-and-run quantum (₹25,000 death / ₹12,500 grievous hurt) → Compensation to Victims of Hit and Run Motor Accidents Scheme, 2022** (effective 1 April 2022; ₹2,00,000 death / ₹50,000 grievous hurt; processed by Claims Enquiry Officer and Claims Settlement Commissioner / District Collector and paid via General Insurance Council — verify before drafting).
- **Workmen's Compensation Act 1923 → Employees' Compensation Act 1923** (renamed by the Workmen's Compensation (Amendment) Act 2009).

Dual-citation is acceptable in any transitional pleading.

## Sarla Verma multiplier table (Verifier reference — not for reproduction in pleadings)

The Verifier checks the multiplier applied in the Quantum Grounds against the *Sarla Verma v. DTC* (2009) 6 SCC 121 age-band table (as reaffirmed in *Reshma Kumari* (2013) 9 SCC 65 and *Pranay Sethi* (2017) 16 SCC 680). The Drafter cites *Sarla Verma* as authority, not the table verbatim:

| Age of deceased | Multiplier |
|---|---|
| Up to 15 years (per *Reshma Kumari*) | 15 |
| 15 to 20 years | 18 |
| 21 to 25 years | 18 |
| 26 to 30 years | 17 |
| 31 to 35 years | 16 |
| 36 to 40 years | 15 |
| 41 to 45 years | 14 |
| 46 to 50 years | 13 |
| 51 to 55 years | 11 |
| 56 to 60 years | 9 |
| 61 to 65 years | 7 |
| Above 65 years | 5 |

## Pranay Sethi future-prospects framework

Per the constitution-bench in *National Insurance Co. Ltd. v. Pranay Sethi* (2017) 16 SCC 680 (paras 59.3–59.4):

| Age band of deceased | Permanent salaried | Self-employed / fixed salary |
|---|---|---|
| Below 40 | 50% | 40% |
| 40 to below 50 | 30% | 25% |
| 50 to below 60 | 15% | 10% |
| 60 and above | nil | nil |

The Verifier checks the figure against these Constitution Bench percentages and flags any inconsistency.

## Pranay Sethi conventional-heads framework

Per *Pranay Sethi*, the conventional-heads at base values are:

- Funeral expenses — ₹15,000
- Loss of estate — ₹15,000
- Loss of consortium — ₹40,000 (extended to filial / parental consortium per *Magma General v. Nanu Ram*)

These figures stand revised at 10% every three years from the date of the *Pranay Sethi* judgment (31 October 2017). The Verifier checks that the figures applied in the pleading reflect the current triennial revision.

## Section 168 award-head completeness map

For a death claim under Section 166 MV Act, the admissible heads are:

- Loss of dependency (multiplier method)
- Loss of consortium (spousal + filial + parental)
- Loss of estate
- Funeral expenses
- Loss of love and affection — **do NOT claim as a separate head**; per *Satinder Kaur* (2021) 11 SCC 780 (and *Somwati* (2020) 9 SCC 644), loss of love and affection is subsumed under loss of consortium and claiming both causes double-counting
- Medical expenses (with exhibit anchors)
- Transportation expenses

For an injury claim under Section 166 MV Act, the admissible heads are:

- Pain and suffering
- Medical expenses (past and future)
- Attendant charges (where permanent disability)
- Loss of income (past — actual; future — multiplier method on permanent disability)
- Loss of amenities
- Loss of marriage prospects
- Loss of enjoyment of life
- Disfigurement / disability allowance

## Section 147 / Section 150 (formerly Section 149) insurer-liability framework

Section 147 prescribes the requirements of insurance policies (compulsory third-party cover). Under the substituted Chapter XI (Motor Vehicles (Amendment) Act, 2019, effective 1 April 2022), the insurer's duty to satisfy judgments and statutory defences moved from **Section 149** to **Section 150**:

- Section 150(2)(a)(i) [formerly Section 149(2)(a)(i)] — vehicle used in breach of permit / hire-or-reward / speed-racing / purpose conditions
- Section 150(2)(a)(ii) [formerly Section 149(2)(a)(ii)] — driver did not hold an effective driving licence
- Section 150(2)(b) [formerly Section 149(2)(b)] — policy void due to non-disclosure of material fact / false representation
- Note: the explicit recovery proviso in former Section 149(4) was structurally altered/omitted in Section 150; verify applicable Supreme Court / High Court rulings on pay-and-recover for post-1 April 2022 accidents.

Pay-and-recover doctrine per *National Insurance v. Swaran Singh* (2004) 3 SCC 297 — the insurer remains primarily liable to the third-party claimant even on breach, with a right of recovery against the owner.

## Section 167 MV Act election-clause

Where the workman / employee killed or injured in a motor-accident is entitled to claim either under the EC Act 1923 forum or the MACT forum under the MV Act 1988, the claimant must irrevocably elect ONE forum under Section 167 of the MV Act. The election is irrevocable. The Drafter pleads the election expressly in the opening of the chosen pleading.

## Limitation framework adapted for MACT matters

| Case-type | Limitation rule |
|---|---|
| Section 166 / 164 / 147 MACT petitions (pre-14 November 1994 accidents) | Subject to the pre-1994 Section 166(3) limitation regime (repealed w.e.f. 14 November 1994) |
| Section 166 / 164 / 147 MACT petitions (14 November 1994 to 31 March 2022 accidents) | NO limitation bar — Section 166(3) was repealed by the Motor Vehicles (Amendment) Act 1994 w.e.f. 14 November 1994 |
| Section 166 / 164 / 147 MACT petitions (accidents on or after 1 April 2022) | **6 months** from occurrence of the accident under re-inserted Section 166(3) (Section 53, Motor Vehicles (Amendment) Act, 2019, effective 1 April 2022) — verify condonation / Supreme Court interim orders before filing |
| Section 161 hit-and-run claims | Verify time-window and Form I / Form IV procedures under the Compensation to Victims of Hit and Run Motor Accidents Scheme, 2022 |
| Section 173 HC appeal | 90 days from date of award per first proviso to Section 173(1); extendable on sufficient cause shown |
| Section 174 Collector recovery | within the period prescribed in the award + Section 174 statutory window |
| EC Act 1923 claim | within two years of the accident OR within two years of the disease's first manifestation (Section 10 EC Act) |
| BNSS Magistrate prosecution | per the BNSS sections corresponding to CrPC Sections 467 — 473 |

## Territorial-jurisdiction rule under Section 166(2)

The Claim Petition may be filed in the Tribunal having jurisdiction over:

(a) the place where the accident occurred, OR
(b) the place where the claimant resides or carries on business, OR
(c) the place where the defendant resides.

The Drafter pleads the territorial-jurisdiction anchor in the opening paragraphs.


---

## v0.2.1 RENDER DISCIPLINE (load-bearing — Drafter must follow)

**Pandoc + reference.docx + post-pandoc fix script.** The Drafter writes Markdown using the heading discipline below. Pandoc converts the Markdown to `.docx` using the SHIPPED reference.docx at `${CLAUDE_PLUGIN_ROOT}/skills/_mact_drafting_base/reference.docx` — pre-customised with locked Word styles matching the filing-grade Bombay HC convention (extracted from an actual filed Second Appeal pleading):

- **Body (Normal)** — TNR 14pt, 1.5 line spacing, justified, 0.5cm first-line indent
- **Heading 1** — TNR 14pt **bold + centered** (NOT underlined) — for the Court / Forum / Tribunal header line and the case-number line
- **Heading 2** — TNR 14pt **bold + UNDERLINED + centered + letter-spacing** — for spaced section headers (`F A C T S`, `G R O U N D S`, `P R A Y E R`, `I N D E X`, `S Y N O P S I S`, `L I S T   O F   A N N E X U R E S`, `V E R I F I C A T I O N`)
- **Heading 3** — TNR 14pt **bold + UNDERLINED + centered** — for unspaced section headers (`TABULAR PARTICULARS`, `NEGLIGENCE GROUNDS`, `QUANTUM COMPUTATION`) and statutory opening (`CLAIM PETITION UNDER SECTION 166 OF THE MOTOR VEHICLES ACT 1988 …`)
- **Heading 4** — TNR 14pt **bold + UNDERLINED + left-aligned** — for left-anchored bold-underlined headings (`MOST RESPECTFULLY SHEWETH:`)
- **Tables** — `tblLayout = fixed`; first row bold centered; cell margins locked

### Markdown heading mapping

| Markdown | Rendered as | Used for |
|---|---|---|
| `# Heading 1` | Bold centered (no underline) | Court header line; case-number line; cover-page anchors |
| `## Heading 2` | Bold centered UNDERLINED with letter-spacing | Spaced section headers (`## F A C T S`, `## G R O U N D S`, `## P R A Y E R`, `## I N D E X`, `## S Y N O P S I S`, `## L I S T   O F   A N N E X U R E S`, `## V E R I F I C A T I O N`) |
| `### Heading 3` | Bold centered UNDERLINED | Unspaced section headers + statutory opening |
| `#### Heading 4` | Bold left UNDERLINED | `#### MOST RESPECTFULLY SHEWETH:` |
| Body paragraph | TNR 14pt justified 1.5 spacing 0.5cm first-line indent | Everything else |
| `**Bold inline**` | Bold | Property descriptors / annexure markers / key terms inline within Facts narrative |

### Bold-number paragraph convention

Facts and Grounds paragraphs use **BOLD NUMBERS**: `**1.**`, `**2.**`, `**3.**` followed by a tab + body. Renders as the gold-standard pleading layout.

### Two-step pandoc command (Step 2 is NON-NEGOTIABLE)

```bash
# Step 1 — pandoc → .docx with locked Word styles
pandoc draft-v1.md -o draft-v1.docx \
  --reference-doc="${CLAUDE_PLUGIN_ROOT}/skills/_mact_drafting_base/reference.docx" \
  --from=markdown+pipe_tables+raw_tex

# Step 2 — force table column widths
python3 "${CLAUDE_PLUGIN_ROOT}/skills/_mact_drafting_base/fix_docx_tables.py" draft-v1.docx
```

Step 2 forces column widths on every table — 5-col (Sr.No / Annx / Particulars / Date / Pgs) = 8/8/60/14/10; 4-col = 10/10/65/15; 3-col = 10/75/15; 2-col Dates–Events = 18/82. Locks first-row bold + centered + vertically-centered cells. **Skipping the fix script reproduces the v0.2.0 Index-table defect (Sr.No / Annx columns stacking vertically).**

Do NOT auto-generate a fresh reference.docx in the case folder. Use the shipped one or a `<case-folder>/reference.docx` override.

### Cover-page discipline

INDEX, SYNOPSIS, LIST OF ANNEXURES each begin on a new page (`\newpage` in Markdown) and carry ONLY: forum header (`#`) + case-number line (`#`) + short cause-title (Petitioner short name `///VERSUS///` Respondent short name) + section header (`##`) + table + Counsel block. DO NOT repeat the full party address block on cover pages.

### Pipeline-optionality (advocate-cost discipline)

The full 6-agent pipeline (Reader → Format → Drafter → Verifier → Refiner → Overseer) is **NOT** mandatory. Only the first three stages are required to produce a filing-grade draft. Stages 4–6 are OPTIONAL QC layers the advocate explicitly invokes. Default exit point is here, after Drafter (~280K tokens). Full pipeline ~600K tokens — disproportionate for routine pleadings.

When `draft-v1.docx` is written, the Drafter's job is complete. The advocate decides whether to invoke the QC stages.


---

## v0.2.2 OUTPUT-PAIRING DISCIPLINE (load-bearing — every agent must follow)

**Every `.md` output artifact MUST be paired with a `.docx`.** Advocates do not natively read Markdown — they read Word. Every pipeline output (case-facts.md from Reader, format-shell.md from Format, draft-v1.md from Drafter, verification-report.md from Verifier, draft-v2.md from Refiner, opposing-notes.md from Overseer) must have a corresponding `.docx` rendered with the same locked Word styles.

**This plugin produces pleadings** — the shipped reference.docx is the pleading variant (TNR 14pt 1.5 spacing, Heading 2 bold + UNDERLINED + centered with letter-spacing for the spaced `F A C T S` effect).

### How to produce the paired `.docx`

Every agent runs the shipped helper script as its final post-`.md`-write step:

```bash
bash "${CLAUDE_PLUGIN_ROOT}/skills/_mact_drafting_base/pair_md_to_docx.sh" <output.md>
```

The helper:
1. Resolves the reference.docx in `${CLAUDE_PLUGIN_ROOT}/skills/_mact_drafting_base/reference.docx`
2. Runs pandoc with `--reference-doc` and `--from=markdown+pipe_tables+raw_tex` to produce the `.docx`
3. Runs the shipped `fix_docx_tables.py` to force column widths on every table

For overriding (e.g., a per-case-folder reference.docx), pass the reference.docx as the second argument:

```bash
bash "${CLAUDE_PLUGIN_ROOT}/skills/_mact_drafting_base/pair_md_to_docx.sh" \
    <output.md> <case-folder>/reference.docx
```

### Per-agent output-pairing map

| Agent | `.md` output | Paired `.docx` |
|---|---|---|
| Reader | `case-facts.md` | `case-facts.docx` |
| Format | `format-shell.md` | `format-shell.docx` |
| Drafter | `draft-v1.md` | `draft-v1.docx` |
| Verifier | `verification-report.md` | `verification-report.docx` |
| Refiner | `draft-v2.md` | `draft-v2.docx` |
| Overseer | `opposing-notes.md` + `final-draft.md` | `opposing-notes.docx` + `final-draft.docx` |

Every agent calls `pair_md_to_docx.sh` once for each `.md` it writes. Skipping this step leaves the advocate with `.md` files that cannot be opened natively in Word.
