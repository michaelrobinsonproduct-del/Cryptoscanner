# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T09:47:20.440872+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51025523655
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6daaa6d5e2ab6a5697498891188b3415d36cb9f9 (atomic ledger/results publication)
**Ledger generation:** 5001 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLD/USD | 0.2572 | 86.954 | 78.145 | +7.57% | +0.27% | 1.74x | 7.8 | 2026-12-22T09:47:12.728058+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ONDO/USD | 0.15603 | 86.786 | 90.728 | +5.65% | -0.42% | 0.81x | 7.7 | 2026-12-22T09:47:12.728058+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 3 | CC/USD | 0.08539 | 82.818 | 79.740 | +6.39% | +0.29% | 1.16x | 4.7 | 2026-12-22T09:47:12.728058+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 4 | HYPE/USD | 65.64 | 73.600 | 58.523 | +0.72% | +0.02% | 24.42x | 3.0 | 2026-12-22T09:47:12.728058+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | INJ/USD | 5.002 | 61.658 | 47.956 | +1.98% | -0.26% | 18.14x | 4.0 | 2026-12-22T09:47:12.728058+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 6 | XBT/USD | 45388.9 | 58.871 | 61.073 | +0.87% | -0.45% | 1.01x | 0.0 | 2026-12-22T09:47:12.728058+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ZEC/USD | 614.62 | 57.781 | 59.635 | +0.88% | -0.51% | 1.07x | 3.1 | 2026-12-22T09:47:12.728058+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.09924 | 54.994 | 69.643 | +2.96% | -1.69% | 0.38x | 12.1 | 2026-12-22T09:47:12.728058+00:00 | Not calibrated | WEAK 27/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | DGAI/USD | 0.72799 | 51.396 | 52.520 | +3.34% | -0.19% | 0.98x | 28.8 | 2026-12-22T09:47:12.728058+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | VVV/USD | 29.455 | 48.466 | 55.013 | +1.19% | -0.24% | 0.47x | 6.8 | 2026-12-22T09:47:12.728058+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ENSO/USD | 0.3394 | 48.012 | 53.657 | +5.47% | +0.53% | 0.17x | 32.4 | 2026-12-22T09:47:12.728058+00:00 | Not calibrated | WEAK 44/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | BNB/USD | 442.61 | 43.866 | 36.980 | +0.37% | -0.47% | 1.92x | 2.3 | 2026-12-22T09:47:12.728058+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 90.728 | 0.15603 | -0.42% | 0.81x |
| 2 | CC/USD | 79.740 | 0.08539 | +0.29% | 1.16x |
| 3 | WLD/USD | 78.145 | 0.2572 | +0.27% | 1.74x |
| 4 | ALGO/USD | 69.643 | 0.09924 | -1.69% | 0.38x |
| 5 | XBT/USD | 61.073 | 45388.9 | -0.45% | 1.01x |
| 6 | ZEC/USD | 59.635 | 614.62 | -0.51% | 1.07x |
| 7 | HYPE/USD | 58.523 | 65.64 | +0.02% | 24.42x |
| 8 | VVV/USD | 55.013 | 29.455 | -0.24% | 0.47x |
| 9 | ENSO/USD | 53.657 | 0.3394 | +0.53% | 0.17x |
| 10 | DGAI/USD | 52.520 | 0.72799 | -0.19% | 0.98x |
| 11 | INJ/USD | 47.956 | 5.002 | -0.26% | 18.14x |
| 12 | BNB/USD | 36.980 | 442.61 | -0.47% | 1.92x |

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

- Persisted scans: 5001; predictions: 48667; observations: 3021711.
- Matured sampled outcomes across 1/6/24/48h: 142584; gap abstentions: 48769. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51025523655 · **Generation:** 5001 · **Legacy run:** 51025523655
**Main quote time:** 2026-12-22T09:47:20.440872+00:00 · **Legacy report time:** 2026-12-22T09:47:54.820963+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2572 | 86.95 | +0.27% | 1.74x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | ONDO/USD | 0.15603 | 86.79 | -0.42% | 0.81x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 3 | CC/USD ⭐ | 0.08539 | 82.82 | +0.29% | 1.16x | STRONG 86/100 | HIGH 62/100 | Watch |
| 4 | HYPE/USD | 65.64 | 73.60 | +0.02% | 24.42x | STRONG 82/100 | HIGH 55/100 | Watch |
| 5 | INJ/USD | 5.002 | 61.66 | -0.26% | 18.14x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 6 | XBT/USD | 45388.9 | 58.87 | -0.45% | 1.01x | WEAK 39/100 | HIGH 68/100 | Watch |
| 7 | ZEC/USD | 614.62 | 57.78 | -0.51% | 1.07x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | ALGO/USD | 0.09924 | 54.99 | -1.69% | 0.38x | WEAK 27/100 | EXTREME 86/100 | Do nothing |
| 9 | DGAI/USD | 0.72799 | 51.40 | -0.19% | 0.98x | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | VVV/USD | 29.455 | 48.47 | -0.24% | 0.47x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ENSO/USD | 0.3394 | 48.01 | +0.53% | 0.17x | WEAK 44/100 | EXTREME 94/100 | Do nothing |
| 12 | BNB/USD | 442.61 | 43.87 | -0.47% | 1.92x | WEAK 42/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2572 | 78.02 | +0.27% | 1.74x | 4745 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08553 | 75.94 | +0.29% | 1.16x | 5784 | STRONG 83/100 | HIGH 62/100 | Watch |
| 3 | TRX/USD | 0.278053 | 54.98 | +0.07% | 2.17x | 5838 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** WLD/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
