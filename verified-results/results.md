# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T04:48:04.983910+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49465430488
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 62cfdf542cf4f9b920168dd8ffa4504df6e0be02 (atomic ledger/results publication)
**Ledger generation:** 4206 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.0077 | 91.081 | 77.569 | +5.91% | +1.71% | 1.50x | 13.0 | 2026-12-15T04:47:58.409055+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Watch | WATCH |
| 2 | INJ/USD | 4.827 | 81.102 | 66.034 | +4.41% | +0.94% | 2.04x | 10.4 | 2026-12-15T04:47:58.409055+00:00 | Not calibrated | STRONG 91/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | QNT/USD | 114.79 | 77.081 | 61.721 | +3.24% | +1.11% | 1.98x | 8.7 | 2026-12-15T04:47:58.409055+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ALGO/USD | 0.09291 | 65.854 | 52.253 | +2.10% | +0.10% | 2.31x | 11.8 | 2026-12-15T04:47:58.409055+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03472 | 63.708 | 52.284 | +0.90% | -0.72% | 2.81x | 2.9 | 2026-12-15T04:47:58.409055+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SENT/USD | 0.022924 | 59.006 | 40.266 | +1.93% | +0.75% | 4.12x | 8.3 | 2026-12-15T04:47:58.409055+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Watch | WATCH |
| 7 | XAUT/USD | 3677.8 | 53.948 | 38.798 | +0.84% | +0.03% | 3.69x | 0.3 | 2026-12-15T04:47:58.409055+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1004 | 48.440 | 44.364 | +0.90% | +0.50% | 1.16x | 10.0 | 2026-12-15T04:47:58.409055+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 9 | TIA/USD | 0.2308 | 45.492 | 46.248 | +2.31% | +0.83% | 0.51x | 4.3 | 2026-12-15T04:47:58.409055+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | XMR/USD | 354.7 | 44.630 | 47.773 | +0.42% | +0.45% | 0.46x | 20.3 | 2026-12-15T04:47:58.409055+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | ICNT/USD | 0.4458 | 44.501 | 42.162 | +2.20% | -0.42% | 1.45x | 20.2 | 2026-12-15T04:47:58.409055+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | ARB/USD | 0.0974 | 36.409 | 36.063 | +0.52% | +0.31% | 0.88x | 10.3 | 2026-12-15T04:47:58.409055+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 77.569 | 0.0077 | +1.71% | 1.50x |
| 2 | INJ/USD | 66.034 | 4.827 | +0.94% | 2.04x |
| 3 | QNT/USD | 61.721 | 114.79 | +1.11% | 1.98x |
| 4 | NIGHT/USD | 52.284 | 0.03472 | -0.72% | 2.81x |
| 5 | ALGO/USD | 52.253 | 0.09291 | +0.10% | 2.31x |
| 6 | XMR/USD | 47.773 | 354.7 | +0.45% | 0.46x |
| 7 | TIA/USD | 46.248 | 0.2308 | +0.83% | 0.51x |
| 8 | ENA/USD | 44.364 | 0.1004 | +0.50% | 1.16x |
| 9 | ICNT/USD | 42.162 | 0.4458 | -0.42% | 1.45x |
| 10 | SENT/USD | 40.266 | 0.022924 | +0.75% | 4.12x |
| 11 | XAUT/USD | 38.798 | 3677.8 | +0.03% | 3.69x |
| 12 | ARB/USD | 36.063 | 0.0974 | +0.31% | 0.88x |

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

- Persisted scans: 4206; predictions: 40412; observations: 2544358.
- Matured sampled outcomes across 1/6/24/48h: 120642; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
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

**Writer:** 49465430488 · **Generation:** 4206 · **Legacy run:** 49465430488
**Main quote time:** 2026-12-15T04:48:04.983910+00:00 · **Legacy report time:** 2026-12-15T04:48:35.178631+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.0077 | 91.08 | +1.71% | 1.50x | STRONG 96/100 | HIGH 61/100 | Watch |
| 2 | INJ/USD ⭐ | 4.827 | 81.10 | +0.94% | 2.04x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | QNT/USD ⭐ | 114.79 | 77.08 | +1.11% | 1.98x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | ALGO/USD ⭐ | 0.09291 | 65.85 | +0.10% | 2.31x | STRONG 83/100 | HIGH 61/100 | Watch |
| 5 | NIGHT/USD | 0.03472 | 63.71 | -0.72% | 2.81x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 6 | SENT/USD ⭐ | 0.022924 | 59.01 | +0.75% | 4.12x | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 7 | XAUT/USD | 3677.8 | 53.95 | +0.03% | 3.69x | STRONG 72/100 | HIGH 60/100 | Watch |
| 8 | ENA/USD | 0.1004 | 48.44 | +0.50% | 1.16x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 9 | TIA/USD | 0.2308 | 45.49 | +0.83% | 0.51x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 10 | XMR/USD | 354.7 | 44.63 | +0.45% | 0.46x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 11 | ICNT/USD | 0.4458 | 44.50 | -0.42% | 1.45x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | ARB/USD | 0.0974 | 36.41 | +0.31% | 0.88x | WEAK 43/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.0077 | 84.72 | +1.71% | 1.50x | 7624 | STRONG 92/100 | HIGH 61/100 | Watch |
| 2 | INJ/USD ⭐ | 4.827 | 83.17 | +0.94% | 2.04x | 4479 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | QNT/USD ⭐ | 114.79 | 78.94 | +1.11% | 1.98x | 5880 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | ALGO/USD ⭐ | 0.09291 | 60.81 | +0.10% | 2.31x | 6671 | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | SENT/USD ⭐ | 0.02288 | 53.59 | +0.75% | 4.12x | 4058 | STRONG 92/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** MON/USD, INJ/USD, QNT/USD, ALGO/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
