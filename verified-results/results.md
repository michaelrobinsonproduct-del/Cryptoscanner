# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T15:23:31.491740+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49320151680
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 926f86537fbc6e2fd9f6c58a47247e4d1301ecfd (atomic ledger/results publication)
**Ledger generation:** 4125 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 157.7602 | 100.286 | 94.768 | +6.40% | -0.29% | 1.70x | 10.1 | 2026-12-14T15:23:22.780999+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.7994 | 82.380 | 72.991 | +9.10% | +0.05% | 1.91x | 12.5 | 2026-12-14T15:23:22.780999+00:00 | Not calibrated | STRONG 71/100 | HIGH 66/100 | Watch | WATCH |
| 3 | MON/USD | 0.00737 | 77.376 | 78.007 | +9.02% | -0.54% | 1.21x | 13.6 | 2026-12-14T15:23:22.780999+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | HYPE/USD | 62.72 | 69.691 | 68.670 | +2.07% | -0.06% | 1.13x | 1.6 | 2026-12-14T15:23:22.780999+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 5 | MORPHO/USD | 1.37513 | 68.582 | 60.235 | +4.93% | +1.03% | 1.32x | 10.8 | 2026-12-14T15:23:22.780999+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | SOL/USD | 57.78 | 58.913 | 58.401 | +0.61% | -0.14% | 1.12x | 1.7 | 2026-12-14T15:23:22.780999+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SUI/USD | 0.58 | 47.328 | 42.639 | +0.49% | -0.15% | 1.55x | 3.4 | 2026-12-14T15:23:22.780999+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 8 | OP/USD | 0.06302 | 46.636 | 43.890 | +2.45% | -0.43% | 1.49x | 8.0 | 2026-12-14T15:23:22.780999+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | UNI/USD | 4.015 | 43.719 | 46.517 | +1.50% | -0.30% | 0.87x | 7.2 | 2026-12-14T15:23:22.780999+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | LINK/USD | 7.24558 | 43.606 | 39.741 | +0.53% | -0.01% | 1.39x | 5.9 | 2026-12-14T15:23:22.780999+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 11 | CC/USD | 0.07206 | 43.394 | 49.393 | +2.75% | +0.06% | 0.37x | 7.0 | 2026-12-14T15:23:22.780999+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | TRX/USD | 0.27868 | 42.004 | 41.828 | +0.90% | +0.02% | 1.01x | 1.7 | 2026-12-14T15:23:22.780999+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 94.768 | 157.7602 | -0.29% | 1.70x |
| 2 | MON/USD | 78.007 | 0.00737 | -0.54% | 1.21x |
| 3 | TRUMP/USD | 72.991 | 0.7994 | +0.05% | 1.91x |
| 4 | HYPE/USD | 68.670 | 62.72 | -0.06% | 1.13x |
| 5 | MORPHO/USD | 60.235 | 1.37513 | +1.03% | 1.32x |
| 6 | SOL/USD | 58.401 | 57.78 | -0.14% | 1.12x |
| 7 | CC/USD | 49.393 | 0.07206 | +0.06% | 0.37x |
| 8 | UNI/USD | 46.517 | 4.015 | -0.30% | 0.87x |
| 9 | OP/USD | 43.890 | 0.06302 | -0.43% | 1.49x |
| 10 | SUI/USD | 42.639 | 0.58 | -0.15% | 1.55x |
| 11 | TRX/USD | 41.828 | 0.27868 | +0.02% | 1.01x |
| 12 | LINK/USD | 39.741 | 7.24558 | -0.01% | 1.39x |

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

- Persisted scans: 4125; predictions: 39672; observations: 2495605.
- Matured sampled outcomes across 1/6/24/48h: 117735; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49320151680 · **Generation:** 4125 · **Legacy run:** 49320151680
**Main quote time:** 2026-12-14T15:23:31.491740+00:00 · **Legacy report time:** 2026-12-14T15:24:14.837979+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 157.7602 | 100.29 | -0.29% | 1.70x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 2 | TRUMP/USD | 0.7994 | 82.38 | +0.05% | 1.91x | STRONG 71/100 | HIGH 66/100 | Watch |
| 3 | MON/USD | 0.00737 | 77.38 | -0.54% | 1.21x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 4 | HYPE/USD | 62.72 | 69.69 | -0.06% | 1.13x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 5 | MORPHO/USD ⭐ | 1.37513 | 68.58 | +1.03% | 1.32x | STRONG 84/100 | VERY_HIGH 73/100 | Watch |
| 6 | SOL/USD | 57.78 | 58.91 | -0.14% | 1.12x | WEAK 39/100 | HIGH 68/100 | Watch |
| 7 | SUI/USD | 0.58 | 47.33 | -0.15% | 1.55x | WEAK 44/100 | HIGH 61/100 | Watch |
| 8 | OP/USD | 0.06302 | 46.64 | -0.43% | 1.49x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |
| 9 | UNI/USD | 4.015 | 43.72 | -0.30% | 0.87x | WEAK 27/100 | HIGH 68/100 | Do nothing |
| 10 | LINK/USD | 7.24558 | 43.61 | -0.01% | 1.39x | WEAK 42/100 | HIGH 61/100 | Watch |
| 11 | CC/USD | 0.07206 | 43.39 | +0.06% | 0.37x | WEAK 42/100 | VERY_HIGH 75/100 | Watch |
| 12 | TRX/USD | 0.27868 | 42.00 | +0.02% | 1.01x | MODERATE 46/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MORPHO/USD ⭐ | 1.3726 | 67.82 | +1.03% | 1.32x | 1773 | STRONG 84/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** MORPHO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
