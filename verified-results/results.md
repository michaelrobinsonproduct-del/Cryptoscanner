# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T05:31:19.582886+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49071462800
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5089dfa3eadf37321787e3c90cc26b69cf681da3 (atomic ledger/results publication)
**Ledger generation:** 3974 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.0561 | 103.926 | 81.976 | +7.12% | +1.39% | 11.98x | 7.2 | 2026-12-13T05:31:11.021915+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 734.09 | 87.006 | 71.090 | +2.82% | +0.18% | 8.42x | 7.2 | 2026-12-13T05:31:11.021915+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5387 | 86.040 | 69.320 | +2.65% | +0.34% | 3.03x | 4.7 | 2026-12-13T05:31:11.021915+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 58.33 | 83.575 | 68.489 | +2.17% | +0.02% | 12.24x | 3.4 | 2026-12-13T05:31:11.021915+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1486.81 | 83.315 | 68.332 | +2.01% | -0.00% | 15.47x | 1.5 | 2026-12-13T05:31:11.021915+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 48445.9 | 82.361 | 67.389 | +1.77% | -0.01% | 25.54x | 0.0 | 2026-12-13T05:31:11.021915+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 7 | VVV/USD | 23.399 | 81.699 | 67.033 | +5.08% | +0.62% | 2.16x | 10.7 | 2026-12-13T05:31:11.021915+00:00 | Not calibrated | STRONG 91/100 | HIGH 61/100 | Consider small entry | WATCH |
| 8 | XRP/USD | 0.79061 | 80.971 | 66.338 | +1.73% | -0.07% | 6.97x | 1.5 | 2026-12-13T05:31:11.021915+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HYPE/USD | 61.32 | 80.631 | 76.673 | +3.42% | +0.33% | 1.23x | 1.6 | 2026-12-13T05:31:11.021915+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LINK/USD | 7.27495 | 74.071 | 58.329 | +2.08% | +0.15% | 5.38x | 4.0 | 2026-12-13T05:31:11.021915+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 11 | BNB/USD | 456.42 | 59.476 | 44.574 | +1.48% | -0.02% | 4.35x | 2.6 | 2026-12-13T05:31:11.021915+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 12 | TNSR/USD | 0.01745 | 55.034 | 67.938 | +9.27% | -1.24% | 0.33x | 17.2 | 2026-12-13T05:31:11.021915+00:00 | Not calibrated | WEAK 28/100 | EXTREME 98/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | UNI/USD | 81.976 | 4.0561 | +1.39% | 11.98x |
| 2 | HYPE/USD | 76.673 | 61.32 | +0.33% | 1.23x |
| 3 | ZEC/USD | 71.090 | 734.09 | +0.18% | 8.42x |
| 4 | NEAR/USD | 69.320 | 2.5387 | +0.34% | 3.03x |
| 5 | SOL/USD | 68.489 | 58.33 | +0.02% | 12.24x |
| 6 | ETH/USD | 68.332 | 1486.81 | -0.00% | 15.47x |
| 7 | TNSR/USD | 67.938 | 0.01745 | -1.24% | 0.33x |
| 8 | XBT/USD | 67.389 | 48445.9 | -0.01% | 25.54x |
| 9 | VVV/USD | 67.033 | 23.399 | +0.62% | 2.16x |
| 10 | XRP/USD | 66.338 | 0.79061 | -0.07% | 6.97x |
| 11 | LINK/USD | 58.329 | 7.27495 | +0.15% | 5.38x |
| 12 | BNB/USD | 44.574 | 456.42 | -0.02% | 4.35x |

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

- Persisted scans: 3974; predictions: 37916; observations: 2404704.
- Matured sampled outcomes across 1/6/24/48h: 110815; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 899 (sampled only; not a success-rate estimate).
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

**Writer:** 49071462800 · **Generation:** 3974 · **Legacy run:** 49071462800
**Main quote time:** 2026-12-13T05:31:19.582886+00:00 · **Legacy report time:** 2026-12-13T05:32:00.098678+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.0561 | 103.93 | +1.39% | 11.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 734.09 | 87.01 | +0.18% | 8.42x | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.5387 | 86.04 | +0.34% | 3.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD | 58.33 | 83.57 | +0.02% | 12.24x | STRONG 87/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1486.81 | 83.32 | -0.00% | 15.47x | STRONG 72/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 48445.9 | 82.36 | -0.01% | 25.54x | STRONG 71/100 | HIGH 61/100 | Watch |
| 7 | VVV/USD ⭐ | 23.399 | 81.70 | +0.62% | 2.16x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 8 | XRP/USD | 0.79061 | 80.97 | -0.07% | 6.97x | STRONG 70/100 | HIGH 61/100 | Watch |
| 9 | HYPE/USD ⭐ | 61.32 | 80.63 | +0.33% | 1.23x | STRONG 85/100 | HIGH 62/100 | Watch |
| 10 | LINK/USD | 7.27495 | 74.07 | +0.15% | 5.38x | STRONG 82/100 | HIGH 55/100 | Watch |
| 11 | BNB/USD | 456.42 | 59.48 | -0.02% | 4.35x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 12 | TNSR/USD | 0.01745 | 55.03 | -1.24% | 0.33x | WEAK 28/100 | EXTREME 98/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.0518 | 90.69 | +1.39% | 11.98x | 7155 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 61.28 | 86.77 | +0.33% | 1.23x | 6959 | STRONG 88/100 | HIGH 62/100 | Watch |
| 3 | VVV/USD ⭐ | 23.399 | 80.58 | +0.62% | 2.16x | 3839 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD ⭐ | 2.5368 | 79.84 | +0.34% | 3.03x | 8334 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD ⭐ | 733.37 | 78.12 | +0.18% | 8.42x | 12793 | STRONG 94/100 | HIGH 55/100 | Watch |

**Same-run overlap:** UNI/USD, ZEC/USD, NEAR/USD, VVV/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
