# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T15:07:11.025019+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47664654203
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** cf2663792fcf0490b8ba82ffc69ba0e3b929991e (atomic ledger/results publication)
**Ledger generation:** 3260 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0480416 | 109.686 | 99.521 | +7.98% | -0.97% | 2.74x | 1.0 | 2026-12-06T15:07:03.632715+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04565 | 104.659 | 87.895 | +5.82% | +0.35% | 4.56x | 2.2 | 2026-12-06T15:07:03.632715+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 153.4613 | 101.026 | 94.323 | +6.48% | -0.36% | 1.85x | 11.4 | 2026-12-06T15:07:03.632715+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 4 | XBT/USD | 45887.7 | 98.649 | 99.139 | +6.65% | -0.38% | 1.14x | 1.7 | 2026-12-06T15:07:03.632715+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 5 | INJ/USD | 5.362 | 94.093 | 98.140 | +9.90% | -0.69% | 0.94x | 3.7 | 2026-12-06T15:07:03.632715+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 6 | HYPE/USD | 62.02 | 93.666 | 92.602 | +5.60% | -0.69% | 1.45x | 3.2 | 2026-12-06T15:07:03.632715+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 60.98 | 92.820 | 99.180 | +7.83% | -0.16% | 0.45x | 1.6 | 2026-12-06T15:07:03.632715+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ETH/USD | 1420.53 | 92.670 | 98.663 | +6.98% | -0.53% | 0.67x | 2.7 | 2026-12-06T15:07:03.632715+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SEI/USD | 0.0315 | 90.030 | 76.294 | +6.74% | -0.25% | 2.76x | 3.2 | 2026-12-06T15:07:03.632715+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5921 | 84.819 | 92.117 | +5.54% | -0.37% | 0.46x | 3.4 | 2026-12-06T15:07:03.632715+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | UNI/USD | 4.0064 | 84.610 | 97.129 | +6.99% | -0.79% | 0.14x | 5.7 | 2026-12-06T15:07:03.632715+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | BNB/USD | 452.03 | 82.872 | 88.383 | +6.42% | -0.34% | 0.62x | 4.9 | 2026-12-06T15:07:03.632715+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 99.521 | 0.0480416 | -0.97% | 2.74x |
| 2 | SOL/USD | 99.180 | 60.98 | -0.16% | 0.45x |
| 3 | XBT/USD | 99.139 | 45887.7 | -0.38% | 1.14x |
| 4 | ETH/USD | 98.663 | 1420.53 | -0.53% | 0.67x |
| 5 | INJ/USD | 98.140 | 5.362 | -0.69% | 0.94x |
| 6 | UNI/USD | 97.129 | 4.0064 | -0.79% | 0.14x |
| 7 | TAO/USD | 94.323 | 153.4613 | -0.36% | 1.85x |
| 8 | HYPE/USD | 92.602 | 62.02 | -0.69% | 1.45x |
| 9 | SUI/USD | 92.117 | 0.5921 | -0.37% | 0.46x |
| 10 | BNB/USD | 88.383 | 452.03 | -0.34% | 0.62x |
| 11 | NIGHT/USD | 87.895 | 0.04565 | +0.35% | 4.56x |
| 12 | SEI/USD | 76.294 | 0.0315 | -0.25% | 2.76x |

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

- Persisted scans: 3260; predictions: 30081; observations: 1977166.
- Matured sampled outcomes across 1/6/24/48h: 84435; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 544 (sampled only; not a success-rate estimate).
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

**Writer:** 47664654203 · **Generation:** 3260 · **Legacy run:** 47664654203
**Main quote time:** 2026-12-06T15:07:11.025019+00:00 · **Legacy report time:** 2026-12-06T15:07:48.197035+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0480416 | 109.69 | -0.97% | 2.74x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.04565 | 104.66 | +0.35% | 4.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD | 153.4613 | 101.03 | -0.36% | 1.85x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 4 | XBT/USD | 45887.7 | 98.65 | -0.38% | 1.14x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 5 | INJ/USD | 5.362 | 94.09 | -0.69% | 0.94x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 6 | HYPE/USD | 62.02 | 93.67 | -0.69% | 1.45x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 60.98 | 92.82 | -0.16% | 0.45x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 8 | ETH/USD | 1420.53 | 92.67 | -0.53% | 0.67x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 9 | SEI/USD | 0.0315 | 90.03 | -0.25% | 2.76x | STRONG 75/100 | HIGH 66/100 | Watch |
| 10 | SUI/USD | 0.5921 | 84.82 | -0.37% | 0.46x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 11 | UNI/USD | 4.0064 | 84.61 | -0.79% | 0.14x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 12 | BNB/USD | 452.03 | 82.87 | -0.34% | 0.62x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04558 | 100.00 | +0.35% | 4.56x | 33005 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
