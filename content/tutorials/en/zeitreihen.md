---
title: "Tutorial: cleaning and smoothing time series (pandas, SciPy)"
---
**Principle from the slides:** the time series is the information, not the single scene. Gaps and outliers must be detected, treated and documented (L9). **Libraries:** `pandas` for time series, `scipy.signal` for filters.

## Install

```bash
pip install pandas scipy
```

## Remove outliers, interpolate, smooth

{{CODE:vl09_zeitreihe_glaetten.py}}

## Check rules as code (pandera)

{{CODE:vl10_pandera_regeln.py}}

## Typical pitfalls

- Filling gaps with zero: means are distorted.
- Not marking interpolated values: they pretend to be measurements.
- Not documenting method and parameters: the result cannot be repeated.

**Next:** [Slides L9](../folien/vl09.html) · [Slides L10](../folien/vl10.html) · [Learning path, exercise 8](../lernpfade/pfad-08.html)
