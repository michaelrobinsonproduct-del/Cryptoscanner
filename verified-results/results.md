# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T04:15:10.316775+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47747251098
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 3f52249998a6af7ed9354370f20a11a60348a772 (atomic ledger/results publication)
**Ledger generation:** 3339 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 306.18 | 73.710 | 72.843 | +2.67% | +0.46% | 0.86x | 1.6 | 2026-12-07T04:15:02.349938+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 2 | QNT/USD | 121.87 | 73.449 | 59.718 | +1.54% | -0.25% | 4.41x | 5.7 | 2026-12-07T04:15:02.349938+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 34.98 | 72.350 | 59.626 | +0.87% | -0.46% | 2.58x | 2.9 | 2026-12-07T04:15:02.349938+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LINK/USD | 7.59815 | 70.971 | 58.508 | +0.70% | -0.23% | 2.36x | 2.8 | 2026-12-07T04:15:02.349938+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1466.28 | 69.583 | 72.374 | +2.49% | -0.06% | 0.75x | 0.1 | 2026-12-07T04:15:02.349938+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XBT/USD | 47108.8 | 61.023 | 65.900 | +1.56% | -0.13% | 0.58x | 0.0 | 2026-12-07T04:15:02.349938+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XRP/USD | 0.77535 | 60.644 | 60.210 | +0.80% | -0.12% | 1.11x | 0.8 | 2026-12-07T04:15:02.349938+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5888 | 58.967 | 55.926 | +0.38% | -0.17% | 1.39x | 3.4 | 2026-12-07T04:15:02.349938+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0492807 | 53.177 | 58.517 | +0.58% | -0.08% | 0.51x | 1.1 | 2026-12-07T04:15:02.349938+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | NIGHT/USD | 0.0463 | 46.795 | 58.238 | +2.03% | -0.54% | 0.12x | 2.2 | 2026-12-07T04:15:02.349938+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | PENGU/USD | 0.0035 | 41.879 | 34.224 | +0.26% | -0.11% | 1.82x | 5.7 | 2026-12-07T04:15:02.349938+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 12 | AAVE/USD | 86.03 | 37.160 | 47.340 | +0.94% | -0.34% | 0.15x | 4.7 | 2026-12-07T04:15:02.349938+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 72.843 | 306.18 | +0.46% | 0.86x |
| 2 | ETH/USD | 72.374 | 1466.28 | -0.06% | 0.75x |
| 3 | XBT/USD | 65.900 | 47108.8 | -0.13% | 0.58x |
| 4 | XRP/USD | 60.210 | 0.77535 | -0.12% | 1.11x |
| 5 | QNT/USD | 59.718 | 121.87 | -0.25% | 4.41x |
| 6 | LTC/USD | 59.626 | 34.98 | -0.46% | 2.58x |
| 7 | XDG/USD | 58.517 | 0.0492807 | -0.08% | 0.51x |
| 8 | LINK/USD | 58.508 | 7.59815 | -0.23% | 2.36x |
| 9 | NIGHT/USD | 58.238 | 0.0463 | -0.54% | 0.12x |
| 10 | SUI/USD | 55.926 | 0.5888 | -0.17% | 1.39x |
| 11 | AAVE/USD | 47.340 | 86.03 | -0.34% | 0.15x |
| 12 | PENGU/USD | 34.224 | 0.0035 | -0.11% | 1.82x |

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

- Persisted scans: 3339; predictions: 30992; observations: 2025176.
- Matured sampled outcomes across 1/6/24/48h: 87522; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47747251098 · **Generation:** 3339 · **Legacy run:** 47747251098
**Main quote time:** 2026-12-07T04:15:10.316775+00:00 · **Legacy report time:** 2026-12-07T04:15:50.443157+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 306.18 | 73.71 | +0.46% | 0.86x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 2 | QNT/USD | 121.87 | 73.45 | -0.25% | 4.41x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD | 34.98 | 72.35 | -0.46% | 2.58x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | LINK/USD | 7.59815 | 70.97 | -0.23% | 2.36x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1466.28 | 69.58 | -0.06% | 0.75x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | XBT/USD | 47108.8 | 61.02 | -0.13% | 0.58x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 7 | XRP/USD | 0.77535 | 60.64 | -0.12% | 1.11x | WEAK 40/100 | HIGH 68/100 | Watch |
| 8 | SUI/USD | 0.5888 | 58.97 | -0.17% | 1.39x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 9 | XDG/USD | 0.0492807 | 53.18 | -0.08% | 0.51x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | NIGHT/USD | 0.0463 | 46.79 | -0.54% | 0.12x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | PENGU/USD | 0.0035 | 41.88 | -0.11% | 1.82x | WEAK 41/100 | HIGH 66/100 | Watch |
| 12 | AAVE/USD | 86.03 | 37.16 | -0.34% | 0.15x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
