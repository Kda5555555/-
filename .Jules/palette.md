## 2026-06-11 - Asset-Centric Repository Entry Point
**Learning:** In repositories where the primary content consists of visual assets rather than code, the absence of a README.md and the use of non-descriptive filenames (especially those with non-ASCII characters) create significant UX friction for both developers and accessibility tools. Surfacing technical metadata and design tokens directly in the entry point provides immediate value.
**Action:** Always rename non-descriptive assets to ASCII-safe, descriptive names and document their technical properties (resolution, palette) in the README to improve discoverability and usability.

## 2026-06-12 - Performance Optimization for Hero Assets
**Learning:** In repositories where a single image is the primary focus (hero element), using `loading="lazy"` on that image in the README.md can negatively impact Largest Contentful Paint (LCP) and the perceived user experience.
**Action:** Use `fetchpriority="high"` and remove `loading="lazy"` for primary hero assets in documentation to ensure they are prioritized by the browser and rendered as quickly as possible.
