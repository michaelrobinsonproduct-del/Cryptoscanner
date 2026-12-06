# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T11:27:49.847231+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47643656956
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** b6c9d150ec1607aa67036fa9bebc2d5a15672193 (atomic ledger/results publication)
**Ledger generation:** 3237 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0466681 | 96.977 | 88.839 | +4.89% | -0.11% | 1.87x | 0.8 | 2026-12-06T11:27:41.687731+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 59.86 | 95.023 | 95.138 | +5.85% | -0.12% | 1.05x | 1.7 | 2026-12-06T11:27:41.687731+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.229e-06 | 92.809 | 89.314 | +7.42% | +0.44% | 1.13x | 12.4 | 2026-12-06T11:27:41.687731+00:00 | Not calibrated | STRONG 76/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XBT/USD | 44888.9 | 92.080 | 85.266 | +4.33% | -0.23% | 1.80x | 0.0 | 2026-12-06T11:27:41.687731+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | INJ/USD | 5.313 | 91.346 | 94.353 | +8.90% | -0.61% | 1.01x | 11.3 | 2026-12-06T11:27:41.687731+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | ARB/USD | 0.1132 | 90.611 | 85.568 | +11.75% | +2.62% | 0.20x | 17.7 | 2026-12-06T11:27:41.687731+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ETH/USD | 1404.71 | 89.505 | 95.460 | +5.79% | -0.41% | 0.61x | 0.1 | 2026-12-06T11:27:41.687731+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | HYPE/USD | 61.96 | 87.926 | 92.692 | +5.50% | -0.21% | 0.63x | 1.6 | 2026-12-06T11:27:41.687731+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | AAVE/USD | 81.73 | 84.964 | 86.797 | +7.16% | -0.33% | 0.98x | 6.1 | 2026-12-06T11:27:41.687731+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 10 | TAO/USD | 152.0387 | 83.399 | 89.354 | +5.49% | -0.08% | 0.45x | 8.1 | 2026-12-06T11:27:41.687731+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | BCH/USD | 172.55 | 78.648 | 87.874 | +9.31% | -0.43% | 0.29x | 8.7 | 2026-12-06T11:27:41.687731+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | UNI/USD | 3.9135 | 77.887 | 84.362 | +4.50% | +0.10% | 0.30x | 4.3 | 2026-12-06T11:27:41.687731+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 95.460 | 1404.71 | -0.41% | 0.61x |
| 2 | SOL/USD | 95.138 | 59.86 | -0.12% | 1.05x |
| 3 | INJ/USD | 94.353 | 5.313 | -0.61% | 1.01x |
| 4 | HYPE/USD | 92.692 | 61.96 | -0.21% | 0.63x |
| 5 | TAO/USD | 89.354 | 152.0387 | -0.08% | 0.45x |
| 6 | PEPE/USD | 89.314 | 3.229e-06 | +0.44% | 1.13x |
| 7 | XDG/USD | 88.839 | 0.0466681 | -0.11% | 1.87x |
| 8 | BCH/USD | 87.874 | 172.55 | -0.43% | 0.29x |
| 9 | AAVE/USD | 86.797 | 81.73 | -0.33% | 0.98x |
| 10 | ARB/USD | 85.568 | 0.1132 | +2.62% | 0.20x |
| 11 | XBT/USD | 85.266 | 44888.9 | -0.23% | 1.80x |
| 12 | UNI/USD | 84.362 | 3.9135 | +0.10% | 0.30x |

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

- Persisted scans: 3237; predictions: 29805; observations: 1963205.
- Matured sampled outcomes across 1/6/24/48h: 83589; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 521 (sampled only; not a success-rate estimate).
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

**Writer:** 47643656956 · **Generation:** 3237 · **Legacy run:** 47643656956
**Main quote time:** 2026-12-06T11:27:49.847231+00:00 · **Legacy report time:** 2026-12-06T11:28:16.250192+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0466681 | 96.98 | -0.11% | 1.87x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD | 59.86 | 95.02 | -0.12% | 1.05x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.229e-06 | 92.81 | +0.44% | 1.13x | STRONG 86/100 | HIGH 68/100 | Watch |
| 4 | XBT/USD | 44888.9 | 92.08 | -0.23% | 1.80x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | INJ/USD | 5.313 | 91.35 | -0.61% | 1.01x | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |
| 6 | ARB/USD | 0.1132 | 90.61 | +2.62% | 0.20x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 7 | ETH/USD | 1404.71 | 89.51 | -0.41% | 0.61x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 8 | HYPE/USD | 61.96 | 87.93 | -0.21% | 0.63x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 9 | AAVE/USD | 81.73 | 84.96 | -0.33% | 0.98x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 10 | TAO/USD | 152.0387 | 83.40 | -0.08% | 0.45x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 11 | BCH/USD | 172.55 | 78.65 | -0.43% | 0.29x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 12 | UNI/USD | 3.9135 | 77.89 | +0.10% | 0.30x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.235e-06 | 84.22 | +0.44% | 1.13x | 10132 | STRONG 82/100 | HIGH 68/100 | Watch |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
