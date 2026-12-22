# UX_UI_GUIDELINES.md — Diabetes Insights Africa (DIA)

| Field | Value |
|---|---|
| Document | 4 of 8 — UX/UI Guidelines |
| Version | 1.3 (v1.0 validated 18 Dec 2026; v1.1 = no-data hatching removed after TECHNICAL_ARCHITECTURE.md TA-3, 21 Dec 2026; v1.2 = dark theme added, v1.3 = map class thresholds and dark country palette, 22 Dec 2026) |
| Date | 2026-12-18 |
| Owner | Stay (project owner) |
| Status | **Validated by the project owner on 18 Dec 2026** |
| Depends on | PROJECT_REQUIREMENTS.md v1.0, DATA_DICTIONARY.md v1.0, METHODOLOGY.md v1.0 |

---

## 0. How to read this document

### 0.1 Purpose

This document is DIA's **design system**: the rules that make every screen look and behave consistently, stay readable and respect the scientific rules of METHODOLOGY.md. It defines *how things look and feel*. *Which* pages exist and what they contain is defined in PAGE_SPECIFICATIONS.md; *how* the rules are implemented in Streamlit is checked in TECHNICAL_ARCHITECTURE.md.

### 0.2 Labels

Same labels as previous documents: **[APPROVED]**, **[RECOMMENDATION]**, **[PENDING VERIFICATION]** (here, mainly "to verify against Streamlit's real capabilities in Document 7"), **[FUTURE]**.

### 0.3 How the colour checks were done

All contrast ratios below were **computed**, not estimated, with the WCAG 2 formula (relative luminance). Chart colours were additionally checked with a colour-vision-deficiency (CVD) simulation (protanopia, deuteranopia, tritanopia). WCAG thresholds used:

| Element | Minimum contrast (WCAG 2.2 AA) |
|---|---|
| Normal text (< 24 px, or < 18.7 px bold) | 4.5 : 1 |
| Large text (≥ 24 px, or ≥ 18.7 px bold) | 3 : 1 |
| UI components and meaningful graphics (borders of inputs, chart marks, focus rings) | 3 : 1 |

---

## 1. Product personality: Scientific & Human [APPROVED]

### 1.1 What it means

| Scientific | Human |
|---|---|
| Precise labels, units and sources everywhere | Plain-language explanations next to technical terms |
| Uncertainty always visible | Calm, respectful tone; no alarmism |
| Restrained colour, no decoration without meaning | Warm accent (amber), generous whitespace |
| Consistent, predictable components | Guided entry points ("Explore a country") rather than raw controls |

### 1.2 What DIA must not look like

- A dense administrative dashboard (dozens of cards, tiny numbers, many filters).
- A hospital management system (clinical forms, red alerts).
- A marketing site (large stock photos, slogans without data).

### 1.3 Tone of voice [RECOMMENDATION]

| Do | Don't |
|---|---|
| "Estimated prevalence among women aged 18+ in 2022" | "Diabetes rate" |
| "Explore how estimates changed since 1990" | "Discover the shocking rise of diabetes" |
| "The uncertainty intervals overlap" | "No difference" / "Significant difference" |
| Short sentences, active voice, one idea per sentence | Jargon without explanation |

The full scientific wording guide is METHODOLOGY.md §14.1; this document applies it to interface text.

### 1.4 No alarm colours for health data [RECOMMENDATION]

DIA never uses traffic-light colours (green / orange / red) to judge prevalence or treatment levels. A higher prevalence is shown as "more" (darker), not as "bad" (red). This keeps the presentation descriptive, as required by the methodology, and avoids stigmatising countries.

---

## 2. Visual design principles

| # | Principle | Practical rule |
|---|---|---|
| VP-1 | **One main message per view** | Each section opens with one headline sentence and one main visual |
| VP-2 | **Context travels with the number** | A value never appears without indicator, sex, year and estimate type nearby (FR-GEN-05) |
| VP-3 | **Uncertainty is part of the data** | Intervals are drawn, not hidden in footnotes |
| VP-4 | **Colour has a job** | Each colour either identifies (women / men), encodes magnitude (map), signals interaction (teal), or highlights (amber). No decorative colour |
| VP-5 | **Progressive disclosure** | Essentials visible; definitions, methods and secondary charts one click away (expanders, popovers, tabs) |
| VP-6 | **Whitespace is structure** | Separate groups with space before using borders or lines |
| VP-7 | **Consistency over novelty** | A component behaves identically everywhere |

### 2.1 Limits to prevent overload [RECOMMENDATION]

These are hard limits for V1.0, to be checked in ACCEPTANCE_CRITERIA.md.

| Element | Maximum visible at once, per view (without scrolling or opening) |
|---|---|
| Headline figures (KPI cards) | 4 |
| Charts | 1 primary + 2 secondary |
| Always-visible filters | 4 (others in a "More options" expander) |
| Countries compared | 5 ([APPROVED] FR-EXP-04) |
| Series colours in one chart | 2 identity colours (women, men) + 1 highlight |
| Introductory text | 3 sentences before a "Learn more" link or expander |
| Decimal places | 1 for percentages and percentage points |

### 2.2 Guiding users to meaning

