# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T02:40:16.528965+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48699199339
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bec30ea84587d435a2d667757eacd51e6139c8b7 (atomic ledger/results publication)
**Ledger generation:** 3748 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 36.45 | 75.965 | 60.415 | +1.17% | +0.11% | 5.71x | 5.5 | 2026-12-11T02:40:10.402894+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.0982 | 72.632 | 63.321 | +1.70% | -1.14% | 2.95x | 7.1 | 2026-12-11T02:40:10.402894+00:00 | Not calibrated | MODERATE 66/100 | HIGH 65/100 | Watch | WATCH |
| 3 | ETH/USD | 1455.15 | 69.550 | 58.306 | +0.48% | +0.07% | 2.09x | 0.1 | 2026-12-11T02:40:10.402894+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 47000.7 | 61.196 | 56.837 | +0.26% | -0.01% | 1.44x | 0.0 | 2026-12-11T02:40:10.402894+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | FET/USD | 0.0879 | 61.030 | 47.731 | +1.85% | -0.34% | 5.50x | 11.4 | 2026-12-11T02:40:10.402894+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 6 | STRK/USD | 0.04395 | 57.643 | 62.586 | +4.30% | -2.20% | 1.61x | 18.2 | 2026-12-11T02:40:10.402894+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 7 | XMR/USD | 350.72 | 54.703 | 58.797 | +2.11% | +0.21% | 0.49x | 12.6 | 2026-12-11T02:40:10.402894+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | AVAX/USD | 5.62 | 50.181 | 41.373 | +0.66% | -0.09% | 1.93x | 5.3 | 2026-12-11T02:40:10.402894+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0471838 | 46.478 | 46.872 | +0.61% | -0.14% | 1.03x | 0.7 | 2026-12-11T02:40:10.402894+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.574 | 44.172 | 51.878 | +0.67% | -0.28% | 0.37x | 3.5 | 2026-12-11T02:40:10.402894+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | BNB/USD | 441.85 | 43.397 | 39.898 | +0.34% | -0.15% | 1.42x | 2.0 | 2026-12-11T02:40:10.402894+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 12 | CAP/USD | 0.100874 | 37.909 | 40.444 | +0.57% | -0.13% | 0.81x | 5.6 | 2026-12-11T02:40:10.402894+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 63.321 | 0.0982 | -1.14% | 2.95x |
| 2 | STRK/USD | 62.586 | 0.04395 | -2.20% | 1.61x |
| 3 | LTC/USD | 60.415 | 36.45 | +0.11% | 5.71x |
| 4 | XMR/USD | 58.797 | 350.72 | +0.21% | 0.49x |
| 5 | ETH/USD | 58.306 | 1455.15 | +0.07% | 2.09x |
| 6 | XBT/USD | 56.837 | 47000.7 | -0.01% | 1.44x |
| 7 | SUI/USD | 51.878 | 0.574 | -0.28% | 0.37x |
| 8 | FET/USD | 47.731 | 0.0879 | -0.34% | 5.50x |
| 9 | XDG/USD | 46.872 | 0.0471838 | -0.14% | 1.03x |
| 10 | AVAX/USD | 41.373 | 5.62 | -0.09% | 1.93x |
| 11 | CAP/USD | 40.444 | 0.100874 | -0.13% | 0.81x |
| 12 | BNB/USD | 39.898 | 441.85 | -0.15% | 1.42x |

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

- Persisted scans: 3748; predictions: 35238; observations: 2269169.
- Matured sampled outcomes across 1/6/24/48h: 100195; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 662 (sampled only; not a success-rate estimate).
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

**Writer:** 48699199339 · **Generation:** 3748 · **Legacy run:** 48699199339
**Main quote time:** 2026-12-11T02:40:16.528965+00:00 · **Legacy report time:** 2026-12-11T02:41:05.318998+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 36.45 | 75.96 | +0.11% | 5.71x | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD | 0.0982 | 72.63 | -1.14% | 2.95x | MODERATE 66/100 | HIGH 65/100 | Watch |
| 3 | ETH/USD ⭐ | 1455.15 | 69.55 | +0.07% | 2.09x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 47000.7 | 61.20 | -0.01% | 1.44x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | FET/USD | 0.0879 | 61.03 | -0.34% | 5.50x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 6 | STRK/USD | 0.04395 | 57.64 | -2.20% | 1.61x | WEAK 44/100 | VERY_HIGH 71/100 | Do nothing |
| 7 | XMR/USD | 350.72 | 54.70 | +0.21% | 0.49x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 8 | AVAX/USD | 5.62 | 50.18 | -0.09% | 1.93x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 9 | XDG/USD | 0.0471838 | 46.48 | -0.14% | 1.03x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 10 | SUI/USD | 0.574 | 44.17 | -0.28% | 0.37x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | BNB/USD | 441.85 | 43.40 | -0.15% | 1.42x | WEAK 42/100 | HIGH 61/100 | Watch |
| 12 | CAP/USD | 0.100874 | 37.91 | -0.13% | 0.81x | WEAK 24/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 36.48 | 64.35 | +0.11% | 5.71x | 13886 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1453.66 | 58.72 | +0.07% | 2.09x | 41531 | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | AKE/USD | 0.00054076 | 49.38 | +0.94% | 2.27x | 4115 | STRONG 70/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** LTC/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
