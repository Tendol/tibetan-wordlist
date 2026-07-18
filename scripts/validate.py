#!/usr/bin/env python3
"""
Validate Tibetan wordlist JSON structure and content.
"""

import json
import sys
from pathlib import Path

REQUIRED_FIELDS = ['tibetan', 'english', 'definition_tibetan', 'definition_english', 'examples', 'frequency_tier', 'syllables']
VALID_TIERS = [1, 2, 3]

def validate_word(word, index):
    """Validate a single word entry."""
    errors = []

    # Check required fields
    for field in REQUIRED_FIELDS:
        if field not in word:
            errors.append(f"Word {index}: missing '{field}'")

    # Validate field types
    if 'tibetan' in word and not isinstance(word['tibetan'], str):
        errors.append(f"Word {index}: 'tibetan' must be string")

    if 'english' in word and not isinstance(word['english'], str):
        errors.append(f"Word {index}: 'english' must be string")

    if 'examples' in word and not isinstance(word['examples'], list):
        errors.append(f"Word {index}: 'examples' must be array")

    if 'syllables' in word and not isinstance(word['syllables'], list):
        errors.append(f"Word {index}: 'syllables' must be array")

    if 'frequency_tier' in word and word['frequency_tier'] not in VALID_TIERS:
        errors.append(f"Word {index}: 'frequency_tier' must be 1, 2, or 3")

    # Validate content
    if 'tibetan' in word and len(word['tibetan']) == 0:
        errors.append(f"Word {index}: 'tibetan' cannot be empty")

    if 'english' in word and len(word['english']) == 0:
        errors.append(f"Word {index}: 'english' cannot be empty")

    if 'examples' in word and len(word['examples']) == 0:
        errors.append(f"Word {index}: 'examples' cannot be empty")

    return errors

def main():
    wordlist_path = Path(__file__).parent.parent / 'data' / 'words.json'

    if not wordlist_path.exists():
        print(f"Error: {wordlist_path} not found")
        sys.exit(1)

    try:
        with open(wordlist_path, 'r', encoding='utf-8') as f:
            words = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON: {e}")
        sys.exit(1)

    if not isinstance(words, list):
        print("Error: wordlist must be a JSON array")
        sys.exit(1)

    all_errors = []
    for i, word in enumerate(words):
        errors = validate_word(word, i)
        all_errors.extend(errors)

    if all_errors:
        print("Validation errors found:")
        for error in all_errors:
            print(f"  ✗ {error}")
        sys.exit(1)
    else:
        print(f"✓ Validation passed! {len(words)} words are valid.")
        sys.exit(0)

if __name__ == '__main__':
    main()
