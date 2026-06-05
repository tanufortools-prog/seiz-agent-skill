# Client Handoff Documentation — SEIZ Agency

## Project: {{project_name}}
**Client**: {{client_name}} | **Date**: {{date}} | **Version**: {{version}}

---

## 1. Asset Inventory
| Asset | Format | Version | Path | Size | Checksum (SHA256) |
|-------|--------|---------|------|------|-------------------|
|       |        |         |      |      |                   |

---

## 2. Brand Guidelines Summary
**Colors**:
- Primary: `{{primary_hex}}` — {{usage}}
- Secondary: `{{secondary_hex}}` — {{usage}}
- Accent: `{{accent_hex}}` — {{usage}}
- Semantic: Success `#00A859` / Warning `#FFB300` / Error `#E53935`

**Typography**:
- Headings: {{heading_font}} — {{weights}}
- Body: {{body_font}} — {{weights}}
- VN diacritics: ✅ Verified

**Logo**: {{logo_variants}} — Clear space: {{value}} — Min size: {{value}}

**Icon Set**: {{icon_set_name}} — {{style}} — {{source_link}}

---

## 3. Design System Tokens (Reference)
```json
{
  "colors": { ... },
  "typography": { ... },
  "spacing": { ... },
  "borderRadius": { ... },
  "shadows": { ... }
}
```
Full tokens: `{{tokens_file_path}}` (JSON/CSS/Figma)

---

## 4. Component Library (If Applicable)
| Component | Variants | States | Props Doc | Storybook |
|-----------|----------|--------|-----------|-----------|
| Button    | Primary/Secondary/Ghost | Default/Hover/Active/Disabled/Loading | {{link}} | {{link}} |
| Input     | Text/Select/Textarea | Default/Focus/Error/Disabled | {{link}} | {{link}} |
| ...       |          |        |           |           |

---

## 5. File Structure (Delivered)
```
{{project_name}}/
├── brand/
│   ├── logos/           # SVG, PNG @1x/2x/3x, favicon
│   ├── colors/          # .ase, .json, CSS custom props
│   ├── typography/      # Font files, @font-face CSS
│   └── guidelines.pdf   # Full brand book
├── design-system/
│   ├── tokens.json      # Design tokens (Style Dictionary)
│   ├── tokens.css       # CSS custom properties
│   └── figma/           # .fig file or Figma link
├── assets/
│   ├── static/          # Images (WebP, PNG, JPG @1x/2x/3x)
│   ├── motion/          # MP4, WebM, Lottie JSON
│   └── interactive/     # React/Vue components, HTML prototypes
├── documentation/
│   ├── README.md        # This file
│   ├── MANIFEST.json    # Full inventory with hashes
│   ├── usage-guide.md   # How to use each asset
│   └── changelog.md     # Version history
└── source/
    ├── figma/           # Source .fig files
    ├── after-effects/   # Source .aep files
    └── code/            # Source repos (if separate)
```

---

## 6. Usage Rights & Licenses
| Asset Type | License | Scope | Attribution | Expiry |
|------------|---------|-------|-------------|--------|
| Brand identity | {{license}} | Global, perpetual | {{yes/no}} | Never |
| Stock photography | {{license}} | {{scope}} | {{yes/no}} | {{date}} |
| Fonts | {{license}} | {{scope}} | {{yes/no}} | {{date}} |
| Custom illustrations | {{license}} | Global, perpetual | {{yes/no}} | Never |
| Code components | MIT / {{custom}} | {{scope}} | {{yes/no}} | Never |

---

## 7. Technical Implementation Notes
**Web**:
- CSS tokens: Import `design-system/tokens.css` → use `var(--token-name)`
- Components: Install via `npm i @{{client}}/ui-components` or copy source
- SSR compatible: Yes/No
- Browser support: Last 2 Chrome/Firefox/Safari/Edge + iOS Safari + Chrome Android

**Mobile (iOS/Android)**:
- Tokens: `DesignTokens.json` for Style Dictionary → Swift/Kotlin
- Assets: `@2x/@3x` in `Assets.xcassets` / `res/drawable-xxxhdpi`
- Fonts: Include in app bundle, `UIAppFonts` / `fontProvider`

**Print**:
- CMYK conversions verified: {{yes/no}}
- Bleed: 3mm standard
- Color profiles: FOGRA39 / US Web Coated SWOP

---

## 8. Maintenance & Support
**SEIZ Retainer**: {{yes/no}} — {{hours/month}} hrs
**Support Channel**: {{slack/email/jira}} — {{contact}}
**SLA**: {{response_time}} — {{resolution_time}}
**Update Cadence**: {{monthly/quarterly/on-demand}}

**Versioning**: SemVer (`MAJOR.MINOR.PATCH`)
- PATCH: Bug fixes, token tweaks
- MINOR: New components, token additions (backward compatible)
- MAJOR: Breaking changes (token removals, component API changes)

---

## 9. Google Drive Sync
**Folder**: `{{gdrive_folder_link}}`
**Structure**: Mirrors delivered structure above
**Sync Script**: `scripts/gdrive-sync.py` — runs weekly / on-demand
**Last Sync**: {{timestamp}}

---

## 10. Sign-Off
| Role | Name | Email | Date | Approved |
|------|------|-------|------|----------|
| SEIZ Creative Lead |      |       |      | [ ] |
| SEIZ Technical Lead |     |       |      | [ ] |
| Client Brand Lead |       |       |      | [ ] |
| Client Technical Lead |    |       |      | [ ] |

---

**Questions?** Contact: {{seiz_contact}} — {{email}} — {{phone}}
**Repository**: `https://github.com/tanufortools-prog/seiz-agent-skill` (this skill)