1. **Lead with a question, not a control.** Section headers are phrased as the question the section answers (e.g. "How has diabetes prevalence changed since 1990?").
2. **Default to the most meaningful view.** Each section opens with sensible defaults (latest year 2022, age-standardised, women), so the first screen already shows something useful.
3. **Explain next to the chart.** A short "How to read this chart" expander under every chart.
4. **Suggest next steps.** At the end of a view, 1–2 links ("Compare with neighbouring countries", "Download this data").

---

## 3. Colour palette and intended use

### 3.1 Approved palette [APPROVED as starting direction]

| Token | Name | Hex | Intended role |
|---|---|---|---|
| `navy` | Deep Navy | `#142D3A` | Primary: text, headings, navigation, highlighted data |
| `teal` | African Teal | `#168C83` | Main accent and interactions |
| `ivory` | Soft Ivory | `#F4F7F5` | Main page background |
| `amber` | Warm Amber | `#E8B45B` | Secondary accent |
| `slate` | Slate Blue | `#54717A` | Secondary information |
| `white` | White | `#FFFFFF` | Cards and surfaces |

### 3.2 Measured contrast of the approved palette

| Foreground | On ivory | On white | On navy | Verdict |
|---|---|---|---|---|
| Navy `#142D3A` | **13.28** | **14.32** | — | Excellent for all text |
| Slate `#54717A` | **4.84** | **5.22** | 2.74 | OK for normal text on light backgrounds; not on navy |
| Teal `#168C83` | 3.81 | 4.11 | 3.49 | **Fails 4.5:1 for normal text** on light backgrounds; OK for large text, icons, borders (≥ 3:1) |
| Amber `#E8B45B` | 1.75 | 1.89 | **7.58** | **Unusable as text or thin marks on light backgrounds**; fine as a fill behind navy text, or on navy |
| White `#FFFFFF` | — | — | **14.32** | Excellent on navy |
| White on teal `#168C83` | — | — | — | 4.11: fails 4.5:1 for button labels |

### 3.3 Additional shades [APPROVED 18 Dec 2026 as extensions]

The six approved colours remain DIA's primary identity and keep their roles. The shades below **extend** that identity for accessibility; they never replace an approved colour.

| New token | Hex | Why | Measured result |
|---|---|---|---|
| `teal-dark` | `#127A72` | Text links, primary buttons, selected states: the approved teal fails 4.5:1 for text | 4.80 on ivory, 5.18 on white; white text on it: 5.18 |
| `teal-chart` | `#0A8F84` | Chart series colour: visually almost identical to the approved teal, but slightly more saturated so it is not read as grey by the colour validator (approved teal: chroma 0.097, just under the 0.10 floor) | Passes chroma, CVD and 3:1 mark-contrast checks |
| `amber-dark` | `#B7791F` | Chart series colour and amber text/marks: the approved amber is too light (1.89:1) to be seen as a thin line | 3.64 on white, 3.38 on ivory (passes 3:1 for marks) |
| `amber-tint` | `#FBF3E4` | Background of notes and callouts | Navy text on it: 12.99 |

### 3.4 Semantic tokens [APPROVED 18 Dec 2026]

The project owner proposed naming colours **by role** (background, surface, border, text-primary, text-secondary, muted). This is adopted: code and design always refer to the role, never to a raw hex value. The values proposed by the owner were measured; where a value would have replaced an approved colour or failed contrast, the approved colour is kept.

