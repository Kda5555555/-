## 2026-06-21 - Non-descriptive and non-ASCII filenames as a barrier to accessibility

**Learning:** In repositories centered on visual assets, the initial state often includes files with non-descriptive and non-ASCII names (e.g., using Arabic-Indic numerals). This is a high-impact UX barrier as it prevents screen readers from providing context and makes terminal-based development/tooling (like `read_media_file`) prone to failure.

**Action:** Always rename primary assets to descriptive, ASCII-based filenames as the first step. Follow this by creating a README.md that surfaces technical metadata (resolution, hex codes) and provides accessible image embedding (alt-text, CLS optimization) to bridge the gap between a raw file and a developer-ready asset.
