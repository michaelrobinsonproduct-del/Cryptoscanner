# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T16:47:15.409561+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50512308338
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e1063bdcdd2b33c5264cee01ecb998874866ace5 (atomic ledger/results publication)
**Ledger generation:** 4698 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 377.11 | 96.249 | 90.438 | +5.35% | +0.37% | 1.40x | 4.0 | 2026-12-19T16:47:07.046579+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XRP/USD | 0.79666 | 94.459 | 79.127 | +3.46% | +0.07% | 5.68x | 0.1 | 2026-12-19T16:47:07.046579+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03869 | 93.101 | 90.540 | +7.83% | +0.47% | 1.02x | 2.6 | 2026-12-19T16:47:07.046579+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 60.19 | 90.703 | 84.504 | +4.33% | -0.10% | 1.67x | 1.7 | 2026-12-19T16:47:07.046579+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TAO/USD | 180.3907 | 89.873 | 95.996 | +9.84% | -0.41% | 0.59x | 8.0 | 2026-12-19T16:47:07.046579+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | WLD/USD | 0.2591 | 80.327 | 82.683 | +10.44% | -0.54% | 1.03x | 7.7 | 2026-12-19T16:47:07.046579+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PEPE/USD | 4.15e-06 | 78.494 | 86.955 | +4.82% | -0.07% | 0.19x | 2.4 | 2026-12-19T16:47:07.046579+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XDG/USD | 0.050222 | 75.800 | 80.835 | +4.87% | -0.16% | 0.58x | 0.4 | 2026-12-19T16:47:07.046579+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ETH/USD | 1561.98 | 75.350 | 76.865 | +3.13% | +0.14% | 0.78x | 0.1 | 2026-12-19T16:47:07.046579+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XBT/USD | 47153.8 | 74.976 | 77.256 | +3.18% | +0.04% | 0.75x | 0.0 | 2026-12-19T16:47:07.046579+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.002869 | 73.873 | 74.826 | +4.59% | +0.03% | 0.89x | 7.0 | 2026-12-19T16:47:07.046579+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 12 | LTC/USD | 43.21 | 70.993 | 76.644 | +3.42% | +0.00% | 0.43x | 4.6 | 2026-12-19T16:47:07.046579+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 95.996 | 180.3907 | -0.41% | 0.59x |
| 2 | NIGHT/USD | 90.540 | 0.03869 | +0.47% | 1.02x |
| 3 | XMR/USD | 90.438 | 377.11 | +0.37% | 1.40x |
| 4 | PEPE/USD | 86.955 | 4.15e-06 | -0.07% | 0.19x |
| 5 | SOL/USD | 84.504 | 60.19 | -0.10% | 1.67x |
| 6 | WLD/USD | 82.683 | 0.2591 | -0.54% | 1.03x |
| 7 | XDG/USD | 80.835 | 0.050222 | -0.16% | 0.58x |
| 8 | XRP/USD | 79.127 | 0.79666 | +0.07% | 5.68x |
| 9 | XBT/USD | 77.256 | 47153.8 | +0.04% | 0.75x |
| 10 | ETH/USD | 76.865 | 1561.98 | +0.14% | 0.78x |
| 11 | LTC/USD | 76.644 | 43.21 | +0.00% | 0.43x |
| 12 | PUMP/USD | 74.826 | 0.002869 | +0.03% | 0.89x |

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

- Persisted scans: 4698; predictions: 46240; observations: 2838910.
- Matured sampled outcomes across 1/6/24/48h: 136450; gap abstentions: 44582. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50512308338 · **Generation:** 4698 · **Legacy run:** 50512308338
**Main quote time:** 2026-12-19T16:47:15.409561+00:00 · **Legacy report time:** 2026-12-19T16:47:41.349898+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 377.11 | 96.25 | +0.37% | 1.40x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.79666 | 94.46 | +0.07% | 5.68x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.03869 | 93.10 | +0.47% | 1.02x | STRONG 92/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD | 60.19 | 90.70 | -0.10% | 1.67x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | TAO/USD | 180.3907 | 89.87 | -0.41% | 0.59x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 6 | WLD/USD | 0.2591 | 80.33 | -0.54% | 1.03x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 7 | PEPE/USD | 4.15e-06 | 78.49 | -0.07% | 0.19x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 8 | XDG/USD | 0.050222 | 75.80 | -0.16% | 0.58x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 9 | ETH/USD | 1561.98 | 75.35 | +0.14% | 0.78x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 10 | XBT/USD | 47153.8 | 74.98 | +0.04% | 0.75x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 11 | PUMP/USD | 0.002869 | 73.87 | +0.03% | 0.89x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 12 | LTC/USD | 43.21 | 70.99 | +0.00% | 0.43x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.79655 | 100.00 | +0.07% | 5.68x | 35805 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.03868 | 91.42 | +0.47% | 1.02x | 20078 | STRONG 91/100 | HIGH 62/100 | Watch |
| 3 | XMR/USD ⭐ | 376.86 | 88.89 | +0.37% | 1.40x | 11069 | STRONG 99/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD, XRP/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