| Semantic token | Owner's proposal | Value retained | Reason |
|---|---|---|---|
| `background` | `#FFFFFF` | **`#F4F7F5` Soft Ivory** | Ivory is the approved main background; white would remove it from the identity |
| `surface` | `#F8FAFC` | **`#FFFFFF` White** | White is the approved card colour; `#F8FAFC` on ivory is almost invisible (cards would not stand out) |
| `border` | `#E2E8F0` | **`#E2E8F0`** (owner's value) | Neutral, light, decorative only (1.23:1 on white, not used to carry meaning) |
| `text-primary` | `#1E293B` | **`#142D3A` Deep Navy** | Navy is the approved primary; both pass easily (navy 13.28:1 on ivory) |
| `text-secondary` | `#64748B` | **`#54717A` Slate Blue** | `#64748B` gives only **4.41:1 on ivory, below the 4.5:1 minimum**; Slate Blue gives 4.84:1 and is approved |
| `muted` | `#94A3B8` | **`#94A3B8`** (owner's value) | Decorative and disabled elements only: 2.56:1 on white, so **never for essential text** |

Additional technical tokens:

| Token | Hex | Use |
|---|---|---|
| `grid` | `#E6EBE9` | Chart gridlines |
| `no-data` | `#C9D0CD` (v1.2: slightly darker than `#E4E8E6`, to stand out on white; v1.1: without hatching, which Plotly maps cannot draw — TA-3) | Map areas with no estimate in the dataset (e.g. Western Sahara) |

**Consequences.** DIA meets WCAG AA contrast for text and marks, with a palette that still looks like the approved one. Without these extensions, teal links and buttons would fail AA for text, and amber could not be used in charts.

### 3.5 Colour roles summary

| Role | Token(s) |
|---|---|
| Page background | `background` = `ivory` |
| Cards, chart surfaces | `surface` = `white` |
| Primary text, headings | `text-primary` = `navy` |
| Secondary text, captions, axis labels | `text-secondary` = `slate` |
| Links, primary buttons, selected state, focus | `teal-dark` |
| Large accents, icons, active navigation indicator | `teal` |
| Callouts, "note" backgrounds | `amber-tint` with `amber` left border |
| Highlighted country in charts | `navy` |
| Non-highlighted countries in charts | `slate` at reduced opacity |
| Women / men series | see §13.3 |
| Country series (comparison charts) | see §13.3 |
| Map magnitude | teal ramp, §14.2 |

### 3.6 Logo [APPROVED — logo to be adapted to the palette]

The current logo concept uses navy, red and gold. Requirements for the adapted version:

| Requirement | Detail |
|---|---|
| Colours | Navy, teal and amber only; red removed |
| Versions | Full logo (symbol + "Diabetes Insights Africa"); compact monogram "DIA" for favicon and mobile header |
| Small sizes | Monogram readable at 32 × 32 px (favicon) and 24 px high in the header |
| Backgrounds | One version for light backgrounds (navy text) and one for navy backgrounds (white text) |
| Clear space | At least the height of the "D" around the logo |
| File | `images/branding/dia_logo.png` (and an SVG if available) |
| Tagline | Not part of the logo until approved (provisional) |

### 3.7 Dark theme [APPROVED 22 Dec 2026]

V1.0 offers a light and a dark theme with the same layout. Each dark colour was chosen and measured for the dark surfaces; it is not an automatic inversion of the light one.

| Semantic token | Dark value | Contrast on background / surface |
|---|---|---|
| `background` | `#0C1C25` | — |
| `surface` | `#142D3A` (Deep Navy) | — |
| `border` | `#2C4A57` | Decorative only |
| `text-primary` | `#F4F7F5` (Soft Ivory) | 16.11 / 13.28 |
| `text-secondary` | `#A9BEC4` | 8.98 / 7.40 |
| Accent: links, buttons, selected state | `#5CC7BC` | 8.57 / 7.06 |
| `amber`: highlighted country, note border | `#E8B45B` | 9.19 / 7.58 |
| Note background | `#1D3843` | `text-primary` on it: 11.46 |
| `grid` | `#24424F` | Decorative only |
| `no-data` | `#4A5B63` | 2.46 / 2.02; always identified in the legend |
| Women series | `#2FA79B` | 5.89 / 4.86 |
| Men series | `#C98A2B` | 5.92 / 4.88 |

Women/men in dark: worst-case CVD difference ΔE 13.3, above the 8 target (CA-5). The dark map ramp is in §14.2.

**Logo.** The project owner's logo file is used unaltered. Its navy lettering is almost invisible on `surface` in dark (about 1.2:1), so on any dark area it is displayed on a white plate with rounded corners.

---

## 4. Colour contrast and accessibility requirements

| # | Rule |
|---|---|
| CA-1 | All body text ≥ 4.5:1 against its background (use `navy` or `slate` on light surfaces) |
| CA-2 | Large text (≥ 24 px, or ≥ 18.7 px bold) ≥ 3:1 |
| CA-3 | Chart marks, input borders and focus indicators ≥ 3:1 against adjacent colours |
| CA-4 | Colour is never the only carrier of meaning: series have legends and direct labels; flags have icons and text |
| CA-5 | Chart series colours pass a CVD simulation check (done for `teal-chart` / `amber-dark`: worst-case difference ΔE 12.0, above the 8 target) |
| CA-6 | No text placed on images or gradients |

---

## 5. Typography system

### 5.1 Typefaces [APPROVED]

| Script | Typeface | Notes |
|---|---|---|
| Latin (French, English) | **Inter** | Supports tabular figures (equal-width digits), useful for tables |
| Arabic | **Noto Sans Arabic** | Designed to harmonise with Latin sans-serifs; full Arabic coverage |
| Fallback | System sans-serif | If a web font fails to load |

How the fonts are loaded in Streamlit (theme font settings or CSS) is [PENDING VERIFICATION] in TECHNICAL_ARCHITECTURE.md.

### 5.2 Weights

Only three weights: **400 Regular** (body), **600 Semibold** (headings, labels, key numbers), **700 Bold** (headline numbers only). Arabic uses the same weights.

### 5.3 Type scale [RECOMMENDATION]

Base size 16 px; scale ratio about 1.25.

| Token | Use | Size / line height (Latin) | Weight |
|---|---|---|---|
| `display` | Headline number in a KPI card | 36 / 44 px | 700 |
| `h1` | Section title (one per section) | 32 / 40 px | 600 |
| `h2` | Sub-section title | 24 / 32 px | 600 |
| `h3` | Card or chart title | 20 / 28 px | 600 |
| `body` | Paragraphs, explanations | 16 / 24 px | 400 |
| `label` | Filter labels, KPI labels, table headers | 14 / 20 px | 600 |
| `small` | Secondary information, intervals, chart subtitles | 14 / 20 px | 400 |
| `caption` | Source lines, footnotes | 12 / 16 px | 400 |

Rules:
- Nothing essential (values, intervals, warnings) below 14 px. 12 px is reserved for source lines.
- Maximum line length about 75 characters for paragraphs (readability).
- Headline numbers use tabular figures where supported.

---

## 6. Heading and text hierarchy

| Level | Rule |
|---|---|
| One `h1` per section | States the section's question or purpose |
| `h2` for sub-sections | E.g. "Country profile", "Compare countries" |
| `h3` for cards and charts | Chart titles are `h3` in the page; inside exported PNGs they are part of the figure |
| No skipped levels | `h1` → `h2` → `h3`, for screen readers and clarity |
| Sentence case | "Country profile", not "COUNTRY PROFILE" (uppercase is also impossible in Arabic) |
| Emphasis | Semibold, never colour alone; no italics in Arabic |

---

## 7. Spacing system [RECOMMENDATION]

A **4 px base unit**. Only these values are used:

| Token | Value | Typical use |
|---|---|---|
| `space-1` | 4 px | Icon to text |
| `space-2` | 8 px | Inside compact components |
| `space-3` | 12 px | Between label and control |
| `space-4` | 16 px | Between related elements |
| `space-6` | 24 px | Card padding; between cards |
| `space-8` | 32 px | Between groups |
| `space-12` | 48 px | Between sections of a page |
| `space-16` | 64 px | Top of page, hero area |

Streamlit controls much of its internal spacing; these tokens apply to custom elements and to the gaps DIA can set [PENDING VERIFICATION in Document 7].

---

## 8. Layout principles

| # | Rule |
|---|---|
| L-1 | Content width capped at about 1200 px on large screens, centred; wider layouts reduce readability |
| L-2 | Reading order: headline → key figures → main visual → explanation → secondary content → next steps |
| L-3 | Filters sit **above** the content they control, in one row, never scattered |
| L-4 | Charts that are compared sit side by side on desktop with identical scales |
| L-5 | Explanatory text sits next to or directly under the visual it explains |
| L-6 | Source and method links at the bottom of each section |
| L-7 | The persistent scientific disclaimer (FR-GEN-08) appears in the footer of every page, in `caption` style |

---

## 9. Card design

### 9.1 Standard card

| Property | Value |
|---|---|
| Background | `white` |
| Border | 1 px `border` (`#E2E8F0`) |
| Corner radius | 12 px |
| Padding | 24 px (`space-6`) |
| Shadow | None or very subtle; borders are preferred (lighter, more scientific look) |

### 9.2 KPI card (headline figure)

Each KPI card shows exactly one estimate:

```
┌──────────────────────────────────────┐
│ Diabetes prevalence · Women · 2022   │  ← label (14 px, semibold, slate)
│ Age-standardised, adults 18+         │  ← small (14 px, slate)
│                                      │
│ 12.4%                                │  ← display (36 px, bold, navy)
│ 95% interval: 9.1% – 16.2%           │  ← small (14 px, slate)
│                                      │
│ Source: NCD-RisC 2024        (i)     │  ← caption + info popover
└──────────────────────────────────────┘
```

*(Values above are placeholders for layout only, not data.)*

Rules: no trend arrows coloured green/red; a change, if shown, is written in percentage points with the interval wording of METHODOLOGY.md §7.5; maximum 4 KPI cards per view.

### 9.3 Note / callout card

`amber-tint` background, 4 px `amber` border on the start side (left in LTR, right in RTL), navy text, info icon. Used for methodological notes (e.g. "This country had no survey data").

---

## 10. Navigation design

### 10.1 Structure

Five main sections (FR-GEN-01): **Overview · Explore Africa · Trends & Demographics · Download Center · About the Data**. Detailed in PAGE_SPECIFICATIONS.md.

### 10.2 Navigation bar [APPROVED U-8, 18 Dec 2026]

| Element | Rule |
|---|---|
| Position | Persistent **top navigation bar** on desktop (logo at the start, sections in the middle, language selector at the end) |
| Active section | Teal underline (3 px) + semibold label; not colour alone |
| Smaller screens [APPROVED U-8] | Compact responsive layout: on tablet, shorter labels and tighter spacing; on mobile, a compact bar with the DIA monogram, a menu button that opens the five sections, and the language selector always visible |
| Labels | Short (1–3 words), translated |
| Inside a section | Sub-views use tabs or segmented controls, not new pages (FR-GEN-03) |

Streamlit offers a native multipage navigation, either in a sidebar or at the top of the page in recent versions. Which option works best with RTL and mobile is [PENDING VERIFICATION] in Document 7. If top navigation proves impractical, the fallback is the sidebar, with the same labels and order.

### 10.3 Preserving context

When the user moves between sections, the selected language and (where meaningful) country, year and sex are kept (FR-GEN-04). A small "context bar" under the section title shows the active selections (e.g. "Cameroon · Women · 2022 · Age-standardised").

---

## 11. Buttons and interaction styles

| Type | Style | Use |
|---|---|---|
| Primary | `teal-dark` background, white text, 8 px radius, 600 weight | One per view at most (e.g. "Download data") |
| Secondary | White background, 1 px `slate` border, navy text | Other actions |
| Tertiary / link | `teal-dark` text, underline on hover | "Learn more", "See methodology" |
| Icon button | 40 × 40 px minimum hit area, tooltip with label | Info, download chart |

States:

| State | Rule |
|---|---|
| Hover | Slightly darker background or underline |
| Focus (keyboard) | 2 px `navy` outline with 2 px offset, always visible (never removed) |
| Disabled | 40% opacity + explanation on hover (e.g. "Select at least one country") |
| Selected | `teal-dark` fill or underline + checkmark or semibold text |

Touch targets: at least 44 × 44 px on mobile (WCAG 2.2 requires 24 px; 44 px is recommended).

---

## 12. Filter and selection components

### 12.1 Components and when to use them [RECOMMENDATION]

| Need | Component | Notes |
|---|---|---|
| Sex | Segmented control **Women │ Men** | Two options only; **no "Both"** (FR-GEN-10). On views that show both sexes side by side, no sex filter |
| Estimate type | Segmented control **Age-standardised │ Crude** | Default: age-standardised; info icon explains the difference |
| Indicator | Segmented control **Prevalence (18+) │ Treated (30+)** | Age range always in the label |
| Year | Slider 1990–2022 (single year) or two-handle slider (period) | Default 2022, or 1990–2022 for trends |
| One country | Searchable select box | Search by name in the current language and by ISO3 |
| Several countries | Multiselect, maximum 5 | Clear message when the limit is reached |
| Sub-region | Segmented control or select box | M49 sub-regions + "All Africa" |

### 12.2 Rules

1. Defaults always produce a meaningful view.
2. Each filter shows its current value; a "Reset" link restores defaults.
3. A filter that does not apply to the current view is hidden, not disabled without explanation.
4. Filters change the content in place; they never navigate to another section.

---

## 13. Chart and visualisation design

### 13.1 Choosing the chart form [APPROVED U-5, 18 Dec 2026]

| Question | Form | Why |
|---|---|---|
| How did one country change over time? | Line with interval band | Time is continuous; band shows uncertainty |
| Women vs men over time | Two lines with bands, direct labels at the line ends | Identity by label, not colour alone |
| Several countries over time (up to 5) | **Small multiples by default**: one small panel per country, same scales, women/men inside each panel. Overlay (all countries in one panel, one sex) only as an option, with the country palette of §13.3 | Keeps women/men colours meaningful and avoids a tangle of 10 lines |
| How do countries compare in one year? | **Dot plot with interval whiskers**, sorted | Bars with error bars are hard to read; dots + intervals show uncertainty cleanly |
| How do sub-regions compare? | **Dot strip**: one dot per country, grouped by sub-region, median as a short line | Shows every country (METHODOLOGY §9.3) |
| How does prevalence vary by age? | Line or dots by age group, in order, with intervals | Ordered categories |
| Crude vs age-standardised | Two dots per country/sex, clearly labelled | Avoid mixing them as if same measure |
| Where are estimates higher? | Choropleth map (§14) | Geographic pattern; always paired with a ranked list or table |

Forms not used in V1.0: pie charts, 3-D charts, gauges, dual-axis charts, stacked areas of prevalence, animated charts.

### 13.2 Chart anatomy (every chart)

| Element | Rule |
|---|---|
| Title | Says what is shown, descriptively (e.g. "Estimated diabetes prevalence, women, 1990–2022") |
| Subtitle | Indicator definition shorthand: "Age-standardised · adults 18+ · 95% uncertainty interval shaded" |
| Axes | Always labelled with unit ("Prevalence (%)"). **Baseline rule [APPROVED U-6]:** bar charts always start at 0. Dot plots with intervals and line charts use a range adapted to the estimates **and their intervals** (the full interval must be visible), with clearly labelled ticks; zero is not forced when it would make comparisons hard to read. Charts that are compared side by side share the same range. A non-zero range is never chosen to exaggerate a difference |
| Gridlines | Horizontal only, `grid` colour, thin |
| Legend | Present when ≥ 2 series, plus direct labels |
| Source line | Inside the figure, bottom: "Source: NCD-RisC, Lancet 2024. Processed by Diabetes Insights Africa." (METHODOLOGY §15.1) |
| Number format | 1 decimal + "%"; intervals as "12.4% (9.1–16.2)" |
| Tooltip | Country, sex, year, value, interval, estimate type |
| Read guide | "How to read this chart" expander below |
| Text alternative | One-sentence summary + "Show data table" toggle (accessibility, §20) |

### 13.3 Colours and secondary encodings in charts [APPROVED U-2 with clarification, 18 Dec 2026]

**Women and men**

| Series | Colour | Marker | Line | Label |
|---|---|---|---|---|
| Women | `teal-chart` `#0A8F84` | Circle ● | Solid, 2 px | Direct label "Women" at the line end or next to the dot |
| Men | `amber-dark` `#B7791F` | Diamond ◆ | Solid, 2 px | Direct label "Men" |

- Colour is **never the only way** to tell the series apart: every chart has explicit labels (legend + direct labels) and different marker shapes.
- Dashed lines are not used for men, because dashed lines usually signal projections or uncertain values. In greyscale print, the marker shapes and labels carry the distinction.
- The women/men pair was checked: worst-case difference for colour-blind readers ΔE 12.0 (target ≥ 8), normal vision ΔE 19.5, both ≥ 3:1 against white and ivory.
- Colours follow the series, never their rank: women are always teal, men always amber, in every chart, map legend and download. No pink/blue gender stereotypes.

**Other encodings**

| Encoding | Colour / mark |
|---|---|
| Highlighted country | `navy` |
| Other countries (context) | `slate` at 40% opacity |
| Uncertainty band | Series colour at 20% opacity |
| Uncertainty whisker (dot plots) | Series colour, 1.5 px |
| Sub-region median line | `navy`, 2 px, labelled "Median of country estimates" |
| Crude vs age-standardised in one chart | Same colour; **filled** marker = age-standardised, **hollow** marker = crude; labelled |

**Country palette for comparisons [APPROVED 18 Dec 2026]**

The owner asked for a palette wide enough for several countries. Most country comparisons need no country colours: in dot plots, countries are named on the axis, and for trends the default is small multiples (§13.1). A country palette is needed only when up to 5 countries are overlaid in one chart (one sex at a time). Five slots, assigned in this fixed order to the countries in the order the user selected them:

| Slot | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Hex | `#2F6DB5` (blue) | `#C2562F` (rust) | `#6A4CA8` (violet) | `#B07A00` (ochre) | `#B4467F` (plum) |

Validation (computed): all five ≥ 3:1 on white; worst adjacent colour-blind difference ΔE 15.3 (target ≥ 8); worst adjacent normal-vision difference ΔE 20.5 (floor 15). Rules:

**Dark theme (v1.3) [APPROVED 22 Dec 2026]:** same five slots, in the same order: `#5B9BE0`, `#D9693F`, `#9479D6`, `#B98A1E`, `#D0659B`. Validated on the dark surface `#142D3A`: all five ≥ 3:1; worst adjacent colour-blind difference ΔE 14.2; worst adjacent normal-vision difference ΔE 19.9.

- Validated for line and bar charts. Five colours cannot all be told apart in a scatter plot or a map; country colours are therefore never used there.
- Direct labels with the country name are mandatory on overlaid lines.
- A country keeps its colour when another country is added or removed.
- Indicators (prevalence vs treatment) are **never** combined in one chart (METHODOLOGY §7.3), so no indicator palette is needed.
- Because only one sex is shown in an overlay chart, the sex is stated in the title; the ochre slot is never used in the same chart as the men series.

### 13.4 Marks

Lines 2 px; dots ≥ 8 px; interval whiskers 1.5 px; no shadows, gradients or 3-D effects; a direct label on selected points only (never a number on every point).

### 13.5 Chart downloads (FR-DL-04)

The exported PNG must contain title, subtitle, axis labels, legend and source line, so that it remains understandable alone. Exported images use a white background.

---

## 14. Map design principles

### 14.1 Content

| Rule | Detail |
|---|---|
| Extent | Africa only, the 54 states in colour; surrounding land in `no-data` grey without labels |
| One sex at a time | **Women / Men** selector on the map; the title and legend state the sex ([APPROVED] FR-EXP-01) |
| Missing data [APPROVED U-7] | Any area without an estimate (currently only Western Sahara, which is outside the dataset) is shown in the neutral `no-data` grey, with its own legend entry and the tooltip "No estimate in the NCD-RisC dataset" (v1.1: hatching removed because Plotly maps cannot draw patterns — TECHNICAL_ARCHITECTURE.md CV-13, TA-3, approved 21 Dec 2026). It is **never** shown in the lightest teal class: "no data" must never look like "low value" |
| Boundaries disclaimer | "Boundaries shown do not imply any judgement on the legal status of any territory" (FR-EXP-08) |
| Small island states | Cabo Verde, Comoros, Mauritius, Sao Tome and Principe, Seychelles are too small to see: marked with circles of the same colour, as in the NCD-RisC appendix map |
| Data-availability flag | Countries **with** an estimate but **without** input survey data (once PV-7 is confirmed) are coloured normally (their estimate exists) and marked with a small icon, explained in the legend (v1.1: a dotted outline is not available in Plotly maps, whose borders have only colour and width). This is distinct from missing data |
| Companion list [APPROVED U-10] | The map is always accompanied by an accessible list providing **the same essential information**: country name, sub-region, value, 95% interval, sex, year, estimate type and data-availability flag. The list is sortable, usable with a keyboard and readable by screen readers |

### 14.2 Colour scale [APPROVED U-7 with conditions, 18 Dec 2026]

Single-hue teal ramp, light (lower estimate) to dark (higher estimate), **six classes**:

| Class | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Hex | `#7DC3B9` | `#55AEA2` | `#2E9488` | `#18786E` | `#0F5C55` | `#0A403C` |

Validated: lightness strictly increasing, visible steps, single hue, lightest class at 2.02:1 against white. Country borders in white (1 px) separate neighbours.

**Dark theme (v1.2) [APPROVED 22 Dec 2026].** On a dark surface the ramp is reversed, so a higher estimate is **brighter** and still stands out most. The legend always shows the direction.

| Class | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Hex | `#2F6F6C` | `#338A83` | `#45A79D` | `#6CC2B7` | `#9ADBD1` | `#CFF3EC` |

Validated: lightness strictly increasing, single hue, lowest class at 2.46:1 against the dark surface. Country borders use `surface`. The class thresholds are identical in both themes.

**Class thresholds — procedure** (the exact values cannot be set before the exploratory analysis, because they depend on the actual African range):

1. Compute the minimum and maximum of the indicator for the 54 countries over **all years and both sexes** (separately for prevalence and for treatment, and for age-standardised and crude).
2. Choose **round, equal-width** thresholds (e.g. steps of 2 or 5 percentage points) that cover this whole range in six classes.
3. Check that the thresholds are useful: no class empty across the whole period, and the countries of the latest year not concentrated in one or two classes. If needed, adjust the step and document why.
4. Use the **same thresholds for all years and both sexes** of one indicator and estimate type, so that maps of different years can be compared.
5. Record the final thresholds and their rationale in METHODOLOGY.md's change log and in the map legend ("Prevalence (%), age-standardised, adults 18+").
6. Quantiles recalculated per view are never used.

**Final thresholds (v1.3) [APPROVED 22 Dec 2026].** Same classes for all years, both sexes and both estimate types. Each class includes its lower bound.

| Indicator | Range of the 54 countries, 1990–2022, both sexes and both estimate types | Six classes |
|---|---|---|
| Prevalence (18+) | 2.4% to 29.6% | 0–5, 5–10, 10–15, 15–20, 20–25, 25–30% |
| Treated (30+) | 4.3% to 58.3% | 0–10, 10–20, 20–30, 30–40, 40–50, 50–60% |

Check of step 3: no class is empty over the whole period. In 2022, two classes hold 42 of 54 countries for women and 40 of 54 for men (age-standardised prevalence). The steps are kept because they are the smallest round, equal steps that cover the range in six classes; the companion list gives the exact values.

### 14.3 Interaction

Hover (desktop) or tap (mobile) shows a tooltip; click/tap selects the country and opens its profile in the same section (FR-EXP-02). Zoom and pan limited to Africa.

---

## 15. Empty, loading and error states

| State | Message pattern (example) | Visual |
|---|---|---|
| Nothing selected yet | "Select a country to see its profile." + suggestion chips (e.g. 3 example countries) | Neutral illustration-free card |
| Comparison limit | "You can compare up to 5 countries. Remove one to add another." | Inline under the selector |
| Not applicable | "Treatment is estimated only for people aged 30 and over." | Note card |
| No estimate | "No estimate available for this selection." | Grey placeholder in the chart area |
| Loading | Spinner with "Loading data…" (Streamlit native) | Avoid layout jumps: reserve chart height |
| Error | "Something went wrong while loading the data. Please reload the page." No technical traceback shown to users | Note card in `amber-tint`, never red |

All messages are translated keys (I18N_GUIDELINES.md).

---

## 16. Responsive design principles

| # | Principle |
|---|---|
| R-1 | Mobile is a real use case (NFR-07), not a squeezed desktop |
| R-2 | Content stacks vertically in the reading order of §8 (L-2) |
| R-3 | One chart per row below tablet width |
| R-4 | Filters collapse into an expander "Filters (3 active)" on mobile |
| R-5 | Tables scroll horizontally inside their container; the page never scrolls sideways |
| R-6 | Charts keep a minimum height (about 320 px) and reduce labels rather than shrinking text below 12 px |
| R-7 | Touch targets ≥ 44 px |

How Streamlit stacks columns on narrow screens is [PENDING VERIFICATION] in Document 7.

---

## 17. Desktop, tablet and mobile adaptations

| Element | Desktop (≥ 1024 px) | Tablet (768–1023 px) | Mobile (< 768 px) |
|---|---|---|---|
| Navigation | Top bar, all labels | Top bar, possibly condensed | Menu button + language selector |
| KPI cards | Up to 4 in a row | 2 per row | 1 per row (max 2 shown, others under "More figures") |
| Filters | One row above content | One or two rows | Collapsible "Filters" expander |
| Main chart | Full width or 2/3 + explanation 1/3 | Full width | Full width, simplified labels |
| Map | Map + ranked list side by side | Map, list below | List first, map below (list is easier to use on a phone) |
| Comparison (5 countries) | Dot plot, all labels | Dot plot | Dot plot, country codes or short names |
| Tables | Full | Horizontal scroll | Fewer columns + "Download full table" |

---

## 18. Arabic RTL requirements

Arabic is delivered in V1.1 ([APPROVED] D-1), but the design must support it from V1.0 so no rework is needed.

| # | Requirement |
|---|---|
| RTL-1 | Whole interface mirrored: navigation order, alignment, card internals, callout border on the right, icons with direction (arrows, "next") flipped |
| RTL-2 | Text right-aligned; mixed Arabic + Latin text (e.g. "NCD-RisC", "ISO") keeps correct order (bidirectional handling, I18N_GUIDELINES.md) |
| RTL-3 | Noto Sans Arabic, line height about 1.7 (Arabic needs more vertical space for diacritics), no letter-spacing, no italics, no uppercase transforms |
| RTL-4 | Arabic may need a slightly larger size than Latin for equal readability; to be confirmed by visual test with the Arabic reviewer |
| RTL-5 | **Charts [APPROVED U-12, 18 Dec 2026]:** the interface is mirrored, but charts keep their data logic: time axes stay chronological from left to right (1990 → 2000 → 2010 → 2022) in Arabic too, and numeric axes keep their usual orientation. Titles, legends and labels are translated and right-aligned. To be confirmed in I18N_GUIDELINES.md and tested in the Arabic interface |
| RTL-6 | Numbers: choice between Western digits (0–9, common in North Africa) and Eastern Arabic digits (٠–٩) is decided in I18N_GUIDELINES.md; one choice applied everywhere |
| RTL-7 | Map: geography is never mirrored; only legend and labels move |
| RTL-8 | Every page is visually checked in Arabic at the three screen widths before V1.1 (SC-8) |

Streamlit has no documented native RTL mode; RTL requires custom styling or a component. Feasibility is [PENDING VERIFICATION] in Document 7.

---

## 19. Consistency rules across the application

| # | Rule |
|---|---|
| CR-1 | Only tokens from this document (semantic colour tokens, sizes, spacing); no ad-hoc values |
| CR-2 | One chart template for all charts (fonts, colours, gridlines, source line) |
| CR-3 | Women always teal-chart with circle markers, men always amber-dark with diamond markers, everywhere, always labelled |
| CR-4 | The same indicator always has the same name, label and unit (taken from the translation files) |
| CR-5 | Number format identical everywhere: 1 decimal, "%", intervals in parentheses with an en dash |
| CR-6 | Filters always above content, in the same order: indicator → estimate type → sex → year → country |
| CR-7 | "How to read this chart" and source line under every chart |
| CR-8 | Same empty/error messages for the same situation |
| CR-9 | V1.0 offers a **light and a dark theme** [APPROVED 22 Dec 2026]. Each theme uses only its own validated tokens (§3.4 light, §3.7 dark); changing theme keeps every selection |

---

## 20. Accessibility considerations

| # | Requirement | Target |
|---|---|---|
| AC-1 | Contrast rules of §4 | WCAG 2.2 AA (NFR-06) |
| AC-2 | Every chart has a text summary and a data-table view | Screen readers; also helps everyone |
| AC-3 | Keyboard navigation through navigation, filters and downloads, with visible focus | WCAG 2.1.1, 2.4.7 |
| AC-4 | Page language declared (`fr`, `en`, `ar`) and direction (`rtl` for Arabic) | Screen-reader pronunciation |
| AC-5 | No information by colour alone | CA-4 |
| AC-6 | No animation or auto-moving content | Comfort, reduced motion |
| AC-7 | Text resizable to 200% without loss of content | WCAG 1.4.4 |
| AC-8 | Link and button labels meaningful out of context ("Download Cameroon data", not "Click here") | WCAG 2.4.4 |
| AC-9 | Downloads include a plain-text metadata file (readable by assistive technologies) | FR-DL-03 |

**Honest limit.** Streamlit's built-in widgets and Plotly charts control part of the accessibility behaviour. DIA aims for AA, documents known gaps, and compensates with text summaries and data tables.

---

## 21. Summary of decisions

| ID | Decision | Status | Section |
|---|---|---|---|
| U-1 | Additional shades `teal-dark`, `teal-chart`, `amber-dark`, `amber-tint`, extending (not replacing) the approved palette | [APPROVED] as extensions | §3.3 |
| U-1b | Semantic tokens with the values of §3.4 (approved colours kept for background, surface, text) | [APPROVED] | §3.4 |
| U-2 | Women = teal, men = amber, everywhere; plus labels and marker shapes (colour never alone) | [APPROVED] with clarification | §13.3 |
| U-2b | Five-colour country palette for overlaid comparisons; small multiples by default | [APPROVED] | §13.1, §13.3 |
| U-3 | No traffic-light colours for health values | [APPROVED] | §1.4 |
| U-4 | Overload limits (4 KPIs, 1+2 charts, 4 filters, 3 sentences) | [APPROVED] | §2.1 |
| U-5 | Dot plots with intervals for country comparisons | [APPROVED] | §13.1 |
| U-6 | Zero baseline for bar charts; adapted, labelled range for dot plots and lines; never exaggerating | [APPROVED] with clarification | §13.2 |
| U-7 | Six teal classes; documented fixed thresholds (procedure); same across years; distinct neutral for missing data | [APPROVED] with conditions | §14.1, §14.2 |
| U-8 | Top navigation with compact responsive layout | [APPROVED] with clarification | §10.2 |
| U-9 | Type scale and 4 px spacing system | [APPROVED] | §5.3, §7 |
| U-10 | Accessible companion list with the same essential information as the map; list first on mobile | [APPROVED] with clarification | §14.1, §17 |
| U-11 | Light and dark themes in V1.0 (replaces "light theme only", v1.2) | [APPROVED] 22 Dec 2026 | §3.7, §14.2, CR-9 |
| U-12 | Chronological left-to-right time axes in Arabic, to be tested | [APPROVED] with clarification | RTL-5 |

## 22. References

- W3C, Web Content Accessibility Guidelines (WCAG) 2.2: https://www.w3.org/TR/WCAG22/
- Machado, Oliveira & Fernandes (2009), physiologically-based model for simulation of colour vision deficiency (used for the CVD checks).
- METHODOLOGY.md v1.0 (wording rules, uncertainty display), PROJECT_REQUIREMENTS.md v1.0.

---

*End of UX_UI_GUIDELINES.md v1.3 — v1.0 validated 18 Dec 2026; v1.1 minor update from TECHNICAL_ARCHITECTURE.md; v1.2 dark theme and v1.3 map classes, 22 Dec 2026.*
