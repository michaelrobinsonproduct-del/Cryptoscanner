# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T02:19:43.469442+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52661142855
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1b36950b68f7b4da2bf2f0fe607ad2652a3c345e (atomic ledger/results publication)
**Ledger generation:** 5882 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06255 | 93.850 | 81.380 | +6.60% | +2.03% | 1.23x | 19.2 | 2026-12-30T02:19:34.630897+00:00 | Not calibrated | STRONG 77/100 | HIGH 68/100 | Watch | WATCH |
| 2 | CC/USD | 0.09286 | 75.528 | 76.275 | +3.66% | -0.69% | 1.27x | 1.1 | 2026-12-30T02:19:34.630897+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZAMA/USD | 0.03255 | 68.981 | 72.231 | +5.89% | +0.28% | 0.54x | 3.1 | 2026-12-30T02:19:34.630897+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | VVV/USD | 36.462 | 64.409 | 68.113 | +2.27% | +0.40% | 0.43x | 5.5 | 2026-12-30T02:19:34.630897+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04171 | 61.184 | 59.492 | +2.21% | +0.02% | 1.16x | 4.8 | 2026-12-30T02:19:34.630897+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 48169.7 | 57.639 | 57.128 | +0.31% | +0.07% | 1.02x | 0.0 | 2026-12-30T02:19:34.630897+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TAO/USD | 178.4214 | 53.361 | 56.687 | +0.73% | -0.74% | 1.04x | 6.8 | 2026-12-30T02:19:34.630897+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.3004 | 51.500 | 58.373 | +0.92% | -0.63% | 0.63x | 6.1 | 2026-12-30T02:19:34.630897+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XMR/USD | 397.75 | 50.114 | 43.252 | +0.41% | -0.09% | 1.73x | 6.8 | 2026-12-30T02:19:34.630897+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ZEC/USD | 869.95 | 49.858 | 57.352 | +0.59% | -0.31% | 0.40x | 3.6 | 2026-12-30T02:19:34.630897+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | PENGU/USD | 0.003314 | 44.234 | 47.850 | +1.13% | -1.20% | 1.24x | 6.0 | 2026-12-30T02:19:34.630897+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 12 | PONS/USD | 0.123 | 35.843 | 33.243 | +0.90% | -0.08% | 1.30x | 8.1 | 2026-12-30T02:19:34.630897+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 81.380 | 0.06255 | +2.03% | 1.23x |
| 2 | CC/USD | 76.275 | 0.09286 | -0.69% | 1.27x |
| 3 | ZAMA/USD | 72.231 | 0.03255 | +0.28% | 0.54x |
| 4 | VVV/USD | 68.113 | 36.462 | +0.40% | 0.43x |
| 5 | NIGHT/USD | 59.492 | 0.04171 | +0.02% | 1.16x |
| 6 | NEAR/USD | 58.373 | 2.3004 | -0.63% | 0.63x |
| 7 | ZEC/USD | 57.352 | 869.95 | -0.31% | 0.40x |
| 8 | XBT/USD | 57.128 | 48169.7 | +0.07% | 1.02x |
| 9 | TAO/USD | 56.687 | 178.4214 | -0.74% | 1.04x |
| 10 | PENGU/USD | 47.850 | 0.003314 | -1.20% | 1.24x |
| 11 | XMR/USD | 43.252 | 397.75 | -0.09% | 1.73x |
| 12 | PONS/USD | 33.243 | 0.123 | -0.08% | 1.30x |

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

- Persisted scans: 5882; predictions: 56618; observations: 3552191.
- Matured sampled outcomes across 1/6/24/48h: 172510; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1157 (sampled only; not a success-rate estimate).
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

**Writer:** 52661142855 · **Generation:** 5882 · **Legacy run:** 52661142855
**Main quote time:** 2026-12-30T02:19:43.469442+00:00 · **Legacy report time:** 2026-12-30T02:20:17.564375+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06255 | 93.85 | +2.03% | 1.23x | STRONG 77/100 | HIGH 68/100 | Watch |
| 2 | CC/USD | 0.09286 | 75.53 | -0.69% | 1.27x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 3 | ZAMA/USD | 0.03255 | 68.98 | +0.28% | 0.54x | MODERATE 64/100 | VERY_HIGH 75/100 | Watch |
| 4 | VVV/USD | 36.462 | 64.41 | +0.40% | 0.43x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.04171 | 61.18 | +0.02% | 1.16x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD | 48169.7 | 57.64 | +0.07% | 1.02x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 7 | TAO/USD | 178.4214 | 53.36 | -0.74% | 1.04x | WEAK 37/100 | HIGH 68/100 | Watch |
| 8 | NEAR/USD | 2.3004 | 51.50 | -0.63% | 0.63x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XMR/USD | 397.75 | 50.11 | -0.09% | 1.73x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 10 | ZEC/USD | 869.95 | 49.86 | -0.31% | 0.40x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | PENGU/USD | 0.003314 | 44.23 | -1.20% | 1.24x | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing |
| 12 | PONS/USD | 0.123 | 35.84 | -0.08% | 1.30x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04176 | 64.46 | +0.89% | 1.48x | 24986 | STRONG 82/100 | HIGH 61/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
