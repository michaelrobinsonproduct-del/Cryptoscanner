# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T18:38:13.132635+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50126631457
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5d55754d7b7904cd99b4da2e20850cb680dc0221 (atomic ledger/results publication)
**Ledger generation:** 4516 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1489.16 | 111.405 | 99.966 | +9.59% | +0.18% | 2.05x | 0.1 | 2026-12-17T18:38:03.659939+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0473679 | 103.799 | 90.285 | +7.60% | -0.30% | 5.26x | 0.0 | 2026-12-17T18:38:03.659939+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.884e-06 | 102.086 | 96.882 | +6.91% | +0.49% | 1.27x | 5.2 | 2026-12-17T18:38:03.659939+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10288 | 100.898 | 94.169 | +6.49% | +1.20% | 1.07x | 11.7 | 2026-12-17T18:38:03.659939+00:00 | Not calibrated | STRONG 80/100 | HIGH 68/100 | Watch | WATCH |
| 5 | LINK/USD | 7.60679 | 98.902 | 99.349 | +9.36% | -0.38% | 1.14x | 1.3 | 2026-12-17T18:38:03.659939+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 6 | AVAX/USD | 6.044 | 98.606 | 84.019 | +6.35% | -0.08% | 4.09x | 1.7 | 2026-12-17T18:38:03.659939+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 58.02 | 97.369 | 99.138 | +7.15% | -0.43% | 1.04x | 1.7 | 2026-12-17T18:38:03.659939+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5757 | 95.184 | 98.263 | +9.26% | -0.05% | 0.72x | 3.5 | 2026-12-17T18:38:03.659939+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ADA/USD | 0.129662 | 94.338 | 98.187 | +7.65% | -0.25% | 0.74x | 3.6 | 2026-12-17T18:38:03.659939+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | TAO/USD | 163.5778 | 94.089 | 96.511 | +8.17% | -0.20% | 0.86x | 7.0 | 2026-12-17T18:38:03.659939+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XRP/USD | 0.77655 | 93.781 | 96.798 | +5.98% | +0.05% | 0.67x | 0.1 | 2026-12-17T18:38:03.659939+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XLM/USD | 0.120409 | 90.881 | 92.990 | +6.16% | +0.00% | 0.79x | 3.4 | 2026-12-17T18:38:03.659939+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1489.16 | +0.18% | 2.05x |
| 2 | LINK/USD | 99.349 | 7.60679 | -0.38% | 1.14x |
| 3 | SOL/USD | 99.138 | 58.02 | -0.43% | 1.04x |
| 4 | SUI/USD | 98.263 | 0.5757 | -0.05% | 0.72x |
| 5 | ADA/USD | 98.187 | 0.129662 | -0.25% | 0.74x |
| 6 | PEPE/USD | 96.882 | 3.884e-06 | +0.49% | 1.27x |
| 7 | XRP/USD | 96.798 | 0.77655 | +0.05% | 0.67x |
| 8 | TAO/USD | 96.511 | 163.5778 | -0.20% | 0.86x |
| 9 | ALGO/USD | 94.169 | 0.10288 | +1.20% | 1.07x |
| 10 | XLM/USD | 92.990 | 0.120409 | +0.00% | 0.79x |
| 11 | XDG/USD | 90.285 | 0.0473679 | -0.30% | 5.26x |
| 12 | AVAX/USD | 84.019 | 6.044 | -0.08% | 4.09x |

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

- Persisted scans: 4516; predictions: 44064; observations: 2729585.
- Matured sampled outcomes across 1/6/24/48h: 130674; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50126631457 · **Generation:** 4516 · **Legacy run:** 50126631457
**Main quote time:** 2026-12-17T18:38:13.132635+00:00 · **Legacy report time:** 2026-12-17T18:38:53.212678+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1489.16 | 111.41 | +0.18% | 2.05x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD | 0.0473679 | 103.80 | -0.30% | 5.26x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.884e-06 | 102.09 | +0.49% | 1.27x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.10288 | 100.90 | +1.20% | 1.07x | STRONG 90/100 | HIGH 68/100 | Watch |
| 5 | LINK/USD | 7.60679 | 98.90 | -0.38% | 1.14x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 6 | AVAX/USD | 6.044 | 98.61 | -0.08% | 4.09x | STRONG 79/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 58.02 | 97.37 | -0.43% | 1.04x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 8 | SUI/USD | 0.5757 | 95.18 | -0.05% | 0.72x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 9 | ADA/USD | 0.129662 | 94.34 | -0.25% | 0.74x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 10 | TAO/USD | 163.5778 | 94.09 | -0.20% | 0.86x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 11 | XRP/USD | 0.77655 | 93.78 | +0.05% | 0.67x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 12 | XLM/USD | 0.120409 | 90.88 | +0.00% | 0.79x | MODERATE 65/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1487.59 | 100.00 | +0.18% | 2.05x | 52772 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.889e-06 | 91.98 | +0.49% | 1.27x | 7597 | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.10292 | 88.90 | +1.20% | 1.07x | 10763 | STRONG 89/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD, PEPE/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
