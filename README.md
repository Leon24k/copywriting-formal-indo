<div align="center">

# copywriting-formal-indo

**Formal Indonesian writing for AI coding agents, delivered as polished Word documents.**

An [Agent Skill](https://agentskills.io) that teaches your agent to write, edit, and check formal
Indonesian (*bahasa Indonesia ragam baku*): SOPs, banking and ISO procedures, FSD/TSD
specifications, official decrees, and contracts. It ships the rules, the templates, a linter, and a
`.docx` builder.

![Agent Skills](https://img.shields.io/badge/Agent%20Skills-SKILL.md-6f42c1)
![Output](https://img.shields.io/badge/output-.docx-2b579a)
![Python](https://img.shields.io/badge/python-3.9%2B-3776ab)
![Language](https://img.shields.io/badge/bahasa-Indonesia-c8102e)

![Demo: lint a typical draft, rewrite it, build a full SOP, open it in Word](docs/demo.gif)

</div>

## Why

Ask an AI agent for an SOP in Indonesian and you usually get one of two things. Either it reads
like a chat message ("di lakukan", "melakukan pengecekan", "jam 23:00"), or it overcorrects into
dictionary Indonesian nobody at a bank actually writes ("rekam cadang", "peladen", "tembolok").
Both get sent back in review.

This skill aims for the middle: **formal, not stiff**. It writes the way a senior IT or legal
practitioner in Indonesia writes. Grammar, spelling, and notation follow EYD V. The terms your
readers already use (*backup*, *server*, *deploy*) stay in, italicized. Requirements get testable,
regulations stay current, and **a linter checks the output** before it becomes a `.docx`.

### Before and after

| Typical draft | With `copywriting-formal-indo` | What changed |
|---|---|---|
| Backup database core banking **di lakukan** setiap hari **jam 23:00 WIB**. | *Backup* basis data *core banking* berjalan otomatis setiap hari **pukul 23.00 WIB**. | *di-* joined to the verb; clock time written *pukul* + dot; English terms kept, in italics |
| Apabila backup gagal maka operator **akan melakukan pengecekan** dan backup ulang **secepatnya**. | Jika *backup* gagal, operator **harus memeriksa** penyebabnya dan menjalankan ulang *backup* **paling lambat 1 jam** setelah notifikasi kegagalan diterima. | a plain verb instead of *melakukan pengecekan*; *harus* for an obligation; a real deadline instead of "ASAP" |
| Data backup **di simpan** di server DRC **dimana** retensinya **adalah merupakan** 30 hari. | Data *backup* disimpan di server DRC dengan masa retensi 30 hari. | no *dimana* as a connector; no doubled *adalah merupakan* |
| KF-01 \| Sistem **akan** menampilkan saldo dengan **cepat** dan **user friendly**. | KF-001 \| Sistem **harus** menampilkan saldo **paling lama 2 detik** setelah pengguna membuka menu Saldo. | requirements say *harus*, not *akan*, and can be tested; fixed-width IDs |
| **Kepada Yth.** Bapak Direktur, bersama ini kami kirimkan perjanjian yang sudah **di tanda tangani** dan **bermaterai Rp 6.000,-**. | **Yth.** Direktur Utama, bersama ini kami kirimkan perjanjian yang telah **ditandatangani** dan **bermeterai Rp10.000**. | standard letter salutation; correct spelling; current stamp duty |

It fixes what's wrong and leaves what's normal alone. If your team writes *rekam cadang* because
OJK does, tell the agent once and it remembers (see *Learns from you* below).

The linter finds **27 issues** in the draft above. The revised version is clean. Both files are in
[`examples/`](examples) and are covered by the test suite.

## What it covers

| Domain | Documents | Standards applied |
|---|---|---|
| **Technical & corporate** | Policies, SOPs and work instructions, backup and restore procedures, DRP/BCP, BRD, FSD/SRS, TSD/SDD, reports | POJK 11/POJK.03/2022, PADK OJK 1/2026, SEOJK 29/2022, ISO/IEC 27001:2022, ISO 22301, ISO/IEC/IEEE 29148, BSN PSN 08 |
| **Official correspondence** (*naskah dinas*) | Decrees (SK), internal regulations, circulars, assignment letters, memos, certificates | Lampiran II UU 12/2011, ANRI 5/2021, Permendagri 1/2023 |
| **Legal** | Contracts, cooperation agreements (PKS), MoUs, NDAs, addenda, powers of attorney, employment contracts (PKWT), warning letters, minutes, demand letters, shareholder resolutions | KUHPerdata, UU 40/2007, UU 10/2020, UU 24/2009, SEMA |
| **All of the above** | Effective sentences, modal verbs, IT terminology, spelling, notation | EYD V, KBBI VI, Badan Bahasa term database (PASTI) |

There are **29 ready-to-fill templates** in [`templates/`](templates). Every regulatory reference
was researched against primary sources as of **October 2026**. Items that could not be verified are
marked in the files.

![Pages of a generated SOP: cover, table of contents, sections, procedure table](docs/pages.png)

## Quick start

**1. Clone and install** (Python 3.9+):

```bash
git clone https://github.com/Leon24k/copywriting-formal-indo.git
cd copywriting-formal-indo
python -m pip install -r requirements.txt
python install.py
```

`install.py` copies the skill to `~/.agents/skills/`, the shared folder most agents read. It also
installs into the folder of every other agent it detects on your machine. Restart your agent
afterwards.

**2. Ask your agent**, in Indonesian or English:

> Buatkan SOP backup dan restore basis data core banking untuk PT Bank Contoh, format Word.

> Rewrite this FSD section in formal Indonesian and check it with the linter.

> Periksa kontrak ini dan tandai klausul yang bermasalah. *(attach the .docx)*

The agent picks the matching template, drafts the document, runs the linter, fixes the findings,
and builds the `.docx`.

### Install options

```bash
python install.py --list                    # supported agents and their folders
python install.py --agent claude codex      # only these agents
python install.py --project path/to/repo    # project-level (.agents/skills + .claude/skills)
python install.py --link                    # symlink instead of copy (handy while editing the skill)
python install.py --uninstall
```

### Supported agents

| Agent | Skill folder used by `install.py` | Invoke |
|---|---|---|
| Codex (CLI, IDE, app) | `~/.agents/skills/` | automatic or `$copywriting-formal-indo` |
| Cursor, GitHub Copilot (VS Code and CLI), OpenCode, Windsurf / Devin Desktop, Cline, Roo Code, Goose, Amp, Qwen Code, Kimi Code, Gemini CLI | `~/.agents/skills/` | automatic, or `/copywriting-formal-indo` where supported |
| Claude Code | `~/.claude/skills/` | automatic or `/copywriting-formal-indo` |
| Antigravity (app, IDE, `agy` CLI) | `~/.gemini/config/skills/`, `~/.gemini/antigravity-cli/skills/` | automatic or `/copywriting-formal-indo` |
| Kiro | `~/.kiro/skills/` | automatic or `/copywriting-formal-indo` |
| ZCode (Z.ai) | `~/.zcode/skills/` | automatic or `$copywriting-formal-indo` |

The skill follows the open [Agent Skills specification](https://agentskills.io/specification): a
`SKILL.md` with `name` and `description`, plus `scripts/`, `references/`, and supporting folders.
Any other client that supports the spec can use it. Point the client at the cloned folder, or copy
it into the client's skills folder.

> Agents that read both `~/.claude/skills` and `~/.agents/skills` (OpenCode, Cursor, Copilot, Goose,
> Amp) may list the skill twice. The copies are identical, so this is harmless. To avoid it, install
> with `--agent universal`.

## How it works

```
your request ─► SKILL.md router ─► jenis/<type>.md rules + references/gaya-formal.md
                                         │
                       templates/<type>.md (draft in a light markdown syntax)
                                         │
                 scripts/lint.py ──► fix findings ──► scripts/build_docx.py ──► .docx (+ PDF preview)
```

- **Rules**: one file per document family in [`jenis/`](jenis), with the legal basis, the canonical
  structure, and defects found by dissecting real documents (8 contracts, 6 decrees, 6 SOPs and
  policies, 5 SRS/SDD documents). Cross-cutting style rules are in [`references/`](references).
- **Builder** ([`scripts/build_docx.py`](scripts/build_docx.py)) turns a markdown-like source into
  Word. It is verified with Microsoft Word and LibreOffice renders.
  - Layout profiles:
    - `dokumen`: A4, Arial 11;
    - `kontrak`;
    - `keputusan`: F4, Bookman Old Style, following ANRI;
    - `surat`.
  - Numbered headings with an automatic table of contents.
  - Running header with the document number and a classification label; "Page x of y" footer.
  - Auto-numbered table and figure captions; column widths that never break words.
  - Code blocks, note boxes, and images.
  - Legal layout: hanging-indent articles, an initials box on every page, a stamp-duty box, and a
    signature block that is never stranded on its own page.
  - Syntax reference: [`references/format-naskah.md`](references/format-naskah.md).
- **Linter** ([`scripts/lint.py`](scripts/lint.py)) accepts `.md` or `.docx`:

| Check | Catches |
|---|---|
| `KATA` | 180+ spelling, style, and terminology rules: KBBI/EYD forms, nominalization, calques, pleonasms, un-italicized foreign terms, clock notation, stamp duty, currency format |
| `SPEK` | duplicate or mixed requirement IDs, *akan* instead of *harus*, untestable words (*cepat*, *mudah*, *tidak pernah*), requirements without a modal verb |
| `TERBILANG` | numbers that don't match their spelled-out words: `5.000.000 (lima ratus ribu)` |
| `HARI` | weekday that doesn't match the date |
| `PASAL` | skipped or duplicated article/paragraph numbers, references to articles that don't exist |
| `ISTILAH` | defined terms written inconsistently |
| `SK` | decree rules: *Menimbang* clauses, legal-hierarchy order of *Mengingat*, *diktum* sequence, effective-date clause |
| `KONTRAK` | conflicting or missing dispute forum, governing law, uncapped penalties, undefined force majeure, Art. 1266 waived without Art. 1267 |
| `ISIAN` | leftover placeholders |

- **Learns from you.** When you correct the agent's wording, it adds the rule to
  [`data/kustom.tsv`](data/kustom.tsv) or to the *Preferensi pengguna* section of `SKILL.md`. Each
  rule is visible and can be deleted. Install with `--link` if you want learned rules to stay in
  your clone.

## Use the tools directly

```bash
python scripts/lint.py draft.md                 # or contract.docx
python scripts/build_docx.py examples/sop-backup-core-banking.md --pdf
python scripts/terbilang.py rp 150000000        # Rp150.000.000,00 (seratus lima puluh juta rupiah)
python scripts/terbilang.py tanggal 2026-10-24  # Sabtu, tanggal 24 (dua puluh empat) bulan Oktober ...
python tests/test_skill.py
```

## Repository layout

```
SKILL.md            entry point: router, workflow, universal rules, self-audit checklist
jenis/              rules per document family (policy/SOP, specification, decree, contract, ...)
references/         style guide, legal drafting, stamp duty/notary, naskah syntax
templates/          29 templates
data/               linter word lists (kata.tsv) and learned corrections (kustom.tsv)
scripts/            build_docx.py, lint.py, terbilang.py
examples/           filled SOP + before/after samples used in this README
install.py          multi-agent installer
tests/              python tests/test_skill.py
```

## Limitations

- **Outputs are drafts.** Legal documents need review by an advocate or notary. Compliance documents
  must match your internal policies and the regulator's latest rules.
- **Some law is changing right now.** This includes the new Manpower Law (Constitutional Court
  ruling 168/PUU-XXI/2023), PP 33/2026 on personal data protection, the ISO 9001:2026 transition,
  and POJK 34/2025 for rural banks (from 18 December 2026). The skill flags these as items to verify.
- **Building `.docx` needs Python with shell access.** Agents without a terminal can still use the
  writing rules, but can't run the linter or the builder.
- **Microsoft Word gives the most accurate final check.** LibreOffice previews can paginate slightly
  differently. Fields such as the table of contents update when Word asks to update fields on open.
