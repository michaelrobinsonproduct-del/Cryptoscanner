# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T03:34:07.562821+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49710425422
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 946c413b738123f7f1e83d7d94d6fa7f8cc37990 (atomic ledger/results publication)
**Ledger generation:** 4331 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 151.6 | 106.258 | 89.847 | +4.98% | +0.28% | 4.05x | 0.0 | 2026-12-16T03:33:58.349418+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 24.165 | 87.556 | 80.582 | +4.98% | +0.47% | 1.46x | 6.2 | 2026-12-16T03:33:58.349418+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 63.24 | 83.751 | 66.282 | +1.95% | +0.49% | 15.00x | 4.7 | 2026-12-16T03:33:58.349418+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XMR/USD | 355.38 | 81.440 | 63.926 | +1.74% | +0.50% | 5.91x | 6.5 | 2026-12-16T03:33:58.349418+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | FARTCOIN/USD | 0.06159 | 78.137 | 76.290 | +5.90% | +0.72% | 0.83x | 11.3 | 2026-12-16T03:33:58.349418+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 6 | LTC/USD | 42.26 | 73.288 | 79.891 | +4.06% | +0.26% | 0.21x | 7.1 | 2026-12-16T03:33:58.349418+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ZEC/USD | 629.23 | 71.216 | 66.253 | +1.98% | -0.07% | 1.53x | 5.2 | 2026-12-16T03:33:58.349418+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 8 | OP/USD | 0.06327 | 68.373 | 66.880 | +5.24% | +0.43% | 0.93x | 4.8 | 2026-12-16T03:33:58.349418+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5365 | 64.172 | 63.590 | +1.36% | -0.15% | 1.13x | 1.9 | 2026-12-16T03:33:58.349418+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 10 | LINK/USD | 7.05322 | 57.921 | 65.206 | +1.88% | +0.06% | 0.24x | 3.0 | 2026-12-16T03:33:58.349418+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XBT/USD | 44728 | 57.230 | 62.731 | +1.11% | -0.29% | 0.59x | 0.0 | 2026-12-16T03:33:58.349418+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SOL/USD | 55.73 | 56.494 | 64.826 | +1.66% | -0.13% | 0.23x | 3.6 | 2026-12-16T03:33:58.349418+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 89.847 | 151.6 | +0.28% | 4.05x |
| 2 | VVV/USD | 80.582 | 24.165 | +0.47% | 1.46x |
| 3 | LTC/USD | 79.891 | 42.26 | +0.26% | 0.21x |
| 4 | FARTCOIN/USD | 76.290 | 0.06159 | +0.72% | 0.83x |
| 5 | OP/USD | 66.880 | 0.06327 | +0.43% | 0.93x |
| 6 | HYPE/USD | 66.282 | 63.24 | +0.49% | 15.00x |
| 7 | ZEC/USD | 66.253 | 629.23 | -0.07% | 1.53x |
| 8 | LINK/USD | 65.206 | 7.05322 | +0.06% | 0.24x |
| 9 | SOL/USD | 64.826 | 55.73 | -0.13% | 0.23x |
| 10 | XMR/USD | 63.926 | 355.38 | +0.50% | 5.91x |
| 11 | SUI/USD | 63.590 | 0.5365 | -0.15% | 1.13x |
| 12 | XBT/USD | 62.731 | 44728 | -0.29% | 0.59x |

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

- Persisted scans: 4331; predictions: 41866; observations: 2618706.
- Matured sampled outcomes across 1/6/24/48h: 123419; gap abstentions: 38957. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49710425422 · **Generation:** 4331 · **Legacy run:** 49710425422
**Main quote time:** 2026-12-16T03:34:07.562821+00:00 · **Legacy report time:** 2026-12-16T03:34:38.120969+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 151.6 | 106.26 | +0.28% | 4.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.165 | 87.56 | +0.47% | 1.46x | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD | 63.24 | 83.75 | +0.49% | 15.00x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD | 355.38 | 81.44 | +0.50% | 5.91x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 5 | FARTCOIN/USD | 0.06159 | 78.14 | +0.72% | 0.83x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 6 | LTC/USD | 42.26 | 73.29 | +0.26% | 0.21x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 7 | ZEC/USD | 629.23 | 71.22 | -0.07% | 1.53x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 8 | OP/USD | 0.06327 | 68.37 | +0.43% | 0.93x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 9 | SUI/USD | 0.5365 | 64.17 | -0.15% | 1.13x | WEAK 42/100 | HIGH 68/100 | Watch |
| 10 | LINK/USD | 7.05322 | 57.92 | +0.06% | 0.24x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | XBT/USD | 44728 | 57.23 | -0.29% | 0.59x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SOL/USD | 55.73 | 56.49 | -0.13% | 0.23x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 151.6446 | 100.00 | +0.28% | 4.05x | 8416 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.159 | 88.78 | +0.47% | 1.46x | 9345 | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | PONS/USD | 0.1469 | 79.55 | +2.85% | 1.18x | 4791 | STRONG 70/100 | VERY_HIGH 80/100 | Watch |
| 4 | ZBCN/USD | 0.001507 | 77.47 | +0.40% | 2.12x | 6340 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 5 | TRUMP/USD | 0.7949 | 74.50 | +0.32% | 1.49x | 4168 | STRONG 77/100 | HIGH 66/100 | Watch |

**Same-run overlap:** TAO/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
