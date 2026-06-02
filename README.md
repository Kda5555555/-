# Zigzag Rolling

<img src="zigzag_rolling.jpg" alt="A top-down view of textured paper or fabric with a zigzag pattern, featuring a warm color palette of mustard yellow, soft grey, and warm white." width="2448" height="3264" loading="lazy">

## 🎯 Overview

This repository hosts the primary visual asset and design specifications for the **Zigzag Rolling** project.

## 🛠 Technical Specifications

| Property | Value |
|---:|:---|
| **Resolution** | 2448 x 3264 pixels |
| **Aspect Ratio** | 3:4 |
| **Format** | JPEG |
| **Equipment** | Xiaomi 220733SFG |
| **Software** | MediaTek Camera Application |

## 🎨 Design Tokens

### Color Palette

These colors are extracted from the primary asset and represent the project's foundational palette.

| Color | Visual | Hex Code |
|:--- |:--- |:--- |
| **Mustard Yellow** | ![#D4B558](https://img.shields.io/badge/-#D4B558-D4B558?style=flat-square) | `#D4B558` |
| **Soft Grey** | ![#C4B7A6](https://img.shields.io/badge/-#C4B7A6-C4B7A6?style=flat-square) | `#C4B7A6` |
| **Warm White** | ![#E0CFB4](https://img.shields.io/badge/-#E0CFB4-E0CFB4?style=flat-square) | `#E0CFB4` |

### ♿ Accessibility Guide

To ensure high readability and compliance with WCAG 2.1 AAA standards, use dark text (`#000000`) when pairing with this palette.

| Color | Hex Code | Contrast Ratio (with #000000) | WCAG Status |
|:---|:---:|:---:|:---:|
| Mustard Yellow | `#D4B558` | 10.5:1 | ✅ AAA |
| Soft Grey | `#C4B7A6` | 10.6:1 | ✅ AAA |
| Warm White | `#E0CFB4` | 13.7:1 | ✅ AAA |

## 🚀 Quick Start: CSS Variables

For a quick implementation, copy these variables into your project's root CSS file:

```css
:root {
  --zigzag-mustard: #D4B558;
  --zigzag-grey: #C4B7A6;
  --zigzag-white: #E0CFB4;
  --zigzag-text: #000000; /* WCAG AAA compliant */
}
```
