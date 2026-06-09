# Zigzag Rolling

A collection of visual assets featuring zigzag patterns and rolling textures.

<img src="zigzag_rolling.jpg" alt="A high-angle shot of a metallic surface with a distinct zigzag rolling pattern, featuring industrial textures in mustard yellow, soft grey, and warm white tones." width="612" height="816" loading="lazy" />

## Technical Specifications

- **Filename:** `zigzag_rolling.jpg`
- **Resolution:** 2448 x 3264 pixels (3:4 Aspect Ratio)
- **File Size:** ~2.4 MB
- **Format:** JPEG (Exif standard)
- **Equipment:** Xiaomi 220733SFG
- **Software:** MediaTek Camera Application

## Design Tokens

These colors are extracted from the primary asset to ensure visual consistency across implementations.

| Color | Hex | Badge | Contrast (w/ Black) |
| :--- | :--- | :--- | :--- |
| **Mustard Yellow** | `#D4B558` | ![#D4B558](https://img.shields.io/badge/color-%23D4B558?style=flat-square&label=) | 10.5:1 (AAA) |
| **Soft Grey** | `#C4B7A6` | ![#C4B7A6](https://img.shields.io/badge/color-%23C4B7A6?style=flat-square&label=) | 10.6:1 (AAA) |
| **Warm White** | `#E0CFB4` | ![#E0CFB4](https://img.shields.io/badge/color-%23E0CFB4?style=flat-square&label=) | 13.7:1 (AAA) |

### CSS Variables

```css
:root {
  --zigzag-mustard: #D4B558;
  --zigzag-grey: #C4B7A6;
  --zigzag-white: #E0CFB4;
}
```

## Accessibility

- **Alt Text:** Descriptive alt text is provided for the primary image.
- **Contrast:** All primary palette colors exceed WCAG AAA contrast ratios (7:1) when paired with black text.
- **Layout:** Image dimensions are explicitly set to prevent Cumulative Layout Shift (CLS).
