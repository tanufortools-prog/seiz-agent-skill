---
name: seiz-agency
description: "SEIZ Creative Agency domain skill — brand strategy, creative workflows, client delivery, asset management"
version: 0.1.0
author: SEIZ
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [creative-agency, brand-strategy, creative-workflow, client-delivery, asset-management]
    related_skills: []
---

# SEIZ Agency Skill

Domain-specific skill for SEIZ Creative Agency operations. Encodes agency processes, brand frameworks, client workflows, and delivery standards.

## Load Order (Tier 1 → Tier 2 → Tier 3)

Tier 1 (always load):
- `knowledge/self/identity.md` — founder profile, ventures SSoT
- `knowledge/self/communication.md` — AI collaboration model, response controls
- `knowledge/self/mental_model.md` — mindset, decisional heuristics, aesthetic opinions

Tier 2 (index router):
- `knowledge/INDEX.md` — maps to Tier 3 business/legal profiles

Tier 3 (load on demand via skill logic):
- Business profiles, legal profiles, client profiles, vendor profiles

## Project Context (seiz-brain)
This skill reads/writes to the active brain repo at `$SEIZ_KNOWLEDGE_PATH/..`:
- `PORTFOLIO.md` — project index, status, paths
- `projects/<id>/BRAIN.md` — context, decisions, constraints
- `projects/<id>/PROJECT_BRIEF.md` — scope and deliverables
- `projects/<id>/PROGRESS.md` — current state and next steps
- `projects/<id>/ASSETS.md` — asset map
- `projects/<id>/<phase>/` — phase-specific briefs, progress, PRDs

## Agency Workflows

### 1. Brief Intake → Strategy
```
Input: Client brief (raw)
Process:
  1. Parse brief → structured brief (template: references/brief-template.md)
  2. Brand audit (if existing brand) → reference: scripts/brand-audit.py
  3. Competitive landscape → template: references/competitive-analysis.md
  4. Strategy framework → output: strategy-deck (template: templates/strategy-deck.md)
Decision gate: Client sign-off on strategy
```

### 2. Creative Development
```
Input: Signed strategy
Process:
  1. Creative directions (3 concepts) → template: templates/creative-direction.md
  2. Design system / brand guidelines → reference: references/design-system.md
  3. Asset production (static, motion, interactive) → scripts/asset-pipeline.py
  4. QA checklist → template: references/qa-checklist.md
Decision gate: Internal review → Client review → Revision (max 2 rounds)
```

### 3. Delivery & Handoff
```
Input: Approved assets
Process:
  1. Asset packaging (formats, naming, structure) → scripts/package-assets.py
  2. Handoff documentation → template: templates/handoff-doc.md
  3. Google Drive sync (asset storage) → scripts/gdrive-sync.py
  4. Invoice trigger → reference: templates/invoice-template.md
Decision gate: Client acceptance
```

### 4. Retainer / Ongoing
```
Monthly cycle:
  1. Performance review → template: templates/monthly-report.md
  2. Backlog grooming → reference: references/backlog-grooming.md
  3. Resource planning → scripts/resource-plan.py
```

## SEIZ-Specific Conventions

- **Vietnamese market default**: High-density, Zalo/Shopee style, light-mode, compact grids, Green/Yellow/Red status tags
- **AI-integrated workflows**: Every brief passes through AI strategy assist; every asset passes through AI QA
- **Markdown-first**: All briefs, strategies, reports as markdown (portable, diffable, version-controlled)
- **Owned tooling**: Lightweight custom scripts over heavy SaaS dependencies
- **SSoT ownership**: Single source of truth in this skill + knowledge/ — no scattered docs

## Skill Commands

| Command | Description |
|---------|-------------|
| `seiz brief <client> <project>` | Scaffold new brief from template |
| `seiz strategy <brief-path>` | Generate strategy deck from brief |
| `seiz creative <strategy-path>` | Scaffold 3 creative directions |
| `seiz qa <asset-dir>` | Run QA checklist on assets |
| `seiz package <asset-dir>` | Package assets for delivery |
| `seiz handoff <project-path>` | Generate handoff documentation |
| `seiz sync <project-path>` | Sync assets to Google Drive |
| `seiz report <client> <month>` | Generate monthly performance report |
| `seiz project <id> [--all]` | Load project context from brain (PORTFOLIO + BRAIN + PROGRESS + phases) |

## Upgrade Protocol

This skill lives at: `https://github.com/tanufortools-prog/seiz-agent-skill`

**To upgrade:**
```bash
cd ~/.hermes/skills/seiz-agency
git pull origin main
# Or if installed via hermes: hermes skill update seiz-agency
```

**To propose changes:**
1. Edit files in this repo
2. `git commit -m "feat: ..." && git push` → auto-triggers skill reload
3. Or open PR for review

## References

- `references/brief-template.md` — Structured brief intake
- `references/competitive-analysis.md` — Competitive landscape framework
- `references/design-system.md` — SEIZ design system conventions
- `references/qa-checklist.md` — Asset QA checklist
- `references/backlog-grooming.md` — Retainer backlog process
- `references/project-structure.md` — Brain repo project conventions & PORTFOLIO schema

## Templates

- `templates/strategy-deck.md` — Strategy presentation structure
- `templates/creative-direction.md` — Creative direction concept doc
- `templates/handoff-doc.md` — Client handoff documentation
- `templates/monthly-report.md` — Monthly retainer report
- `templates/invoice-template.md` — Invoice structure

## Scripts

- `scripts/brand-audit.py` — Automated brand audit from URLs/assets
- `scripts/project-loader.py` — Load project context from PORTFOLIO.md + BRAIN.md + PROGRESS.md + phases
- `scripts/asset-pipeline.py` — Asset processing pipeline
- `scripts/package-assets.py` — Delivery packaging
- `scripts/gdrive-sync.py` — Google Drive asset sync
- `scripts/resource-plan.py` — Team/resource planning