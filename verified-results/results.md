# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T17:16:45.506870+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50346122406
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bf82e6ea841590637f393dfb2022102e08ec4fb0 (atomic ledger/results publication)
**Ledger generation:** 4604 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.3199 | 95.200 | 80.264 | +4.04% | -0.01% | 2.77x | 6.0 | 2026-12-18T17:16:38.946669+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 27.694 | 86.090 | 92.729 | +6.16% | -0.78% | 0.72x | 10.8 | 2026-12-18T17:16:38.946669+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | MON/USD | 0.00865 | 82.788 | 87.447 | +8.53% | -0.12% | 0.59x | 23.1 | 2026-12-18T17:16:38.946669+00:00 | Not calibrated | WEAK 36/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | LINK/USD | 7.73556 | 80.892 | 77.101 | +3.84% | -0.24% | 1.50x | 7.5 | 2026-12-18T17:16:38.946669+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 5 | STRK/USD | 0.04339 | 79.061 | 69.572 | +6.50% | +1.22% | 1.34x | 20.8 | 2026-12-18T17:16:38.946669+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5807 | 77.644 | 81.752 | +4.07% | +0.16% | 0.51x | 3.4 | 2026-12-18T17:16:38.946669+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1488.06 | 76.416 | 80.632 | +3.67% | -0.58% | 0.87x | 0.1 | 2026-12-18T17:16:38.946669+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 8 | HYPE/USD | 64.83 | 76.098 | 79.437 | +3.71% | -0.38% | 0.86x | 3.1 | 2026-12-18T17:16:38.946669+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.10481 | 74.525 | 69.560 | +2.69% | +1.18% | 0.91x | 8.6 | 2026-12-18T17:16:38.946669+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LTC/USD | 41.18 | 70.179 | 55.301 | +0.39% | -0.02% | 4.60x | 4.9 | 2026-12-18T17:16:38.946669+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0468744 | 61.809 | 71.198 | +2.74% | -0.34% | 0.23x | 0.3 | 2026-12-18T17:16:38.946669+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XBT/USD | 45295.6 | 55.765 | 63.134 | +1.16% | -0.40% | 0.47x | 0.0 | 2026-12-18T17:16:38.946669+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 92.729 | 27.694 | -0.78% | 0.72x |
| 2 | MON/USD | 87.447 | 0.00865 | -0.12% | 0.59x |
| 3 | SUI/USD | 81.752 | 0.5807 | +0.16% | 0.51x |
| 4 | ETH/USD | 80.632 | 1488.06 | -0.58% | 0.87x |
| 5 | NEAR/USD | 80.264 | 2.3199 | -0.01% | 2.77x |
| 6 | HYPE/USD | 79.437 | 64.83 | -0.38% | 0.86x |
| 7 | LINK/USD | 77.101 | 7.73556 | -0.24% | 1.50x |
| 8 | XDG/USD | 71.198 | 0.0468744 | -0.34% | 0.23x |
| 9 | STRK/USD | 69.572 | 0.04339 | +1.22% | 1.34x |
| 10 | ALGO/USD | 69.560 | 0.10481 | +1.18% | 0.91x |
| 11 | XBT/USD | 63.134 | 45295.6 | -0.40% | 0.47x |
| 12 | LTC/USD | 55.301 | 41.18 | -0.02% | 4.60x |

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

- Persisted scans: 4604; predictions: 45112; observations: 2782347.
- Matured sampled outcomes across 1/6/24/48h: 134640; gap abstentions: 41842. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50346122406 · **Generation:** 4604 · **Legacy run:** 50346122406
**Main quote time:** 2026-12-18T17:16:45.506870+00:00 · **Legacy report time:** 2026-12-18T17:17:16.262464+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.3199 | 95.20 | -0.01% | 2.77x | STRONG 78/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 27.694 | 86.09 | -0.78% | 0.72x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 3 | MON/USD | 0.00865 | 82.79 | -0.12% | 0.59x | WEAK 36/100 | EXTREME 88/100 | Do nothing |
| 4 | LINK/USD | 7.73556 | 80.89 | -0.24% | 1.50x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 5 | STRK/USD ⭐ | 0.04339 | 79.06 | +1.22% | 1.34x | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 6 | SUI/USD | 0.5807 | 77.64 | +0.16% | 0.51x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1488.06 | 76.42 | -0.58% | 0.87x | WEAK 43/100 | HIGH 68/100 | Watch |
| 8 | HYPE/USD | 64.83 | 76.10 | -0.38% | 0.86x | WEAK 43/100 | HIGH 68/100 | Watch |
| 9 | ALGO/USD | 0.10481 | 74.52 | +1.18% | 0.91x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 10 | LTC/USD | 41.18 | 70.18 | -0.02% | 4.60x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 11 | XDG/USD | 0.0468744 | 61.81 | -0.34% | 0.23x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | XBT/USD | 45295.6 | 55.77 | -0.40% | 0.47x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04339 | 78.00 | +1.22% | 1.34x | 3264 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
