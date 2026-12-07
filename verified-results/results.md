# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T03:02:32.180568+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47739257232
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 57aff6d2d499ae877e0db956ec2fa33e5bdb9cc5 (atomic ledger/results publication)
**Ledger generation:** 3332 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1475.71 | 74.370 | 75.395 | +3.15% | +0.78% | 0.51x | 3.3 | 2026-12-07T03:02:23.432893+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04638 | 73.953 | 59.277 | +2.20% | -0.06% | 3.15x | 2.2 | 2026-12-07T03:02:23.432893+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 47398.6 | 66.469 | 68.807 | +2.18% | +0.50% | 0.52x | 3.0 | 2026-12-07T03:02:23.432893+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | LTC/USD | 35.61 | 66.234 | 69.559 | +2.68% | +0.51% | 0.41x | 8.4 | 2026-12-07T03:02:23.432893+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0499465 | 65.020 | 66.774 | +1.94% | +0.68% | 0.49x | 3.6 | 2026-12-07T03:02:23.432893+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XMR/USD | 306.46 | 64.762 | 66.812 | +2.76% | +0.16% | 0.71x | 15.0 | 2026-12-07T03:02:23.432893+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SOL/USD | 61.99 | 61.278 | 62.197 | +1.37% | +0.34% | 0.74x | 4.8 | 2026-12-07T03:02:23.432893+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.783 | 59.618 | 64.683 | +1.79% | +0.40% | 0.29x | 5.8 | 2026-12-07T03:02:23.432893+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5954 | 59.159 | 62.144 | +1.50% | +0.71% | 0.35x | 6.7 | 2026-12-07T03:02:23.432893+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | UNI/USD | 4.0977 | 58.541 | 59.614 | +2.33% | +0.89% | 0.45x | 10.0 | 2026-12-07T03:02:23.432893+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | INJ/USD | 5.336 | 56.302 | 52.543 | +0.45% | +1.46% | 0.65x | 11.2 | 2026-12-07T03:02:23.432893+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | QNT/USD | 122.35 | 55.477 | 60.837 | +1.94% | +0.42% | 0.25x | 10.6 | 2026-12-07T03:02:23.432893+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 75.395 | 1475.71 | +0.78% | 0.51x |
| 2 | LTC/USD | 69.559 | 35.61 | +0.51% | 0.41x |
| 3 | XBT/USD | 68.807 | 47398.6 | +0.50% | 0.52x |
| 4 | XMR/USD | 66.812 | 306.46 | +0.16% | 0.71x |
| 5 | XDG/USD | 66.774 | 0.0499465 | +0.68% | 0.49x |
| 6 | XRP/USD | 64.683 | 0.783 | +0.40% | 0.29x |
| 7 | SOL/USD | 62.197 | 61.99 | +0.34% | 0.74x |
| 8 | SUI/USD | 62.144 | 0.5954 | +0.71% | 0.35x |
| 9 | QNT/USD | 60.837 | 122.35 | +0.42% | 0.25x |
| 10 | UNI/USD | 59.614 | 4.0977 | +0.89% | 0.45x |
| 11 | NIGHT/USD | 59.277 | 0.04638 | -0.06% | 3.15x |
| 12 | INJ/USD | 52.543 | 5.336 | +1.46% | 0.65x |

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

- Persisted scans: 3332; predictions: 30908; observations: 2020920.
- Matured sampled outcomes across 1/6/24/48h: 87240; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 604 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47739257232 · **Generation:** 3332 · **Legacy run:** 47739257232
**Main quote time:** 2026-12-07T03:02:32.180568+00:00 · **Legacy report time:** 2026-12-07T03:03:04.763019+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1475.71 | 74.37 | +0.78% | 0.51x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 2 | NIGHT/USD | 0.04638 | 73.95 | -0.06% | 3.15x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 47398.6 | 66.47 | +0.50% | 0.52x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 4 | LTC/USD | 35.61 | 66.23 | +0.51% | 0.41x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 5 | XDG/USD | 0.0499465 | 65.02 | +0.68% | 0.49x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 6 | XMR/USD | 306.46 | 64.76 | +0.16% | 0.71x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 7 | SOL/USD | 61.99 | 61.28 | +0.34% | 0.74x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.783 | 59.62 | +0.40% | 0.29x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | SUI/USD | 0.5954 | 59.16 | +0.71% | 0.35x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 10 | UNI/USD | 4.0977 | 58.54 | +0.89% | 0.45x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 11 | INJ/USD | 5.336 | 56.30 | +1.46% | 0.65x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 12 | QNT/USD | 122.35 | 55.48 | +0.42% | 0.25x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD | 0.02453 | 88.00 | +2.32% | 6.30x | 6333 | STRONG 89/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
