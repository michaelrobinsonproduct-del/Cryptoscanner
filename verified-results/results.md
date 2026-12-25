# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T09:47:51.529071+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51764463651
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** da167ef387f7e3918f22cd53294fa0c710df5ecc (atomic ledger/results publication)
**Ledger generation:** 5365 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00959 | 108.243 | 75.210 | +7.03% | +3.61% | 4.19x | 10.4 | 2026-12-25T09:47:43.376813+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03885 | 90.347 | 89.988 | +7.00% | -0.13% | 1.10x | 5.1 | 2026-12-25T09:47:43.376813+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5975 | 86.542 | 70.368 | +2.43% | +0.23% | 2.75x | 3.3 | 2026-12-25T09:47:43.376813+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 62.22 | 83.564 | 65.980 | +1.68% | +0.52% | 3.10x | 1.6 | 2026-12-25T09:47:43.376813+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | NEAR/USD | 2.2892 | 77.703 | 66.038 | +1.98% | +0.35% | 1.99x | 5.7 | 2026-12-25T09:47:43.376813+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 50313.1 | 73.091 | 71.074 | +2.30% | +0.32% | 1.04x | 0.0 | 2026-12-25T09:47:43.376813+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1597.83 | 72.979 | 71.349 | +2.40% | +0.18% | 1.07x | 0.9 | 2026-12-25T09:47:43.376813+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XRP/USD | 0.8228 | 72.560 | 65.615 | +1.53% | +0.49% | 1.45x | 0.1 | 2026-12-25T09:47:43.376813+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ANTS/USD | 0.5479 | 66.428 | 75.857 | +10.31% | -0.38% | 0.25x | 5.5 | 2026-12-25T09:47:43.376813+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | AVAX/USD | 6.049 | 64.708 | 47.799 | +1.34% | +0.38% | 6.50x | 1.7 | 2026-12-25T09:47:43.376813+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XMR/USD | 385.79 | 57.179 | 54.335 | +0.42% | +0.22% | 1.18x | 7.3 | 2026-12-25T09:47:43.376813+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XLM/USD | 0.120908 | 54.599 | 56.231 | +0.87% | +0.33% | 0.67x | 0.7 | 2026-12-25T09:47:43.376813+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 89.988 | 0.03885 | -0.13% | 1.10x |
| 2 | ANTS/USD | 75.857 | 0.5479 | -0.38% | 0.25x |
| 3 | MON/USD | 75.210 | 0.00959 | +3.61% | 4.19x |
| 4 | ETH/USD | 71.349 | 1597.83 | +0.18% | 1.07x |
| 5 | XBT/USD | 71.074 | 50313.1 | +0.32% | 1.04x |
| 6 | SUI/USD | 70.368 | 0.5975 | +0.23% | 2.75x |
| 7 | NEAR/USD | 66.038 | 2.2892 | +0.35% | 1.99x |
| 8 | SOL/USD | 65.980 | 62.22 | +0.52% | 3.10x |
| 9 | XRP/USD | 65.615 | 0.8228 | +0.49% | 1.45x |
| 10 | XLM/USD | 56.231 | 0.120908 | +0.33% | 0.67x |
| 11 | XMR/USD | 54.335 | 385.79 | +0.22% | 1.18x |
| 12 | AVAX/USD | 47.799 | 6.049 | +0.38% | 6.50x |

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

- Persisted scans: 5365; predictions: 52078; observations: 3239905.
- Matured sampled outcomes across 1/6/24/48h: 154930; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51764463651 · **Generation:** 5365 · **Legacy run:** 51764463651
**Main quote time:** 2026-12-25T09:47:51.529071+00:00 · **Legacy report time:** 2026-12-25T09:48:22.861485+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00959 | 108.24 | +3.61% | 4.19x | STRONG 100/100 | VERY_HIGH 76/100 | Watch |
| 2 | NIGHT/USD | 0.03885 | 90.35 | -0.13% | 1.10x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5975 | 86.54 | +0.23% | 2.75x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD | 62.22 | 83.56 | +0.52% | 3.10x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | NEAR/USD ⭐ | 2.2892 | 77.70 | +0.35% | 1.99x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 50313.1 | 73.09 | +0.32% | 1.04x | STRONG 82/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD ⭐ | 1597.83 | 72.98 | +0.18% | 1.07x | STRONG 71/100 | HIGH 62/100 | Watch |
| 8 | XRP/USD ⭐ | 0.8228 | 72.56 | +0.49% | 1.45x | STRONG 91/100 | HIGH 55/100 | Watch |
| 9 | ANTS/USD | 0.5479 | 66.43 | -0.38% | 0.25x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 10 | AVAX/USD | 6.049 | 64.71 | +0.38% | 6.50x | STRONG 87/100 | HIGH 55/100 | Watch |
| 11 | XMR/USD | 385.79 | 57.18 | +0.22% | 1.18x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 12 | XLM/USD | 0.120908 | 54.60 | +0.33% | 0.67x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00964 | 89.29 | +3.61% | 4.19x | 3332 | STRONG 100/100 | VERY_HIGH 76/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5977 | 82.62 | +0.23% | 2.75x | 8195 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 50295.4 | 80.22 | +0.32% | 1.04x | 177800 | STRONG 85/100 | HIGH 62/100 | Watch |
| 4 | DGAI/USD | 0.68943 | 78.39 | +0.18% | 1.01x | 43399 | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |
| 5 | ETH/USD ⭐ | 1595.52 | 76.83 | +0.18% | 1.07x | 54591 | STRONG 73/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD ⭐ | 0.82266 | 72.88 | +0.49% | 1.45x | 51511 | STRONG 91/100 | HIGH 55/100 | Watch |
| 7 | DOT/USD | 0.5736 | 71.80 | +0.72% | 1.51x | 8335 | STRONG 81/100 | HIGH 60/100 | Consider small entry |
| 8 | NEAR/USD ⭐ | 2.2896 | 70.53 | +0.35% | 1.99x | 10679 | STRONG 90/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** MON/USD, SUI/USD, NEAR/USD, XBT/USD, ETH/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
