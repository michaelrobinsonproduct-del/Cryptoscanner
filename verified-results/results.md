# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T15:04:21.004934+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46445109842
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** a28c6f0db0de569c99b396228c3f517712615ca1 (atomic ledger/results publication)
**Ledger generation:** 2459 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | 2Z/USD | 0.01688 | 76.069 | 70.190 | +7.65% | +2.75% | 0.21x | 11.9 | 2026-11-30T15:04:14.690705+00:00 | Not calibrated | MODERATE 63/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | USELESS/USD | 0.0783 | 67.529 | 58.763 | +8.36% | -1.25% | 3.77x | 43.7 | 2026-11-30T15:04:14.690705+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 92/100 | Do nothing | WATCH |
| 3 | DRV/USD | 0.38218 | 62.710 | 46.689 | +2.98% | +0.20% | 3.50x | 19.4 | 2026-11-30T15:04:14.690705+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Watch | WATCH |
| 4 | LUNA/USD | 4.744e-05 | 60.675 | 51.381 | +3.06% | +0.06% | 1.90x | 2.1 | 2026-11-30T15:04:14.690705+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 5 | RE/USD | 0.21702 | 59.747 | 64.648 | +9.36% | -0.20% | 0.61x | 27.7 | 2026-11-30T15:04:14.690705+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 753.39 | 57.640 | 54.915 | +0.40% | -0.87% | 1.71x | 5.7 | 2026-11-30T15:04:14.690705+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DOT/USD | 0.6421 | 54.997 | 44.414 | +1.81% | -0.09% | 2.11x | 1.6 | 2026-11-30T15:04:14.690705+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0579011 | 52.828 | 56.760 | +0.81% | -0.59% | 0.90x | 2.9 | 2026-11-30T15:04:14.690705+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | MANA/USD | 0.05484 | 46.442 | 32.079 | +0.68% | -0.13% | 2.86x | 7.3 | 2026-11-30T15:04:14.690705+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | SYRUP/USD | 0.07208 | 45.735 | 56.012 | +4.90% | -1.35% | 0.65x | 19.4 | 2026-11-30T15:04:14.690705+00:00 | Not calibrated | WEAK 23/100 | EXTREME 98/100 | Do nothing | WATCH |
| 11 | W/USD | 0.00889 | 42.583 | 28.143 | +0.34% | -0.11% | 5.01x | 11.2 | 2026-11-30T15:04:14.690705+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | XLM/USD | 0.12234 | 38.408 | 46.897 | +0.27% | -0.41% | 0.35x | 3.9 | 2026-11-30T15:04:14.690705+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | 2Z/USD | 70.190 | 0.01688 | +2.75% | 0.21x |
| 2 | RE/USD | 64.648 | 0.21702 | -0.20% | 0.61x |
| 3 | USELESS/USD | 58.763 | 0.0783 | -1.25% | 3.77x |
| 4 | XDG/USD | 56.760 | 0.0579011 | -0.59% | 0.90x |
| 5 | SYRUP/USD | 56.012 | 0.07208 | -1.35% | 0.65x |
| 6 | ZEC/USD | 54.915 | 753.39 | -0.87% | 1.71x |
| 7 | LUNA/USD | 51.381 | 4.744e-05 | +0.06% | 1.90x |
| 8 | XLM/USD | 46.897 | 0.12234 | -0.41% | 0.35x |
| 9 | DRV/USD | 46.689 | 0.38218 | +0.20% | 3.50x |
| 10 | DOT/USD | 44.414 | 0.6421 | -0.09% | 2.11x |
| 11 | MANA/USD | 32.079 | 0.05484 | -0.13% | 2.86x |
| 12 | W/USD | 28.143 | 0.00889 | -0.11% | 5.01x |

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

- Persisted scans: 2459; predictions: 21851; observations: 1489938.
- Matured sampled outcomes across 1/6/24/48h: 56496; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 187 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46445109842 · **Generation:** 2459 · **Legacy run:** 46445109842
**Main quote time:** 2026-11-30T15:04:21.004934+00:00 · **Legacy report time:** 2026-11-30T15:05:13.421284+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | 2Z/USD | 0.01688 | 76.07 | +2.75% | 0.21x | MODERATE 63/100 | EXTREME 88/100 | Do nothing |
| 2 | USELESS/USD | 0.0783 | 67.53 | -1.25% | 3.77x | MODERATE 49/100 | EXTREME 92/100 | Do nothing |
| 3 | DRV/USD | 0.38218 | 62.71 | +0.20% | 3.50x | STRONG 81/100 | HIGH 66/100 | Watch |
| 4 | LUNA/USD | 4.744e-05 | 60.67 | +0.06% | 1.90x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 5 | RE/USD | 0.21702 | 59.75 | -0.20% | 0.61x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 6 | ZEC/USD | 753.39 | 57.64 | -0.87% | 1.71x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 7 | DOT/USD ⭐ | 0.6421 | 55.00 | -0.09% | 2.11x | MODERATE 67/100 | HIGH 66/100 | Watch |
| 8 | XDG/USD | 0.0579011 | 52.83 | -0.59% | 0.90x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 9 | MANA/USD | 0.05484 | 46.44 | -0.13% | 2.86x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 10 | SYRUP/USD | 0.07208 | 45.74 | -1.35% | 0.65x | WEAK 23/100 | EXTREME 98/100 | Do nothing |
| 11 | W/USD | 0.00889 | 42.58 | -0.11% | 5.01x | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |
| 12 | XLM/USD | 0.12234 | 38.41 | -0.41% | 0.35x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD ⭐ | 0.6416 | 53.79 | +0.11% | 1.11x | 8186 | MODERATE 62/100 | HIGH 67/100 | Watch |

**Same-run overlap:** DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
