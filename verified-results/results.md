# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T13:07:03.792164+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47652830908
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2225bd0d4bb9081e43388c3f6bdc1a16e0858d94 (atomic ledger/results publication)
**Ledger generation:** 3247 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.461 | 110.626 | 97.248 | +11.93% | +1.03% | 1.82x | 5.5 | 2026-12-06T13:06:57.762159+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 4.0425 | 109.899 | 96.532 | +7.95% | -0.33% | 2.70x | 6.9 | 2026-12-06T13:06:57.762159+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TAO/USD | 155.3458 | 105.803 | 96.520 | +7.78% | +0.14% | 1.86x | 7.0 | 2026-12-06T13:06:57.762159+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0488916 | 105.505 | 99.622 | +9.89% | +0.46% | 1.36x | 0.8 | 2026-12-06T13:06:57.762159+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 63.08 | 102.361 | 96.821 | +7.41% | +0.14% | 1.48x | 6.4 | 2026-12-06T13:06:57.762159+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.9779 | 101.272 | 90.633 | +5.72% | -0.49% | 2.31x | 8.8 | 2026-12-06T13:06:57.762159+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 46610 | 99.760 | 99.828 | +8.33% | -0.34% | 1.16x | 0.3 | 2026-12-06T13:06:57.762159+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SOL/USD | 61.67 | 99.715 | 98.377 | +9.05% | +0.24% | 1.01x | 3.2 | 2026-12-06T13:06:57.762159+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5942 | 97.917 | 93.900 | +5.92% | -0.22% | 1.51x | 5.1 | 2026-12-06T13:06:57.762159+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.7805 | 97.727 | 95.466 | +5.89% | -0.05% | 1.25x | 1.5 | 2026-12-06T13:06:57.762159+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 11 | CC/USD | 0.07376 | 96.690 | 81.442 | +6.51% | +0.70% | 2.18x | 5.4 | 2026-12-06T13:06:57.762159+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | ETH/USD | 1434.7 | 93.383 | 98.885 | +8.04% | -0.60% | 0.75x | 2.2 | 2026-12-06T13:06:57.762159+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.828 | 46610 | -0.34% | 1.16x |
| 2 | XDG/USD | 99.622 | 0.0488916 | +0.46% | 1.36x |
| 3 | ETH/USD | 98.885 | 1434.7 | -0.60% | 0.75x |
| 4 | SOL/USD | 98.377 | 61.67 | +0.24% | 1.01x |
| 5 | INJ/USD | 97.248 | 5.461 | +1.03% | 1.82x |
| 6 | HYPE/USD | 96.821 | 63.08 | +0.14% | 1.48x |
| 7 | UNI/USD | 96.532 | 4.0425 | -0.33% | 2.70x |
| 8 | TAO/USD | 96.520 | 155.3458 | +0.14% | 1.86x |
| 9 | XRP/USD | 95.466 | 0.7805 | -0.05% | 1.25x |
| 10 | SUI/USD | 93.900 | 0.5942 | -0.22% | 1.51x |
| 11 | NEAR/USD | 90.633 | 2.9779 | -0.49% | 2.31x |
| 12 | CC/USD | 81.442 | 0.07376 | +0.70% | 2.18x |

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

- Persisted scans: 3247; predictions: 29925; observations: 1969275.
- Matured sampled outcomes across 1/6/24/48h: 83950; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 527 (sampled only; not a success-rate estimate).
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

**Writer:** 47652830908 · **Generation:** 3247 · **Legacy run:** 47652830908
**Main quote time:** 2026-12-06T13:07:03.792164+00:00 · **Legacy report time:** 2026-12-06T13:07:39.245898+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.461 | 110.63 | +1.03% | 1.82x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD | 4.0425 | 109.90 | -0.33% | 2.70x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | TAO/USD ⭐ | 155.3458 | 105.80 | +0.14% | 1.86x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0488916 | 105.50 | +0.46% | 1.36x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD ⭐ | 63.08 | 102.36 | +0.14% | 1.48x | STRONG 95/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD | 2.9779 | 101.27 | -0.49% | 2.31x | STRONG 80/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD | 46610 | 99.76 | -0.34% | 1.16x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 8 | SOL/USD ⭐ | 61.67 | 99.71 | +0.24% | 1.01x | STRONG 95/100 | HIGH 62/100 | Watch |
| 9 | SUI/USD | 0.5942 | 97.92 | -0.22% | 1.51x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.7805 | 97.73 | -0.05% | 1.25x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 11 | CC/USD | 0.07376 | 96.69 | +0.70% | 2.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | ETH/USD | 1434.7 | 93.38 | -0.60% | 0.75x | MODERATE 52/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 61.61 | 97.53 | +0.24% | 1.01x | 69761 | STRONG 94/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD ⭐ | 62.89 | 95.99 | +0.14% | 1.48x | 39760 | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | TAO/USD ⭐ | 155.2464 | 93.40 | +0.14% | 1.86x | 16187 | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | INJ/USD ⭐ | 5.435 | 91.66 | +1.03% | 1.82x | 20745 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0488202 | 89.09 | +0.46% | 1.36x | 21516 | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | ADA/USD | 0.127744 | 88.97 | +0.52% | 1.37x | 16091 | STRONG 89/100 | HIGH 55/100 | Watch |

**Same-run overlap:** INJ/USD, TAO/USD, XDG/USD, HYPE/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
