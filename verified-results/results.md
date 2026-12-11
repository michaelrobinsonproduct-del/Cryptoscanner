# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T13:45:59.757373+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48794194239
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 99a94470fdc8d21a6e0fff8ded6e71cbd64942ce (atomic ledger/results publication)
**Ledger generation:** 3798 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.025141 | 87.232 | 71.487 | +8.32% | +1.39% | 1.88x | 8.7 | 2026-12-11T13:45:51.171811+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.110099 | 83.144 | 73.262 | +9.76% | +0.30% | 1.84x | 21.6 | 2026-12-11T13:45:51.171811+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | LTC/USD | 37.24 | 75.946 | 75.821 | +3.36% | +0.24% | 0.89x | 5.4 | 2026-12-11T13:45:51.171811+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 4 | GRASS/USD | 0.325 | 74.548 | 79.171 | +6.94% | -0.28% | 0.68x | 12.3 | 2026-12-11T13:45:51.171811+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | GBP/USD | 1.29453 | 71.758 | 57.036 | +0.32% | -0.06% | 3.12x | 0.4 | 2026-12-11T13:45:51.171811+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09702 | 68.540 | 54.722 | +0.48% | -0.24% | 7.69x | 7.2 | 2026-12-11T13:45:51.171811+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TRUST/USD | 0.07973 | 62.686 | 74.933 | +6.55% | -0.60% | 0.07x | 17.6 | 2026-12-11T13:45:51.171811+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | PAXG/USD | 3695.98 | 59.154 | 45.002 | +1.30% | -0.17% | 3.08x | 2.5 | 2026-12-11T13:45:51.171811+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XLM/USD | 0.118864 | 56.170 | 57.800 | +1.34% | -0.28% | 0.98x | 3.5 | 2026-12-11T13:45:51.171811+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | AUD/USD | 0.6527 | 54.211 | 39.586 | +0.57% | -0.07% | 4.72x | 2.3 | 2026-12-11T13:45:51.171811+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 11 | BNB/USD | 442.14 | 54.080 | 39.848 | +0.41% | +0.04% | 2.40x | 2.3 | 2026-12-11T13:45:51.171811+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ENA/USD | 0.0963 | 51.482 | 61.023 | +3.66% | -0.10% | 0.10x | 10.4 | 2026-12-11T13:45:51.171811+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 79.171 | 0.325 | -0.28% | 0.68x |
| 2 | LTC/USD | 75.821 | 37.24 | +0.24% | 0.89x |
| 3 | TRUST/USD | 74.933 | 0.07973 | -0.60% | 0.07x |
| 4 | CAP/USD | 73.262 | 0.110099 | +0.30% | 1.84x |
| 5 | SENT/USD | 71.487 | 0.025141 | +1.39% | 1.88x |
| 6 | ENA/USD | 61.023 | 0.0963 | -0.10% | 0.10x |
| 7 | XLM/USD | 57.800 | 0.118864 | -0.28% | 0.98x |
| 8 | GBP/USD | 57.036 | 1.29453 | -0.06% | 3.12x |
| 9 | ALGO/USD | 54.722 | 0.09702 | -0.24% | 7.69x |
| 10 | PAXG/USD | 45.002 | 3695.98 | -0.17% | 3.08x |
| 11 | BNB/USD | 39.848 | 442.14 | +0.04% | 2.40x |
| 12 | AUD/USD | 39.586 | 0.6527 | -0.07% | 4.72x |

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

- Persisted scans: 3798; predictions: 35827; observations: 2298953.
- Matured sampled outcomes across 1/6/24/48h: 102453; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 703 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48794194239 · **Generation:** 3798 · **Legacy run:** 48794194239
**Main quote time:** 2026-12-11T13:45:59.757373+00:00 · **Legacy report time:** 2026-12-11T13:46:52.890120+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.025141 | 87.23 | +1.39% | 1.88x | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.110099 | 83.14 | +0.30% | 1.84x | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 3 | LTC/USD | 37.24 | 75.95 | +0.24% | 0.89x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 4 | GRASS/USD | 0.325 | 74.55 | -0.28% | 0.68x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 5 | GBP/USD | 1.29453 | 71.76 | -0.06% | 3.12x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | ALGO/USD | 0.09702 | 68.54 | -0.24% | 7.69x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 7 | TRUST/USD | 0.07973 | 62.69 | -0.60% | 0.07x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | PAXG/USD | 3695.98 | 59.15 | -0.17% | 3.08x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | XLM/USD | 0.118864 | 56.17 | -0.28% | 0.98x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 10 | AUD/USD | 0.6527 | 54.21 | -0.07% | 4.72x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 11 | BNB/USD | 442.14 | 54.08 | +0.04% | 2.40x | STRONG 72/100 | HIGH 55/100 | Watch |
| 12 | ENA/USD | 0.0963 | 51.48 | -0.10% | 0.10x | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.110075 | 82.47 | +0.30% | 1.84x | 8048 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.025202 | 78.20 | +1.39% | 1.88x | 4187 | STRONG 94/100 | HIGH 67/100 | Consider small entry |
| 3 | AKE/USD | 0.00060577 | 77.87 | +0.93% | 1.98x | 4379 | MODERATE 69/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** SENT/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
