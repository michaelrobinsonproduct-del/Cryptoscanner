# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T21:32:24.431197+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49165820503
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7df04d45b53f1ee9f94396d8f8d10cc3cfeff52e (atomic ledger/results publication)
**Ledger generation:** 4042 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.0069 | 97.937 | 82.012 | +5.82% | +0.18% | 3.19x | 5.7 | 2026-12-13T21:32:15.859232+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 61.54 | 82.162 | 80.752 | +3.79% | -0.34% | 1.31x | 1.6 | 2026-12-13T21:32:15.859232+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.78993 | 80.322 | 66.421 | +1.64% | -0.22% | 3.94x | 0.1 | 2026-12-13T21:32:15.859232+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1476.96 | 78.895 | 64.307 | +1.33% | -0.08% | 4.22x | 0.1 | 2026-12-13T21:32:15.859232+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 39.97 | 65.197 | 54.435 | +0.33% | -0.22% | 2.19x | 5.0 | 2026-12-13T21:32:15.859232+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | KAS/USD | 0.02409 | 64.094 | 68.511 | +8.12% | -0.54% | 0.83x | 24.9 | 2026-12-13T21:32:15.859232+00:00 | Not calibrated | WEAK 27/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | NEAR/USD | 2.5127 | 64.014 | 64.388 | +1.60% | -0.24% | 1.08x | 3.6 | 2026-12-13T21:32:15.859232+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XBT/USD | 47915 | 63.218 | 59.582 | +0.66% | -0.03% | 1.38x | 0.0 | 2026-12-13T21:32:15.859232+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ZEC/USD | 727.52 | 62.242 | 66.822 | +1.90% | -0.07% | 0.58x | 2.9 | 2026-12-13T21:32:15.859232+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SOL/USD | 57.78 | 58.936 | 62.595 | +1.21% | -0.19% | 0.73x | 1.7 | 2026-12-13T21:32:15.859232+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0479302 | 53.755 | 44.034 | +0.78% | -0.35% | 2.15x | 0.6 | 2026-12-13T21:32:15.859232+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.78 | 47.524 | 40.683 | +1.10% | -0.16% | 1.76x | 1.7 | 2026-12-13T21:32:15.859232+00:00 | Not calibrated | WEAK 44/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | UNI/USD | 82.012 | 4.0069 | +0.18% | 3.19x |
| 2 | HYPE/USD | 80.752 | 61.54 | -0.34% | 1.31x |
| 3 | KAS/USD | 68.511 | 0.02409 | -0.54% | 0.83x |
| 4 | ZEC/USD | 66.822 | 727.52 | -0.07% | 0.58x |
| 5 | XRP/USD | 66.421 | 0.78993 | -0.22% | 3.94x |
| 6 | NEAR/USD | 64.388 | 2.5127 | -0.24% | 1.08x |
| 7 | ETH/USD | 64.307 | 1476.96 | -0.08% | 4.22x |
| 8 | SOL/USD | 62.595 | 57.78 | -0.19% | 0.73x |
| 9 | XBT/USD | 59.582 | 47915 | -0.03% | 1.38x |
| 10 | LTC/USD | 54.435 | 39.97 | -0.22% | 2.19x |
| 11 | XDG/USD | 44.034 | 0.0479302 | -0.35% | 2.15x |
| 12 | AVAX/USD | 40.683 | 5.78 | -0.16% | 1.76x |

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

- Persisted scans: 4042; predictions: 38732; observations: 2445640.
- Matured sampled outcomes across 1/6/24/48h: 114139; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 970 (sampled only; not a success-rate estimate).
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

**Writer:** 49165820503 · **Generation:** 4042 · **Legacy run:** 49165820503
**Main quote time:** 2026-12-13T21:32:24.431197+00:00 · **Legacy report time:** 2026-12-13T21:33:06.681137+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.0069 | 97.94 | +0.18% | 3.19x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD | 61.54 | 82.16 | -0.34% | 1.31x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD | 0.78993 | 80.32 | -0.22% | 3.94x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1476.96 | 78.89 | -0.08% | 4.22x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | LTC/USD | 39.97 | 65.20 | -0.22% | 2.19x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | KAS/USD | 0.02409 | 64.09 | -0.54% | 0.83x | WEAK 27/100 | EXTREME 85/100 | Do nothing |
| 7 | NEAR/USD | 2.5127 | 64.01 | -0.24% | 1.08x | WEAK 42/100 | HIGH 68/100 | Watch |
| 8 | XBT/USD | 47915 | 63.22 | -0.03% | 1.38x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 9 | ZEC/USD | 727.52 | 62.24 | -0.07% | 0.58x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 10 | SOL/USD | 57.78 | 58.94 | -0.19% | 0.73x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XDG/USD | 0.0479302 | 53.75 | -0.35% | 2.15x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 12 | AVAX/USD | 5.78 | 47.52 | -0.16% | 1.76x | WEAK 44/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.0069 | 100.00 | +0.18% | 3.19x | 7964 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD | 354.28 | 74.62 | +0.05% | 2.61x | 9234 | STRONG 77/100 | HIGH 61/100 | Watch |

**Same-run overlap:** UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
