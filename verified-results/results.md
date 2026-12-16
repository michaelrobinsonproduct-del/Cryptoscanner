# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T01:44:21.419691+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49694669184
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ec92ba3905524428d34dae32a954568dde24a725 (atomic ledger/results publication)
**Ledger generation:** 4320 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5325 | 68.880 | 57.352 | +0.60% | +0.19% | 2.06x | 3.8 | 2026-12-16T01:44:15.062632+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LTC/USD | 40.91 | 65.041 | 57.727 | +0.74% | +0.37% | 1.55x | 4.9 | 2026-12-16T01:44:15.062632+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | IMX/USD | 0.07373 | 61.420 | 61.255 | +8.67% | -0.70% | 1.37x | 30.0 | 2026-12-16T01:44:15.062632+00:00 | Not calibrated | WEAK 41/100 | EXTREME 85/100 | Do nothing | WATCH |
| 4 | XBT/USD | 44445.9 | 60.047 | 58.267 | +0.47% | +0.09% | 1.13x | 0.0 | 2026-12-16T01:44:15.062632+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ADA/USD | 0.120077 | 59.505 | 44.093 | +0.52% | +0.08% | 3.87x | 7.0 | 2026-12-16T01:44:15.062632+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZRX/USD | 0.06604 | 58.999 | 51.039 | +5.97% | +1.58% | 1.01x | 43.8 | 2026-12-16T01:44:15.062632+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 96/100 | Do nothing | WATCH |
| 7 | TAO/USD | 144.8995 | 57.113 | 54.860 | +0.34% | +0.14% | 1.15x | 5.0 | 2026-12-16T01:44:15.062632+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.3482 | 56.445 | 58.458 | +0.74% | +0.52% | 0.54x | 3.4 | 2026-12-16T01:44:15.062632+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1384.23 | 56.025 | 57.537 | +0.37% | -0.07% | 0.88x | 0.1 | 2026-12-16T01:44:15.062632+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | FIGHT/USD | 0.04332 | 53.026 | 47.931 | +3.00% | +1.03% | 1.00x | 20.8 | 2026-12-16T01:44:15.062632+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | XMR/USD | 352.26 | 46.382 | 55.649 | +0.84% | -0.04% | 0.09x | 10.5 | 2026-12-16T01:44:15.062632+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0441972 | 45.221 | 45.969 | +0.26% | -0.06% | 0.95x | 0.8 | 2026-12-16T01:44:15.062632+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | IMX/USD | 61.255 | 0.07373 | -0.70% | 1.37x |
| 2 | NEAR/USD | 58.458 | 2.3482 | +0.52% | 0.54x |
| 3 | XBT/USD | 58.267 | 44445.9 | +0.09% | 1.13x |
| 4 | LTC/USD | 57.727 | 40.91 | +0.37% | 1.55x |
| 5 | ETH/USD | 57.537 | 1384.23 | -0.07% | 0.88x |
| 6 | SUI/USD | 57.352 | 0.5325 | +0.19% | 2.06x |
| 7 | XMR/USD | 55.649 | 352.26 | -0.04% | 0.09x |
| 8 | TAO/USD | 54.860 | 144.8995 | +0.14% | 1.15x |
| 9 | ZRX/USD | 51.039 | 0.06604 | +1.58% | 1.01x |
| 10 | FIGHT/USD | 47.931 | 0.04332 | +1.03% | 1.00x |
| 11 | XDG/USD | 45.969 | 0.0441972 | -0.06% | 0.95x |
| 12 | ADA/USD | 44.093 | 0.120077 | +0.08% | 3.87x |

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

- Persisted scans: 4320; predictions: 41734; observations: 2612147.
- Matured sampled outcomes across 1/6/24/48h: 123185; gap abstentions: 38789. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49694669184 · **Generation:** 4320 · **Legacy run:** 49694669184
**Main quote time:** 2026-12-16T01:44:21.419691+00:00 · **Legacy report time:** 2026-12-16T01:44:52.681626+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.5325 | 68.88 | +0.19% | 2.06x | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD ⭐ | 40.91 | 65.04 | +0.37% | 1.55x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 3 | IMX/USD | 0.07373 | 61.42 | -0.70% | 1.37x | WEAK 41/100 | EXTREME 85/100 | Do nothing |
| 4 | XBT/USD ⭐ | 44445.9 | 60.05 | +0.09% | 1.13x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 5 | ADA/USD | 0.120077 | 59.51 | +0.08% | 3.87x | STRONG 75/100 | HIGH 55/100 | Watch |
| 6 | ZRX/USD ⭐ | 0.06604 | 59.00 | +1.58% | 1.01x | MODERATE 59/100 | EXTREME 96/100 | Do nothing |
| 7 | TAO/USD | 144.8995 | 57.11 | +0.14% | 1.15x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 8 | NEAR/USD | 2.3482 | 56.45 | +0.52% | 0.54x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1384.23 | 56.03 | -0.07% | 0.88x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 10 | FIGHT/USD | 0.04332 | 53.03 | +1.03% | 1.00x | MODERATE 47/100 | VERY_HIGH 74/100 | Watch |
| 11 | XMR/USD | 352.26 | 46.38 | -0.04% | 0.09x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | XDG/USD | 0.0441972 | 45.22 | -0.06% | 0.95x | WEAK 28/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZRX/USD ⭐ | 0.06604 | 69.60 | +1.58% | 1.01x | 1938 | STRONG 70/100 | EXTREME 86/100 | Do nothing |
| 2 | XBT/USD ⭐ | 44421.6 | 57.71 | +0.09% | 1.13x | 197044 | MODERATE 64/100 | HIGH 62/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5318 | 54.94 | +0.19% | 2.06x | 7038 | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | LTC/USD ⭐ | 40.9 | 54.08 | +0.37% | 1.55x | 17904 | STRONG 82/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** SUI/USD, LTC/USD, XBT/USD, ZRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
