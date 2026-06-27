# Demo Guide

## What This Demonstrates

Threat Model STRIDE CLI demonstrates turning architecture notes into structured STRIDE review questions.

## Five-Minute Demo

```bash
python -m pip install -e .
python -m unittest discover -s tests
python -m threat_model_stride examples/architecture.json
```

## Recruiter Talking Points

- Shows secure design review and trust-boundary reasoning.
- Maps every data flow to six STRIDE categories.
- Creates a register that can seed design review, issues, or classroom discussion.

## Interview Narrative

This project is intentionally small and safe. It shows that I can define a defensive security workflow, write explainable Python, include tests, document the usage path, and keep the project scoped to synthetic local data.
