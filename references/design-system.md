# SEIZ Design System — Vietnamese Market Conventions

## Core Principles
- **High density, high utility**: Zalo/Shopee information density — compact grids, minimal whitespace
- **Light-mode default**: Dark mode as opt-in, not default
- **Clear status semantics**: Green (success/active), Yellow (warning/pending), Red (error/critical)
- **Vietnamese-first typography**: System fonts (SF Pro / Roboto) with VN diacritic support
- **Touch-first, mouse-comfortable**: 44px minimum touch targets, dense but not cramped

## Color System

### Semantic Colors
| Token | Light | Dark | Usage |
|-------|-------|------|-------|
| `--color-success` | `#00A859` | `#00C853` | Green — confirmed, active, positive |
| `--color-warning` | `#FFB300` | `#FFD600` | Yellow — pending, attention needed |
| `--color-error` | `#E53935` | `#EF5350` | Red — error, destructive, critical |
| `--color-info` | `#1E88E5` | `#64B5F6` | Blue — info, neutral actions |

### Brand Colors (per client)
- **Primary**: `{{client_primary}}` — main brand actions, headers
- **Secondary**: `{{client_secondary}}` — supporting elements
- **Accent**: `{{client_accent}}` — highlights, CTAs

### Neutral Scale (VN preference: warmer grays)
| Token | Value | Usage |
|-------|-------|-------|
| `--gray-50` | `#FAFAFA` | Page background |
| `--gray-100` | `#F5F5F5` | Card background |
| `--gray-200` | `#EEEEEE` | Borders, dividers |
| `--gray-300` | `#E0E0E0` | Input borders |
| `--gray-400` | `#BDBDBD` | Disabled text |
| `--gray-500` | `#9E9E9E` | Secondary text |
| `--gray-600` | `#757575` | Body text |
| `--gray-700` | `#616161` | Headings |
| `--gray-800` | `#424242` | High emphasis |
| `--gray-900` | `#212121` | Maximum emphasis |

## Typography Scale (VN-optimized)
| Token | Size | Weight | Line Height | Usage |
|-------|------|--------|-------------|-------|
| `--text-display` | 32px | 700 | 1.2 | Hero headlines |
| `--text-h1` | 24px | 700 | 1.3 | Page titles |
| `--text-h2` | 20px | 600 | 1.4 | Section headers |
| `--text-h3` | 16px | 600 | 1.5 | Subsection headers |
| `--text-body-lg` | 16px | 400 | 1.6 | Body copy (VN friendly) |
| `--text-body` | 14px | 400 | 1.6 | Standard body |
| `--text-body-sm` | 13px | 400 | 1.5 | Dense lists, tables |
| `--text-caption` | 12px | 400 | 1.4 | Meta, labels |
| `--text-micro` | 11px | 500 | 1.3 | Tags, badges |

## Spacing System (4px base)
| Token | Value | Usage |
|-------|-------|-------|
| `--space-1` | 4px | Micro gaps |
| `--space-2` | 8px | Element padding |
| `--space-3` | 12px | Component gaps |
| `--space-4` | 16px | Section padding |
| `--space-5` | 24px | Major sections |
| `--space-6` | 32px | Page margins |
| `--space-8` | 48px | Hero sections |

## Border Radius
| Token | Value | Usage |
|-------|-------|-------|
| `--radius-none` | 0 | Tables, full-width banners |
| `--radius-sm` | 4px | Buttons, inputs, tags |
| `--radius-md` | 8px | Cards, modals, dropdowns |
| `--radius-lg` | 12px | Prominent cards |
| `--radius-full` | 9999px | Pills, avatars, FABs |

## Shadows (Subtle, VN style)
| Token | Value | Usage |
|-------|-------|-------|
| `--shadow-sm` | `0 1px 2px rgba(0,0,0,0.05)` | Cards, inputs |
| `--shadow-md` | `0 4px 8px rgba(0,0,0,0.08)` | Modals, dropdowns |
| `--shadow-lg` | `0 8px 24px rgba(0,0,0,0.12)` | Toasts, FABs |

## Icon System
- **Style**: Outlined, 24px base, 2px stroke
- **Set**: Phosphor Icons / Material Symbols (consistent weight)
- **VN-specific**: Zalo, Shopee, MoMo, VNPay, VietQR icons as needed

## Component Patterns (VN Market)

### Data-Dense Table
- Sticky header, horizontal scroll on mobile
- Row hover: `--gray-50`, selected: `--color-info` 10%
- Status badges: semantic colors only
- Actions: icon-only with tooltip, max 3 per row

### Card Grid (Masonry/List toggle)
- Default: 2-col desktop, 1-col mobile
- Image: 16:9 or 4:3, object-fit: cover
- Content: max 3 lines clamped, expand on click

### Form Density
- Label above input (not left-aligned) — saves horizontal space
- Inline validation: semantic color + icon, no toast
- VN phone: `+84 XX XXX XXXX` mask
- VN address: Province → District → Ward cascade

### Navigation
- Bottom nav (mobile): 5 max, icon + label
- Sidebar (desktop): Collapsible, icon-only when collapsed
- Breadcrumbs: Always show on depth > 2

## Motion
- **Duration**: 150ms (micro), 250ms (standard), 350ms (macro)
- **Easing**: `cubic-bezier(0.4, 0, 0.2, 1)` — Material standard
- **Reduce motion**: Respect `prefers-reduced-motion`

## Accessibility (VN Context)
- **Contrast**: WCAG AA minimum (4.5:1 text, 3:1 UI)
- **Focus**: Visible ring `--color-info` 2px offset 2px
- **Screen readers**: VN language tags in HTML `lang="vi-VN"`
- **Touch targets**: 44×44px minimum (Apple/Google standard)

---

**Usage**: Import tokens as CSS custom properties or design tokens JSON. Each client project extends/adapts this base.