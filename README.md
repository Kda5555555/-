# Zigzag Rolling

This repository contains visual assets and design specifications for the "Zigzag Rolling" project.

## Primary Asset

![Zigzag Rolling](zigzag_rolling.jpg)
*Figure 1: High-resolution capture of the Zigzag Rolling aesthetic.*

### Technical Specifications
- **File Name:** `zigzag_rolling.jpg`
- **Resolution:** 2448 x 3264 pixels
- **Aspect Ratio:** 3:4
- **Format:** JPEG
- **File Size:** 2.3 MB
- **Equipment:** Xiaomi 220733SFG

## Design Tokens

The following color palette is derived from the primary asset. You can use these CSS variables in your project to maintain visual consistency.

```css
:root {
  --color-mustard-yellow: #D4B558;
  --color-soft-grey: #C4B7A6;
  --color-warm-white: #E0CFB4;
}
```

| Name | Hex Code | Preview | Contrast (Black) | Accessibility |
| :--- | :--- | :--- | :--- | :--- |
| **Mustard Yellow** | `#D4B558` | ![](https://via.placeholder.com/15/D4B558/000000?text=+) | 10.5:1 | **Pass AAA** |
| **Soft Grey** | `#C4B7A6` | ![](https://via.placeholder.com/15/C4B7A6/000000?text=+) | 10.6:1 | **Pass AAA** |
| **Warm White** | `#E0CFB4` | ![](https://via.placeholder.com/15/E0CFB4/000000?text=+) | 13.7:1 | **Pass AAA** |

## Accessibility & Usage

To ensure the interface remains accessible to all users, please adhere to the following guidelines when using the project palette:

- **Text Contrast:** The core colors are light-toned. To achieve **WCAG AAA** contrast ratios (7:1 or higher), always use dark text (e.g., `#000000`) when overlaying text on these background colors.
- **Alt Text:** Always provide descriptive alternative text for visual assets, as demonstrated in this document.
