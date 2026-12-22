# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T20:28:43.850967+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51161125916
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 605ec8828264018e03fd38b881fc5c56415401ad (atomic ledger/results publication)
**Ledger generation:** 5063 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.05214 | 106.609 | 70.086 | +7.09% | +4.30% | 5.51x | 28.8 | 2026-12-22T20:28:36.491674+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15728 | 103.026 | 93.635 | +6.50% | -1.12% | 4.04x | 12.7 | 2026-12-22T20:28:36.491674+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10717 | 94.197 | 93.003 | +11.18% | +0.26% | 0.99x | 14.0 | 2026-12-22T20:28:36.491674+00:00 | Not calibrated | STRONG 72/100 | HIGH 68/100 | Watch | WATCH |
| 4 | HYPE/USD | 66.67 | 81.754 | 67.360 | +2.30% | -0.12% | 5.55x | 7.5 | 2026-12-22T20:28:36.491674+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0493288 | 79.549 | 65.354 | +3.43% | -0.16% | 8.13x | 8.8 | 2026-12-22T20:28:36.491674+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 46301 | 79.428 | 73.652 | +2.90% | +0.10% | 1.53x | 3.2 | 2026-12-22T20:28:36.491674+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | MON/USD | 0.00808 | 77.237 | 67.638 | +8.75% | +0.50% | 1.71x | 24.8 | 2026-12-22T20:28:36.491674+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | XRP/USD | 0.75801 | 72.458 | 57.947 | +0.58% | -0.10% | 9.66x | 2.2 | 2026-12-22T20:28:36.491674+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 58.8 | 72.382 | 63.322 | +1.43% | -0.21% | 2.01x | 3.4 | 2026-12-22T20:28:36.491674+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 10 | LTC/USD | 42.53 | 67.926 | 63.454 | +2.09% | -0.14% | 1.52x | 4.7 | 2026-12-22T20:28:36.491674+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TRX/USD | 0.279516 | 65.180 | 50.194 | +0.75% | -0.00% | 2.82x | 4.4 | 2026-12-22T20:28:36.491674+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 12 | TAO/USD | 167.4832 | 62.632 | 52.321 | +0.42% | -0.14% | 2.10x | 11.3 | 2026-12-22T20:28:36.491674+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 93.635 | 0.15728 | -1.12% | 4.04x |
| 2 | ALGO/USD | 93.003 | 0.10717 | +0.26% | 0.99x |
| 3 | XBT/USD | 73.652 | 46301 | +0.10% | 1.53x |
| 4 | STRK/USD | 70.086 | 0.05214 | +4.30% | 5.51x |
| 5 | MON/USD | 67.638 | 0.00808 | +0.50% | 1.71x |
| 6 | HYPE/USD | 67.360 | 66.67 | -0.12% | 5.55x |
| 7 | XDG/USD | 65.354 | 0.0493288 | -0.16% | 8.13x |
| 8 | LTC/USD | 63.454 | 42.53 | -0.14% | 1.52x |
| 9 | SOL/USD | 63.322 | 58.8 | -0.21% | 2.01x |
| 10 | XRP/USD | 57.947 | 0.75801 | -0.10% | 9.66x |
| 11 | TAO/USD | 52.321 | 167.4832 | -0.14% | 2.10x |
| 12 | TRX/USD | 50.194 | 0.279516 | -0.00% | 2.82x |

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

- Persisted scans: 5063; predictions: 49381; observations: 3058238.
- Matured sampled outcomes across 1/6/24/48h: 144319; gap abstentions: 49224. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1010 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51161125916 · **Generation:** 5063 · **Legacy run:** 51161125916
**Main quote time:** 2026-12-22T20:28:43.850967+00:00 · **Legacy report time:** 2026-12-22T20:29:36.231938+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.05214 | 106.61 | +4.30% | 5.51x | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | ONDO/USD | 0.15728 | 103.03 | -1.12% | 4.04x | STRONG 75/100 | VERY_HIGH 71/100 | Watch |
| 3 | ALGO/USD | 0.10717 | 94.20 | +0.26% | 0.99x | STRONG 72/100 | HIGH 68/100 | Watch |
| 4 | HYPE/USD | 66.67 | 81.75 | -0.12% | 5.55x | STRONG 71/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD | 0.0493288 | 79.55 | -0.16% | 8.13x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD ⭐ | 46301 | 79.43 | +0.10% | 1.53x | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | MON/USD ⭐ | 0.00808 | 77.24 | +0.50% | 1.71x | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 8 | XRP/USD | 0.75801 | 72.46 | -0.10% | 9.66x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 58.8 | 72.38 | -0.21% | 2.01x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 10 | LTC/USD | 42.53 | 67.93 | -0.14% | 1.52x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 11 | TRX/USD | 0.279516 | 65.18 | -0.00% | 2.82x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 12 | TAO/USD | 167.4832 | 62.63 | -0.14% | 2.10x | MODERATE 56/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 46421.5 | 92.25 | +0.10% | 1.53x | 155645 | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD ⭐ | 0.05238 | 91.79 | +4.30% | 5.51x | 5335 | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 3 | MON/USD ⭐ | 0.00806 | 77.37 | +0.50% | 1.71x | 3129 | STRONG 89/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** STRK/USD, XBT/USD, MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
