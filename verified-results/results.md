# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T15:58:19.311948+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51101974066
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 45b8a927b09059a09d32b6de48511c2968878f2d (atomic ledger/results publication)
**Ledger generation:** 5038 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.08559 | 114.908 | 82.776 | +6.64% | +3.43% | 5.83x | 7.0 | 2026-12-22T15:58:11.510484+00:00 | Not calibrated | STRONG 100/100 | HIGH 65/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10471 | 105.841 | 92.840 | +8.63% | +2.06% | 1.27x | 14.3 | 2026-12-22T15:58:11.510484+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.15251 | 75.756 | 74.286 | +3.27% | +1.03% | 0.63x | 7.2 | 2026-12-22T15:58:11.510484+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 610.77 | 68.292 | 53.973 | +0.25% | -0.14% | 3.79x | 5.6 | 2026-12-22T15:58:11.510484+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 45529.2 | 62.647 | 63.179 | +1.18% | -0.18% | 1.03x | 0.2 | 2026-12-22T15:58:11.510484+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 6 | DCR/USD | 7.478 | 60.529 | 44.657 | +2.44% | +0.17% | 3.18x | 6.7 | 2026-12-22T15:58:11.510484+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.72872 | 52.686 | 54.083 | +3.44% | -0.62% | 1.17x | 26.7 | 2026-12-22T15:58:11.510484+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | LTC/USD | 42.13 | 46.202 | 55.102 | +1.13% | -0.28% | 0.25x | 4.7 | 2026-12-22T15:58:11.510484+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.279457 | 45.049 | 51.593 | +0.72% | +0.12% | 0.29x | 0.6 | 2026-12-22T15:58:11.510484+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4548 | 43.152 | 50.821 | +2.52% | -0.06% | 0.26x | 6.2 | 2026-12-22T15:58:11.510484+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | VVV/USD | 29.186 | 41.553 | 44.076 | +0.27% | +0.11% | 0.69x | 7.9 | 2026-12-22T15:58:11.510484+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 443.39 | 38.635 | 39.153 | +0.54% | -0.25% | 1.07x | 2.7 | 2026-12-22T15:58:11.510484+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.840 | 0.10471 | +2.06% | 1.27x |
| 2 | CC/USD | 82.776 | 0.08559 | +3.43% | 5.83x |
| 3 | ONDO/USD | 74.286 | 0.15251 | +1.03% | 0.63x |
| 4 | XBT/USD | 63.179 | 45529.2 | -0.18% | 1.03x |
| 5 | LTC/USD | 55.102 | 42.13 | -0.28% | 0.25x |
| 6 | DGAI/USD | 54.083 | 0.72872 | -0.62% | 1.17x |
| 7 | ZEC/USD | 53.973 | 610.77 | -0.14% | 3.79x |
| 8 | TRX/USD | 51.593 | 0.279457 | +0.12% | 0.29x |
| 9 | PEARL/USD | 50.821 | 1.4548 | -0.06% | 0.26x |
| 10 | DCR/USD | 44.657 | 7.478 | +0.17% | 3.18x |
| 11 | VVV/USD | 44.076 | 29.186 | +0.11% | 0.69x |
| 12 | BNB/USD | 39.153 | 443.39 | -0.25% | 1.07x |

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

- Persisted scans: 5038; predictions: 49101; observations: 3043391.
- Matured sampled outcomes across 1/6/24/48h: 143569; gap abstentions: 49036. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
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

**Writer:** 51101974066 · **Generation:** 5038 · **Legacy run:** 51101974066
**Main quote time:** 2026-12-22T15:58:19.311948+00:00 · **Legacy report time:** 2026-12-22T15:59:02.837531+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08559 | 114.91 | +3.43% | 5.83x | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10471 | 105.84 | +2.06% | 1.27x | STRONG 90/100 | HIGH 61/100 | Watch |
| 3 | ONDO/USD | 0.15251 | 75.76 | +1.03% | 0.63x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 610.77 | 68.29 | -0.14% | 3.79x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 45529.2 | 62.65 | -0.18% | 1.03x | WEAK 41/100 | HIGH 68/100 | Watch |
| 6 | DCR/USD | 7.478 | 60.53 | +0.17% | 3.18x | STRONG 75/100 | HIGH 67/100 | Watch |
| 7 | DGAI/USD | 0.72872 | 52.69 | -0.62% | 1.17x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | LTC/USD | 42.13 | 46.20 | -0.28% | 0.25x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TRX/USD | 0.279457 | 45.05 | +0.12% | 0.29x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 10 | PEARL/USD | 1.4548 | 43.15 | -0.06% | 0.26x | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | VVV/USD | 29.186 | 41.55 | +0.11% | 0.69x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 443.39 | 38.64 | -0.25% | 1.07x | WEAK 29/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0855 | 96.07 | +3.43% | 5.83x | 7678 | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10473 | 92.26 | +2.06% | 1.27x | 13839 | STRONG 86/100 | HIGH 61/100 | Watch |
| 3 | STRK/USD | 0.05114 | 83.25 | +3.50% | 1.15x | 4648 | STRONG 72/100 | VERY_HIGH 78/100 | Watch |

**Same-run overlap:** CC/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
