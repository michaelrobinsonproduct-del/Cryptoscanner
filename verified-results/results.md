# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T16:43:48.846296+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47869181915
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 4944f05d16b92c07e141680592d27571781ba3c3 (atomic ledger/results publication)
**Ledger generation:** 3413 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 311.37 | 88.681 | 79.093 | +4.41% | +0.08% | 1.92x | 13.5 | 2026-12-07T16:43:42.225201+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CT/USD | 0.1442 | 75.862 | 65.306 | +6.89% | +0.56% | 1.78x | 20.8 | 2026-12-07T16:43:42.225201+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | XBT/USD | 47388.8 | 70.036 | 69.102 | +2.16% | -0.78% | 1.48x | 2.1 | 2026-12-07T16:43:42.225201+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XLM/USD | 0.122484 | 69.053 | 64.244 | +2.36% | +0.49% | 1.24x | 3.3 | 2026-12-07T16:43:42.225201+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TRX/USD | 0.265097 | 67.867 | 57.509 | +0.49% | -0.11% | 2.09x | 1.8 | 2026-12-07T16:43:42.225201+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LTC/USD | 34.79 | 67.501 | 55.783 | +0.32% | -0.66% | 3.12x | 2.9 | 2026-12-07T16:43:42.225201+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78866 | 65.395 | 72.646 | +2.53% | -0.58% | 0.56x | 0.1 | 2026-12-07T16:43:42.225201+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.619e-06 | 63.074 | 75.562 | +3.13% | -1.07% | 0.29x | 2.8 | 2026-12-07T16:43:42.225201+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | KAS/USD | 0.02729 | 62.825 | 67.058 | +4.60% | +0.04% | 0.56x | 11.0 | 2026-12-07T16:43:42.225201+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.472 | 60.443 | 68.987 | +5.98% | -0.14% | 0.21x | 13.6 | 2026-12-07T16:43:42.225201+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | XPL/USD | 0.02494 | 59.328 | 73.721 | +6.49% | -1.23% | 0.17x | 12.0 | 2026-12-07T16:43:42.225201+00:00 | Not calibrated | WEAK 30/100 | EXTREME 91/100 | Do nothing | WATCH |
| 12 | ETH/USD | 1452.51 | 55.658 | 64.604 | +1.52% | -0.61% | 0.41x | 2.1 | 2026-12-07T16:43:42.225201+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 79.093 | 311.37 | +0.08% | 1.92x |
| 2 | PEPE/USD | 75.562 | 3.619e-06 | -1.07% | 0.29x |
| 3 | XPL/USD | 73.721 | 0.02494 | -1.23% | 0.17x |
| 4 | XRP/USD | 72.646 | 0.78866 | -0.58% | 0.56x |
| 5 | XBT/USD | 69.102 | 47388.8 | -0.78% | 1.48x |
| 6 | PEARL/USD | 68.987 | 1.472 | -0.14% | 0.21x |
| 7 | KAS/USD | 67.058 | 0.02729 | +0.04% | 0.56x |
| 8 | CT/USD | 65.306 | 0.1442 | +0.56% | 1.78x |
| 9 | ETH/USD | 64.604 | 1452.51 | -0.61% | 0.41x |
| 10 | XLM/USD | 64.244 | 0.122484 | +0.49% | 1.24x |
| 11 | TRX/USD | 57.509 | 0.265097 | -0.11% | 2.09x |
| 12 | LTC/USD | 55.783 | 34.79 | -0.66% | 3.12x |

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

- Persisted scans: 3413; predictions: 31880; observations: 2070058.
- Matured sampled outcomes across 1/6/24/48h: 90877; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 624 (sampled only; not a success-rate estimate).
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

**Writer:** 47869181915 · **Generation:** 3413 · **Legacy run:** 47869181915
**Main quote time:** 2026-12-07T16:43:48.846296+00:00 · **Legacy report time:** 2026-12-07T16:44:30.842724+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 311.37 | 88.68 | +0.08% | 1.92x | STRONG 84/100 | HIGH 61/100 | Watch |
| 2 | CT/USD | 0.1442 | 75.86 | +0.56% | 1.78x | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 3 | XBT/USD | 47388.8 | 70.04 | -0.78% | 1.48x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 4 | XLM/USD ⭐ | 0.122484 | 69.05 | +0.49% | 1.24x | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | TRX/USD | 0.265097 | 67.87 | -0.11% | 2.09x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | LTC/USD | 34.79 | 67.50 | -0.66% | 3.12x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.78866 | 65.40 | -0.58% | 0.56x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | PEPE/USD | 3.619e-06 | 63.07 | -1.07% | 0.29x | WEAK 37/100 | VERY_HIGH 80/100 | Watch |
| 9 | KAS/USD | 0.02729 | 62.82 | +0.04% | 0.56x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 10 | PEARL/USD | 1.472 | 60.44 | -0.14% | 0.21x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 11 | XPL/USD | 0.02494 | 59.33 | -1.23% | 0.17x | WEAK 30/100 | EXTREME 91/100 | Do nothing |
| 12 | ETH/USD | 1452.51 | 55.66 | -0.61% | 0.41x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 311.57 | 88.92 | +0.08% | 1.92x | 13315 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | FIGHT/USD | 0.02251 | 84.11 | +0.44% | 3.11x | 5642 | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 3 | PIEVERSE/USD | 3.784 | 81.99 | +1.64% | 1.47x | 3691 | STRONG 71/100 | HIGH 67/100 | Watch |
| 4 | XLM/USD ⭐ | 0.12258 | 71.39 | +0.49% | 1.24x | 9252 | STRONG 81/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
