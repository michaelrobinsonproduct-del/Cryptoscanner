# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T13:35:10.143758+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48979956252
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 950c7d5e112dcb64d3cc745b9953db9dd6f4ee21 (atomic ledger/results publication)
**Ledger generation:** 3904 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47837.9 | 84.966 | 68.491 | +1.93% | +0.29% | 5.67x | 0.0 | 2026-12-12T13:35:02.590474+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 745.1 | 80.548 | 80.415 | +3.93% | +0.47% | 0.78x | 4.2 | 2026-12-12T13:35:02.590474+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1336 | 72.681 | 72.525 | +11.80% | +0.15% | 0.94x | 7.5 | 2026-12-12T13:35:02.590474+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | AVAX/USD | 5.818 | 70.716 | 55.302 | +2.43% | +0.14% | 2.47x | 5.2 | 2026-12-12T13:35:02.590474+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5833 | 68.606 | 52.747 | +1.06% | +0.17% | 2.58x | 3.4 | 2026-12-12T13:35:02.590474+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | FLR/USD | 0.00424 | 68.076 | 64.765 | +5.66% | +0.24% | 1.21x | 11.8 | 2026-12-12T13:35:02.590474+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | VVV/USD | 22.264 | 67.381 | 50.352 | +1.82% | +0.41% | 5.45x | 8.1 | 2026-12-12T13:35:02.590474+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1467.97 | 66.302 | 64.228 | +1.32% | +0.16% | 1.13x | 0.1 | 2026-12-12T13:35:02.590474+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LTC/USD | 38.92 | 66.206 | 58.423 | +0.67% | +0.39% | 1.58x | 2.6 | 2026-12-12T13:35:02.590474+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TRX/USD | 0.271208 | 61.977 | 47.818 | +1.33% | -0.17% | 3.00x | 2.9 | 2026-12-12T13:35:02.590474+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 11 | BNB/USD | 450.92 | 59.093 | 43.516 | +1.21% | +0.12% | 15.06x | 3.8 | 2026-12-12T13:35:02.590474+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XRP/USD | 0.78365 | 59.083 | 63.581 | +1.24% | +0.12% | 0.49x | 0.1 | 2026-12-12T13:35:02.590474+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 80.415 | 745.1 | +0.47% | 0.78x |
| 2 | PONS/USD | 72.525 | 0.1336 | +0.15% | 0.94x |
| 3 | XBT/USD | 68.491 | 47837.9 | +0.29% | 5.67x |
| 4 | FLR/USD | 64.765 | 0.00424 | +0.24% | 1.21x |
| 5 | ETH/USD | 64.228 | 1467.97 | +0.16% | 1.13x |
| 6 | XRP/USD | 63.581 | 0.78365 | +0.12% | 0.49x |
| 7 | LTC/USD | 58.423 | 38.92 | +0.39% | 1.58x |
| 8 | AVAX/USD | 55.302 | 5.818 | +0.14% | 2.47x |
| 9 | SUI/USD | 52.747 | 0.5833 | +0.17% | 2.58x |
| 10 | VVV/USD | 50.352 | 22.264 | +0.41% | 5.45x |
| 11 | TRX/USD | 47.818 | 0.271208 | -0.17% | 3.00x |
| 12 | BNB/USD | 43.516 | 450.92 | +0.12% | 15.06x |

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

- Persisted scans: 3904; predictions: 37085; observations: 2362589.
- Matured sampled outcomes across 1/6/24/48h: 107444; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 823 (sampled only; not a success-rate estimate).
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

**Writer:** 48979956252 · **Generation:** 3904 · **Legacy run:** 48979956252
**Main quote time:** 2026-12-12T13:35:10.143758+00:00 · **Legacy report time:** 2026-12-12T13:35:45.057862+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47837.9 | 84.97 | +0.29% | 5.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 745.1 | 80.55 | +0.47% | 0.78x | STRONG 70/100 | HIGH 62/100 | Watch |
| 3 | PONS/USD | 0.1336 | 72.68 | +0.15% | 0.94x | MODERATE 56/100 | VERY_HIGH 74/100 | Watch |
| 4 | AVAX/USD ⭐ | 5.818 | 70.72 | +0.14% | 2.47x | STRONG 90/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.5833 | 68.61 | +0.17% | 2.58x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | FLR/USD ⭐ | 0.00424 | 68.08 | +0.24% | 1.21x | STRONG 74/100 | VERY_HIGH 80/100 | Watch |
| 7 | VVV/USD | 22.264 | 67.38 | +0.41% | 5.45x | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | ETH/USD ⭐ | 1467.97 | 66.30 | +0.16% | 1.13x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 9 | LTC/USD | 38.92 | 66.21 | +0.39% | 1.58x | STRONG 78/100 | HIGH 55/100 | Watch |
| 10 | TRX/USD | 0.271208 | 61.98 | -0.17% | 3.00x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 11 | BNB/USD | 450.92 | 59.09 | +0.12% | 15.06x | STRONG 75/100 | HIGH 55/100 | Watch |
| 12 | XRP/USD | 0.78365 | 59.08 | +0.12% | 0.49x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47809.6 | 83.26 | +0.29% | 5.67x | 147137 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD | 0.099 | 73.12 | +0.20% | 5.67x | 3782 | STRONG 82/100 | HIGH 67/100 | Consider small entry |
| 3 | DGAI/USD | 0.7908 | 69.11 | +0.48% | 1.41x | 37068 | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | AVAX/USD ⭐ | 5.815 | 68.02 | +0.14% | 2.47x | 4395 | STRONG 89/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD ⭐ | 1467.09 | 68.00 | +0.16% | 1.13x | 33312 | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | FLR/USD ⭐ | 0.00424 | 63.37 | +0.24% | 1.21x | 1580 | STRONG 72/100 | VERY_HIGH 80/100 | Watch |
| 7 | SUI/USD ⭐ | 0.5833 | 63.32 | +0.17% | 2.58x | 3995 | STRONG 87/100 | HIGH 55/100 | Watch |
| 8 | XDG/USD | 0.0477881 | 57.21 | +0.38% | 1.54x | 4172 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, AVAX/USD, SUI/USD, FLR/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
