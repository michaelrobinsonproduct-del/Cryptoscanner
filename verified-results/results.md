# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T14:02:03.321380+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50309243205
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fa8d87643bfd329b6a8e73de56fb3aa616a51c05 (atomic ledger/results publication)
**Ledger generation:** 4591 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.39 | 78.431 | 63.274 | +1.41% | +0.03% | 4.46x | 3.2 | 2026-12-18T14:01:54.880397+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LINK/USD | 7.51658 | 73.859 | 57.681 | +0.90% | +0.24% | 3.95x | 3.1 | 2026-12-18T14:01:54.880397+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 26.807 | 66.516 | 55.672 | +2.76% | +2.21% | 0.98x | 23.5 | 2026-12-18T14:01:54.880397+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | MON/USD | 0.00811 | 66.012 | 50.794 | +1.76% | +1.12% | 1.96x | 24.7 | 2026-12-18T14:01:54.880397+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 5 | CC/USD | 0.0751 | 59.978 | 55.214 | +2.61% | +0.36% | 1.30x | 5.3 | 2026-12-18T14:01:54.880397+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 6 | VELO/USD | 0.001481 | 58.341 | 61.336 | +6.39% | -0.47% | 0.93x | 33.8 | 2026-12-18T14:01:54.880397+00:00 | Not calibrated | WEAK 24/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | TRX/USD | 0.280279 | 55.346 | 45.637 | +0.74% | +0.10% | 1.92x | 1.2 | 2026-12-18T14:01:54.880397+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.00261 | 54.134 | 59.977 | +3.57% | -0.27% | 0.55x | 7.7 | 2026-12-18T14:01:54.880397+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PONS/USD | 0.14 | 43.286 | 33.108 | +1.30% | +2.33% | 0.85x | 14.3 | 2026-12-18T14:01:54.880397+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 10 | QNT/USD | 115.72 | 31.890 | 39.279 | +0.29% | +0.03% | 0.25x | 6.1 | 2026-12-18T14:01:54.880397+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AUD/USD | 0.64629 | 31.780 | 40.648 | +0.26% | -0.02% | 0.12x | 1.2 | 2026-12-18T14:01:54.880397+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 63.274 | 63.39 | +0.03% | 4.46x |
| 2 | VELO/USD | 61.336 | 0.001481 | -0.47% | 0.93x |
| 3 | PUMP/USD | 59.977 | 0.00261 | -0.27% | 0.55x |
| 4 | LINK/USD | 57.681 | 7.51658 | +0.24% | 3.95x |
| 5 | VVV/USD | 55.672 | 26.807 | +2.21% | 0.98x |
| 6 | CC/USD | 55.214 | 0.0751 | +0.36% | 1.30x |
| 7 | MON/USD | 50.794 | 0.00811 | +1.12% | 1.96x |
| 8 | TRX/USD | 45.637 | 0.280279 | +0.10% | 1.92x |
| 9 | AUD/USD | 40.648 | 0.64629 | -0.02% | 0.12x |
| 10 | QNT/USD | 39.279 | 115.72 | +0.03% | 0.25x |
| 11 | PONS/USD | 33.108 | 0.14 | +2.33% | 0.85x |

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

- Persisted scans: 4591; predictions: 44958; observations: 2774525.
- Matured sampled outcomes across 1/6/24/48h: 134501; gap abstentions: 41327. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50309243205 · **Generation:** 4591 · **Legacy run:** 50309243205
**Main quote time:** 2026-12-18T14:02:03.321380+00:00 · **Legacy report time:** 2026-12-18T14:02:37.253603+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 63.39 | 78.43 | +0.03% | 4.46x | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD ⭐ | 7.51658 | 73.86 | +0.24% | 3.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 26.807 | 66.52 | +2.21% | 0.98x | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |
| 4 | MON/USD ⭐ | 0.00811 | 66.01 | +1.12% | 1.96x | STRONG 78/100 | HIGH 67/100 | Consider small entry |
| 5 | CC/USD ⭐ | 0.0751 | 59.98 | +0.36% | 1.30x | STRONG 75/100 | HIGH 55/100 | Watch |
| 6 | VELO/USD | 0.001481 | 58.34 | -0.47% | 0.93x | WEAK 24/100 | EXTREME 85/100 | Do nothing |
| 7 | TRX/USD ⭐ | 0.280279 | 55.35 | +0.10% | 1.92x | STRONG 73/100 | HIGH 55/100 | Watch |
| 8 | PUMP/USD | 0.00261 | 54.13 | -0.27% | 0.55x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PONS/USD | 0.14 | 43.29 | +2.33% | 0.85x | MODERATE 47/100 | VERY_HIGH 80/100 | Watch |
| 10 | QNT/USD | 115.72 | 31.89 | +0.03% | 0.25x | WEAK 36/100 | VERY_HIGH 70/100 | Watch |
| 11 | AUD/USD | 0.64629 | 31.78 | -0.02% | 0.12x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0751 | 73.68 | +0.36% | 1.30x | 7457 | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD ⭐ | 7.5153 | 62.19 | +0.24% | 3.95x | 5875 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | MON/USD ⭐ | 0.0081 | 61.32 | +1.12% | 1.96x | 11227 | STRONG 81/100 | HIGH 61/100 | Consider small entry |
| 4 | TRX/USD ⭐ | 0.280259 | 52.16 | +0.10% | 1.92x | 4628 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD, MON/USD, CC/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
