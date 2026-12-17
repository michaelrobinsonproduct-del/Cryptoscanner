# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T16:22:06.987813+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50098228060
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 785e9c4fe5ab444d22a18b55b69eff940d1afae4 (atomic ledger/results publication)
**Ledger generation:** 4507 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.76827 | 103.405 | 88.887 | +4.85% | -0.10% | 3.51x | 0.1 | 2026-12-17T16:22:00.955725+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5646 | 100.798 | 98.232 | +7.16% | +0.12% | 1.19x | 3.5 | 2026-12-17T16:22:00.955725+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 3 | AAVE/USD | 92.79 | 98.036 | 90.631 | +7.52% | +0.26% | 1.61x | 5.4 | 2026-12-17T16:22:00.955725+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ADA/USD | 0.128822 | 93.592 | 97.632 | +6.95% | +0.30% | 0.45x | 4.7 | 2026-12-17T16:22:00.955725+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ETH/USD | 1467.82 | 92.844 | 99.966 | +8.02% | -0.01% | 0.29x | 0.1 | 2026-12-17T16:22:00.955725+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SOL/USD | 57.31 | 91.534 | 94.977 | +5.84% | +0.30% | 0.51x | 1.7 | 2026-12-17T16:22:00.955725+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03428 | 90.630 | 88.525 | +5.44% | +0.09% | 1.17x | 2.9 | 2026-12-17T16:22:00.955725+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 8 | LINK/USD | 7.53453 | 90.316 | 96.696 | +8.32% | +0.22% | 0.25x | 6.6 | 2026-12-17T16:22:00.955725+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TAO/USD | 160.6245 | 88.668 | 94.937 | +6.22% | +0.38% | 0.18x | 7.2 | 2026-12-17T16:22:00.955725+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5742 | 88.200 | 86.451 | +7.59% | -0.24% | 1.30x | 1.7 | 2026-12-17T16:22:00.955725+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0467174 | 82.728 | 87.106 | +6.12% | +0.00% | 0.56x | 0.3 | 2026-12-17T16:22:00.955725+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XLM/USD | 0.118535 | 79.986 | 85.217 | +4.51% | -0.04% | 0.50x | 0.1 | 2026-12-17T16:22:00.955725+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1467.82 | -0.01% | 0.29x |
| 2 | SUI/USD | 98.232 | 0.5646 | +0.12% | 1.19x |
| 3 | ADA/USD | 97.632 | 0.128822 | +0.30% | 0.45x |
| 4 | LINK/USD | 96.696 | 7.53453 | +0.22% | 0.25x |
| 5 | SOL/USD | 94.977 | 57.31 | +0.30% | 0.51x |
| 6 | TAO/USD | 94.937 | 160.6245 | +0.38% | 0.18x |
| 7 | AAVE/USD | 90.631 | 92.79 | +0.26% | 1.61x |
| 8 | XRP/USD | 88.887 | 0.76827 | -0.10% | 3.51x |
| 9 | NIGHT/USD | 88.525 | 0.03428 | +0.09% | 1.17x |
| 10 | XDG/USD | 87.106 | 0.0467174 | +0.00% | 0.56x |
| 11 | DOT/USD | 86.451 | 0.5742 | -0.24% | 1.30x |
| 12 | XLM/USD | 85.217 | 0.118535 | -0.04% | 0.50x |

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

- Persisted scans: 4507; predictions: 43956; observations: 2724206.
- Matured sampled outcomes across 1/6/24/48h: 130166; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50098228060 · **Generation:** 4507 · **Legacy run:** 50098228060
**Main quote time:** 2026-12-17T16:22:06.987813+00:00 · **Legacy report time:** 2026-12-17T16:22:37.996676+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.76827 | 103.41 | -0.10% | 3.51x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5646 | 100.80 | +0.12% | 1.19x | STRONG 85/100 | HIGH 62/100 | Watch |
| 3 | AAVE/USD ⭐ | 92.79 | 98.04 | +0.26% | 1.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ADA/USD | 0.128822 | 93.59 | +0.30% | 0.45x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 5 | ETH/USD | 1467.82 | 92.84 | -0.01% | 0.29x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 6 | SOL/USD | 57.31 | 91.53 | +0.30% | 0.51x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.03428 | 90.63 | +0.09% | 1.17x | STRONG 80/100 | HIGH 62/100 | Watch |
| 8 | LINK/USD | 7.53453 | 90.32 | +0.22% | 0.25x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 9 | TAO/USD | 160.6245 | 88.67 | +0.38% | 0.18x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 10 | DOT/USD | 0.5742 | 88.20 | -0.24% | 1.30x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 11 | XDG/USD | 0.0467174 | 82.73 | +0.00% | 0.56x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 12 | XLM/USD | 0.118535 | 79.99 | -0.04% | 0.50x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.002555 | 96.17 | +1.07% | 72.43x | 5251 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5646 | 94.08 | +0.12% | 1.19x | 8106 | STRONG 82/100 | HIGH 62/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.03431 | 93.22 | +0.09% | 1.17x | 20974 | STRONG 82/100 | HIGH 62/100 | Watch |
| 4 | PEPE/USD | 3.805e-06 | 90.23 | +0.29% | 1.12x | 7546 | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | AAVE/USD ⭐ | 92.79 | 86.30 | +0.26% | 1.61x | 6484 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** SUI/USD, AAVE/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
