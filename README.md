# Zigzag Rolling 🎨

A curated visual asset featuring a high-resolution, textured zigzag pattern. This repository focuses on providing high-quality design assets with complete technical metadata and accessibility-first documentation.

## Primary Asset

<img src="zigzag_rolling.jpg" width="612" height="816" alt="A vertical shot of a zigzag-patterned rolling surface with warm mustard and grey tones." loading="lazy" />

## Design Tokens

These tokens are extracted directly from the primary asset to ensure visual consistency across implementations.

### Color Palette

| Color | Hex | Badge | Contrast (w/ #000) |
| :--- | :--- | :--- | :--- |
| **Mustard Yellow** | `#D4B558` | ![#D4B558](https://img.shields.io/badge/-D4B558?style=flat-square&color=D4B558) | 10.5:1 (AAA) |
| **Soft Grey** | `#C4B7A6` | ![#C4B7A6](https://img.shields.io/badge/-C4B7A6?style=flat-square&color=C4B7A6) | 10.6:1 (AAA) |
| **Warm White** | `#E0CFB4` | ![#E0CFB4](https://img.shields.io/badge/-E0CFB4?style=flat-square&color=E0CFB4) | 13.7:1 (AAA) |

### CSS Variables

```css
:root {
  --zigzag-mustard: #D4B558;
  --zigzag-grey: #C4B7A6;
  --zigzag-white: #E0CFB4;
}
```

## Technical Specifications

| Property | Value |
| :--- | :--- |
| **Dimensions** | 2448 x 3264 pixels |
| **Aspect Ratio** | 3:4 |
| **File Format** | JPEG |
| **File Size** | ~2.4 MB |
| **Equipment** | Xiaomi 220733SFG |
| **Software** | MediaTek Camera Application |

## Accessibility

- **Alt-Text:** The primary image includes descriptive alt-text for screen readers.
- **CLS Optimization:** Explicit `width` and `height` attributes are set on the `<img>` tag to prevent Cumulative Layout Shift.
- **Contrast:** All palette colors exceed WCAG AAA standards (7:1) when paired with black text.
