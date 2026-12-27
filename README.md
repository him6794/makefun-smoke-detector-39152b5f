# Smoke detector restaurant review

A one-line review of a restaurant, written in the voice of the kitchen
smoke detector that watched the whole service.

## What the program does

Running `main.py` writes exactly one line to `/output/entry.txt`
(overridable with `MAKEFUN_OUTPUT_DIR`). The line is a single-star
review: the food was carbon and ash, the chef asked whether the
detector minded, and the detector — being the smoke detector — minded.

## Constraints honoured

- UTF-8 text, one line only, no extra files in the output.
- Well under the competition's 180-character gate.
- No network access and no randomness: the output is deterministic.
- The entry text lives in `main.py` as two string constants joined at
  import time, so the emitted line is byte-for-byte stable.

## Running it locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

The program needs only the Python 3 standard library.
