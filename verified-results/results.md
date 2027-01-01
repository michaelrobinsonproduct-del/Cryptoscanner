# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T07:18:01.478024+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53104971168
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ffbf43b7e92eae7f47869870daeacff391da6a6e (atomic ledger/results publication)
**Ledger generation:** 6128 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00924 | 77.581 | 77.923 | +6.70% | +0.43% | 0.75x | 10.8 | 2027-01-01T07:17:53.831502+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04287 | 76.914 | 87.479 | +5.67% | -0.44% | 0.16x | 2.3 | 2027-01-01T07:17:53.831502+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | HYPE/USD | 70.36 | 72.664 | 58.090 | +0.54% | -0.09% | 5.11x | 1.4 | 2027-01-01T07:17:53.831502+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | STRK/USD | 0.07841 | 62.270 | 57.610 | +1.65% | -2.07% | 2.57x | 17.8 | 2027-01-01T07:17:53.831502+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | NEAR/USD | 2.5668 | 61.709 | 71.362 | +2.78% | -0.89% | 0.48x | 6.2 | 2027-01-01T07:17:53.831502+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | DRIFT/USD | 0.006625 | 61.156 | 67.963 | +10.77% | -0.02% | 0.33x | 16.6 | 2027-01-01T07:17:53.831502+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | WLD/USD | 0.2365 | 61.000 | 65.714 | +4.83% | +0.68% | 0.19x | 8.5 | 2027-01-01T07:17:53.831502+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | VVV/USD | 35.321 | 56.773 | 60.499 | +1.68% | -0.31% | 0.78x | 11.1 | 2027-01-01T07:17:53.831502+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | XLM/USD | 0.106498 | 55.395 | 55.746 | +0.26% | +0.03% | 0.95x | 2.2 | 2027-01-01T07:17:53.831502+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XRP/USD | 0.74129 | 55.351 | 57.185 | +0.34% | -0.14% | 0.89x | 0.4 | 2027-01-01T07:17:53.831502+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | SOL/USD | 60.12 | 55.006 | 58.739 | +0.65% | -0.07% | 0.66x | 1.7 | 2027-01-01T07:17:53.831502+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ZEC/USD | 1018.33 | 52.446 | 59.402 | +0.71% | +0.04% | 0.29x | 1.2 | 2027-01-01T07:17:53.831502+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 87.479 | 0.04287 | -0.44% | 0.16x |
| 2 | MON/USD | 77.923 | 0.00924 | +0.43% | 0.75x |
| 3 | NEAR/USD | 71.362 | 2.5668 | -0.89% | 0.48x |
| 4 | DRIFT/USD | 67.963 | 0.006625 | -0.02% | 0.33x |
| 5 | WLD/USD | 65.714 | 0.2365 | +0.68% | 0.19x |
| 6 | VVV/USD | 60.499 | 35.321 | -0.31% | 0.78x |
| 7 | ZEC/USD | 59.402 | 1018.33 | +0.04% | 0.29x |
| 8 | SOL/USD | 58.739 | 60.12 | -0.07% | 0.66x |
| 9 | HYPE/USD | 58.090 | 70.36 | -0.09% | 5.11x |
| 10 | STRK/USD | 57.610 | 0.07841 | -2.07% | 2.57x |
| 11 | XRP/USD | 57.185 | 0.74129 | -0.14% | 0.89x |
| 12 | XLM/USD | 55.746 | 0.106498 | +0.03% | 0.95x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 6128; predictions: 59427; observations: 3701010.
- Matured sampled outcomes across 1/6/24/48h: 184316; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1388 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53104971168 · **Generation:** 6128 · **Legacy run:** 53104971168
**Main quote time:** 2027-01-01T07:18:01.478024+00:00 · **Legacy report time:** 2027-01-01T07:18:51.277827+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00924 | 77.58 | +0.43% | 0.75x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 2 | NIGHT/USD | 0.04287 | 76.91 | -0.44% | 0.16x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 3 | HYPE/USD | 70.36 | 72.66 | -0.09% | 5.11x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | STRK/USD | 0.07841 | 62.27 | -2.07% | 2.57x | MODERATE 56/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | NEAR/USD | 2.5668 | 61.71 | -0.89% | 0.48x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | DRIFT/USD | 0.006625 | 61.16 | -0.02% | 0.33x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 7 | WLD/USD | 0.2365 | 61.00 | +0.68% | 0.19x | MODERATE 61/100 | VERY_HIGH 75/100 | Watch |
| 8 | VVV/USD | 35.321 | 56.77 | -0.31% | 0.78x | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | XLM/USD | 0.106498 | 55.39 | +0.03% | 0.95x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 10 | XRP/USD | 0.74129 | 55.35 | -0.14% | 0.89x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | SOL/USD | 60.12 | 55.01 | -0.07% | 0.66x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ZEC/USD | 1018.33 | 52.45 | +0.04% | 0.29x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ACU/USD | 0.1255 | 72.63 | +0.16% | 1.23x | 5695 | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
