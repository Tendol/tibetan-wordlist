# Contributing to Tibetan Wordlist

Thank you for interest in improving this resource! Here's how you can help.

## Adding Words

1. **Edit `data/words.json`** — add your word with required fields:
   - `tibetan`: Tibetan Unicode text
   - `english`: Brief English translation
   - `definition`: Detailed explanation
   - `examples`: Array of 1-3 example sentences
   - `frequency_tier`: 1 (common), 2 (medium), 3 (rare)
   - `syllables`: Pre-segmented array (use Botok or Pybo)

2. **Validate your changes**:
   ```bash
   python scripts/validate.py
   ```

3. **Submit a pull request** with:
   - Description of words added
   - Source/reference if applicable
   - Any relevant context

## Improving Existing Words

- Better definitions
- Additional examples
- Corrected syllable segmentation
- Missing frequency tiers

## Word Segmentation

Use [Botok](https://github.com/Esukhia/botok) or [Pybo](https://github.com/tibLab/pybo) for syllable splitting:

```python
from botok import Tokenizer
tok = Tokenizer()
tokens = tok.tokenize('བོད་པ')
syllables = [t.text for t in tokens]
```

## Guidelines

- **Accuracy first** — verify words are correctly segmented and spelled
- **One commit per contribution** — makes review easier
- **Descriptive commit messages** — "Add 10 food-related words" not "update"
- **Attribution** — credit sources in PR description if applicable

## Standards

- Keep definitions concise (< 100 chars)
- Use proper Tibetan Unicode (no Latin transliteration)
- Examples should be natural sentences
- Frequency tier based on common usage

## Questions?

Open an issue or contact maintainers. We're here to help!
