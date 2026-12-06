# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T19:27:27.903668+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47691261937
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d522472af82f3b9a155daed91704d1851389d82e (atomic ledger/results publication)
**Ledger generation:** 3286 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.368 | 99.692 | 96.272 | +10.02% | +0.39% | 1.15x | 7.5 | 2026-12-06T19:27:19.835862+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | UNI/USD | 4.0191 | 96.561 | 93.959 | +7.32% | -0.15% | 1.33x | 3.7 | 2026-12-06T19:27:19.835862+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1435.64 | 95.493 | 99.965 | +8.11% | -0.37% | 0.74x | 0.1 | 2026-12-06T19:27:19.835862+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XBT/USD | 45960.4 | 92.190 | 99.989 | +6.82% | -0.13% | 0.29x | 0.0 | 2026-12-06T19:27:19.835862+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SOL/USD | 61.46 | 91.626 | 99.187 | +8.68% | -0.16% | 0.33x | 1.6 | 2026-12-06T19:27:19.835862+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | HYPE/USD | 62.35 | 91.537 | 97.345 | +6.16% | +0.31% | 0.27x | 1.6 | 2026-12-06T19:27:19.835862+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0489897 | 89.996 | 99.449 | +10.11% | -0.30% | 0.20x | 1.1 | 2026-12-06T19:27:19.835862+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.9741 | 89.261 | 92.214 | +5.58% | -0.13% | 0.77x | 3.7 | 2026-12-06T19:27:19.835862+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TAO/USD | 154.7796 | 87.243 | 95.943 | +7.39% | -0.18% | 0.22x | 8.1 | 2026-12-06T19:27:19.835862+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ADA/USD | 0.128082 | 86.446 | 86.470 | +4.94% | -0.17% | 1.08x | 6.2 | 2026-12-06T19:27:19.835862+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5875 | 81.337 | 87.215 | +4.72% | -0.24% | 0.53x | 1.7 | 2026-12-06T19:27:19.835862+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | LTC/USD | 33.86 | 79.584 | 87.220 | +5.02% | -0.65% | 0.56x | 5.9 | 2026-12-06T19:27:19.835862+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 45960.4 | -0.13% | 0.29x |
| 2 | ETH/USD | 99.965 | 1435.64 | -0.37% | 0.74x |
| 3 | XDG/USD | 99.449 | 0.0489897 | -0.30% | 0.20x |
| 4 | SOL/USD | 99.187 | 61.46 | -0.16% | 0.33x |
| 5 | HYPE/USD | 97.345 | 62.35 | +0.31% | 0.27x |
| 6 | INJ/USD | 96.272 | 5.368 | +0.39% | 1.15x |
| 7 | TAO/USD | 95.943 | 154.7796 | -0.18% | 0.22x |
| 8 | UNI/USD | 93.959 | 4.0191 | -0.15% | 1.33x |
| 9 | NEAR/USD | 92.214 | 2.9741 | -0.13% | 0.77x |
| 10 | LTC/USD | 87.220 | 33.86 | -0.65% | 0.56x |
| 11 | SUI/USD | 87.215 | 0.5875 | -0.24% | 0.53x |
| 12 | ADA/USD | 86.470 | 0.128082 | -0.17% | 1.08x |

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

- Persisted scans: 3286; predictions: 30393; observations: 1992955.
- Matured sampled outcomes across 1/6/24/48h: 85503; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 580 (sampled only; not a success-rate estimate).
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

**Writer:** 47691261937 · **Generation:** 3286 · **Legacy run:** 47691261937
**Main quote time:** 2026-12-06T19:27:27.903668+00:00 · **Legacy report time:** 2026-12-06T19:28:04.544766+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.368 | 99.69 | +0.39% | 1.15x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | UNI/USD | 4.0191 | 96.56 | -0.15% | 1.33x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1435.64 | 95.49 | -0.37% | 0.74x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 4 | XBT/USD | 45960.4 | 92.19 | -0.13% | 0.29x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 5 | SOL/USD | 61.46 | 91.63 | -0.16% | 0.33x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 6 | HYPE/USD | 62.35 | 91.54 | +0.31% | 0.27x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 7 | XDG/USD | 0.0489897 | 90.00 | -0.30% | 0.20x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 8 | NEAR/USD | 2.9741 | 89.26 | -0.13% | 0.77x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 9 | TAO/USD | 154.7796 | 87.24 | -0.18% | 0.22x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 10 | ADA/USD | 0.128082 | 86.45 | -0.17% | 1.08x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 11 | SUI/USD | 0.5875 | 81.34 | -0.24% | 0.53x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 12 | LTC/USD | 33.86 | 79.58 | -0.65% | 0.56x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.368 | 90.60 | +0.39% | 1.15x | 18167 | STRONG 90/100 | HIGH 62/100 | Watch |

**Same-run overlap:** INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
