# `csnpi-open-spec`

Public open specification and **synthetic** reference benchmark for **Calibrated Signal-Native Physical Instruments (`CSNPI-Open`)**, developed by **Ticalasi LLC** (`https://ticalasi.com/`).

## Purpose & Scope

This repository supports reproducible open-science discussions around:
1. Continuous physical time-series sensing with strict latency and memory budgets.
2. Finite-sample **split-conformal calibration** for prediction intervals under distribution shift.
3. Explicit abstention signals when observed residuals deviate from calibration priors.

**Privacy / IP Notice:** This repository contains **only** synthetic signal generators, pure-stdlib reference code, and unit tests. It intentionally excludes proprietary model weights, private training pipelines, and internal deployment configurations.

## Quick Start

```bash
python3 csnpi_conformal_demo.py
python3 -m unittest discover -s tests -v
```

## License

Apache License 2.0 — Copyright 2026 Ticalasi LLC.
