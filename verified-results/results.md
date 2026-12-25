# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T09:32:31.538665+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51762553904
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 61b921d6b43445674d6eb842aab379b29cbf2d26 (atomic ledger/results publication)
**Ledger generation:** 5364 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0391 | 93.327 | 91.552 | +7.68% | -0.03% | 1.19x | 2.6 | 2026-12-25T09:32:23.921008+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XBT/USD | 50082.7 | 74.661 | 67.795 | +1.83% | +0.19% | 1.59x | 0.0 | 2026-12-25T09:32:23.921008+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0506391 | 74.065 | 61.236 | +0.92% | +0.11% | 2.23x | 0.5 | 2026-12-25T09:32:23.921008+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.68863 | 71.887 | 70.232 | +4.62% | +0.40% | 0.97x | 10.3 | 2026-12-25T09:32:23.921008+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CC/USD | 0.08461 | 70.139 | 54.370 | +2.56% | +0.15% | 2.87x | 1.2 | 2026-12-25T09:32:23.921008+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5962 | 65.847 | 68.803 | +2.21% | +0.44% | 0.49x | 3.4 | 2026-12-25T09:32:23.921008+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1594.29 | 62.771 | 69.446 | +2.17% | +0.21% | 0.23x | 1.5 | 2026-12-25T09:32:23.921008+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2828 | 61.923 | 64.910 | +1.70% | +0.32% | 0.54x | 3.9 | 2026-12-25T09:32:23.921008+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.81975 | 57.235 | 62.980 | +1.15% | +0.13% | 0.36x | 0.1 | 2026-12-25T09:32:23.921008+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ZEC/USD | 819.51 | 56.320 | 63.295 | +1.40% | +0.34% | 0.13x | 3.1 | 2026-12-25T09:32:23.921008+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LINK/USD | 7.97964 | 50.091 | 58.932 | +0.72% | +0.10% | 0.07x | 1.1 | 2026-12-25T09:32:23.921008+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XLM/USD | 0.12052 | 49.864 | 54.223 | +0.55% | +0.14% | 0.50x | 0.1 | 2026-12-25T09:32:23.921008+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 91.552 | 0.0391 | -0.03% | 1.19x |
| 2 | DGAI/USD | 70.232 | 0.68863 | +0.40% | 0.97x |
| 3 | ETH/USD | 69.446 | 1594.29 | +0.21% | 0.23x |
| 4 | SUI/USD | 68.803 | 0.5962 | +0.44% | 0.49x |
| 5 | XBT/USD | 67.795 | 50082.7 | +0.19% | 1.59x |
| 6 | NEAR/USD | 64.910 | 2.2828 | +0.32% | 0.54x |
| 7 | ZEC/USD | 63.295 | 819.51 | +0.34% | 0.13x |
| 8 | XRP/USD | 62.980 | 0.81975 | +0.13% | 0.36x |
| 9 | XDG/USD | 61.236 | 0.0506391 | +0.11% | 2.23x |
| 10 | LINK/USD | 58.932 | 7.97964 | +0.10% | 0.07x |
| 11 | CC/USD | 54.370 | 0.08461 | +0.15% | 2.87x |
| 12 | XLM/USD | 54.223 | 0.12052 | +0.14% | 0.50x |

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

- Persisted scans: 5364; predictions: 52066; observations: 3239302.
- Matured sampled outcomes across 1/6/24/48h: 154890; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51762553904 · **Generation:** 5364 · **Legacy run:** 51762553904
**Main quote time:** 2026-12-25T09:32:31.538665+00:00 · **Legacy report time:** 2026-12-25T09:33:00.960714+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.0391 | 93.33 | -0.03% | 1.19x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 2 | XBT/USD ⭐ | 50082.7 | 74.66 | +0.19% | 1.59x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0506391 | 74.07 | +0.11% | 2.23x | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | DGAI/USD | 0.68863 | 71.89 | +0.40% | 0.97x | MODERATE 61/100 | HIGH 68/100 | Watch |
| 5 | CC/USD ⭐ | 0.08461 | 70.14 | +0.15% | 2.87x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | SUI/USD | 0.5962 | 65.85 | +0.44% | 0.49x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1594.29 | 62.77 | +0.21% | 0.23x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 8 | NEAR/USD | 2.2828 | 61.92 | +0.32% | 0.54x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.81975 | 57.24 | +0.13% | 0.36x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | ZEC/USD | 819.51 | 56.32 | +0.34% | 0.13x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 11 | LINK/USD | 7.97964 | 50.09 | +0.10% | 0.07x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 12 | XLM/USD | 0.12052 | 49.86 | +0.14% | 0.50x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD | 0.02541 | 79.99 | +0.12% | 5.85x | 3240 | STRONG 80/100 | HIGH 66/100 | Watch |
| 2 | CC/USD ⭐ | 0.08461 | 77.52 | +0.15% | 2.87x | 7178 | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 50071.7 | 76.58 | +0.19% | 1.59x | 175757 | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0506679 | 68.04 | +0.11% | 2.23x | 18641 | STRONG 89/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, XDG/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
