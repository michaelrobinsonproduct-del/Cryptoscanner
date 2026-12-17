# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T13:01:19.152393+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50057620982
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 66ce00d893c7376b9da7f5abc4440daf2cf93967 (atomic ledger/results publication)
**Ledger generation:** 4493 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.48526 | 110.235 | 97.194 | +7.61% | -0.39% | 4.08x | 5.6 | 2026-12-17T13:01:10.141621+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DOT/USD | 0.5704 | 99.836 | 86.161 | +6.88% | -0.23% | 2.48x | 1.8 | 2026-12-17T13:01:10.141621+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 41.78 | 98.852 | 80.231 | +3.78% | +0.72% | 3.41x | 2.4 | 2026-12-17T13:01:10.141621+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.76515 | 96.365 | 85.514 | +4.42% | -0.15% | 2.16x | 0.9 | 2026-12-17T13:01:10.141621+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5612 | 96.350 | 99.109 | +6.51% | -0.20% | 0.82x | 1.8 | 2026-12-17T13:01:10.141621+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XLM/USD | 0.11963 | 93.730 | 91.607 | +5.47% | -0.20% | 1.31x | 3.4 | 2026-12-17T13:01:10.141621+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TAO/USD | 160.7582 | 91.092 | 96.779 | +6.31% | -0.05% | 0.45x | 4.8 | 2026-12-17T13:01:10.141621+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 45557.2 | 89.753 | 80.077 | +3.58% | -0.12% | 2.03x | 0.0 | 2026-12-17T13:01:10.141621+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ETH/USD | 1440.43 | 89.271 | 97.012 | +6.01% | +0.11% | 0.17x | 0.1 | 2026-12-17T13:01:10.141621+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ADA/USD | 0.129959 | 88.300 | 97.074 | +7.89% | -0.22% | 0.23x | 5.9 | 2026-12-17T13:01:10.141621+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | HYPE/USD | 65.26 | 86.731 | 73.182 | +2.71% | -0.29% | 5.16x | 1.5 | 2026-12-17T13:01:10.141621+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.84e-06 | 86.349 | 92.285 | +5.70% | -0.08% | 0.45x | 5.2 | 2026-12-17T13:01:10.141621+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 99.109 | 0.5612 | -0.20% | 0.82x |
| 2 | LINK/USD | 97.194 | 7.48526 | -0.39% | 4.08x |
| 3 | ADA/USD | 97.074 | 0.129959 | -0.22% | 0.23x |
| 4 | ETH/USD | 97.012 | 1440.43 | +0.11% | 0.17x |
| 5 | TAO/USD | 96.779 | 160.7582 | -0.05% | 0.45x |
| 6 | PEPE/USD | 92.285 | 3.84e-06 | -0.08% | 0.45x |
| 7 | XLM/USD | 91.607 | 0.11963 | -0.20% | 1.31x |
| 8 | DOT/USD | 86.161 | 0.5704 | -0.23% | 2.48x |
| 9 | XRP/USD | 85.514 | 0.76515 | -0.15% | 2.16x |
| 10 | LTC/USD | 80.231 | 41.78 | +0.72% | 3.41x |
| 11 | XBT/USD | 80.077 | 45557.2 | -0.12% | 2.03x |
| 12 | HYPE/USD | 73.182 | 65.26 | -0.29% | 5.16x |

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

- Persisted scans: 4493; predictions: 43788; observations: 2715877.
- Matured sampled outcomes across 1/6/24/48h: 129375; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50057620982 · **Generation:** 4493 · **Legacy run:** 50057620982
**Main quote time:** 2026-12-17T13:01:19.152393+00:00 · **Legacy report time:** 2026-12-17T13:01:58.235916+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD | 7.48526 | 110.24 | -0.39% | 4.08x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | DOT/USD | 0.5704 | 99.84 | -0.23% | 2.48x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD ⭐ | 41.78 | 98.85 | +0.72% | 3.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD | 0.76515 | 96.37 | -0.15% | 2.16x | STRONG 78/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.5612 | 96.35 | -0.20% | 0.82x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 6 | XLM/USD | 0.11963 | 93.73 | -0.20% | 1.31x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | TAO/USD | 160.7582 | 91.09 | -0.05% | 0.45x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD | 45557.2 | 89.75 | -0.12% | 2.03x | STRONG 75/100 | HIGH 61/100 | Watch |
| 9 | ETH/USD | 1440.43 | 89.27 | +0.11% | 0.17x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 10 | ADA/USD | 0.129959 | 88.30 | -0.22% | 0.23x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 11 | HYPE/USD | 65.26 | 86.73 | -0.29% | 5.16x | STRONG 73/100 | HIGH 61/100 | Watch |
| 12 | PEPE/USD | 3.84e-06 | 86.35 | -0.08% | 0.45x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 41.72 | 96.09 | +0.72% | 3.41x | 17294 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
