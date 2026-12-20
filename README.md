# Resume Keyword Analyzer

Compares a plain-text resume with an explicit skills list and reports matched/missing keywords locally.

## Run

```sh
python analyzer.py sample_resume.txt skills.json
python -m unittest -v
```

## Architecture

Input → validation / processing → output

## Files

- `analyzer.py`
- `sample_resume.txt`
- `skills.json`
- `test_analyzer.py`

## Scope and limitations

Deterministic keyword matching, not an AI model or ATS predictor. Does not infer candidate ability or suitability; do not use to make hiring decisions. Sample resume is fictional.

## Status

Independent learning portfolio prototype. See test instructions above. No employer material or claimed hardware validation.

[Engineering validation report](https://github.com/sam08git/sam08git/blob/main/VALIDATION.md)
