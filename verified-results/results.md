# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T20:39:42.671203+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47419972610
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 59787d4109faa52a32fdb2206196f56561327198 (atomic ledger/results publication)
**Ledger generation:** 3041 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 601; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02551 | 70.658 | 77.209 | +6.29% | -0.51% | 0.60x | 15.7 | 2026-12-04T20:39:37.997042+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | XAUT/USD | 3759.9 | 69.364 | 54.776 | +1.42% | -0.08% | 2.88x | 0.3 | 2026-12-04T20:39:37.997042+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 949.46 | 62.025 | 53.720 | +0.65% | +2.03% | 0.82x | 11.7 | 2026-12-04T20:39:37.997042+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PAXG/USD | 3756.77 | 61.834 | 60.767 | +1.30% | -0.11% | 1.16x | 2.1 | 2026-12-04T20:39:37.997042+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 5 | KNTQ/USD | 0.21482 | 56.171 | 50.125 | +2.77% | +0.21% | 1.50x | 0.5 | 2026-12-04T20:39:37.997042+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 6 | VVV/USD | 23.008 | 55.316 | 52.049 | +1.50% | +0.41% | 1.12x | 18.7 | 2026-12-04T20:39:37.997042+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 7 | WIF/USD | 0.1363 | 46.183 | 31.512 | +0.96% | +0.07% | 2.43x | 14.7 | 2026-12-04T20:39:37.997042+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 8 | ARB/USD | 0.121 | 37.861 | 39.827 | +0.83% | +0.17% | 0.72x | 16.5 | 2026-12-04T20:39:37.997042+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XPL/USD | 0.04593 | 33.066 | 30.740 | +0.48% | +0.44% | 1.01x | 10.9 | 2026-12-04T20:39:37.997042+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 77.209 | 0.02551 | -0.51% | 0.60x |
| 2 | PAXG/USD | 60.767 | 3756.77 | -0.11% | 1.16x |
| 3 | XAUT/USD | 54.776 | 3759.9 | -0.08% | 2.88x |
| 4 | ZEC/USD | 53.720 | 949.46 | +2.03% | 0.82x |
| 5 | VVV/USD | 52.049 | 23.008 | +0.41% | 1.12x |
| 6 | KNTQ/USD | 50.125 | 0.21482 | +0.21% | 1.50x |
| 7 | ARB/USD | 39.827 | 0.121 | +0.17% | 0.72x |
| 8 | WIF/USD | 31.512 | 0.1363 | +0.07% | 2.43x |
| 9 | XPL/USD | 30.740 | 0.04593 | +0.44% | 1.01x |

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

- Persisted scans: 3041; predictions: 27665; observations: 1844371.
- Matured sampled outcomes across 1/6/24/48h: 76356; gap abstentions: 30438. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47419972610 · **Generation:** 3041 · **Legacy run:** 47419972610
**Main quote time:** 2026-12-04T20:39:42.671203+00:00 · **Legacy report time:** 2026-12-04T20:40:07.132888+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02551 | 70.66 | -0.51% | 0.60x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 2 | XAUT/USD ⭐ | 3759.9 | 69.36 | -0.08% | 2.88x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 949.46 | 62.02 | +2.03% | 0.82x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 4 | PAXG/USD | 3756.77 | 61.83 | -0.11% | 1.16x | WEAK 41/100 | HIGH 68/100 | Watch |
| 5 | KNTQ/USD ⭐ | 0.21482 | 56.17 | +0.21% | 1.50x | STRONG 83/100 | HIGH 67/100 | Watch |
| 6 | VVV/USD | 23.008 | 55.32 | +0.41% | 1.12x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 7 | WIF/USD ⭐ | 0.1363 | 46.18 | +0.07% | 2.43x | STRONG 73/100 | HIGH 66/100 | Watch |
| 8 | ARB/USD | 0.121 | 37.86 | +0.17% | 0.72x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XPL/USD | 0.04593 | 33.07 | +0.44% | 1.01x | MODERATE 47/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XAUT/USD ⭐ | 3761.6 | 68.95 | +0.08% | 2.41x | 4853 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | KNTQ/USD ⭐ | 0.21482 | 52.94 | +1.78% | 1.50x | 1407 | STRONG 81/100 | HIGH 67/100 | Watch |
| 3 | WIF/USD ⭐ | 0.1363 | 43.30 | +1.41% | 4.77x | 2189 | STRONG 82/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** XAUT/USD, KNTQ/USD, WIF/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
