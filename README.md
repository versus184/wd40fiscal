# WD-40 Company (WDFC) — Financial Intelligence

> A comprehensive financial documentation & education site about WD-40 Company.
> 55+ pages of deep-dive analysis using 10 fiscal years of SEC filings (2016–2026).
> Built with Apple's iOS 26 Liquid Glass design language.

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Architecture & File Structure](#2-architecture--file-structure)
3. [Design System](#3-design-system)
4. [Liquid Glass Engine](#4-liquid-glass-engine)
5. [Animation Framework](#5-animation-framework)
6. [Navigation & UX](#6-navigation--ux)
7. [Content Structure — 55 Pages](#7-content-structure--55-pages)
8. [Chart System (Apple Stocks + Health)](#8-chart-system-apple-stocks--health)
9. [Data Extraction from Filings](#9-data-extraction-from-filings)
10. [Dark/Light Mode](#10-darklight-mode)
11. [GitHub Pages Deployment](#11-github-pages-deployment)
12. [Implementation Phases](#12-implementation-phases)
13. [Design Principles](#13-design-principles)
14. [Appendix: CSS Token Reference](#14-appendix-css-token-reference)
15. [Appendix: Animation Reference](#15-appendix-animation-reference)

---

## 1. Project Overview

### What We Are Building

A static HTML website that transforms WD-40 Company's SEC filings (10-K, 10-Q, DEF 14A, 8-K) from 2016–2026 into an interactive, beautifully designed financial education resource. The site teaches a reader to become an expert on WD-40's financials through 55+ sequential pages of clear explanation, data visualization, and contextual analysis.

### Design Inspiration

- **iOS 26 Liquid Glass** — Translucent, refractive UI material that floats above content
- **Apple Stocks app** — Clean financial charts with large headlines, minimal axes, green/red deltas
- **Apple Health app** — Ring visualizations, card-based metrics, progress indicators, gesture-driven interaction
- **Apple Books** — Sequential page navigation with persistent chapter sidebar
- **visionOS** — Depth, parallax, specular highlights that respond to movement

### Key Facts

| Item | Detail |
|------|--------|
| Company | WD-40 Company (NASDAQ: WDFC) |
| Fiscal Year End | August 31 |
| Data Range | FY2016 – FY2025 (10 complete fiscal years) + FY2026 partial |
| Filing Types | 10-K (annual), 10-Q (quarterly), DEF 14A (proxy), 8-K (current), ARS (shareholder report) |
| Page Count | 55 pages (~137,500 words) |
| Charts | ~60 data visualizations across all pages |
| Output | Static HTML files, GitHub Pages compatible |

---

## 2. Architecture & File Structure

```
/Users/vaidyanathan/Documents/ai/
│
├── index.html                    # Landing page / Page 1 of 55
├── page-01.html                  # Page 2: About WD-40 Company
├── page-02.html                  # Page 3: Company History
├── ... (through page-54.html)    # (index.html = page 0 internally)
│
├── assets/
│   ├── css/
│   │   ├── reset.css             # CSS reset (minimal, Apple-style)
│   │   ├── tokens.css            # All CSS custom properties (colors, type, spacing, glass)
│   │   ├── liquid-glass.css      # Glass layer system, backdrop-filter, SVG filter refs
│   │   ├── typography.css        # Apple type scale (SF Pro system font stack)
│   │   ├── layout.css            # Grid: sidebar + main content + top bar + page nav
│   │   ├── components.css        # Cards, sidebar links, buttons, tables, callouts, badges
│   │   ├── charts.css            # Chart.js Apple-themed configuration overrides
│   │   ├── animations.css        # @keyframes, transitions, entrance animations
│   │   └── dark-mode.css         # Dark mode overrides (driven by [data-theme="dark"])
│   │
│   ├── js/
│   │   ├── theme.js              # Dark/light mode toggle, system preference detection, persistence
│   │   ├── liquid-glass.js       # Specular cursor tracking, refraction enhancement, fallback detection
│   │   ├── navigation.js         # Sidebar rendering, page tracking, prev/next, keyboard shortcuts
│   │   ├── charts.js             # Chart.js initialization, Apple theme config, per-page chart setup
│   │   ├── animations.js         # Intersection Observer, scroll reveals, count-up, stagger
│   │   └── financial-data.js     # ALL extracted financial data (2016–2026) as a JS module
│   │
│   └── icons/                    # SVG icons in Apple SF Symbols style
│       ├── wdfc-icon.svg
│       ├── chevron-left.svg
│       ├── chevron-right.svg
│       ├── sun.svg
│       ├── moon.svg
│       ├── chart-line.svg
│       ├── chart-bar.svg
│       ├── dollar.svg
│       ├── percent.svg
│       ├── building.svg
│       ├── globe.svg
│       ├── shield.svg
│       ├── book.svg
│       └── arrow-right.svg
│
├── filings/                      # SEC filing data (read-only source)
│   ├── 2016/ ... 2026/
│   │   ├── 10-K/                 # Annual reports (primary data source)
│   │   ├── 10-Q/                 # Quarterly reports
│   │   ├── DEF 14A/              # Proxy statements (executive comp, governance)
│   │   ├── 8-K/                  # Current reports (material events)
│   │   ├── ARS/                  # Annual reports to shareholders
│   │   └── ... (other filings)
│   │
│   └── (all years: 2016–2026)
│
└── README.md                     # This document
```

### Why Multiple HTML Files (Not SPA)

- **GitHub Pages native**: Each URL like `/page-12.html` loads instantly, no JS routing
- **Bookmarked/Shareable**: Readers can link to specific pages
- **SEO**: If ever needed, each page has unique content
- **Progress persistence**: `navigation.js` saves `localStorage` with last-read page
- **No build step**: Just HTML + CSS + JS, push to GitHub, it works

### Shared Template

Each `.html` page shares an identical shell:
```html
<!DOCTYPE html>
<html lang="en" data-theme="auto">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <meta name="theme-color" content="#000000">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <title>Page X: [Title] — WD-40 Financial Intelligence</title>
  <link rel="stylesheet" href="assets/css/reset.css">
  <link rel="stylesheet" href="assets/css/tokens.css">
  <link rel="stylesheet" href="assets/css/liquid-glass.css">
  <link rel="stylesheet" href="assets/css/typography.css">
  <link rel="stylesheet" href="assets/css/layout.css">
  <link rel="stylesheet" href="assets/css/components.css">
  <link rel="stylesheet" href="assets/css/charts.css">
  <link rel="stylesheet" href="assets/css/animations.css">
  <link rel="stylesheet" href="assets/css/dark-mode.css">
</head>
<body>
  <!-- Persistent Sidebar -->
  <nav class="sidebar lg-surface" data-glass="heavy" id="sidebar">
    <div class="sidebar-header">
      <img src="assets/icons/wdfc-icon.svg" alt="" class="sidebar-icon" width="32" height="32">
      <div class="sidebar-titles">
        <span class="sidebar-title">WD-40 Company</span>
        <span class="sidebar-subtitle">Financial Intelligence</span>
      </div>
    </div>
    <div class="sidebar-scroll" id="sidebar-scroll">
      <!-- Rendered by navigation.js -->
    </div>
    <div class="sidebar-footer">
      <button class="sidebar-theme-btn" id="theme-toggle" aria-label="Toggle dark mode">
        <svg class="theme-icon-sun" viewBox="0 0 24 24" width="20" height="20">...</svg>
        <svg class="theme-icon-moon" viewBox="0 0 24 24" width="20" height="20">...</svg>
      </button>
      <span class="sidebar-version">Data: 2016–2026</span>
    </div>
  </nav>

  <!-- Main Content Area -->
  <main class="main-content" id="main-content">
    <!-- Top Bar (shrinks on scroll) -->
    <header class="top-bar lg-surface" id="top-bar" data-glass="light">
      <div class="top-bar-left">
        <span class="page-counter" id="page-counter">Page X of 55</span>
      </div>
      <div class="top-bar-center">
        <span class="chapter-label" id="chapter-label">Chapter N: [Chapter Name]</span>
      </div>
      <div class="top-bar-right"></div>
    </header>

    <!-- Page Content -->
    <article class="page" id="page-content">
      <!-- Per-page content goes here -->
    </article>

    <!-- Bottom Navigation -->
    <footer class="page-nav" id="page-nav">
      <a class="nav-btn lg-pill" id="prev-page" href="page-XX.html">
        <svg class="nav-icon" viewBox="0 0 24 24" width="20" height="20">...</svg>
        <span class="nav-label">Previous</span>
        <span class="nav-title" id="prev-title">[Previous Page Title]</span>
      </a>
      <div class="nav-divider"></div>
      <a class="nav-btn lg-pill lg-pill--accent" id="next-page" href="page-YY.html">
        <span class="nav-label">Next</span>
        <span class="nav-title" id="next-title">[Next Page Title]</span>
        <svg class="nav-icon" viewBox="0 0 24 24" width="20" height="20">...</svg>
      </a>
    </footer>
  </main>

  <!-- SVG Filters (global, hidden) -->
  <svg class="svg-filters" aria-hidden="true">
    <filter id="lg-refraction">...</filter>
    <filter id="lg-edge-blur">...</filter>
  </svg>

  <script src="assets/js/financial-data.js"></script>
  <script src="assets/js/theme.js"></script>
  <script src="assets/js/liquid-glass.js"></script>
  <script src="assets/js/navigation.js"></script>
  <script src="assets/js/charts.js"></script>
  <script src="assets/js/animations.js"></script>
</body>
</html>
```

---

## 3. Design System

### 3.1 Typography (Apple SF Pro system font stack)

```
--font-stack: -apple-system, BlinkMacSystemFont, 'SF Pro Text',
              'Helvetica Neue', Helvetica, Arial, sans-serif;
--font-display: -apple-system, BlinkMacSystemFont, 'SF Pro Display',
                'Helvetica Neue', Helvetica, Arial, sans-serif;
--font-mono: 'SF Mono', SFMono-Regular, Menlo, Monaco, monospace;
```

**Apple Dynamic Type Scale:**

| Token | Size | Weight | Line Height | Use |
|-------|------|--------|-------------|-----|
| `--large-title` | 34px | 700 (bold) | 41px | H1 — page title, headline metric |
| `--title-1` | 28px | 700 (bold) | 34px | H2 — section headers |
| `--title-2` | 22px | 700 (bold) | 28px | H3 — card headers |
| `--title-3` | 20px | 600 (semibold) | 25px | H4 — sub-section headers |
| `--headline` | 17px | 600 (semibold) | 22px | Headline body |
| `--body` | 17px | 400 (regular) | 22px | Body text |
| `--callout` | 16px | 400 | 21px | Callouts, annotations |
| `--subhead` | 15px | 400 | 20px | Subhead, secondary |
| `--footnote` | 13px | 400 | 18px | Footnotes, chart sources |
| `--caption-1` | 12px | 400 | 16px | Chart labels, small print |
| `--caption-2` | 11px | 400 | 13px | Legal, tiny notes |

### 3.2 Color System (Apple HIG Colors)

**Light Mode:**

```
--systemBlue:        #007AFF
--systemGreen:       #34C759
--systemRed:         #FF3B30
--systemOrange:      #FF9500
--systemYellow:      #FFCC00
--systemTeal:        #5AC8FA
--systemPurple:      #AF52DE
--systemPink:        #FF2D55
--systemIndigo:      #5856D6

--systemGray:        #8E8E93
--systemGray2:       #AEAEB2
--systemGray3:       #C7C7CC
--systemGray4:       #D1D1D6
--systemGray5:       #E5E5EA
--systemGray6:       #F2F2F7

--label:             #000000
--secondaryLabel:    #3C3C43   (opacity 0.6)
--tertiaryLabel:     #8E8E93   (opacity 0.3)
--quaternaryLabel:   #C6C6C8   (opacity 0.18)

--systemBackground:            #FFFFFF
--secondarySystemBackground:   #F2F2F7
--tertiarySystemBackground:    #FFFFFF

--systemGroupedBackground:          #F2F2F7
--secondarySystemGroupedBackground: #FFFFFF
--tertiarySystemGroupedBackground:  #F2F2F7

--separator:         #C6C6C8   (opacity 0.3)
--opaqueSeparator:   #C6C6C8
--link:              #007AFF
--placeholderText:   #C7C7CC
```

**Dark Mode:**

```
--systemBlue:        #0A84FF
--systemGreen:       #30D158
--systemRed:         #FF453A
--systemOrange:      #FF9F0A
--systemYellow:      #FFD60A

--systemGray:        #8E8E93
--systemGray2:       #636366
--systemGray3:       #48484A
--systemGray4:       #3A3A3C
--systemGray5:       #2C2C2E
--systemGray6:       #1C1C1E

--label:             #FFFFFF
--secondaryLabel:    #EBEBF5   (opacity 0.6)
--tertiaryLabel:     #EBEBF5   (opacity 0.3)

--systemBackground:            #000000
--secondarySystemBackground:   #1C1C1E
--tertiarySystemBackground:    #2C2C2E

--systemGroupedBackground:          #000000
--secondarySystemGroupedBackground: #1C1C1E
--tertiarySystemGroupedBackground:  #2C2C2E

--link:              #0A84FF
```

### 3.3 Semantic Color Mappings (for this project)

```
--color-up:          var(--systemGreen)        # Gains, positive changes
--color-down:        var(--systemRed)          # Losses, negative changes
--color-neutral:     var(--systemGray)         # Flat, comparison baseline
--color-revenue:     var(--systemBlue)         # Revenue lines
--color-profit:      var(--systemGreen)        # Profit/income
--color-cost:        var(--systemOrange)       # COGS, expenses
--color-asset:       var(--systemTeal)         # Assets
--color-liability:   var(--systemRed)          # Liabilities
--color-equity:      var(--systemPurple)       # Equity
--color-dividend:    var(--systemGreen)        # Dividends
--color-cash:        var(--systemBlue)         # Cash flow
--color-americas:    var(--systemBlue)         # Americas segment
--color-emea:        var(--systemGreen)        # EMEA segment
--color-apac:        var(--systemOrange)       # APAC segment
--color-primary:     var(--systemBlue)         # Accent/accent color
```

### 3.4 Spacing Grid

```
--spacing-2xs:  2px
--spacing-xs:   4px
--spacing-sm:   8px
--spacing-md:   16px
--spacing-lg:   24px
--spacing-xl:   32px
--spacing-2xl:  48px
--spacing-3xl:  64px
--spacing-4xl:  96px
--spacing-5xl:  128px
```

### 3.5 Border Radius

```
--radius-sm:    6px      (small controls, badges)
--radius-md:    10px     (cards, larger surfaces)
--radius-lg:    14px     (cards, modals)
--radius-xl:    20px     (large cards, containers)
--radius-2xl:   28px     (very large surfaces)
--radius-full:  9999px   (pills, circular)
```

---

## 4. Liquid Glass Engine

### 4.1 The Glass Layer Stack

Each glass surface is built from 4 stacked layers inside a container:

```
.glass-container (position: relative, overflow: hidden, border-radius)
├── Layer 0: .glass-tint
│   background: var(--glass-tint)   — semi-transparent color layer
│   z-index: 0
│
├── Layer 1: .glass-refraction
│   backdrop-filter: blur(8px) saturate(180%) brightness(1.08) url(#lg-refraction)
│   filter: url(#lg-refraction)    — SVG displacement for refraction
│   z-index: 1
│
├── Layer 2: .glass-specular
│   box-shadow: (inset highlights for rim lighting)
│   z-index: 2
│
├── Layer 3: .glass-sheen
│   ::after pseudo-element
│   background: linear-gradient(135deg, rgba(255,255,255,0.4) → transparent)
│   mix-blend-mode: screen
│   z-index: 3
│
└── Layer 4: .glass-content
    position: relative
    z-index: 4
    (text, icons, interactive elements)
```

### 4.2 CSS Custom Properties for Glass

```css
:root {
  /* Light mode glass defaults */
  --glass-tint-light: rgba(255, 255, 255, 0.12);
  --glass-tint-heavy: rgba(255, 255, 255, 0.18);
  --glass-tint-dark:  rgba(255, 255, 255, 0.06);

  --glass-blur: 8px;
  --glass-blur-heavy: 16px;
  --glass-blur-light: 4px;

  --glass-saturate: 180%;
  --glass-brightness: 1.08;

  --glass-border-color: rgba(255, 255, 255, 0.18);
  --glass-border-heavy: rgba(255, 255, 255, 0.30);
  --glass-border-light: rgba(255, 255, 255, 0.08);

  --glass-shadow-outer: 0 8px 32px rgba(0, 0, 0, 0.20);
  --glass-shadow-outer-heavy: 0 12px 48px rgba(0, 0, 0, 0.30);

  --glass-rim-top: rgba(255, 255, 255, 0.50);
  --glass-rim-bottom: rgba(255, 255, 255, 0.25);
  --glass-rim-side: rgba(255, 255, 255, 0.18);

  --glass-sheen-angle: 135deg;
  --glass-sheen-start: rgba(255, 255, 255, 0.40);
  --glass-sheen-mid: rgba(255, 255, 255, 0.06);
  --glass-sheen-end: transparent;

  --glass-specular-size: 100%;
  --glass-specular-x: 30%;
  --glass-specular-y: 0%;
}

[data-theme="dark"] {
  --glass-tint-light: rgba(255, 255, 255, 0.06);
  --glass-tint-heavy: rgba(255, 255, 255, 0.10);
  --glass-tint-dark:  rgba(0, 0, 0, 0.20);

  --glass-border-color: rgba(255, 255, 255, 0.10);
  --glass-border-heavy: rgba(255, 255, 255, 0.18);
  --glass-border-light: rgba(255, 255, 255, 0.05);

  --glass-shadow-outer: 0 8px 32px rgba(0, 0, 0, 0.50);

  --glass-rim-top: rgba(255, 255, 255, 0.25);
  --glass-rim-bottom: rgba(255, 255, 255, 0.12);
  --glass-rim-side: rgba(255, 255, 255, 0.08);

  --glass-sheen-start: rgba(255, 255, 255, 0.15);
  --glass-sheen-mid: rgba(255, 255, 255, 0.03);
}
```

### 4.3 The Base Glass Class

```css
.lg-surface {
  position: relative;
  background: var(--glass-tint-light);
  backdrop-filter: blur(var(--glass-blur)) saturate(var(--glass-saturate))
                   brightness(var(--glass-brightness));
  -webkit-backdrop-filter: blur(var(--glass-blur)) saturate(var(--glass-saturate))
                            brightness(var(--glass-brightness));

  /* Refraction — applied via backdrop-filter url() in browsers that support it */
  backdrop-filter: blur(var(--glass-blur)) saturate(var(--glass-saturate))
                   brightness(var(--glass-brightness))
                   url(#lg-refraction);

  border: 1px solid var(--glass-border-color);
  border-radius: var(--radius-xl);

  box-shadow:
    var(--glass-shadow-outer),
    inset 0 1px 0 var(--glass-rim-top),
    inset 0 -1px 0 var(--glass-rim-bottom),
    inset 1px 0 0 var(--glass-rim-side),
    inset -1px 0 0 var(--glass-rim-side);

  overflow: hidden;
  isolation: isolate;
}

/* Specular sheen overlay */
.lg-surface::after {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: inherit;
  pointer-events: none;
  z-index: 3;
  background: radial-gradient(
    circle at var(--glass-specular-x, 30%) var(--glass-specular-y, 0%),
    var(--glass-sheen-start) 0%,
    var(--glass-sheen-mid) 28%,
    transparent 58%
  );
  mix-blend-mode: screen;
}

/* Ensure content is above all glass layers */
.lg-surface > * {
  position: relative;
  z-index: 4;
}

/* Heavy glass variant */
.lg-surface--heavy {
  background: var(--glass-tint-heavy);
  backdrop-filter: blur(var(--glass-blur-heavy)) saturate(var(--glass-saturate))
                   brightness(var(--glass-brightness));
  box-shadow: var(--glass-shadow-outer-heavy), ...;
  border-color: var(--glass-border-heavy);
}

/* Light glass variant */
.lg-surface--light {
  background: var(--glass-tint-dark);
  backdrop-filter: blur(var(--glass-blur-light));
  border-color: var(--glass-border-light);
  box-shadow: none;
}
```

### 4.4 SVG Refraction Filter

```svg
<svg class="svg-filters" aria-hidden="true" style="position:absolute;width:0;height:0">
  <defs>
    <!-- Main Liquid Glass refraction filter -->
    <filter id="lg-refraction" x="-10%" y="-10%" width="120%" height="120%">
      <!-- Blur the noise to make it soft/wavy -->
      <feGaussianBlur in="SourceGraphic" stdDeviation="1" result="blurred" />

      <!-- Generate organic noise for displacement map -->
      <feTurbulence
        type="fractalNoise"
        baseFrequency="0.006 0.006"
        numOctaves="2"
        seed="92"
        result="noise"
      />

      <!-- Soften noise into liquid-like blobs -->
      <feGaussianBlur in="noise" stdDeviation="2" result="liquidNoise" />

      <!-- Displace the blurred SourceGraphic using the liquid noise -->
      <feDisplacementMap
        in="blurred"
        in2="liquidNoise"
        scale="35"
        xChannelSelector="R"
        yChannelSelector="G"
        result="displaced"
      />

      <!-- Blend displaced with original for subtle effect -->
      <feBlend in="SourceGraphic" in2="displaced" mode="screen" result="blended" />
    </filter>

    <!-- Edge blur for depth-of-field effect on page transitions -->
    <filter id="lg-blur-in" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur in="SourceGraphic" stdDeviation="0" result="blur" />
    </filter>
  </defs>
</svg>
```

**Important**: The `url(#lg-refraction)` inside `backdrop-filter` only works in Chromium-based browsers. The fallback is handled by declaring the pure-CSS `backdrop-filter` version first. Browsers that don't support the `url()` function in `backdrop-filter` will silently ignore it and use the previous declaration.

```css
/* Fallback (all browsers) */
.lg-surface {
  -webkit-backdrop-filter: blur(var(--glass-blur)) saturate(var(--glass-saturate));
  backdrop-filter: blur(var(--glass-blur)) saturate(var(--glass-saturate));
}

/* Enhancement (Chromium only) — automatically overrides if supported */
@supports (backdrop-filter: blur(0px) url(#lg-refraction)) {
  .lg-surface {
    backdrop-filter: blur(var(--glass-blur)) saturate(var(--glass-saturate))
                     brightness(var(--glass-brightness))
                     url(#lg-refraction);
  }
}
```

### 4.5 Glass Variants (Usage Map)

| Class | Where Used | Tint | Blur | Border |
|-------|-----------|------|------|--------|
| `.lg-surface` | Cards, stat boxes, callouts | Light | 8px | 0.18 |
| `.lg-surface--heavy` | Sidebar, top bar, nav buttons | Heavy | 16px | 0.30 |
| `.lg-surface--light` | Nested cards, inline badges | Dark | 4px | 0.08 |
| `.lg-pill` | Navigation buttons, toggles | Light | 8px | 0.18 |
| `.lg-pill--accent` | Primary action ("Next") | Heavy+tinted | 8px | 0.30 |
| `.lg-card` | Chart containers, metric cards | Light | 8px | 0.18 |
| `.lg-callout` | Definition/explanation boxes | Light | 8px | 0.18 + left accent border |
| `.lg-table` | Data tables | Light | 8px | 0.18 |
| `.lg-sidebar-link` | Sidebar navigation items | Light | 4px | none (on hover) |

### 4.6 Specular Cursor Tracking (liquid-glass.js)

```javascript
// Purpose: Makes the radial-gradient sheen on glass surfaces
//          track the user's cursor in real-time.
// Applied to all elements with [data-glass-specular="track"]

document.addEventListener('DOMContentLoaded', () => {
  const glassElements = document.querySelectorAll('[data-glass-specular="track"]');

  glassElements.forEach(el => {
    el.addEventListener('mousemove', (e) => {
      const rect = el.getBoundingClientRect();
      // Normalize cursor position within element (0-100%)
      const x = ((e.clientX - rect.left) / rect.width) * 100;
      const y = ((e.clientY - rect.top) / rect.height) * 100;
      el.style.setProperty('--glass-specular-x', `${x}%`);
      el.style.setProperty('--glass-specular-y', `${y}%`);
    });

    // Smoothly reset to center when cursor leaves
    el.addEventListener('mouseleave', () => {
      el.style.setProperty('--glass-specular-x', `50%`);
      el.style.setProperty('--glass-specular-y', `50%`);
    });
  });
});
```

---

## 5. Animation Framework

### 5.1 Spring Physics (All Interactive Elements)

Every interactive element uses Apple-style spring curves:

```css
/* Apple's standard spring — the primary interaction curve */
:root {
  --spring-standard: cubic-bezier(0.175, 0.885, 0.32, 1.275);
  --spring-snappy:   cubic-bezier(0.175, 0.885, 0.42, 1.1);
  --spring-gentle:   cubic-bezier(0.25, 0.1, 0.25, 1);
  --ease-out:        cubic-bezier(0, 0, 0.2, 1);
  --ease-in-out:     cubic-bezier(0.4, 0, 0.2, 1);
  --ease-in:         cubic-bezier(0.4, 0, 1, 1);
}

/* Button press feedback */
.nav-btn:active {
  transform: scale(0.94);
  transition: transform 0.1s var(--spring-snappy);
}
.nav-btn:not(:active) {
  transition: transform 0.3s var(--spring-standard);
}

/* Card hover lift */
.lg-card {
  transition:
    transform 0.3s var(--spring-standard),
    box-shadow 0.3s var(--spring-gentle);
}
.lg-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--glass-shadow-outer-heavy), ...;
}
```

### 5.2 Page Transition System

Purpose: When navigating between pages, create a cinematic blur-fade transition.

```javascript
// animations.js — Page transition logic

function transitionToPage(targetUrl) {
  const content = document.getElementById('page-content');
  const overlay = document.createElement('div');

  // 1. Create blur overlay
  overlay.className = 'page-transition-overlay';
  overlay.style.cssText = `
    position: fixed; inset: 0; z-index: 1000;
    backdrop-filter: blur(0px);
    opacity: 0;
    transition: all 0.4s cubic-bezier(0.25, 0.1, 0.25, 1);
    pointer-events: none;
  `;
  document.body.appendChild(overlay);

  // 2. Trigger blur-in + fade
  requestAnimationFrame(() => {
    overlay.style.backdropFilter = 'blur(12px)';
    overlay.style.opacity = '1';
  });

  // 3. After animation, navigate
  setTimeout(() => {
    window.location.href = targetUrl;
  }, 400);
}

// On page load — animate in
document.addEventListener('DOMContentLoaded', () => {
  const content = document.getElementById('page-content');
  if (!content) return;

  // Start invisible, blurred, slightly down
  content.style.opacity = '0';
  content.style.transform = 'translateY(16px)';
  content.style.filter = 'blur(6px)';

  // Spring in
  requestAnimationFrame(() => {
    content.style.transition = `
      opacity 0.6s cubic-bezier(0.25, 0.1, 0.25, 1),
      transform 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275),
      filter 0.6s cubic-bezier(0.25, 0.1, 0.25, 1)
    `;
    content.style.opacity = '1';
    content.style.transform = 'translateY(0)';
    content.style.filter = 'blur(0)';
  });

  // Stagger: reveal sub-elements one by one
  const children = content.querySelectorAll(
    '.page > *:not(.page-header-anchor)'
  );
  children.forEach((child, i) => {
    child.style.opacity = '0';
    child.style.transform = 'translateY(12px)';
    setTimeout(() => {
      child.style.transition = `
        opacity 0.5s cubic-bezier(0.25, 0.1, 0.25, 1),
        transform 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275)
      `;
      child.style.opacity = '1';
      child.style.transform = 'translateY(0)';
    }, 150 + (i * 80)); // Stagger: 80ms between each
  });
});
```

### 5.3 Scroll-Triggered Animations

Using Intersection Observer for performant scroll reveals:

```javascript
// animations.js — ScrollObserver

const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      const el = entry.target;
      const delay = el.dataset.animDelay || 0;
      const anim = el.dataset.anim || 'fadeInUp';

      el.style.transitionDelay = `${delay}ms`;
      el.classList.add(`anim-${anim}`, 'anim-active`);
      observer.unobserve(el); // Only animate once
    }
  });
}, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });

// Observe all elements with data-anim attribute
document.querySelectorAll('[data-anim]').forEach(el => observer.observe(el));
```

**Animation classes available (applied on scroll reveal):**

| Class | Effect | Duration |
|-------|--------|----------|
| `.anim-fadeInUp` | opacity 0→1, translateY(20px)→0 | 500ms |
| `.anim-fadeIn` | opacity 0→1 | 400ms |
| `.anim-slideLeft` | translateX(-30px)→0 + fade | 500ms |
| `.anim-slideRight` | translateX(30px)→0 + fade | 500ms |
| `.anim-scaleIn` | scale(0.95)→1 + fade | 400ms |
| `.anim-blurIn` | blur(6px)→0 + fade | 600ms |
| `.anim-countUp` | animated number counting (JS-driven, not CSS) | 800ms |

### 5.4 Stat Number Count-Up

```javascript
// animations.js — CountUp numbers

function animateCountUp(element, target, suffix = '', duration = 800) {
  const startTime = performance.now();
  const startValue = 0;

  function update(currentTime) {
    const elapsed = currentTime - startTime;
    const progress = Math.min(elapsed / duration, 1);
    // Ease-out cubic
    const eased = 1 - Math.pow(1 - progress, 3);
    const current = Math.round(startValue + (target - startValue) * eased);

    // Format large numbers with commas
    element.textContent = current.toLocaleString() + suffix;

    if (progress < 1) {
      requestAnimationFrame(update);
    } else {
      element.textContent = target.toLocaleString() + suffix;
    }
  }

  requestAnimationFrame(update);
}

// Usage: numbers with data-count attribute
document.querySelectorAll('[data-count]').forEach(el => {
  const target = parseFloat(el.dataset.count);
  const suffix = el.dataset.countSuffix || '';
  animateCountUp(el, target, suffix);
});
```

### 5.5 Chart Draw Animations

Chart.js has built-in animation support. Configure it to match Apple's style:

```javascript
// charts.js — Apple-themed Chart.js defaults

Chart.defaults.animation = {
  duration: 800,
  easing: 'easeOutQuart'
};

Chart.defaults.plugins.tooltip = {
  backgroundColor: 'rgba(255, 255, 255, 0.12)',
  backdropColor: 'transparent',
  backdropFilter: 'blur(8px) saturate(180%)',
  borderColor: 'rgba(255, 255, 255, 0.18)',
  borderWidth: 1,
  borderRadius: 10,
  padding: 12,
  titleFont: { family: '-apple-system', size: 13, weight: '600' },
  bodyFont: { family: '-apple-system', size: 15, weight: '400' },
  caretPadding: 8,
  displayColors: true,
  boxPadding: { left: 4, right: 4, top: 2, bottom: 2 }
};
```

---

## 6. Navigation & UX

### 6.1 Sidebar (Persistent, Full Chapter Outline)

- Fixed position on the left (280px wide)
- Liquid Glass background (`.lg-surface--heavy`)
- Shows all 55 page titles grouped by 8 chapters
- Current page highlighted with an accent left border + brighter glass
- Chapter headers are bold, page titles are secondary weight
- Scrollable within itself (if sidebar overflows viewport)
- Collapsible chapters: click chapter header to expand/collapse

**Sidebar HTML structure:**
```html
<div class="sidebar-chapter">
  <button class="sidebar-chapter-header" data-chapter="1">
    <span class="chapter-number">01</span>
    <span class="chapter-name">Company Foundation</span>
    <span class="chapter-pages">Pages 1–6</span>
    <svg class="chapter-chevron" viewBox="0 0 24 24" width="16" height="16">...</svg>
  </button>
  <div class="sidebar-chapter-pages">
    <a class="sidebar-page-link" href="index.html" data-page="1">
      <span class="page-num">1</span>
      <span class="page-title">Welcome to WD-40 Financial Intelligence</span>
    </a>
    <a class="sidebar-page-link" href="page-01.html" data-page="2">
      <span class="page-num">2</span>
      <span class="page-title">About WD-40 Company</span>
    </a>
    <!-- ... -->
  </div>
</div>
```

**Active page highlighting (navigation.js):**
```javascript
const currentPage = parseInt(document.body.dataset.page);
document.querySelectorAll('.sidebar-page-link').forEach(link => {
  const pageNum = parseInt(link.dataset.page);
  if (pageNum === currentPage) {
    link.classList.add('active');
    // Scroll sidebar to keep active link visible
    link.scrollIntoView({ block: 'center', behavior: 'smooth' });
  }
});
```

### 6.2 Top Bar (Shrinks on Scroll)

- Shows "Page X of 55" on the left, chapter name on the right
- Liquid Glass background
- When user scrolls down more than 100px, the top bar shrinks:
  - Height: 52px → 36px
  - Font size shrinks proportionally
  - On scroll back to top, it expands again
- Implemented via Intersection Observer on a sentinel element at top of page

```javascript
// top-bar scroll behavior — navigation.js
const topBar = document.getElementById('top-bar');
const scrollSentinel = document.getElementById('scroll-sentinel');

if (scrollSentinel && topBar) {
  const observer = new IntersectionObserver(([entry]) => {
    if (entry.isIntersecting) {
      topBar.classList.remove('top-bar--shrunk');
    } else {
      topBar.classList.add('top-bar--shrunk');
    }
  }, { threshold: 0 });
  observer.observe(scrollSentinel);
}
```

### 6.3 Bottom Navigation Bar

- Two large pill buttons: "← Previous" and "Next →"
- "Next" button is `.lg-pill--accent` (blue-tinted, call to action)
- Hover: slight lift with specular brightening
- Click: triggers `transitionToPage()` (blur dissolve)
- Shows the title of the prev/next page below the label
- Responsive: on narrow screens, just show arrows without text labels

### 6.4 Keyboard Navigation

```javascript
// Keyboard shortcuts — navigation.js
document.addEventListener('keydown', (e) => {
  if (e.key === 'ArrowRight') {
    const next = document.getElementById('next-page');
    if (next) transitionToPage(next.href);
  } else if (e.key === 'ArrowLeft') {
    const prev = document.getElementById('prev-page');
    if (prev) transitionToPage(prev.href);
  }
});
```

### 6.5 Progress Persistence

```javascript
// Save reading progress — navigation.js
const currentPage = parseInt(document.body.dataset.page);
if (currentPage && !isNaN(currentPage)) {
  const saved = parseInt(localStorage.getItem('wdfc-last-page') || '0');
  if (currentPage > saved) {
    localStorage.setItem('wdfc-last-page', currentPage.toString());
  }
  // Also save reading progress percentage
  const progress = Math.round((currentPage / 55) * 100);
  localStorage.setItem('wdfc-reading-progress', progress.toString());
}
```

---

## 7. Content Structure — 55 Pages

### Chapter 1: Company Foundation (Pages 1–6)

| Page | Title | Description | Chart Type |
|------|-------|-------------|------------|
| **index.html** | Welcome to WD-40 Financial Intelligence | Overview, how to read this guide, what you'll learn | — |
| **page-01.html** | About WD-40 Company | Business overview, mission, founding year (1953), HQ (San Diego), employees, stock listing | — |
| **page-02.html** | Company History & Milestones | Timeline from 1953 to present: IPO, product launches, global expansion | Timeline visualization |
| **page-03.html** | The WD-40 Brand & Product Portfolio | WD-40 Multi-Use, WD-40 Specialist, 3-IN-ONE, GT85, Lava, X-14, 2000 Flushes, Carpet Fresh, etc. | Donut chart: revenue by brand |
| **page-04.html** | Global Operations Footprint | Americas, EMEA, APAC — where they sell, where they manufacture | Bar chart: revenue by geography + world map |
| **page-05.html** | Competitive Advantage & Strategy | Brand moat, distribution network, marketing model, pricing power, innovation pipeline | — |

### Chapter 2: Revenue & Growth (Pages 6–13)

| Page | Title | Description | Chart Type |
|------|-------|-------------|------------|
| **page-06.html** | Revenue Overview | Total revenue trend FY2016–FY2025, CAGR, growth drivers summary | Line chart: revenue 2016–2025 |
| **page-07.html** | Revenue by Geography: Americas | Americas segment deep dive, US vs rest of Americas, growth drivers | Line + bar combo |
| **page-08.html** | Revenue by Geography: EMEA | EMEA segment: Europe, Middle East, Africa, constant currency impact | Line + bar combo |
| **page-09.html** | Revenue by Geography: APAC | Asia-Pacific: Australia, China, Japan, Southeast Asia growth story | Line + bar combo |
| **page-10.html** | Revenue Growth Drivers | Organic growth vs acquisitions, price vs volume, new markets | Area chart: organic vs total |
| **page-11.html** | Constant Currency Analysis | FX impact on reported revenue, constant currency growth rates | Multi-line: reported vs constant currency |
| **page-12.html** | Quarterly Revenue Trends | Quarterly revenue for all years, seasonal patterns | Quarterly bar chart (10 years × 4 quarters) |
| **page-13.html** | Revenue Concentration & Risk | Top customer concentration, channel mix (retail, industrial, e-commerce) | Stacked bar: channel mix |

### Chapter 3: Costs & Margins (Pages 14–21)

| Page | Title | Description | Chart Type |
|------|-------|-------------|------------|
| **page-14.html** | Cost of Goods Sold Deep Dive | COGS composition: raw materials, packaging, labor, freight | Stacked area: COGS components |
| **page-15.html** | Gross Margin Analysis | Gross margin % trend 2016–2025, drivers of margin change | Line: gross margin % |
| **page-16.html** | Operating Expenses Overview | SG&A, Advertising, R&D as % of revenue | Stacked bar: op ex |
| **page-17.html** | SG&A & Advertising Spend | Sales force, marketing costs, brand investment | Bar: SG&A line items |
| **page-18.html** | EBITDA & Operating Margin | EBITDA calculation, EBITDA margin trend | Multi-line: revenue, EBITDA, margin % |
| **page-19.html** | Operating Leverage Analysis | How costs scale with revenue, contribution margin | Scatter: revenue growth vs cost growth |
| **page-20.html** | Quarterly Margin Trends | Quarterly gross margin + operating margin | Quarterly multi-line |
| **page-21.html** | From Revenue to Operating Income | Full cost waterfall showing each cost layer | Waterfall chart |

### Chapter 4: Profitability (Pages 22–29)

| Page | Title | Description | Chart Type |
|------|-------|-------------|------------|
| **page-22.html** | Net Income Overview | Net income trend 2016–2025, growth rate, drivers | Line: net income |
| **page-23.html** | Earnings Per Share (EPS) | Diluted EPS trend, diluted shares outstanding, EPS growth | Line: diluted EPS + bar: growth % |
| **page-24.html** | Dividend History | Dividend per share trend 2016–2025, dividend growth rate | Line: DPS + area: total dividends paid |
| **page-25.html** | Share Buybacks | Shares repurchased, impact on share count, buyback authorization | Bar: buyback $ + line: shares outstanding |
| **page-26.html** | Return on Equity (ROE) | ROE trend, DuPont decomposition (profit margin × asset turnover × equity multiplier) | Line: ROE + components |
| **page-27.html** | Return on Invested Capital (ROIC) | ROIC trend, NOPAT calculation, invested capital drivers | Line: ROIC |
| **page-28.html** | Profitability Summary Dashboard | All profitability metrics in one view: net margin, operating margin, ROE, ROIC, EPS | Multi-card dashboard + radar chart |
| **page-29.html** | Quarterly Profit Trends | Quarterly net income, EPS, margins | Quarterly bars + lines |

### Chapter 5: Balance Sheet (Pages 30–37)

| Page | Title | Description | Chart Type |
|------|-------|-------------|------------|
| **page-30.html** | Balance Sheet Overview | Total assets, liabilities, equity structure trend | Stacked bar: assets structure |
| **page-31.html** | Cash & Investments | Cash and equivalents, short-term investments, restricted cash | Area: cash & investments |
| **page-32.html** | Accounts Receivable | AR balance, Days Sales Outstanding (DSO), credit quality | Bar: AR + DSO line |
| **page-33.html** | Inventory Analysis | Inventory balance, turnover ratio, inventory composition (raw, WIP, finished) | Bar: inventory + line: turnover |
| **page-34.html** | Total Assets & Growth | Asset growth rate, composition (current vs non-current), asset intensity | Line: total assets + area: composition |
| **page-35.html** | Debt & Liabilities | Short-term vs long-term debt, lease liabilities, other liabilities | Stacked area: debt structure |
| **page-36.html** | Shareholders' Equity | Common stock, APIC, retained earnings, treasury stock, accumulated OCI | Bar: equity components |
| **page-37.html** | Working Capital & Liquidity | Current ratio, quick ratio, NWC trend, operating working capital | Multi-line: liquidity ratios |

### Chapter 6: Cash Flow (Pages 38–43)

| Page | Title | Description | Chart Type |
|------|-------|-------------|------------|
| **page-38.html** | Cash Flow Overview | CFO vs CFF vs CFI, net change in cash | Waterfall: CFO to FCF |
| **page-39.html** | Operating Cash Flow | CFO components: net income + D&A + working capital changes | Line: CFO + bar: components |
| **page-40.html** | Free Cash Flow | FCF = CFO − Capex, FCF yield, FCF conversion ratio | Line: FCF |
| **page-41.html** | Capital Expenditures | Capex trend, capex as % of revenue, maintenance vs growth capex | Bar: capex |
| **page-42.html** | Cash Conversion Cycle | CCC trend: Days Inventory, Days Receivable, Days Payable | Multi-line: DIO, DSO, DPO, CCC |
| **page-43.html** | Cash Allocation Strategy | How the company allocates cash: dividends, buybacks, capex, M&A, debt repayment | Donut: cash use allocation |

### Chapter 7: Valuation & Ratios (Pages 44–49)

| Page | Title | Description | Chart Type |
|------|-------|-------------|------------|
| **page-44.html** | Valuation Overview | P/E, P/S, EV/EBITDA, P/B multi-year trends | Multi-line: all multiples |
| **page-45.html** | P/E Ratio History | P/E range (high/low/close) for each year, relative to S&P 500 | Area: P/E band |
| **page-46.html** | EV/EBITDA Analysis | Enterprise value, EBITDA, EV/EBITDA multiple history | Line: EV/EBITDA |
| **page-47.html** | Dividend Yield & Payout Ratio | Dividend yield history, payout ratio trend, dividend sustainability | Line: yield + bar: payout |
| **page-48.html** | Peer Comparison | Compare WDFC to peers (Clorox, Church & Dwight, Newell Brands, SC Johnson) on key metrics | Radar chart + bar comparison |
| **page-49.html** | Intrinsic Value Estimation | Simplified DCF model, assumptions, sensitivity analysis | DCF visualization + table |

### Chapter 8: Risk & Outlook (Pages 50–55)

| Page | Title | Description | Chart Type |
|------|-------|-------------|------------|
| **page-50.html** | Risk Factor Analysis | Top risks from 10-K: FX, concentration, raw materials, competition, regulation | Heatmap: risk matrix |
| **page-51.html** | Foreign Exchange Exposure | Revenue and profit FX impact, hedging strategy | Area: FX impact on revenue |
| **page-52.html** | Raw Material & Supply Chain | Petroleum-based inputs, price volatility, supply chain resilience | Line: input cost index |
| **page-53.html** | Management & Governance | Executive team, board composition, insider ownership, compensation philosophy | — |
| **page-54.html** | Strategy & Future Outlook | Growth pillars, M&A strategy, new markets, R&D pipeline | — |
| **page-55.html** | The Complete Picture | Summary of all key findings, the 5 numbers to remember, final takeaways | Summary dashboard with all key metrics |

### Page Content Template (for each page)

```html
<article class="page" data-page="N">
  <!-- Page Header -->
  <div class="page-header" data-anim="fadeInUp">
    <div class="page-header-meta">
      <span class="page-header-chapter">Chapter X</span>
      <span class="page-header-dash">·</span>
      <span class="page-header-section">Section Name</span>
    </div>
    <h1 class="page-header-title">Page Title Goes Here</h1>
    <p class="page-header-subtitle">A brief subtitle or key takeaway sentence.</p>
  </div>

  <!-- Hero Metric Card -->
  <div class="metric-hero lg-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="100">
    <span class="metric-hero-label">Key Metric Name</span>
    <span class="metric-hero-value" data-count="1234567" data-count-suffix="">$1,234,567</span>
    <span class="metric-hero-delta metric-hero-delta--up">▲ +X% YoY</span>
    <span class="metric-hero-annotation">Context and explanation of this metric's significance.</span>
  </div>

  <!-- Body Text -->
  <div class="page-body" data-anim="fadeInUp" data-anim-delay="200">
    <p class="page-paragraph">Educational explanation text goes here. Each paragraph
      is carefully written to teach the reader one concept at a time, building understanding
      progressively across the 55-page sequence.</p>

    <p class="page-paragraph">The text draws from the MD&A sections of actual 10-K filings,
      translated into clear, accessible language. No jargon without explanation.</p>
  </div>

  <!-- Chart Card -->
  <div class="lg-card chart-card" data-glass-specular="track" data-anim="fadeInUp" data-anim-delay="300">
    <div class="chart-card-header">
      <h2 class="chart-card-title">Revenue Over Time (FY2016–FY2025)</h2>
      <div class="chart-card-timeframe">
        <button class="timeframe-btn active">1Y</button>
        <button class="timeframe-btn">5Y</button>
        <button class="timeframe-btn">All</button>
      </div>
    </div>
    <div class="chart-card-headline">
      <span class="chart-headline-value" data-count="591100000">$591.1M</span>
      <span class="chart-headline-delta chart-headline-delta--up">▲ +4.8% YoY</span>
    </div>
    <div class="chart-card-canvas">
      <canvas id="chart-revenue" width="800" height="300"></canvas>
    </div>
    <p class="chart-card-footnote">Source: WD-40 Company 10-K filings 2016–2025. Constant currency growth was +5.2%.</p>
  </div>

  <!-- Data Table -->
  <div class="lg-card table-card" data-anim="fadeInUp" data-anim-delay="400">
    <h3 class="table-title">Revenue by Fiscal Year</h3>
    <div class="table-wrapper">
      <table class="lg-table">
        <thead>
          <tr>
            <th>Fiscal Year</th>
            <th>Revenue</th>
            <th>YoY Growth</th>
            <th>Americas</th>
            <th>EMEA</th>
            <th>APAC</th>
          </tr>
        </thead>
        <tbody>
          <tr><td>2016</td><td>$380.5M</td><td>+5.2%</td><td>$190.2M</td><td>$114.1M</td><td>$76.2M</td></tr>
          <!-- ... all years ... -->
        </tbody>
      </table>
    </div>
  </div>

  <!-- Definition Callout -->
  <div class="lg-callout" data-anim="slideRight" data-anim-delay="500">
    <div class="lg-callout-accent"></div>
    <div class="lg-callout-content">
      <h4 class="lg-callout-title">What is CAGR?</h4>
      <p class="lg-callout-text">Compound Annual Growth Rate measures the
        mean annual growth rate over a specified period longer than one year.
        For WD-40's revenue from FY2016 ($380.5M) to FY2025 ($591.1M),
        the CAGR is approximately 5.0%.</p>
    </div>
  </div>
</article>
```

---

## 8. Chart System (Apple Stocks + Health)

### 8.1 Chart.js Configuration

All charts use Chart.js with a custom Apple-themed plugin and style.

**Global Apple theme:**
```javascript
// charts.js — AppleChartTheme

const AppleChartTheme = {
  light: {
    gridColor: 'rgba(60, 60, 67, 0.08)',
    textColor: '#8E8E93',
    fontFamily: '-apple-system, BlinkMacSystemFont, sans-serif',
    tooltipBackground: 'rgba(255, 255, 255, 0.85)',
    tooltipBorder: 'rgba(255, 255, 255, 0.95)',
    tooltipTextColor: '#000000',
  },
  dark: {
    gridColor: 'rgba(235, 235, 245, 0.08)',
    textColor: '#8E8E93',
    fontFamily: '-apple-system, BlinkMacSystemFont, sans-serif',
    tooltipBackground: 'rgba(28, 28, 30, 0.90)',
    tooltipBorder: 'rgba(44, 44, 46, 0.95)',
    tooltipTextColor: '#FFFFFF',
  }
};

function getAppleChartDefaults() {
  const theme = document.documentElement.getAttribute('data-theme') === 'dark'
    ? AppleChartTheme.dark : AppleChartTheme.light;

  return {
    responsive: true,
    maintainAspectRatio: false,
    animation: {
      duration: 800,
      easing: 'easeOutQuart'
    },
    plugins: {
      legend: { display: false }, // Apple rarely uses legends
      tooltip: {
        backgroundColor: theme.tooltipBackground,
        titleFont: { family: theme.fontFamily, size: 13, weight: '600' },
        bodyFont: { family: theme.fontFamily, size: 15, weight: '400' },
        padding: 12,
        cornerRadius: 10,
        displayColors: true,
        boxPadding: { left: 4, right: 4, top: 2, bottom: 2 }
      }
    },
    scales: {
      x: {
        grid: { display: false },
        ticks: {
          font: { family: theme.fontFamily, size: 11 },
          color: theme.textColor,
          maxTicksLimit: 6, // Apple's minimal label approach
          maxRotation: 0
        }
      },
      y: {
        grid: {
          color: theme.gridColor,
          drawBorder: false
        },
        ticks: {
          font: { family: theme.fontFamily, size: 11 },
          color: theme.textColor,
          maxTicksLimit: 5,
          callback: (value) => {
            if (value >= 1000000000) return `$${(value / 1e9).toFixed(1)}B`;
            if (value >= 1000000) return `$${(value / 1e6).toFixed(1)}M`;
            if (value >= 1000) return `$${(value / 1e3).toFixed(0)}K`;
            return `$${value}`;
          }
        }
      }
    }
  };
}
```

### 8.2 Apple-Style Chart Types

**A. Line Chart with Gradient Fill** (Revenue, Net Income, EPS trends)
- Single colored line (systemBlue)
- Gradient fill from line color to transparent
- No markers (or very subtle dots on hover)
- Minimal axis labels

```javascript
function createAppleLineChart(canvasId, data, options = {}) {
  const ctx = document.getElementById(canvasId).getContext('2d');
  const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
  const color = options.color || '#007AFF';
  const gradient = ctx.createLinearGradient(0, 0, 0, 300);
  gradient.addColorStop(0, color + '40');  // 25% opacity
  gradient.addColorStop(1, color + '00');  // 0% opacity

  return new Chart(ctx, {
    type: 'line',
    data: {
      labels: data.labels,
      datasets: [{
        data: data.values,
        borderColor: color,
        backgroundColor: gradient,
        borderWidth: 2,
        fill: true,
        tension: 0.3,        // Slight curve (not too smooth)
        pointRadius: 0,       // No points by default
        pointHoverRadius: 6,
        pointHoverBackgroundColor: color,
        pointHoverBorderColor: isDark ? '#000' : '#FFF',
        pointHoverBorderWidth: 2,
      }]
    },
    options: {
      ...getAppleChartDefaults(),
      plugins: {
        tooltip: {
          callbacks: {
            label: (ctx) => {
              const val = ctx.parsed.y;
              if (val >= 1e9) return `$${(val / 1e9).toFixed(2)}B`;
              if (val >= 1e6) return `$${(val / 1e6).toFixed(1)}M`;
              if (val >= 1e3) return `$${(val / 1e3).toFixed(0)}K`;
              return `$${val.toFixed(2)}`;
            }
          }
        }
      },
      ...options.chartOptions
    }
  });
}
```

**B. Bar Chart with Rounded Tops** (Comparisons, segment data)
- Individual bars with rounded top corners (Apple Health style)
- Single accent color for primary, muted gray for comparison
- Smooth corner radius via `borderRadius` in chart.js plugins

```javascript
function createAppleBarChart(canvasId, data, options = {}) {
  return new Chart(ctx, {
    type: 'bar',
    data: {
      labels: data.labels,
      datasets: [{
        data: data.values,
        backgroundColor: data.colors || options.color || '#007AFF',
        borderRadius: 4,  // Rounded bar tops
        borderSkipped: false,
        barPercentage: 0.65,
      }]
    },
    options: {
      ...getAppleChartDefaults(),
      plugins: {
        tooltip: { ... }
      }
    }
  });
}
```

**C. Donut/Ring Chart** (Segment breakdown — Apple Activity Ring style)
- Thick arc (not thin donut)
- Starting at 12 o'clock
- Clockwise
- Center text showing total
- Gap between segments

```javascript
function createAppleRingChart(canvasId, data, options = {}) {
  return new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels: data.labels,
      datasets: [{
        data: data.values,
        backgroundColor: data.colors || ['#007AFF', '#34C759', '#FF9500'],
        borderWidth: 0,
        hoverOffset: 8,
        spacing: 4,  // Gap between segments (Health ring style)
      }]
    },
    options: {
      cutout: '75%',  // Thick ring
      plugins: {
        legend: { display: false },
        tooltip: { ... }
      }
    }
  });
}
```

**D. Waterfall Chart** (Revenue to Operating Income, Cash Flow)
- Custom implementation using stacked bar chart
- Total bars are colored, intermediate bars are gray
- Connector lines between bars

### 8.3 Chart Data Updates on Theme Change

```javascript
// When theme toggles, update all charts
function updateChartsForTheme() {
  Chart.instances.forEach(instance => {
    const theme = document.documentElement.getAttribute('data-theme') === 'dark'
      ? AppleChartTheme.dark : AppleChartTheme.light;
    instance.options.scales.x.ticks.color = theme.textColor;
    instance.options.scales.y.ticks.color = theme.textColor;
    instance.options.scales.y.grid.color = theme.gridColor;
    instance.update('none'); // Update without re-animating
  });
}
```

---

## 9. Data Extraction from Filings

### 9.1 Data Sources

| Filing Type | Frequency | Key Data Extracted |
|-------------|-----------|-------------------|
| **10-K** (Annual) | Yearly (2016–2025) | Full income statement, balance sheet, cash flow, segment data, MD&A narrative |
| **10-Q** (Quarterly) | Quarterly (all years) | Quarterly income statement, segment data, YTD cash flow |
| **DEF 14A** (Proxy) | Yearly | Executive compensation, board composition, shareholder proposals |
| **8-K** (Current) | As needed | Material events, leadership changes, material agreements |
| **ARS** (Shareholder Report) | Yearly (2023–2025) | Narrative summary, CEO letter, strategic overview |

### 9.2 Key Data Points to Extract (stored in financial-data.js)

```javascript
// financial-data.js — Master data object

const WDFC_DATA = {
  metadata: {
    ticker: 'WDFC',
    companyName: 'WD-40 Company',
    fiscalYearEnd: 'August 31',
    founded: 1953,
    headquarters: 'San Diego, California',
    employees: { 2016: 405, 2017: 420, /* ... */ 2025: 550 },
    sharesOutstanding: { 2016: 13800000, /* ... */ 2025: 13500000 },
  },

  annual: {
    // All values in thousands ($000)
    incomeStatement: {
      revenue:             { 2016: 380508, 2017: 380508, /* ... */ 2025: 591100 },
      costOfGoodsSold:     { 2016: 190254, 2017: 190254, /* ... */ 2025: 295550 },
      grossProfit:         { /* calculated: revenue - COGS */ },
      sgaExpense:          { /* */ },
      advertisingExpense:  { /* */ },
      operatingIncome:     { /* */ },
      interestIncome:      { /* */ },
      interestExpense:     { /* */ },
      otherIncome:         { /* */ },
      pretaxIncome:        { /* */ },
      incomeTaxExpense:    { /* */ },
      netIncome:           { /* */ },
      dilutedEPS:          { /* */ },
      dividendsPerShare:   { /* */ },
    },
    balanceSheet: {
      cashAndEquivalents:     { /* */ },
      accountsReceivable:     { /* */ },
      inventory:              { /* */ },
      totalCurrentAssets:     { /* */ },
      ppe:                    { /* */ },
      goodwill:               { /* */ },
      totalAssets:            { /* */ },
      accountsPayable:        { /* */ },
      totalCurrentLiabilities:{ /* */ },
      longTermDebt:           { /* */ },
      totalLiabilities:       { /* */ },
      retainedEarnings:       { /* */ },
      totalEquity:            { /* */ },
    },
    cashFlow: {
      netIncome:             { /* */ },
      depreciation:          { /* */ },
      workingCapitalChanges: { /* */ },
      operatingCashFlow:     { /* */ },
      capex:                 { /* */ },
      freeCashFlow:          { /* calculated: CFO - capex */ },
      dividendsPaid:         { /* */ },
      shareBuybacks:         { /* */ },
      financingCashFlow:     { /* */ },
    },
    segments: {
      americas: { revenue: { /* */ }, operatingIncome: { /* */ } },
      emea:     { revenue: { /* */ }, operatingIncome: { /* */ } },
      apac:     { revenue: { /* */ }, operatingIncome: { /* */ } },
    }
  },

  quarterly: {
    // Structure similar to annual, but keyed by fiscal quarter
    // Q1 = Nov-Dec-Jan, Q2 = Feb-Mar-Apr, Q3 = May-Jun-Jul, Q4 = Aug-Sep-Oct
    revenue: {
      '2016-Q1': 95000, '2016-Q2': 98000, /* ... */ '2025-Q4': 148000,
    },
    netIncome: { /* */ },
    eps: { /* */ },
    // ...
  },

  calculated: {
    // Derived ratios (computed from above)
    grossMargin:       { /* revenue - cogs / revenue */ },
    operatingMargin:   { /* op income / revenue */ },
    netMargin:         { /* net income / revenue */ },
    roe:               { /* net income / equity */ },
    roic:              { /* nopat / invested capital */ },
    currentRatio:      { /* current assets / current liabilities */ },
    dso:               { /* receivables / (revenue/365) */ },
    dpo:               { /* payables / (cogs/365) */ },
    pe_ratio:          { /* price / eps */ },
    ev_ebitda:         { /* ev / ebitda */ },
  },

  narratives: {
    // Key quotes from MD&A sections, organized by year and topic
    '2016': { /* */ },
    '2017': { /* */ },
    // ...
    '2025': {
      revenue: 'Revenue increased primarily due to ...',
      margins: 'Gross margin was affected by ...',
      outlook: 'Looking forward, the company expects ...',
    }
  }
};
```

### 9.3 Extraction Process

For each 10-K filing (2016–2025):

1. Open the main `.htm` filing document
2. Navigate to the financial statement exhibits (typically R1.htm through R85+.htm)
3. Extract:
   - **Item 6 / Item 7**: Management's Discussion and Analysis (MD&A) — narrative context
   - **Item 8**: Financial Statements — income statement, balance sheet, cash flow, equity
   - **Item 15**: Exhibits and schedules
4. Parse XBRL-tagged data where available for accuracy
5. Cross-reference with 10-Qs for quarterly breakdowns
6. Validate consistency (e.g., quarterly sum should ≈ annual total)
7. Store all data in `financial-data.js`

For DEF 14A (proxy) filings, extract:
- Executive compensation (CEO, CFO, other named officers)
- Board member names, tenure, independence
- Shareholder proposals and voting results

### 9.4 MD&A Narrative Extraction

Management's Discussion & Analysis provides the "story" behind the numbers. Extract key narratives for each year:

- **Revenue drivers**: What management says drove growth/decline
- **Margin commentary**: Raw material costs, pricing, mix shifts
- **Strategic initiatives**: New products, market expansion, M&A
- **Risk factors**: What management highlights as key risks
- **Outlook**: Forward-looking statements about expected performance

These narratives are woven into the educational text on each page, providing expert-level context.

---

## 10. Dark/Light Mode

### 10.1 Implementation

```css
/* Automatic CSS custom property switching */
:root {
  --system-background: #FFFFFF;
  /* ... light mode values ... */
}

[data-theme="dark"] {
  --system-background: #000000;
  /* ... dark mode values ... */
}
```

### 10.2 Theme JS Logic

```javascript
// theme.js

const STORAGE_KEY = 'wdfc-theme';

function getPreferredTheme() {
  const stored = localStorage.getItem(STORAGE_KEY);
  if (stored === 'light' || stored === 'dark') return stored;
  // System preference
  return window.matchMedia('(prefers-color-scheme: dark)').matches
    ? 'dark' : 'light';
}

function setTheme(theme) {
  document.documentElement.setAttribute('data-theme', theme);
  localStorage.setItem(STORAGE_KEY, theme);
  // Update chart themes if charts exist
  if (typeof updateChartsForTheme === 'function') updateChartsForTheme();
  // Update meta theme-color
  document.querySelector('meta[name="theme-color"]').content =
    theme === 'dark' ? '#000000' : '#FFFFFF';
}

// Initialize on load
document.addEventListener('DOMContentLoaded', () => {
  setTheme(getPreferredTheme());

  // Toggle button
  document.getElementById('theme-toggle')?.addEventListener('click', () => {
    const current = document.documentElement.getAttribute('data-theme');
    setTheme(current === 'dark' ? 'light' : 'dark');
  });

  // Listen for system changes
  window.matchMedia('(prefers-color-scheme: dark)')
    .addEventListener('change', (e) => {
      const stored = localStorage.getItem(STORAGE_KEY);
      if (!stored) { // Only auto-switch if user hasn't set a preference
        setTheme(e.matches ? 'dark' : 'light');
      }
    });
});

// Smooth transition on theme change
// Applied via CSS:
// *, *::before, *::after { transition: background-color 0.4s ease, ... }
```

### 10.3 Theme Transition

```css
/* Global theme transition — applied to all themed properties */
*,
*::before,
*::after {
  transition:
    background-color 0.4s cubic-bezier(0.25, 0.1, 0.25, 1),
    color 0.4s cubic-bezier(0.25, 0.1, 0.25, 1),
    border-color 0.4s cubic-bezier(0.25, 0.1, 0.25, 1),
    box-shadow 0.4s cubic-bezier(0.25, 0.1, 0.25, 1),
    fill 0.4s cubic-bezier(0.25, 0.1, 0.25, 1);
}

/* Disable transitions on initial page load to prevent flash */
.theme-transitioning {
  transition: none !important;
}
```

The icon in the toggle button morphs:
- Sun icon (light mode): rays rotate + fade on dark mode switch
- Moon icon (dark mode): crescent appears
- Both icons use SVG morphing via CSS `d` path animation

---

## 11. GitHub Pages Deployment

### 11.1 Configuration

This is a static site. No build step needed. The site is fully self-contained.

**To deploy:**
```bash
# Push to GitHub
git add .
git commit -m "WD-40 Financial Intelligence — complete static site"
git push origin main

# In GitHub repo Settings > Pages:
# Source: Deploy from branch: main
# Folder: / (root)
```

The site will be available at: `https://[username].github.io/ai/`

### 11.2 URL Structure

```
https://[username].github.io/ai/            → index.html (Page 1)
https://[username].github.io/ai/page-01.html → Page 2
https://[username].github.io/ai/page-02.html → Page 3
...
https://[username].github.io/ai/page-54.html → Page 55
```

### 11.3 Important Considerations

- **No build step**: Pure HTML, CSS, JS — no Jekyll, no bundler
- **Relative paths**: All asset references use relative paths (`assets/css/...`, not `/assets/css/...`) so they work from any subdirectory
- **No Jekyll**: Add `.nojekyll` file to the root to prevent GitHub Pages from trying to process the site with Jekyll
- **No server-side**: Everything is client-side JavaScript
- **Chart.js**: Loaded from CDN with a local fallback
  ```html
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.7/dist/chart.umd.min.js"></script>
  ```
- **Local fallback**: Include Chart.js in `assets/js/lib/chart.umd.min.js` for offline development

### 11.4 Performance Targets

| Metric | Target | Strategy |
|--------|--------|----------|
| First Contentful Paint | < 1.0s | Minimal CSS, system fonts, no blocking JS |
| Largest Contentful Paint | < 1.5s | Progressive rendering, staggered entrance |
| Time to Interactive | < 2.0s | Deferred JS (chart.js loaded after paint) |
| Page weight (HTML) | < 30KB per page | Minimal markup, shared CSS/JS |
| Total page weight | < 200KB (incl. assets) | Only load what's visible |

---

## 12. Implementation Phases

### Phase 1: Foundation (Days 1–2)

**Goal**: Get the template working with Liquid Glass + navigation + theme across all 55 pages.

**Tasks:**
1. [ ] Create `index.html` (shell template)
2. [ ] Create `assets/css/reset.css`
3. [ ] Create `assets/css/tokens.css` (all CSS custom properties)
4. [ ] Create `assets/css/liquid-glass.css` (glass layers + SVG filter refs)
5. [ ] Create `assets/css/typography.css` (Apple type scale)
6. [ ] Create `assets/css/layout.css` (sidebar + main + top bar grid)
7. [ ] Create `assets/css/components.css` (cards, buttons, sidebar links, tables, callouts, badges)
8. [ ] Create `assets/css/dark-mode.css` (dark overrides + transitions)
9. [ ] Create `assets/css/animations.css` (@keyframes, transition defaults)
10. [ ] Create `assets/css/charts.css` (Chart.js overrides)
11. [ ] Create `assets/js/theme.js`
12. [ ] Create `assets/js/navigation.js` (sidebar render, prev/next, page counter, keyboard)
13. [ ] Create `assets/js/liquid-glass.js` (specular tracking, refraction fallback)
14. [ ] Create SVG filter defs (lg-refraction)
15. [ ] Create SVG icons (12 icons listed in file structure)
16. [ ] Create `.nojekyll` file
17. [ ] Initial 55-page scaffold: duplicate `index.html` to `page-01.html` through `page-54.html` with correct `data-page` attributes and prev/next links

**Verification**: Template renders correctly, Liquid Glass effects visible, navigation links work, theme toggle works, sidebar renders 55 pages.

### Phase 2: Data Extraction (Days 3–5)

**Goal**: Extract all financial data from 10 years of 10-K filings + quarterly 10-Qs.

**Tasks:**
1. [ ] Parse 10-K for FY2016: extract income statement, balance sheet, cash flow, segments
2. [ ] Parse 10-K for FY2017
3. [ ] Parse 10-K for FY2018
4. [ ] Parse 10-K for FY2019
5. [ ] Parse 10-K for FY2020
6. [ ] Parse 10-K for FY2021
7. [ ] Parse 10-K for FY2022
8. [ ] Parse 10-K for FY2023
9. [ ] Parse 10-K for FY2024
10. [ ] Parse 10-K for FY2025
11. [ ] Extract quarterly revenue/earnings from 10-Qs (all years)
12. [ ] Extract MD&A narratives from each 10-K
13. [ ] Extract executive compensation from DEF 14A filings
14. [ ] Calculate all derived ratios (margins, ROE, ROIC, DSO, etc.)
15. [ ] Build `assets/js/financial-data.js`
16. [ ] Validate data: cross-check sums, YoY changes, segment totals

**Verification**: `financial-data.js` contains all 10 years of clean data. Ratios match manual calculations.

### Phase 3: Page Content — Chapter 1 (Day 6)

**Tasks:**
1. [ ] Write page 1 content (Welcome)
2. [ ] Create index.html with hero glass card, overview
3. [ ] Write page 2 content (About WD-40)
4. [ ] Write page 3 content (History timeline)
5. [ ] Write page 4 content (Brands portfolio)
6. [ ] Write page 5 content (Global footprint)
7. [ ] Write page 6 content (Strategy)

**Verification**: Pages 1–6 render with correct content, charts, navigation, and animations.

### Phase 4: Page Content — Chapter 2 (Days 7–8)

**Tasks:**
1. [ ] Write content for pages 7–14 (Revenue & Growth)
2. [ ] Create revenue line chart (page 7)
3. [ ] Create Americas revenue chart (page 8)
4. [ ] Create EMEA revenue chart (page 9)
5. [ ] Create APAC revenue chart (page 10)
6. [ ] Create growth drivers area chart (page 11)
7. [ ] Create constant currency chart (page 12)
8. [ ] Create quarterly revenue chart (page 13)
9. [ ] Create concentration bar chart (page 14)

**Verification**: All 8 pages have correct content, charts render with Apple styling, educational explanations are clear.

### Phase 5: Page Content — Chapters 3–4 (Days 9–11)

**Tasks:**
1. [ ] Write content for pages 15–22 (Costs & Margins)
2. [ ] Write content for pages 23–30 (Profitability)
3. [ ] Create COGS, margin, EBITDA charts
4. [ ] Create operating leverage scatter chart
5. [ ] Create waterfall chart (revenue to operating income)
6. [ ] Create net income, EPS, dividend charts
7. [ ] Create buyback, ROE, ROIC charts
8. [ ] Create profitability dashboard (page 29)

**Verification**: 16 pages of content, complex charts working.

### Phase 6: Page Content — Chapters 5–6 (Days 12–14)

**Tasks:**
1. [ ] Write content for pages 31–38 (Balance Sheet)
2. [ ] Write content for pages 39–44 (Cash Flow)
3. [ ] Create balance sheet stacked bar charts
4. [ ] Create cash/AR/inventory charts
5. [ ] Create liquidity ratio charts
6. [ ] Create cash flow waterfall
7. [ ] Create FCF, capex, CCC charts
8. [ ] Create cash allocation donut chart

**Verification**: 14 pages of content.

### Phase 7: Page Content — Chapters 7–8 (Days 15–16)

**Tasks:**
1. [ ] Write content for pages 45–50 (Valuation)
2. [ ] Write content for pages 51–55 (Risk & Outlook)
3. [ ] Create P/E, EV/EBITDA, yield charts
4. [ ] Create peer comparison radar chart
5. [ ] Create DCF visualization
6. [ ] Create risk heatmap, FX impact chart
7. [ ] Create final summary dashboard (page 55)
8. [ ] Write comprehensive closing summary

**Verification**: All 55 pages complete.

### Phase 8: Polish & QA (Days 17–18)

**Tasks:**
1. [ ] Test all 55 pages for navigation correctness
2. [ ] Verify all chart data accuracy against filings
3. [ ] Test Liquid Glass on Safari, Firefox, Chrome
4. [ ] Test dark/light mode on all pages
5. [ ] Test responsive layout (mobile, tablet, desktop)
6. [ ] Add reduced-motion support
7. [ ] Add keyboard navigation (arrow keys)
8. [ ] Test performance (Lighthouse)
9. [ ] Fix any content gaps or inaccuracies
10. [ ] Cross-browser testing
11. [ ] Final read-through of all 55 pages
12. [ ] Push to GitHub Pages

**Verification**: Site is live, all pages render correctly, animations smooth, data accurate.

---

## 13. Design Principles

These principles guide every decision in this project. They mirror Apple's Human Interface Guidelines:

### 13.1 Clarity

- Every page answers one core question
- Type hierarchy is strict and consistent
- Charts show one insight at a time
- Glass effects never obscure content (text always legible)

### 13.2 Deference

- The content takes center stage; the UI is a transparent layer
- Liquid Glass is translucent — content shows through
- Animations serve understanding, not decoration
- Color is used for meaning, not ornament

### 13.3 Depth

- Layers create hierarchy: glass UI layer floats above content
- Parallax reinforces the physical metaphor
- Transitions (blur dissolve) use depth as a narrative device
- Specular highlights make glass feel real

### 13.4 Consistency

- Every page follows the same template
- Same chart types for same data types
- Same color mappings throughout (blue = revenue, green = profit)
- Same animation patterns throughout

### 13.5 Purpose

- Every element earns its place
- Every animation has a reason (feedback, orientation, delight)
- Every chart answers a specific question
- Every page builds toward the goal: financial expertise

### 13.6 Craft

- Pixels are precise (alignment, spacing, color)
- Animations are smooth (60fps, spring physics)
- Transitions are polished (no flicker, no jank)
- Text is carefully written (clear, concise, educational)
- Details matter (hover states, micro-interactions)

---

## 14. Appendix: CSS Token Reference

### Complete `tokens.css` Structure

```css
/* ============================
   TOKENS.CSS — Design Tokens
   ============================ */

:root {
  /* ---- Colors: System ---- */
  --systemBlue:         #007AFF;
  --systemGreen:        #34C759;
  /* ... all system colors ... */

  /* ---- Colors: Backgrounds ---- */
  --systemBackground:            #FFFFFF;
  --secondarySystemBackground:   #F2F2F7;
  --tertiarySystemBackground:    #FFFFFF;
  /* ... */

  /* ---- Colors: Text ---- */
  --label:               #000000;
  --secondaryLabel:      #3C3C43;
  /* ... */

  /* ---- Colors: Semantic ---- */
  --color-up:       var(--systemGreen);
  --color-down:     var(--systemRed);
  --color-revenue:  var(--systemBlue);
  --color-profit:   var(--systemGreen);
  /* ... */

  /* ---- Typography ---- */
  --font-stack:  -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Helvetica Neue', sans-serif;
  --font-display: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Helvetica Neue', sans-serif;
  --font-mono:   'SF Mono', SFMono-Regular, Menlo, Monaco, monospace;

  --large-title:   34px;
  --title-1:       28px;
  --title-2:       22px;
  --title-3:       20px;
  --headline:      17px;
  --body:          17px;
  --callout:       16px;
  --subhead:       15px;
  --footnote:      13px;
  --caption-1:     12px;
  --caption-2:     11px;

  /* ---- Spacing ---- */
  --spacing-xs:   4px;
  --spacing-sm:   8px;
  --spacing-md:   16px;
  --spacing-lg:   24px;
  --spacing-xl:   32px;
  --spacing-2xl:  48px;
  --spacing-3xl:  64px;
  --spacing-4xl:  96px;

  /* ---- Radius ---- */
  --radius-sm:    6px;
  --radius-md:    10px;
  --radius-lg:    14px;
  --radius-xl:    20px;
  --radius-2xl:   28px;
  --radius-full:  9999px;

  /* ---- Shadows ---- */
  --shadow-sm:  0 1px 3px rgba(0,0,0,0.08);
  --shadow-md:  0 4px 12px rgba(0,0,0,0.10);
  --shadow-lg:  0 8px 32px rgba(0,0,0,0.15);
  --shadow-xl:  0 12px 48px rgba(0,0,0,0.20);

  /* ---- Timing ---- */
  --spring-standard: cubic-bezier(0.175, 0.885, 0.32, 1.275);
  --spring-snappy:   cubic-bezier(0.175, 0.885, 0.42, 1.1);
  --spring-gentle:   cubic-bezier(0.25, 0.1, 0.25, 1);
  --ease-out:        cubic-bezier(0, 0, 0.2, 1);
  --ease-in-out:     cubic-bezier(0.4, 0, 0.2, 1);

  --duration-fast:   150ms;
  --duration-normal: 300ms;
  --duration-slow:   500ms;

  /* ---- Glass ---- */
  --glass-tint-light:   rgba(255,255,255,0.12);
  --glass-tint-heavy:   rgba(255,255,255,0.18);
  --glass-tint-dark:    rgba(255,255,255,0.06);
  --glass-blur:         8px;
  --glass-blur-heavy:   16px;
  --glass-blur-light:   4px;
  --glass-saturate:     180%;
  --glass-brightness:   1.08;
  --glass-border:       rgba(255,255,255,0.18);
  --glass-border-heavy: rgba(255,255,255,0.30);
  --glass-border-light: rgba(255,255,255,0.08);
  --glass-shadow:       0 8px 32px rgba(0,0,0,0.20);
  --glass-shadow-heavy: 0 12px 48px rgba(0,0,0,0.30);
  --glass-rim-top:      rgba(255,255,255,0.50);
  --glass-rim-bottom:   rgba(255,255,255,0.25);
  --glass-rim-side:     rgba(255,255,255,0.18);
  --glass-sheen-start:  rgba(255,255,255,0.40);
  --glass-sheen-mid:    rgba(255,255,255,0.06);
  --glass-specular-x:   30%;
  --glass-specular-y:   0%;

  /* ---- Layout ---- */
  --sidebar-width: 280px;
  --topbar-height: 52px;
  --topbar-height-shrunk: 36px;
  --content-max-width: 840px;
  --page-nav-height: 72px;
}

/* ============================
   DARK MODE OVERRIDES
   ============================ */
[data-theme="dark"] {
  --systemBlue:         #0A84FF;
  --systemGreen:        #30D158;
  /* ... dark mode system colors ... */

  --systemBackground:            #000000;
  --secondarySystemBackground:   #1C1C1E;
  --tertiarySystemBackground:    #2C2C2E;

  --label:               #FFFFFF;
  --secondaryLabel:      #EBEBF5;

  --glass-tint-light:    rgba(255,255,255,0.06);
  --glass-tint-heavy:    rgba(255,255,255,0.10);
  --glass-border:        rgba(255,255,255,0.10);
  --glass-border-heavy:  rgba(255,255,255,0.18);
  --glass-shadow:        0 8px 32px rgba(0,0,0,0.50);
  --glass-shadow-heavy:  0 12px 48px rgba(0,0,0,0.60);
  --glass-rim-top:       rgba(255,255,255,0.25);
  --glass-rim-bottom:    rgba(255,255,255,0.12);
  --glass-rim-side:      rgba(255,255,255,0.08);
  --glass-sheen-start:   rgba(255,255,255,0.15);
  --glass-sheen-mid:     rgba(255,255,255,0.03);

  --shadow-sm:  0 1px 3px rgba(0,0,0,0.30);
  --shadow-md:  0 4px 12px rgba(0,0,0,0.40);
  --shadow-lg:  0 8px 32px rgba(0,0,0,0.50);
  --shadow-xl:  0 12px 48px rgba(0,0,0,0.60);
}
```

---

## 15. Appendix: Animation Reference

### All Animation Durations & Curves

| Use Case | Property | Duration | Easing |
|----------|----------|----------|--------|
| Button press | transform: scale | 100ms | spring-snappy |
| Button release | transform: scale | 300ms | spring-standard |
| Card hover | transform, box-shadow | 300ms | spring-gentle |
| Page enter (content) | opacity, transform, filter | 600ms | spring-gentle |
| Page exit (transition) | backdrop-filter, opacity | 400ms | ease-in-out |
| Stagger delay (between items) | — | 80ms | — |
| Scroll reveal | opacity, transform | 500ms | ease-out |
| Stat count-up | textContent | 800ms | ease-out |
| Chart draw | chart.js animation | 800ms | easeOutQuart |
| Dark mode switch | all themed properties | 400ms | spring-gentle |
| Sidebar link active | left border, background | 200ms | ease-out |
| Top bar shrink | height, font-size | 300ms | spring-gentle |
| Specular tracking | background-position | 100ms | — (direct) |
| Tooltip appear | opacity | 150ms | ease-out |
| Table row stagger | opacity, transform | 400ms | ease-out (40ms stagger) |

### Reduced Motion Support

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }

  .page-content {
    opacity: 1 !important;
    transform: none !important;
    filter: none !important;
  }

  [data-anim] {
    opacity: 1 !important;
    transform: none !important;
    animation: none !important;
  }
}
```

---

*This README serves as the comprehensive build plan for the WD-40 Company Financial Intelligence site.
All design decisions documented here should be followed throughout implementation.
If context is lost, refer back to this document for guidance.*
