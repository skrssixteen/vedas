# The Four Vedas (Chaturveda) — All 20,335 Mantras & 32-Language Crux

A complete interactive web reader, structured JSON dataset, and Python 3 CLI covering all **Four Vedas** (**20,335 mantras**) in **accented Sanskrit (Devanagari) + IAST**, with built-in **English & Hindi translations** for Rigveda and Atharvaveda, instant native transliteration across **9 Indian scripts**, a curated **Crux of the Four Vedas** in all **22 Constitutional Indian Languages + 10 Major World Languages (32 languages total)**, and one-click live mantra translation.

## Included Vedic Samhitas (20,335 Mantras)

| Veda | Recension | Structure | Mantras | Built-in Translations |
| --- | --- | --- | ---: | --- |
| **Rigveda** (ऋग्वेदः) | Shakala | 10 Mandalas · 1,028 Suktas | 10,552 | Sanskrit + IAST + English + Hindi |
| **Yajurveda** (शुक्ल यजुर्वेदः) | Madhyandina Vajasaneyi | 40 Adhyayas | 1,975 | Sanskrit + IAST (+ Live 32-Lang) |
| **Samaveda** (सामवेदः) | Kauthuma | Purvarchika & Uttararchika | 1,875 | Sanskrit (Sama accents) + IAST (+ Live 32-Lang) |
| **Atharvaveda** (अथर्ववेदः) | Shaunaka | 20 Kandas · 731 Suktas | 5,933 | Sanskrit + IAST + English + Hindi |

## 32 Supported Languages (22 Indian + 10 World)

- **22 Scheduled Indian Languages**: Sanskrit, Hindi, Bengali, Marathi, Telugu, Tamil, Gujarati, Urdu, Kannada, Odia, Malayalam, Punjabi, Assamese, Maithili, Kashmiri, Konkani, Manipuri, Nepali, Bodo, Dogri, Santhali, Sindhi.
- **10 Major World Languages**: English, Spanish, French, German, Mandarin Chinese, Japanese, Arabic, Russian, Portuguese, Korean.
- **9 Native Indian Scripts (Instant Offline Transliteration)**: Devanagari (with optional Vedic svara accents), Bengali/Assamese, Gujarati, Gurmukhi (Punjabi), Odia, Tamil, Telugu, Kannada, and Malayalam.

## Quick Start

### 1. Live Web Reader (GitHub Pages)
Enable GitHub Pages on `main` / `/ (root)` to host `index.html` directly (lazy-loads each Veda's JSON on demand). For local preview:
```bash
python3 -m http.server 8000
```

### 2. Python 3 CLI
```bash
python3 scripts/veda_cli.py read rigveda 3.62.10 --script tamil
python3 scripts/veda_cli.py read atharvaveda 12.1.12
python3 scripts/veda_cli.py search "सत्य" --veda rigveda
python3 scripts/veda_cli.py random
python3 scripts/veda_cli.py crux --lang hi
```

## Source Attribution & License

All four Vedic Samhita datasets are sourced from the [Vedic Scriptures](https://github.com/vedicscriptures) open-source repositories (`rigveda`, `yajurveda`, `samaveda`, `atharvaveda`) under the **GNU General Public License v3.0**. This repository is released under **GNU GPL v3.0**.
