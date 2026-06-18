## 2026-06-16 - Non-ASCII Filenames as Technical Debt
**Learning:** In initial repository states, assets with non-ASCII or non-descriptive filenames (e.g., Arabic-Indic numerals) present a significant barrier to both accessibility and technical tool compatibility. Renaming these is a prerequisite for robust "Developer UX".
**Action:** Always audit filenames in asset-centric repositories first and rename to descriptive, ASCII-based formats to ensure they are screen-reader friendly and accessible to CLI tools.

## 2026-06-16 - Surfacing Metadata for Asset UX
**Learning:** For repositories centered on a single high-quality asset, "User Experience" extends to providing technical metadata (resolution, equipment) and design tokens (hex codes, contrast ratios) directly in the documentation. This reduces cognitive load for developers and designers who intend to use the asset.
**Action:** Document technical specifications and derived design tokens (CSS variables) in the README of asset-only repositories to bridge the gap between "file" and "component".
