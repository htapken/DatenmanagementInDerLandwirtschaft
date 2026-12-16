---
title: "Tutorial: yield models with scikit-learn"
---
**Principle from the slides:** the quality of a model stands and falls with the validation. You always compare against a simple baseline and check every feature for data leaks (L12). **Library:** `scikit-learn`.

## Install

```bash
pip install scikit-learn pandas numpy
```

## Random forest with grouped cross-validation

`GroupKFold` keeps all rows of a field together, so they are never in training and test at the same time.

{{CODE:vl12_random_forest.py}}

## A pipeline you can repeat

{{CODE:vl13_pipeline.py}}

## Typical pitfalls

- Random cross-validation with dependent data: score too optimistic.
- A feature that is only known after the harvest: data leak.
- No comparison with the mean or the previous year: you do not know whether the model adds anything.

**Next:** [Slides L12](../folien/vl12.html) · [Slides L13](../folien/vl13.html) · [Learning path, exercise 10](../lernpfade/pfad-10.html)
