# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T07:10:02.025106+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47492170485
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** df233a88e45e8e32365f31171582f1267042de2c (atomic ledger/results publication)
**Ledger generation:** 3096 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.06952 | 87.450 | 86.042 | +7.70% | +0.39% | 0.94x | 2.9 | 2026-12-05T07:09:55.959830+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 2 | UNI/USD | 3.8217 | 84.293 | 71.246 | +2.77% | -0.39% | 2.85x | 6.3 | 2026-12-05T07:09:55.959830+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XLM/USD | 0.106122 | 73.107 | 69.033 | +2.29% | -0.22% | 1.52x | 4.1 | 2026-12-05T07:09:55.959830+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 4 | BNB/USD | 440.39 | 73.078 | 70.355 | +2.49% | +0.06% | 1.24x | 4.1 | 2026-12-05T07:09:55.959830+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 5 | VVV/USD | 22.593 | 70.790 | 81.225 | +4.51% | -1.00% | 0.46x | 10.6 | 2026-12-05T07:09:55.959830+00:00 | Not calibrated | WEAK 35/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | OP/USD | 0.06412 | 69.954 | 58.496 | +3.69% | -0.34% | 2.32x | 6.2 | 2026-12-05T07:09:55.959830+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 7 | HBAR/USD | 0.04525 | 69.468 | 71.246 | +2.79% | +0.07% | 0.79x | 6.6 | 2026-12-05T07:09:55.959830+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TAO/USD | 147.0327 | 69.427 | 67.909 | +2.62% | +0.30% | 1.00x | 10.8 | 2026-12-05T07:09:55.959830+00:00 | Not calibrated | MODERATE 65/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TRUMP/USD | 0.7402 | 67.891 | 68.476 | +7.40% | -0.37% | 1.12x | 31.1 | 2026-12-05T07:09:55.959830+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | PUMP/USD | 0.002297 | 67.583 | 78.695 | +4.31% | -0.26% | 0.02x | 8.7 | 2026-12-05T07:09:55.959830+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ENA/USD | 0.089 | 66.993 | 76.680 | +4.71% | -0.67% | 0.37x | 22.5 | 2026-12-05T07:09:55.959830+00:00 | Not calibrated | WEAK 28/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | XRP/USD | 0.744 | 66.510 | 62.245 | +1.18% | +0.31% | 1.27x | 2.0 | 2026-12-05T07:09:55.959830+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 86.042 | 0.06952 | +0.39% | 0.94x |
| 2 | VVV/USD | 81.225 | 22.593 | -1.00% | 0.46x |
| 3 | PUMP/USD | 78.695 | 0.002297 | -0.26% | 0.02x |
| 4 | ENA/USD | 76.680 | 0.089 | -0.67% | 0.37x |
| 5 | UNI/USD | 71.246 | 3.8217 | -0.39% | 2.85x |
| 6 | HBAR/USD | 71.246 | 0.04525 | +0.07% | 0.79x |
| 7 | BNB/USD | 70.355 | 440.39 | +0.06% | 1.24x |
| 8 | XLM/USD | 69.033 | 0.106122 | -0.22% | 1.52x |
| 9 | TRUMP/USD | 68.476 | 0.7402 | -0.37% | 1.12x |
| 10 | TAO/USD | 67.909 | 147.0327 | +0.30% | 1.00x |
| 11 | XRP/USD | 62.245 | 0.744 | +0.31% | 1.27x |
| 12 | OP/USD | 58.496 | 0.06412 | -0.34% | 2.32x |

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

- Persisted scans: 3096; predictions: 28151; observations: 1877618.
- Matured sampled outcomes across 1/6/24/48h: 77712; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47492170485 · **Generation:** 3096 · **Legacy run:** 47492170485
**Main quote time:** 2026-12-05T07:10:02.025106+00:00 · **Legacy report time:** 2026-12-05T07:10:25.611074+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.06952 | 87.45 | +0.39% | 0.94x | STRONG 84/100 | HIGH 62/100 | Watch |
| 2 | UNI/USD | 3.8217 | 84.29 | -0.39% | 2.85x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | XLM/USD | 0.106122 | 73.11 | -0.22% | 1.52x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 4 | BNB/USD | 440.39 | 73.08 | +0.06% | 1.24x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 5 | VVV/USD | 22.593 | 70.79 | -1.00% | 0.46x | WEAK 35/100 | EXTREME 86/100 | Do nothing |
| 6 | OP/USD | 0.06412 | 69.95 | -0.34% | 2.32x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 7 | HBAR/USD | 0.04525 | 69.47 | +0.07% | 0.79x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 8 | TAO/USD | 147.0327 | 69.43 | +0.30% | 1.00x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 9 | TRUMP/USD ⭐ | 0.7402 | 67.89 | -0.37% | 1.12x | WEAK 44/100 | VERY_HIGH 80/100 | Watch |
| 10 | PUMP/USD | 0.002297 | 67.58 | -0.26% | 0.02x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 11 | ENA/USD | 0.089 | 66.99 | -0.67% | 0.37x | WEAK 28/100 | EXTREME 88/100 | Do nothing |
| 12 | XRP/USD | 0.744 | 66.51 | +0.31% | 1.27x | MODERATE 68/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.06937 | 82.95 | +1.39% | 1.33x | 9067 | STRONG 91/100 | HIGH 61/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.7405 | 75.97 | +0.16% | 1.02x | 6848 | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |
| 3 | DGAI/USD | 0.83254 | 74.27 | +0.12% | 1.01x | 41656 | MODERATE 47/100 | VERY_HIGH 84/100 | Watch |

**Same-run overlap:** CC/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
