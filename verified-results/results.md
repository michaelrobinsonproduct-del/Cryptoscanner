# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T15:16:38.068063+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49125894628
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 452580a3fdf882bc31bee08110f987c7adcc6eca (atomic ledger/results publication)
**Ledger generation:** 4016 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.62 | 85.957 | 81.697 | +3.93% | +0.06% | 1.39x | 1.6 | 2026-12-13T15:16:29.912557+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1482.81 | 78.120 | 67.117 | +1.74% | +0.14% | 2.03x | 0.1 | 2026-12-13T15:16:29.912557+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5219 | 77.818 | 67.198 | +1.97% | +0.09% | 2.02x | 3.2 | 2026-12-13T15:16:29.912557+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | KAS/USD | 0.02454 | 77.722 | 68.458 | +10.14% | +0.25% | 1.80x | 28.5 | 2026-12-13T15:16:29.912557+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 5 | XBT/USD | 47950.8 | 75.212 | 60.108 | +0.73% | +0.02% | 3.59x | 0.0 | 2026-12-13T15:16:29.912557+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETC/USD | 4.932 | 73.972 | 70.866 | +6.06% | +0.84% | 0.89x | 12.1 | 2026-12-13T15:16:29.912557+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | UNI/USD | 3.9586 | 67.406 | 69.768 | +4.55% | +0.16% | 0.68x | 4.0 | 2026-12-13T15:16:29.912557+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ZEC/USD | 728.01 | 64.638 | 67.784 | +1.96% | +0.02% | 0.68x | 1.9 | 2026-12-13T15:16:29.912557+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.14 | 60.731 | 68.755 | +7.48% | -0.56% | 0.48x | 18.7 | 2026-12-13T15:16:29.912557+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | BNB/USD | 451.36 | 59.359 | 43.482 | +0.36% | +0.18% | 14.16x | 2.2 | 2026-12-13T15:16:29.912557+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SOL/USD | 57.58 | 56.132 | 60.140 | +0.86% | -0.02% | 0.61x | 1.7 | 2026-12-13T15:16:29.912557+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PEPE/USD | 3.634e-06 | 52.123 | 55.191 | +2.80% | +0.22% | 0.58x | 2.8 | 2026-12-13T15:16:29.912557+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 81.697 | 61.62 | +0.06% | 1.39x |
| 2 | ETC/USD | 70.866 | 4.932 | +0.84% | 0.89x |
| 3 | UNI/USD | 69.768 | 3.9586 | +0.16% | 0.68x |
| 4 | LIGHTER/USD | 68.755 | 2.14 | -0.56% | 0.48x |
| 5 | KAS/USD | 68.458 | 0.02454 | +0.25% | 1.80x |
| 6 | ZEC/USD | 67.784 | 728.01 | +0.02% | 0.68x |
| 7 | NEAR/USD | 67.198 | 2.5219 | +0.09% | 2.02x |
| 8 | ETH/USD | 67.117 | 1482.81 | +0.14% | 2.03x |
| 9 | SOL/USD | 60.140 | 57.58 | -0.02% | 0.61x |
| 10 | XBT/USD | 60.108 | 47950.8 | +0.02% | 3.59x |
| 11 | PEPE/USD | 55.191 | 3.634e-06 | +0.22% | 0.58x |
| 12 | BNB/USD | 43.482 | 451.36 | +0.18% | 14.16x |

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

- Persisted scans: 4016; predictions: 38420; observations: 2429988.
- Matured sampled outcomes across 1/6/24/48h: 112831; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 955 (sampled only; not a success-rate estimate).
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

**Writer:** 49125894628 · **Generation:** 4016 · **Legacy run:** 49125894628
**Main quote time:** 2026-12-13T15:16:38.068063+00:00 · **Legacy report time:** 2026-12-13T15:17:20.016385+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.62 | 85.96 | +0.06% | 1.39x | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1482.81 | 78.12 | +0.14% | 2.03x | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.5219 | 77.82 | +0.09% | 2.02x | STRONG 94/100 | HIGH 55/100 | Watch |
| 4 | KAS/USD ⭐ | 0.02454 | 77.72 | +0.25% | 1.80x | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 5 | XBT/USD | 47950.8 | 75.21 | +0.02% | 3.59x | STRONG 83/100 | HIGH 55/100 | Watch |
| 6 | ETC/USD | 4.932 | 73.97 | +0.84% | 0.89x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 7 | UNI/USD | 3.9586 | 67.41 | +0.16% | 0.68x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 8 | ZEC/USD | 728.01 | 64.64 | +0.02% | 0.68x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | LIGHTER/USD | 2.14 | 60.73 | -0.56% | 0.48x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 10 | BNB/USD | 451.36 | 59.36 | +0.18% | 14.16x | STRONG 75/100 | HIGH 55/100 | Watch |
| 11 | SOL/USD | 57.58 | 56.13 | -0.02% | 0.61x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PEPE/USD | 3.634e-06 | 52.12 | +0.22% | 0.58x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.65 | 98.29 | +0.06% | 1.39x | 7579 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | KAS/USD ⭐ | 0.02454 | 78.59 | +0.25% | 1.80x | 4207 | STRONG 89/100 | HIGH 61/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1481.9 | 76.49 | +0.14% | 2.03x | 28929 | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.5221 | 73.72 | +0.09% | 2.02x | 10255 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, ETH/USD, NEAR/USD, KAS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
