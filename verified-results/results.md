# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T18:25:08.487309+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51405111228
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 86fcfeaa362aa0a2666e01d806989a85b4106831 (atomic ledger/results publication)
**Ledger generation:** 5181 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLD/USD | 0.263 | 86.502 | 73.692 | +5.58% | +1.55% | 1.51x | 3.8 | 2026-12-23T18:25:02.634297+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 30.543 | 78.655 | 74.931 | +3.32% | +0.18% | 1.28x | 0.7 | 2026-12-23T18:25:02.634297+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 3 | MON/USD | 0.00826 | 76.172 | 59.350 | +3.38% | +0.36% | 3.49x | 12.1 | 2026-12-23T18:25:02.634297+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 68.91 | 73.225 | 58.253 | +0.67% | +1.16% | 1.92x | 2.9 | 2026-12-23T18:25:02.634297+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ENA/USD | 0.1276 | 68.114 | 72.395 | +4.93% | -0.31% | 0.73x | 15.7 | 2026-12-23T18:25:02.634297+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | LTC/USD | 42.61 | 52.630 | 54.462 | +0.26% | +0.92% | 0.35x | 4.7 | 2026-12-23T18:25:02.634297+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | KAS/USD | 0.02254 | 46.995 | 34.204 | +1.12% | -0.44% | 7.40x | 17.7 | 2026-12-23T18:25:02.634297+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | XTEN/USD | 0.17 | 46.168 | 28.804 | +1.80% | +0.47% | 23.24x | 29.5 | 2026-12-23T18:25:02.634297+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | ONDO/USD | 0.15881 | 44.717 | 45.288 | +1.27% | +0.60% | 0.64x | 11.3 | 2026-12-23T18:25:02.634297+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | RIVER/USD | 1.1987 | 42.986 | 60.556 | +7.51% | -3.49% | 0.99x | 33.4 | 2026-12-23T18:25:02.634297+00:00 | Not calibrated | WEAK 16/100 | EXTREME 89/100 | Do nothing | WATCH |
| 11 | PUMP/USD | 0.002644 | 42.485 | 38.133 | +0.65% | +0.99% | 0.94x | 11.4 | 2026-12-23T18:25:02.634297+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 12 | CT/USD | 0.1509 | 40.957 | 23.627 | +0.33% | +0.47% | 4.13x | 19.9 | 2026-12-23T18:25:02.634297+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 74.931 | 30.543 | +0.18% | 1.28x |
| 2 | WLD/USD | 73.692 | 0.263 | +1.55% | 1.51x |
| 3 | ENA/USD | 72.395 | 0.1276 | -0.31% | 0.73x |
| 4 | RIVER/USD | 60.556 | 1.1987 | -3.49% | 0.99x |
| 5 | MON/USD | 59.350 | 0.00826 | +0.36% | 3.49x |
| 6 | HYPE/USD | 58.253 | 68.91 | +1.16% | 1.92x |
| 7 | LTC/USD | 54.462 | 42.61 | +0.92% | 0.35x |
| 8 | ONDO/USD | 45.288 | 0.15881 | +0.60% | 0.64x |
| 9 | PUMP/USD | 38.133 | 0.002644 | +0.99% | 0.94x |
| 10 | KAS/USD | 34.204 | 0.02254 | -0.44% | 7.40x |
| 11 | XTEN/USD | 28.804 | 0.17 | +0.47% | 23.24x |
| 12 | CT/USD | 23.627 | 0.1509 | +0.47% | 4.13x |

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

- Persisted scans: 5181; predictions: 50047; observations: 3129033.
- Matured sampled outcomes across 1/6/24/48h: 147574; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1066 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51405111228 · **Generation:** 5181 · **Legacy run:** 51405111228
**Main quote time:** 2026-12-23T18:25:08.487309+00:00 · **Legacy report time:** 2026-12-23T18:26:07.318443+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.263 | 86.50 | +1.55% | 1.51x | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 30.543 | 78.66 | +0.18% | 1.28x | STRONG 74/100 | HIGH 55/100 | Watch |
| 3 | MON/USD ⭐ | 0.00826 | 76.17 | +0.36% | 3.49x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 68.91 | 73.23 | +1.16% | 1.92x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | ENA/USD | 0.1276 | 68.11 | -0.31% | 0.73x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | LTC/USD | 42.61 | 52.63 | +0.92% | 0.35x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 7 | KAS/USD | 0.02254 | 47.00 | -0.44% | 7.40x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |
| 8 | XTEN/USD | 0.17 | 46.17 | +0.47% | 23.24x | MODERATE 68/100 | VERY_HIGH 79/100 | Watch |
| 9 | ONDO/USD | 0.15881 | 44.72 | +0.60% | 0.64x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 10 | RIVER/USD | 1.1987 | 42.99 | -3.49% | 0.99x | WEAK 16/100 | EXTREME 89/100 | Do nothing |
| 11 | PUMP/USD | 0.002644 | 42.48 | +0.99% | 0.94x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 12 | CT/USD | 0.1509 | 40.96 | +0.47% | 4.13x | STRONG 70/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.577 | 92.44 | +0.18% | 1.28x | 9105 | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | WLD/USD ⭐ | 0.2641 | 88.05 | +1.55% | 1.51x | 5220 | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 3 | MON/USD ⭐ | 0.00825 | 77.16 | +0.36% | 3.49x | 8165 | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 68.99 | 59.92 | +1.16% | 1.92x | 18525 | STRONG 85/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** WLD/USD, VVV/USD, MON/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
