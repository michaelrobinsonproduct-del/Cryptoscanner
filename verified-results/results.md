# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T23:03:41.943431+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46765394686
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 1e0af7991adec383c88143456ba692d0f50c7785 (atomic ledger/results publication)
**Ledger generation:** 2649 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8253 | 112.870 | 96.273 | +10.67% | +1.26% | 2.03x | 7.3 | 2026-12-01T23:03:33.069010+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.2056 | 87.720 | 68.633 | +2.17% | +0.82% | 4.20x | 3.1 | 2026-12-01T23:03:33.069010+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | WLFI/USD | 0.01435 | 84.227 | 78.811 | +9.71% | +0.35% | 1.37x | 7.0 | 2026-12-01T23:03:33.069010+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1058 | 77.550 | 60.160 | +1.93% | +0.48% | 3.92x | 9.5 | 2026-12-01T23:03:33.069010+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XRP/USD | 0.9482 | 76.763 | 59.637 | +0.67% | +0.43% | 6.58x | 0.1 | 2026-12-01T23:03:33.069010+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 59890 | 75.580 | 59.130 | +0.59% | +0.29% | 5.88x | 0.0 | 2026-12-01T23:03:33.069010+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ADA/USD | 0.148684 | 74.034 | 55.386 | +1.02% | +0.73% | 3.67x | 4.1 | 2026-12-01T23:03:33.069010+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | BNB/USD | 566.25 | 68.401 | 52.054 | +2.26% | +0.27% | 3.64x | 1.6 | 2026-12-01T23:03:33.069010+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CAP/USD | 0.095008 | 60.612 | 69.776 | +5.70% | -0.35% | 0.26x | 6.1 | 2026-12-01T23:03:33.069010+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | DOT/USD | 0.6686 | 59.140 | 41.880 | +1.32% | +0.45% | 8.39x | 3.0 | 2026-12-01T23:03:33.069010+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.7245 | 58.263 | 61.046 | +3.80% | -0.20% | 0.82x | 0.6 | 2026-12-01T23:03:33.069010+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | ASTER/USD | 0.48489 | 39.458 | 43.020 | +1.65% | +0.46% | 0.41x | 4.5 | 2026-12-01T23:03:33.069010+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 96.273 | 0.8253 | +1.26% | 2.03x |
| 2 | WLFI/USD | 78.811 | 0.01435 | +0.35% | 1.37x |
| 3 | CAP/USD | 69.776 | 0.095008 | -0.35% | 0.26x |
| 4 | NEAR/USD | 68.633 | 3.2056 | +0.82% | 4.20x |
| 5 | PEARL/USD | 61.046 | 1.7245 | -0.20% | 0.82x |
| 6 | ENA/USD | 60.160 | 0.1058 | +0.48% | 3.92x |
| 7 | XRP/USD | 59.637 | 0.9482 | +0.43% | 6.58x |
| 8 | XBT/USD | 59.130 | 59890 | +0.29% | 5.88x |
| 9 | ADA/USD | 55.386 | 0.148684 | +0.73% | 3.67x |
| 10 | BNB/USD | 52.054 | 566.25 | +0.27% | 3.64x |
| 11 | ASTER/USD | 43.020 | 0.48489 | +0.46% | 0.41x |
| 12 | DOT/USD | 41.880 | 0.6686 | +0.45% | 8.39x |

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

- Persisted scans: 2649; predictions: 23984; observations: 1605875.
- Matured sampled outcomes across 1/6/24/48h: 64403; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 255 (sampled only; not a success-rate estimate).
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

**Writer:** 46765394686 · **Generation:** 2649 · **Legacy run:** 46765394686
**Main quote time:** 2026-12-01T23:03:41.943431+00:00 · **Legacy report time:** 2026-12-01T23:04:35.273824+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8253 | 112.87 | +1.26% | 2.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 3.2056 | 87.72 | +0.82% | 4.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | WLFI/USD ⭐ | 0.01435 | 84.23 | +0.35% | 1.37x | STRONG 97/100 | HIGH 55/100 | Watch |
| 4 | ENA/USD | 0.1058 | 77.55 | +0.48% | 3.92x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD | 0.9482 | 76.76 | +0.43% | 6.58x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD | 59890 | 75.58 | +0.29% | 5.88x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 7 | ADA/USD | 0.148684 | 74.03 | +0.73% | 3.67x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 8 | BNB/USD ⭐ | 566.25 | 68.40 | +0.27% | 3.64x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 9 | CAP/USD | 0.095008 | 60.61 | -0.35% | 0.26x | WEAK 35/100 | VERY_HIGH 81/100 | Watch |
| 10 | DOT/USD | 0.6686 | 59.14 | +0.45% | 8.39x | STRONG 85/100 | HIGH 60/100 | Watch |
| 11 | PEARL/USD | 1.7245 | 58.26 | -0.20% | 0.82x | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | ASTER/USD | 0.48489 | 39.46 | +0.46% | 0.41x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8256 | 92.86 | +1.26% | 2.03x | 14540 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | QNT/USD | 144.63 | 82.57 | +0.79% | 11.29x | 5080 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 3.2079 | 82.52 | +0.82% | 4.20x | 20312 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | WLFI/USD ⭐ | 0.01432 | 77.91 | +0.35% | 1.37x | 7983 | STRONG 94/100 | HIGH 55/100 | Watch |
| 5 | BNB/USD ⭐ | 566.25 | 73.65 | +0.27% | 3.64x | 3940 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD, NEAR/USD, WLFI/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
