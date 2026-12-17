# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T03:41:09.264506+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49968769373
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 634a04cb4d19069de258de654a7ad932aca6567e (atomic ledger/results publication)
**Ledger generation:** 4453 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.25976 | 91.494 | 76.636 | +4.37% | -0.03% | 12.37x | 10.5 | 2026-12-17T03:41:03.054507+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ETH/USD | 1396.53 | 90.550 | 74.396 | +2.78% | +0.23% | 4.83x | 0.1 | 2026-12-17T03:41:03.054507+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 45039.6 | 88.373 | 71.839 | +2.41% | +0.31% | 2.64x | 0.0 | 2026-12-17T03:41:03.054507+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 55.5 | 87.456 | 71.551 | +2.49% | +0.18% | 3.42x | 1.8 | 2026-12-17T03:41:03.054507+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.74308 | 81.018 | 64.484 | +1.41% | +0.31% | 5.03x | 0.8 | 2026-12-17T03:41:03.054507+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XMR/USD | 356.44 | 75.525 | 70.862 | +3.74% | +0.84% | 1.04x | 13.2 | 2026-12-17T03:41:03.054507+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 7 | HYPE/USD | 66.38 | 74.585 | 84.782 | +4.47% | -0.27% | 0.12x | 3.0 | 2026-12-17T03:41:03.054507+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.00252 | 72.523 | 63.837 | +4.05% | +0.12% | 1.81x | 4.0 | 2026-12-17T03:41:03.054507+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TAO/USD | 154.7445 | 72.080 | 69.191 | +2.33% | +0.48% | 1.05x | 3.1 | 2026-12-17T03:41:03.054507+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5362 | 68.938 | 62.863 | +1.76% | +0.19% | 1.51x | 3.7 | 2026-12-17T03:41:03.054507+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 2.485 | 66.667 | 69.144 | +7.07% | +0.40% | 0.55x | 20.1 | 2026-12-17T03:41:03.054507+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0449355 | 64.435 | 57.739 | +2.07% | +0.32% | 1.51x | 0.5 | 2026-12-17T03:41:03.054507+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 84.782 | 66.38 | -0.27% | 0.12x |
| 2 | LINK/USD | 76.636 | 7.25976 | -0.03% | 12.37x |
| 3 | ETH/USD | 74.396 | 1396.53 | +0.23% | 4.83x |
| 4 | XBT/USD | 71.839 | 45039.6 | +0.31% | 2.64x |
| 5 | SOL/USD | 71.551 | 55.5 | +0.18% | 3.42x |
| 6 | XMR/USD | 70.862 | 356.44 | +0.84% | 1.04x |
| 7 | TAO/USD | 69.191 | 154.7445 | +0.48% | 1.05x |
| 8 | LIGHTER/USD | 69.144 | 2.485 | +0.40% | 0.55x |
| 9 | XRP/USD | 64.484 | 0.74308 | +0.31% | 5.03x |
| 10 | PUMP/USD | 63.837 | 0.00252 | +0.12% | 1.81x |
| 11 | SUI/USD | 62.863 | 0.5362 | +0.19% | 1.51x |
| 12 | XDG/USD | 57.739 | 0.0449355 | +0.32% | 1.51x |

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

- Persisted scans: 4453; predictions: 43308; observations: 2691906.
- Matured sampled outcomes across 1/6/24/48h: 127600; gap abstentions: 40651. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49968769373 · **Generation:** 4453 · **Legacy run:** 49968769373
**Main quote time:** 2026-12-17T03:41:09.264506+00:00 · **Legacy report time:** 2026-12-17T03:41:45.507417+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD | 7.25976 | 91.49 | -0.03% | 12.37x | STRONG 71/100 | HIGH 67/100 | Watch |
| 2 | ETH/USD ⭐ | 1396.53 | 90.55 | +0.23% | 4.83x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 45039.6 | 88.37 | +0.31% | 2.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 55.5 | 87.46 | +0.18% | 3.42x | STRONG 99/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.74308 | 81.02 | +0.31% | 5.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XMR/USD ⭐ | 356.44 | 75.53 | +0.84% | 1.04x | STRONG 78/100 | HIGH 68/100 | Watch |
| 7 | HYPE/USD | 66.38 | 74.58 | -0.27% | 0.12x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 8 | PUMP/USD ⭐ | 0.00252 | 72.52 | +0.12% | 1.81x | STRONG 81/100 | HIGH 55/100 | Watch |
| 9 | TAO/USD ⭐ | 154.7445 | 72.08 | +0.48% | 1.05x | STRONG 81/100 | HIGH 62/100 | Watch |
| 10 | SUI/USD ⭐ | 0.5362 | 68.94 | +0.19% | 1.51x | STRONG 79/100 | HIGH 55/100 | Watch |
| 11 | LIGHTER/USD | 2.485 | 66.67 | +0.40% | 0.55x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 12 | XDG/USD | 0.0449355 | 64.44 | +0.32% | 1.51x | STRONG 77/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1398.22 | 95.35 | +0.23% | 4.83x | 53405 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 45080.7 | 89.45 | +0.31% | 2.64x | 210350 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 55.56 | 88.19 | +0.18% | 3.42x | 30293 | STRONG 99/100 | HIGH 55/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.002521 | 85.16 | +0.12% | 1.81x | 3527 | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | XMR/USD ⭐ | 357 | 84.33 | +0.84% | 1.04x | 9872 | STRONG 82/100 | HIGH 68/100 | Watch |
| 6 | XRP/USD ⭐ | 0.74356 | 78.39 | +0.31% | 5.03x | 26367 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | TAO/USD ⭐ | 154.8279 | 73.56 | +0.48% | 1.05x | 7807 | STRONG 82/100 | HIGH 62/100 | Watch |
| 8 | SUI/USD ⭐ | 0.5365 | 71.19 | +0.19% | 1.51x | 7709 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, XBT/USD, SOL/USD, XRP/USD, XMR/USD, PUMP/USD, TAO/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
