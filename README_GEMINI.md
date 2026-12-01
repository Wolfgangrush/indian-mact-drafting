# 🇮🇳 Indian Motor Accident Claims Drafting — Gemini CLI Port

> The same `indian-mact-drafting` pipeline you know, now invokable from Gemini CLI. **Same 6-agent pipeline. Same canonical agent specs. Same filing-grade output. Different LLM brain.**

**Version:** Gemini port 2026-05-24 · **License:** MIT · **Publisher:** wolfgang_rush

---

## What this port adds

```
indian-mact-drafting/
├── .claude-plugin/                  ← Claude plugin manifest (unchanged)
├── agents/                          ← Canonical 6-agent specs (unchanged · single source of truth)
├── skills/                          ← 10 case-type skills + shared base (unchanged)
├── .gemini/                         ← NEW
│   └── commands/
│       ├── reader.toml · format.toml · drafter.toml
│       ├── verifier.toml · refiner.toml · overseer.toml
│       └── pipeline.toml             ← runs all 6 sequentially
├── GEMINI.md                        ← NEW · auto-loaded context
└── README_GEMINI.md                 ← NEW · this file
```

Each Gemini command reads its canonical spec from `agents/<name>/<name>.md` via shell injection at call time — `.md` files remain the single source of truth.

---

## Install — 4 steps

### Step 1 — Install Gemini CLI and `.docx` rendering dependencies

Requires Node.js 20+ ([download](https://nodejs.org/)), **pandoc**, and **Python 3 with `python-docx`**:

```bash
npm install -g @google/gemini-cli
gemini --version

# macOS (Homebrew)
brew install pandoc
# Ubuntu / Debian: sudo apt-get install pandoc

# Python dependency (from the plugin root)
pip install -r requirements.txt
```

### Step 2 — Set your API key

Get one from [Google AI Studio](https://aistudio.google.com/apikey).

**For client work → enable PAID billing first** (free tier sends prompts into training).

```bash
echo 'export GEMINI_API_KEY="paste-your-key-here"' >> ~/.zshrc
source ~/.zshrc
```

### Step 3 — Prepare your case folder

```
<case-folder>/
├── case-config.md + state-config.md           ← advocate-supplied (required)
├── laws/                            ← put required statute PDFs here
└── inputs/                          ← case documents (<documents>.pdf)
```

### Step 4 — Launch Gemini CLI from the plugin folder

```bash
cd "indian-mact-drafting"
gemini
```

Gemini auto-loads `GEMINI.md` + all 7 slash commands.

---

## Use — the 7 commands

| Command | Stage | Output |
|---|---|---|
| `/reader <folder>` | 1 | `case-facts.md` + `case-facts.docx` |
| `/format <folder>` | 2 | `format-shell.md` + `format-shell.docx` |
| `/drafter <folder>` | 3 | `draft-v1.md` + `draft-v1.docx` |
| `/verifier <folder>` | 4 | `verification-report.md` + `verification-report.docx` |
| `/refiner <folder>` | 5 | `draft-v2.md` + `draft-v2.docx` |
| `/overseer <folder>` | 6 | `opposing-notes.md` + `opposing-notes.docx` + `final-draft.md` + `final-draft.docx` |
| `/pipeline <folder>` | all | runs 6 sequentially |

---

## Privacy

- **Important:** Case documents you load are sent to the AI model you use (Gemini or Claude), and the model sees real names, numbers, and figures. The `[Placeholder]` labels in `case-facts.md` are a **drafting aid**, NOT a privacy control.
- If confidentiality requires it, remove or mask client identifiers before loading documents into the case folder (the separate [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository can be used by hand for that, as an optional manual step).
- ✅ **Gemini paid tier** → templates, study, public-record / consented matters (with client consent + DPA where required)
- ✅ **Local Ollama** (via parent `ailawfirm-india` CLI) → local execution option under BCI Rule 17
- ❌ **Gemini free tier** → never for client work
- ❌ **Any cloud LLM** for client data without consent + DPA → breach of BCI Rule 17 + Advocates Act §35

---

## Forum support

**Forum:** Motor Accident Claims Tribunal (territorial district) / High Court for Section 173 MV Act appeal / Magistrate Court for rash and negligent driving / Commissioner under the Employees' Compensation Act 1923 / Collector under Section 174 MV Act (and Claims Enquiry Officer / Claims Settlement Commissioner under the 2022 Hit-and-Run Scheme)

**Case types covered:** Section 166 fault-based claim · Section 164 structured lump-sum claim · Section 161 hit-and-run Solatium Scheme (2022) claim · Section 147 / 150 (formerly 149) third-party insurance claim · Interim compensation application · Section 173 High Court appeal · MACT award execution (Order 21 CPC / Section 174) · Employees' Compensation Act 1923 claim · Motor-vehicle criminal defence (BNS / BNSS 2023) · Section 174 Collector-route recovery

---

## What this port does NOT do

- Does **NOT** modify any existing file in the plugin
- Does **NOT** replace the Claude port
- Does **NOT** invent its own agent specs (reads canonical `.md` at call time)
- Does **NOT** route around BCI Rule 17 / DPDP Act 2023

---

## ⚖️ Compliance

Same Supreme Court e-Committee alignment as the Claude port: *"AI and digital tools must be used as supportive instruments and should not be allowed to override judicial reasoning."* — Justice Rajesh Bindal, April 2026.

Every draft must be advocate-owned and human-verified before filing.

---

## ⚠️ Third-party CLI tools — user assumes all risk

The publisher does NOT recommend Gemini CLI specifically, receives no compensation from Google, and verifies no claims about Gemini's privacy posture. Use of this Gemini port is at your own risk under MIT license + Google's Gemini API terms.

---

`चलिए शुरू करें · Let's begin.` 🙏
