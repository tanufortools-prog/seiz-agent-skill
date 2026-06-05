# Asset QA Checklist — SEIZ Agency

## Pre-Flight (Before Production)
- [ ] Brief signed off by client
- [ ] Strategy deck approved
- [ ] Creative direction selected (1 of 3)
- [ ] Brand guidelines finalized (colors, fonts, logo usage)
- [ ] Asset specs documented (formats, sizes, naming)
- [ ] Technical constraints confirmed (platform, file limits, code requirements)

## Design QA (Per Asset)
### Visual Accuracy
- [ ] Matches approved creative direction
- [ ] Brand colors exact (hex/token, not eye-dropped)
- [ ] Typography: correct tokens, VN diacritics render
- [ ] Logo usage: clear space, correct variant, no distortion
- [ ] Icon style consistent (weight, size, corner radius)
- [ ] Imagery: licensed, correct aspect ratio, no compression artifacts

### VN Market Specific
- [ ] Vietnamese text: no broken diacritics, proper line breaking
- [ ] Number formatting: `1.000.000` (VN) not `1,000,000`
- [ ] Date format: `DD/MM/YYYY` or `DD tháng MM, YYYY`
- [ ] Currency: `₫` symbol, comma separators
- [ ] Phone: `+84 XX XXX XXXX` format
- [ ] Address: Province/District/Ward hierarchy correct

### Layout & Density
- [ ] Spacing uses 4px base system
- [ ] Touch targets ≥ 44×44px
- [ ] Text hierarchy: display → h1 → h2 → h3 → body → caption
- [ ] No orphan lines, no widowed words in VN text
- [ ] Responsive breakpoints tested: 375 / 768 / 1440px

## Technical QA (Per Asset)

### Static Assets (Images)
- [ ] Formats: WebP (primary), PNG (transparency), JPG (photos)
- [ ] Sizes: @1x, @2x, @3x for raster; SVG for vectors
- [ ] Naming: `{{project}}/{{component}}-{{variant}}-{{size}}.{{ext}}`
- [ ] Optimization: WebP quality 85, PNG compressed (oxipng), SVG cleaned (svgo)
- [ ] Color profile: sRGB embedded

### Motion Assets
- [ ] Formats: MP4 (H.264, main profile), WebM (VP9), Lottie JSON
- [ ] Duration: ≤ 15s loops, ≤ 30s one-shot
- [ ] Frame rate: 30fps standard, 60fps for UI micro-interactions
- [ ] File size: < 2MB (mobile), < 10MB (desktop hero)
- [ ] Transparency: WebM/HEVC for alpha, Lottie for vectors

### Interactive / Code Assets
- [ ] No console errors/warnings
- [ ] TypeScript strict mode passes
- [ ] ESLint + Prettier clean
- [ ] Unit tests ≥ 80% coverage (critical paths)
- [ ] Storybook stories for all components
- [ ] A11y: axe-core passes, keyboard nav works, ARIA labels present

## Delivery Package QA
- [ ] Folder structure matches `references/delivery-structure.md`
- [ ] `README.md` with usage instructions
- [ ] `MANIFEST.json` with all files, hashes, versions
- [ ] Source files included (Figma, PS, AI, .lottie, source code)
- [ ] License/usage rights documented per asset
- [ ] Google Drive sync verified (folder structure matches)

## Sign-Off
| Role | Name | Date | Signature |
|------|------|------|-----------|
| Creative Lead |      |      |           |
| Technical Lead |     |      |           |
| Account Lead |      |      |           |
| Client |          |      |           |

---

**Automation**: Run `seiz qa <asset-dir>` to execute scripted checks.