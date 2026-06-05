# SEIZ Project Structure — Brain Repo Conventions

## Root Structure
```
seiz-brain/
├── AGENTS.md              # Agent context (this file defines the brain)
├── PORTFOLIO.md           # Project index table (source of truth for active projects)
├── BRAIN.md               # Brain OS rules (session start/end, core principles)
├── CHANGELOG.md           # Brain version history
├── INDEX.md               # Knowledge index router (Tier 1/2/3)
├── knowledge/             # Tier 1-3 knowledge
│   ├── self/
│   │   ├── identity.md
│   │   ├── communication.md
│   │   └── mental_model.md
│   ├── business/
│   │   ├── brand_identity.md
│   │   ├── legal_profile.md
│   │   └── financial_logic.md
│   └── policy-radar/
├── inbox/                 # Raw client inputs, unsorted
├── content/               # Blog posts, social content
└── projects/              # ALL project work lives here
```

## Project Structure (per project)
```
projects/<project-id>/
├── BRAIN.md               # Project context, decisions, constraints (REQUIRED)
├── PROJECT_BRIEF.md       # Scope, deliverables, success metrics (REQUIRED)
├── PROGRESS.md            # Current state, next steps, blockers (REQUIRED)
├── ASSETS.md              # Asset inventory, file map (when assets exist)
├── finance/               # Financial tracking (optional)
│   ├── FINANCE_PLAN.md
│   ├── CONTRACTORS.md
│   └── SUMMARY.md
├── LEARNINGS.md           # Post-project learnings (optional)
├── data_request.md        # Client data needs (optional)
└── <phase-name>/          # Phase/sub-project folders
    ├── PROJECT_BRIEF.md   # Phase-specific brief
    ├── PROGRESS.md        # Phase progress
    ├── PRD.md             # Product requirements (for digital products)
    ├── UI_DESIGN_BRIEF.md # UI/UX brief
    └── output/            # Phase deliverables, reviews
```

## PORTFOLIO.md Schema
| Column | Description | Example |
|--------|-------------|---------|
| ID | Zero-padded number | 01, 02, 03 |
| Project | Markdown link to project folder | `[26-campaign-meiji](projects/26-campaign-meiji/)` |
| Type | Campaign / Identity / Game / Digital Product / Retainer | Campaign |
| Status | ACTIVE / ON_HOLD / DONE / ARCHIVED | ACTIVE |
| Phase | Current phase name | R2 Revision / Polish / Discovery |
| Next Action | Immediate next step | Client feedback on KV |
| Updated | ISO date (YYYY-MM-DD) | 2026-04-08 |

## Naming Conventions
- **Project ID**: `YY-<slug>` (e.g., `26-campaign-meiji`)
- **Phase folder**: `<nn>-<slug>` (e.g., `01-kv`, `02-mini-web-game`)
- **Files**: UPPER_SNAKE_CASE.md for canonical files (BRAIN, PROGRESS), kebab-case for others

## Cross-References
- PORTFOLIO.md links use relative paths from repo root
- Project BRAIN.md references knowledge files via `../knowledge/...`
- Phase PROGRESS.md references parent project BRAIN.md
- Assets reference Google Drive paths in ASSETS.md

## Maintenance Rules
1. PORTFOLIO.md updated on: project create, status change, phase change, weekly maintenance
2. PROGRESS.md updated each session with decisions/learnings
3. BRAIN.md append-only for decisions, constraints, context
4. ASSETS.md synced with Google Drive on delivery
5. CHANGELOG.md updated with brain version bumps

## Project Loader Script
```bash
# Load full project context
python scripts/project-loader.py 01 --all --format markdown

# Load only PROGRESS for quick status
python scripts/project-loader.py 02 --progress --format markdown

# Export JSON for pipeline
python scripts/project-loader.py 03 --all --output project-03.json
```