## 2026-05-30 - Repository Entry Point UX
**Learning:** In asset-only repositories, the absence of a README.md and the use of non-ASCII/non-descriptive filenames are high-impact UX barriers. They create an "empty state" feeling that increases cognitive load for new contributors and users.
**Action:** Always establish a descriptive README.md that surfaces technical metadata and design tokens, and ensure all primary assets have descriptive, accessible filenames to provide immediate context and utility upon entry.

## 2026-05-31 - Optimizing for Perceived Performance and Stability
**Learning:** In documentation-heavy or asset-centric repositories, large images without explicit dimensions cause significant Cumulative Layout Shift (CLS), which disrupts the user's reading flow as the page reflows during image loading.
**Action:** Use HTML <img> tags with explicit width and height attributes and loading="lazy" to reserve space in the layout and improve the perceived stability and performance of the repository overview.

## 2026-06-02 - Visualizing Design Tokens for Immediate Recognition
**Learning:** While hex codes provide precision, they require cognitive effort to visualize. Adding immediate visual color swatches or badges to design token documentation reduces the mental translation step for developers and designers, making the palette immediately recognizable.
**Action:** Use visual indicators (like Shields.io badges or inline color swatches) alongside hex codes in README documentation to surface the visual identity of the project at a glance.
