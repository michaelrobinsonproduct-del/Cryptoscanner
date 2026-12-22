# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T06:02:20.656982+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50985945776
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b73b76c630235ac3bf4187880ebbc424aa4f7211 (atomic ledger/results publication)
**Ledger generation:** 4978 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GEN/USD | 0.0321 | 83.821 | 63.160 | +4.97% | +3.34% | 1.40x | 15.6 | 2026-12-22T06:02:12.537669+00:00 | Not calibrated | STRONG 82/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.313 | 56.524 | 66.962 | +6.64% | -0.41% | 0.16x | 19.3 | 2026-12-22T06:02:12.537669+00:00 | Not calibrated | WEAK 28/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | ONDO/USD | 0.14857 | 54.282 | 55.508 | +0.60% | -0.80% | 1.28x | 7.4 | 2026-12-22T06:02:12.537669+00:00 | Not calibrated | WEAK 37/100 | HIGH 61/100 | Watch | WATCH |
| 4 | BCH/USD | 179.09 | 51.650 | 44.137 | +1.50% | -0.27% | 1.89x | 7.8 | 2026-12-22T06:02:12.537669+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 5 | WLD/USD | 0.2415 | 51.087 | 38.599 | +1.00% | +0.46% | 2.02x | 8.3 | 2026-12-22T06:02:12.537669+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 6 | CAP/USD | 0.09591 | 47.318 | 31.500 | +0.42% | +0.17% | 2.50x | 6.1 | 2026-12-22T06:02:12.537669+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.72933 | 46.455 | 49.803 | +3.53% | -0.03% | 0.68x | 36.8 | 2026-12-22T06:02:12.537669+00:00 | Not calibrated | WEAK 13/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.08178 | 41.309 | 48.707 | +1.89% | -0.12% | 0.32x | 1.2 | 2026-12-22T06:02:12.537669+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | FET/USD | 0.0796 | 36.867 | 34.269 | +0.76% | -0.25% | 1.39x | 12.6 | 2026-12-22T06:02:12.537669+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 10 | DCR/USD | 7.412 | 31.774 | 38.403 | +1.53% | +0.16% | 0.26x | 8.1 | 2026-12-22T06:02:12.537669+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | SYRUP/USD | 0.06195 | 27.516 | 34.984 | +2.26% | -0.54% | 0.53x | 24.2 | 2026-12-22T06:02:12.537669+00:00 | Not calibrated | WEAK 9/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 66.962 | 0.313 | -0.41% | 0.16x |
| 2 | GEN/USD | 63.160 | 0.0321 | +3.34% | 1.40x |
| 3 | ONDO/USD | 55.508 | 0.14857 | -0.80% | 1.28x |
| 4 | DGAI/USD | 49.803 | 0.72933 | -0.03% | 0.68x |
| 5 | CC/USD | 48.707 | 0.08178 | -0.12% | 0.32x |
| 6 | BCH/USD | 44.137 | 179.09 | -0.27% | 1.89x |
| 7 | WLD/USD | 38.599 | 0.2415 | +0.46% | 2.02x |
| 8 | DCR/USD | 38.403 | 7.412 | +0.16% | 0.26x |
| 9 | SYRUP/USD | 34.984 | 0.06195 | -0.54% | 0.53x |
| 10 | FET/USD | 34.269 | 0.0796 | -0.25% | 1.39x |
| 11 | CAP/USD | 31.500 | 0.09591 | +0.17% | 2.50x |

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

- Persisted scans: 4978; predictions: 48436; observations: 3007826.
- Matured sampled outcomes across 1/6/24/48h: 142147; gap abstentions: 48642. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50985945776 · **Generation:** 4978 · **Legacy run:** 50985945776
**Main quote time:** 2026-12-22T06:02:20.656982+00:00 · **Legacy report time:** 2026-12-22T06:02:56.712491+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD ⭐ | 0.0321 | 83.82 | +3.34% | 1.40x | STRONG 92/100 | VERY_HIGH 76/100 | Watch |
| 2 | GRASS/USD | 0.313 | 56.52 | -0.41% | 0.16x | WEAK 28/100 | EXTREME 94/100 | Do nothing |
| 3 | ONDO/USD | 0.14857 | 54.28 | -0.80% | 1.28x | WEAK 37/100 | HIGH 61/100 | Watch |
| 4 | BCH/USD | 179.09 | 51.65 | -0.27% | 1.89x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 5 | WLD/USD ⭐ | 0.2415 | 51.09 | +0.46% | 2.02x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 6 | CAP/USD ⭐ | 0.09591 | 47.32 | +0.17% | 2.50x | STRONG 79/100 | HIGH 67/100 | Watch |
| 7 | DGAI/USD | 0.72933 | 46.45 | -0.03% | 0.68x | WEAK 13/100 | EXTREME 88/100 | Do nothing |
| 8 | CC/USD | 0.08178 | 41.31 | -0.12% | 0.32x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | FET/USD | 0.0796 | 36.87 | -0.25% | 1.39x | WEAK 33/100 | VERY_HIGH 72/100 | Do nothing |
| 10 | DCR/USD | 7.412 | 31.77 | +0.16% | 0.26x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 11 | SYRUP/USD | 0.06195 | 27.52 | -0.54% | 0.53x | WEAK 9/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD ⭐ | 0.0321 | 85.82 | +3.34% | 1.40x | 8138 | STRONG 98/100 | VERY_HIGH 70/100 | Watch |
| 2 | WLD/USD ⭐ | 0.2415 | 42.93 | +0.46% | 2.02x | 3915 | STRONG 86/100 | HIGH 60/100 | Consider small entry |
| 3 | CAP/USD ⭐ | 0.09591 | 34.49 | +0.17% | 2.50x | 3327 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** GEN/USD, WLD/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
