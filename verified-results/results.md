# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T17:04:00.686675+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52569628537
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9fdd2806962fdb562d6760b6d36130e6738ab72c (atomic ledger/results publication)
**Ledger generation:** 5828 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 862.45 | 83.100 | 91.361 | +5.56% | -0.98% | 0.66x | 5.1 | 2026-12-29T17:03:51.708462+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | CC/USD | 0.09451 | 82.514 | 87.778 | +6.79% | -0.83% | 0.89x | 5.3 | 2026-12-29T17:03:51.708462+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.11006 | 78.888 | 66.101 | +3.24% | -0.44% | 3.21x | 10.9 | 2026-12-29T17:03:51.708462+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003361 | 76.006 | 78.444 | +5.99% | -0.12% | 0.82x | 6.0 | 2026-12-29T17:03:51.708462+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.2644 | 68.752 | 70.374 | +2.64% | -0.06% | 0.87x | 6.2 | 2026-12-29T17:03:51.708462+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 6 | STRK/USD | 0.05887 | 66.037 | 78.537 | +8.02% | -0.76% | 0.13x | 20.4 | 2026-12-29T17:03:51.708462+00:00 | Not calibrated | WEAK 28/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | ZEREBRO/USD | 0.02262 | 59.396 | 58.236 | +8.28% | +0.09% | 1.07x | 35.4 | 2026-12-29T17:03:51.708462+00:00 | Not calibrated | WEAK 40/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.104361 | 58.416 | 64.495 | +4.58% | -0.28% | 0.53x | 1.3 | 2026-12-29T17:03:51.708462+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | TIA/USD | 0.2396 | 53.885 | 36.152 | +1.05% | +0.55% | 2.72x | 4.2 | 2026-12-29T17:03:51.708462+00:00 | Not calibrated | STRONG 82/100 | HIGH 67/100 | Watch | WATCH |
| 10 | LTC/USD | 40.11 | 51.365 | 57.808 | +0.73% | +0.33% | 0.19x | 2.5 | 2026-12-29T17:03:51.708462+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.28634 | 46.284 | 41.565 | +0.72% | -0.07% | 1.51x | 1.5 | 2026-12-29T17:03:51.708462+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XMR/USD | 397.45 | 46.117 | 52.461 | +1.08% | -0.03% | 0.38x | 3.5 | 2026-12-29T17:03:51.708462+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 91.361 | 862.45 | -0.98% | 0.66x |
| 2 | CC/USD | 87.778 | 0.09451 | -0.83% | 0.89x |
| 3 | STRK/USD | 78.537 | 0.05887 | -0.76% | 0.13x |
| 4 | PENGU/USD | 78.444 | 0.003361 | -0.12% | 0.82x |
| 5 | NEAR/USD | 70.374 | 2.2644 | -0.06% | 0.87x |
| 6 | ALGO/USD | 66.101 | 0.11006 | -0.44% | 3.21x |
| 7 | CAP/USD | 64.495 | 0.104361 | -0.28% | 0.53x |
| 8 | ZEREBRO/USD | 58.236 | 0.02262 | +0.09% | 1.07x |
| 9 | LTC/USD | 57.808 | 40.11 | +0.33% | 0.19x |
| 10 | XMR/USD | 52.461 | 397.45 | -0.03% | 0.38x |
| 11 | TRX/USD | 41.565 | 0.28634 | -0.07% | 1.51x |
| 12 | TIA/USD | 36.152 | 0.2396 | +0.55% | 2.72x |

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

- Persisted scans: 5828; predictions: 56007; observations: 3519550.
- Matured sampled outcomes across 1/6/24/48h: 170517; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52569628537 · **Generation:** 5828 · **Legacy run:** 52569628537
**Main quote time:** 2026-12-29T17:04:00.686675+00:00 · **Legacy report time:** 2026-12-29T17:04:38.663971+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 862.45 | 83.10 | -0.98% | 0.66x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 2 | CC/USD | 0.09451 | 82.51 | -0.83% | 0.89x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 3 | ALGO/USD | 0.11006 | 78.89 | -0.44% | 3.21x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 4 | PENGU/USD | 0.003361 | 76.01 | -0.12% | 0.82x | WEAK 43/100 | HIGH 68/100 | Watch |
| 5 | NEAR/USD | 2.2644 | 68.75 | -0.06% | 0.87x | WEAK 39/100 | HIGH 68/100 | Watch |
| 6 | STRK/USD | 0.05887 | 66.04 | -0.76% | 0.13x | WEAK 28/100 | EXTREME 88/100 | Do nothing |
| 7 | ZEREBRO/USD ⭐ | 0.02262 | 59.40 | +0.09% | 1.07x | MODERATE 50/100 | EXTREME 86/100 | Do nothing |
| 8 | CAP/USD | 0.104361 | 58.42 | -0.28% | 0.53x | WEAK 34/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | TIA/USD | 0.2396 | 53.89 | +0.55% | 2.72x | STRONG 82/100 | HIGH 67/100 | Watch |
| 10 | LTC/USD | 40.11 | 51.37 | +0.33% | 0.19x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.28634 | 46.28 | -0.07% | 1.51x | WEAK 43/100 | HIGH 61/100 | Watch |
| 12 | XMR/USD | 397.45 | 46.12 | -0.03% | 0.38x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 5.0247 | 77.24 | +3.18% | 4.61x | 1405 | STRONG 79/100 | EXTREME 92/100 | Do nothing |
| 2 | ZEREBRO/USD ⭐ | 0.02262 | 59.86 | +0.09% | 1.07x | 1289 | MODERATE 55/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** ZEREBRO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
