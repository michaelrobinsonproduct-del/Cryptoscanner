# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T23:42:38.001744+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47717518781
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d4c15ab3c85d1d621481fc923ccca7d205a7b0aa (atomic ledger/results publication)
**Ledger generation:** 3312 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.39 | 109.043 | 96.216 | +6.23% | -0.10% | 2.33x | 4.8 | 2026-12-06T23:42:31.912721+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | UNI/USD | 3.9912 | 105.452 | 91.413 | +6.58% | -0.19% | 2.53x | 6.3 | 2026-12-06T23:42:31.912721+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ADA/USD | 0.128611 | 104.035 | 89.205 | +5.37% | +0.39% | 2.29x | 6.8 | 2026-12-06T23:42:31.912721+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LTC/USD | 34.35 | 99.311 | 97.089 | +6.54% | +0.09% | 1.18x | 5.8 | 2026-12-06T23:42:31.912721+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XBT/USD | 46236.8 | 98.041 | 99.989 | +7.46% | +0.02% | 0.80x | 0.0 | 2026-12-06T23:42:31.912721+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ETH/USD | 1429.38 | 96.026 | 99.265 | +7.64% | -0.26% | 0.81x | 1.5 | 2026-12-06T23:42:31.912721+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0488069 | 95.150 | 99.826 | +9.70% | +0.19% | 0.44x | 0.3 | 2026-12-06T23:42:31.912721+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 60.83 | 94.463 | 99.178 | +7.57% | +0.02% | 0.52x | 1.6 | 2026-12-06T23:42:31.912721+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TAO/USD | 154.9473 | 90.488 | 97.733 | +7.51% | +0.09% | 0.23x | 4.5 | 2026-12-06T23:42:31.912721+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | INJ/USD | 5.307 | 89.260 | 97.176 | +8.77% | +0.09% | 0.16x | 5.6 | 2026-12-06T23:42:31.912721+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | QNT/USD | 119.32 | 87.892 | 94.341 | +6.76% | +0.23% | 0.24x | 5.9 | 2026-12-06T23:42:31.912721+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5851 | 84.106 | 84.217 | +4.30% | +0.21% | 0.89x | 1.7 | 2026-12-06T23:42:31.912721+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46236.8 | +0.02% | 0.80x |
| 2 | XDG/USD | 99.826 | 0.0488069 | +0.19% | 0.44x |
| 3 | ETH/USD | 99.265 | 1429.38 | -0.26% | 0.81x |
| 4 | SOL/USD | 99.178 | 60.83 | +0.02% | 0.52x |
| 5 | TAO/USD | 97.733 | 154.9473 | +0.09% | 0.23x |
| 6 | INJ/USD | 97.176 | 5.307 | +0.09% | 0.16x |
| 7 | LTC/USD | 97.089 | 34.35 | +0.09% | 1.18x |
| 8 | HYPE/USD | 96.216 | 62.39 | -0.10% | 2.33x |
| 9 | QNT/USD | 94.341 | 119.32 | +0.23% | 0.24x |
| 10 | UNI/USD | 91.413 | 3.9912 | -0.19% | 2.53x |
| 11 | ADA/USD | 89.205 | 0.128611 | +0.39% | 2.29x |
| 12 | SUI/USD | 84.217 | 0.5851 | +0.21% | 0.89x |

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

- Persisted scans: 3312; predictions: 30705; observations: 2008761.
- Matured sampled outcomes across 1/6/24/48h: 86478; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 591 (sampled only; not a success-rate estimate).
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

**Writer:** 47717518781 · **Generation:** 3312 · **Legacy run:** 47717518781
**Main quote time:** 2026-12-06T23:42:38.001744+00:00 · **Legacy report time:** 2026-12-06T23:43:15.275740+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 62.39 | 109.04 | -0.10% | 2.33x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | UNI/USD | 3.9912 | 105.45 | -0.19% | 2.53x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | ADA/USD ⭐ | 0.128611 | 104.03 | +0.39% | 2.29x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 34.35 | 99.31 | +0.09% | 1.18x | STRONG 85/100 | HIGH 62/100 | Watch |
| 5 | XBT/USD | 46236.8 | 98.04 | +0.02% | 0.80x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | ETH/USD | 1429.38 | 96.03 | -0.26% | 0.81x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 7 | XDG/USD | 0.0488069 | 95.15 | +0.19% | 0.44x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 60.83 | 94.46 | +0.02% | 0.52x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 9 | TAO/USD | 154.9473 | 90.49 | +0.09% | 0.23x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 10 | INJ/USD | 5.307 | 89.26 | +0.09% | 0.16x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 11 | QNT/USD | 119.32 | 87.89 | +0.23% | 0.24x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.5851 | 84.11 | +0.21% | 0.89x | STRONG 72/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD ⭐ | 0.12869 | 99.48 | +0.39% | 2.29x | 12689 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 34.36 | 95.15 | +0.09% | 1.18x | 19711 | STRONG 83/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ADA/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
