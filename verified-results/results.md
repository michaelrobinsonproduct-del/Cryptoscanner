# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T23:39:05.324205+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51198961103
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 591d3364c7207fac1c080263fd1791d21efafaf8 (atomic ledger/results publication)
**Ledger generation:** 5082 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48040.2 | 94.722 | 99.990 | +6.76% | -0.54% | 0.75x | 0.0 | 2026-12-22T23:38:58.446412+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | QNT/USD | 124.56 | 93.216 | 80.260 | +7.69% | -0.41% | 11.65x | 8.9 | 2026-12-22T23:38:58.446412+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0509573 | 90.822 | 99.509 | +6.84% | -0.48% | 0.37x | 1.0 | 2026-12-22T23:38:58.446412+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.15771 | 88.739 | 92.463 | +6.79% | -0.43% | 0.84x | 14.0 | 2026-12-22T23:38:58.446412+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | HYPE/USD | 68.6 | 88.342 | 90.383 | +5.26% | -0.49% | 1.04x | 2.9 | 2026-12-22T23:38:58.446412+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 60.56 | 80.882 | 85.449 | +4.47% | -0.72% | 0.90x | 1.7 | 2026-12-22T23:38:58.446412+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ETH/USD | 1547.53 | 79.916 | 84.065 | +4.16% | -0.56% | 0.87x | 0.1 | 2026-12-22T23:38:58.446412+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ADA/USD | 0.130218 | 79.017 | 75.603 | +3.46% | -0.54% | 1.61x | 7.2 | 2026-12-22T23:38:58.446412+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5763 | 78.881 | 75.538 | +3.06% | -0.48% | 1.58x | 1.7 | 2026-12-22T23:38:58.446412+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.77969 | 77.636 | 78.564 | +3.46% | -0.18% | 1.00x | 1.3 | 2026-12-22T23:38:58.446412+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 11 | CC/USD | 0.08416 | 72.311 | 76.249 | +4.86% | +0.11% | 0.55x | 1.2 | 2026-12-22T23:38:58.446412+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 460.82 | 64.597 | 74.356 | +4.50% | -0.12% | 0.08x | 2.0 | 2026-12-22T23:38:58.446412+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 48040.2 | -0.54% | 0.75x |
| 2 | XDG/USD | 99.509 | 0.0509573 | -0.48% | 0.37x |
| 3 | ONDO/USD | 92.463 | 0.15771 | -0.43% | 0.84x |
| 4 | HYPE/USD | 90.383 | 68.6 | -0.49% | 1.04x |
| 5 | SOL/USD | 85.449 | 60.56 | -0.72% | 0.90x |
| 6 | ETH/USD | 84.065 | 1547.53 | -0.56% | 0.87x |
| 7 | QNT/USD | 80.260 | 124.56 | -0.41% | 11.65x |
| 8 | XRP/USD | 78.564 | 0.77969 | -0.18% | 1.00x |
| 9 | CC/USD | 76.249 | 0.08416 | +0.11% | 0.55x |
| 10 | ADA/USD | 75.603 | 0.130218 | -0.54% | 1.61x |
| 11 | SUI/USD | 75.538 | 0.5763 | -0.48% | 1.58x |
| 12 | BNB/USD | 74.356 | 460.82 | -0.12% | 0.08x |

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

- Persisted scans: 5082; predictions: 49609; observations: 3069577.
- Matured sampled outcomes across 1/6/24/48h: 144859; gap abstentions: 49373. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1011 (sampled only; not a success-rate estimate).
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

**Writer:** 51198961103 · **Generation:** 5082 · **Legacy run:** 51198961103
**Main quote time:** 2026-12-22T23:39:05.324205+00:00 · **Legacy report time:** 2026-12-22T23:39:59.364455+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 48040.2 | 94.72 | -0.54% | 0.75x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 2 | QNT/USD | 124.56 | 93.22 | -0.41% | 11.65x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD | 0.0509573 | 90.82 | -0.48% | 0.37x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 4 | ONDO/USD | 0.15771 | 88.74 | -0.43% | 0.84x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 5 | HYPE/USD | 68.6 | 88.34 | -0.49% | 1.04x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 60.56 | 80.88 | -0.72% | 0.90x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 7 | ETH/USD | 1547.53 | 79.92 | -0.56% | 0.87x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 8 | ADA/USD | 0.130218 | 79.02 | -0.54% | 1.61x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | SUI/USD | 0.5763 | 78.88 | -0.48% | 1.58x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.77969 | 77.64 | -0.18% | 1.00x | WEAK 44/100 | HIGH 68/100 | Watch |
| 11 | CC/USD | 0.08416 | 72.31 | +0.11% | 0.55x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 460.82 | 64.60 | -0.12% | 0.08x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
