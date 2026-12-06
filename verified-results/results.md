# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T19:17:08.472997+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47690212940
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** fa7ff73f6ed0f52bde31811a95546541324486fd (atomic ledger/results publication)
**Ledger generation:** 3285 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.9824 | 97.998 | 93.443 | +5.88% | +0.17% | 1.37x | 5.4 | 2026-12-06T19:17:00.642776+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1442.59 | 97.748 | 99.237 | +8.64% | +0.04% | 0.83x | 1.5 | 2026-12-06T19:17:00.642776+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 3 | INJ/USD | 5.375 | 97.034 | 98.139 | +10.17% | +0.54% | 0.62x | 3.7 | 2026-12-06T19:17:00.642776+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SOL/USD | 61.58 | 95.374 | 99.188 | +8.89% | -0.13% | 0.68x | 1.6 | 2026-12-06T19:17:00.642776+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XDG/USD | 0.04912 | 94.207 | 99.725 | +10.40% | -0.15% | 0.52x | 0.6 | 2026-12-06T19:17:00.642776+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | UNI/USD | 4.0225 | 93.496 | 93.946 | +7.42% | +0.07% | 0.92x | 4.0 | 2026-12-06T19:17:00.642776+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 46090.8 | 92.446 | 99.989 | +7.12% | +0.09% | 0.20x | 0.0 | 2026-12-06T19:17:00.642776+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | HYPE/USD | 62.39 | 92.062 | 97.822 | +6.23% | -0.21% | 0.53x | 1.6 | 2026-12-06T19:17:00.642776+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | QNT/USD | 118.06 | 88.533 | 86.660 | +5.64% | +0.61% | 0.88x | 6.8 | 2026-12-06T19:17:00.642776+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 10 | TAO/USD | 154.9943 | 88.497 | 96.281 | +7.54% | -0.02% | 0.23x | 7.4 | 2026-12-06T19:17:00.642776+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5868 | 85.158 | 86.341 | +4.60% | -0.36% | 1.06x | 1.7 | 2026-12-06T19:17:00.642776+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ADA/USD | 0.128189 | 85.018 | 88.139 | +5.02% | -0.29% | 0.83x | 4.1 | 2026-12-06T19:17:00.642776+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46090.8 | +0.09% | 0.20x |
| 2 | XDG/USD | 99.725 | 0.04912 | -0.15% | 0.52x |
| 3 | ETH/USD | 99.237 | 1442.59 | +0.04% | 0.83x |
| 4 | SOL/USD | 99.188 | 61.58 | -0.13% | 0.68x |
| 5 | INJ/USD | 98.139 | 5.375 | +0.54% | 0.62x |
| 6 | HYPE/USD | 97.822 | 62.39 | -0.21% | 0.53x |
| 7 | TAO/USD | 96.281 | 154.9943 | -0.02% | 0.23x |
| 8 | UNI/USD | 93.946 | 4.0225 | +0.07% | 0.92x |
| 9 | NEAR/USD | 93.443 | 2.9824 | +0.17% | 1.37x |
| 10 | ADA/USD | 88.139 | 0.128189 | -0.29% | 0.83x |
| 11 | QNT/USD | 86.660 | 118.06 | +0.61% | 0.88x |
| 12 | SUI/USD | 86.341 | 0.5868 | -0.36% | 1.06x |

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

- Persisted scans: 3285; predictions: 30381; observations: 1992347.
- Matured sampled outcomes across 1/6/24/48h: 85451; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 578 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47690212940 · **Generation:** 3285 · **Legacy run:** 47690212940
**Main quote time:** 2026-12-06T19:17:08.472997+00:00 · **Legacy report time:** 2026-12-06T19:17:38.880575+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.9824 | 98.00 | +0.17% | 1.37x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD | 1442.59 | 97.75 | +0.04% | 0.83x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 3 | INJ/USD | 5.375 | 97.03 | +0.54% | 0.62x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 4 | SOL/USD | 61.58 | 95.37 | -0.13% | 0.68x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 5 | XDG/USD | 0.04912 | 94.21 | -0.15% | 0.52x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 6 | UNI/USD | 4.0225 | 93.50 | +0.07% | 0.92x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD | 46090.8 | 92.45 | +0.09% | 0.20x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 8 | HYPE/USD | 62.39 | 92.06 | -0.21% | 0.53x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 9 | QNT/USD | 118.06 | 88.53 | +0.61% | 0.88x | STRONG 74/100 | HIGH 62/100 | Watch |
| 10 | TAO/USD | 154.9943 | 88.50 | -0.02% | 0.23x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 11 | SUI/USD | 0.5868 | 85.16 | -0.36% | 1.06x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 12 | ADA/USD | 0.128189 | 85.02 | -0.29% | 0.83x | MODERATE 48/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06624 | 100.00 | +2.59% | 5.18x | 33980 | STRONG 90/100 | VERY_HIGH 77/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.98 | 93.93 | +0.17% | 1.37x | 24955 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
