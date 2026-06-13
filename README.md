# Zigzag Rolling

A repository dedicated to high-quality visual assets and design tokens. This project serves as a foundation for a consistent visual identity across our ecosystem.

<img src="zigzag_rolling.jpg" alt="A high-resolution photograph of a zigzag rolling pattern with a warm, textured aesthetic" width="612" height="816" loading="lazy">

## Technical Specifications

- **Resolution:** 2448 x 3264 pixels (3:4 Aspect Ratio)
- **Format:** JPEG
- **Device:** Xiaomi 220733SFG
- **Software:** MediaTek Camera Application

## Design Tokens

These primary colors are extracted from the main asset and should be used to maintain visual consistency.

### Palette

| Color | Hex | Variable | Preview |
|-------|-----|----------|---------|
| Mustard Yellow | `#D4B558` | `--zigzag-mustard` | ![#D4B558](https://img.shields.io/badge/-#D4B558-D4B558?style=flat-square) |
| Soft Grey | `#C4B7A6` | `--zigzag-grey` | ![#C4B7A6](https://img.shields.io/badge/-#C4B7A6-C4B7A6?style=flat-square) |
| Warm White | `#E0CFB4` | `--zigzag-white` | ![#E0CFB4](https://img.shields.io/badge/-#E0CFB4-E0CFB4?style=flat-square) |

```css
:root {
  --zigzag-mustard: #D4B558;
  --zigzag-grey: #C4B7A6;
  --zigzag-white: #E0CFB4;
}
```

## Accessibility

Our palette is designed with readability in mind. All primary colors achieve a WCAG AAA contrast ratio when paired with black text (#000000):

- **Mustard Yellow:** 10.5:1
- **Soft Grey:** 10.6:1
- **Warm White:** 13.7:1
