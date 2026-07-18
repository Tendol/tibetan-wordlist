# Tibetan Wordlist

A curated, open-source collection of Tibetan words with English translations, definitions, and examples. Built for educational games, NLP projects, and language tools.

## Features

- **Pre-segmented syllables** — words split into Tibetan syllables for game validation
- **Multiple formats** — JSON, CSV, SQL for easy integration
- **Frequency tiers** — common, medium, and rare words for difficulty scaling
- **English examples** — usage examples for each word
- **Open source** — CC0 license, free for any use

## Quick Start

```python
import json

with open('data/words.json') as f:
    words = json.load(f)

# Find all 4-letter words
four_letter = [w for w in words if len(w['syllables']) == 4]
print(f"Found {len(four_letter)} four-letter words")
```

## Data Format

```json
{
  "tibetan": "བོད་པ",
  "english": "Tibetan person",
  "definition": "A person from Tibet",
  "examples": ["ཁོང་ནི་བོད་པ་ཞིག་རེད།"],
  "frequency_tier": 1,
  "syllables": ["བོ", "ད", "་", "པ"]
}
```

### Fields

| Field | Type | Description |
|-------|------|-------------|
| `tibetan` | string | Tibetan word in Unicode |
| `english` | string | Brief English translation |
| `definition` | string | Detailed English definition |
| `examples` | array | Example sentences in Tibetan |
| `frequency_tier` | int | 1=common, 2=medium, 3=rare |
| `syllables` | array | Pre-segmented syllables |

## Stats

- **Total words**: [TO BE UPDATED]
- **Frequency distribution**: Common (%), Medium (%), Rare (%)
- **Last updated**: [DATE]

## License

This wordlist is released under the **CC0 1.0 Universal** license (public domain). You are free to use, modify, and distribute it for any purpose without attribution.

See [LICENSE](LICENSE) for details.

## Contributing

We welcome contributions! To add or improve words:

1. Fork the repository
2. Add/edit words in `data/words.json`
3. Run `scripts/validate.py` to check formatting
4. Submit a pull request

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

## Use Cases

- **Word games** — Wordle, crosswords, spelling bees
- **Language learning** — Tibetan education apps
- **NLP research** — Corpus building, word embeddings
- **Spell checkers** — Tibetan text validation
- **Translation tools** — Word reference databases

## Related Projects

- [Tsemo](https://github.com/yourusername/tsemo) — Tibetan word games using this wordlist
- Botok — Tibetan word segmentation
- Pybo — Tibetan text processing

## Questions?

Open an issue on GitHub or contact the maintainers.
