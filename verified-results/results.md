# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T19:59:07.533659+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47190150992
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 7a34e8323dfffa583630bd13562a7ada45c5f16d (atomic ledger/results publication)
**Ledger generation:** 2902 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEARL/USD | 1.5233 | 103.880 | 74.897 | +4.09% | +2.80% | 3.61x | 3.9 | 2026-12-03T19:59:03.176912+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.0503 | 88.824 | 90.482 | +5.50% | +0.74% | 0.47x | 2.0 | 2026-12-03T19:59:03.176912+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.2628 | 76.363 | 79.116 | +3.86% | +0.31% | 0.57x | 5.8 | 2026-12-03T19:59:03.176912+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PAXG/USD | 3743.4 | 75.290 | 76.140 | +3.14% | +0.19% | 0.82x | 1.7 | 2026-12-03T19:59:03.176912+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8097 | 71.097 | 68.505 | +4.40% | +1.10% | 0.71x | 6.2 | 2026-12-03T19:59:03.176912+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | INJ/USD | 6.101 | 67.859 | 59.747 | +1.28% | +0.97% | 1.33x | 8.2 | 2026-12-03T19:59:03.176912+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XAUT/USD | 3741.5 | 65.070 | 65.464 | +3.01% | +0.12% | 0.90x | 0.3 | 2026-12-03T19:59:03.176912+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TRIA/USD | 0.00256 | 63.285 | 56.082 | +6.40% | +1.54% | 0.95x | 39.2 | 2026-12-03T19:59:03.176912+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | SHX/USD | 0.003343 | 58.495 | 55.761 | +4.47% | +0.21% | 1.17x | 15.0 | 2026-12-03T19:59:03.176912+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | XPL/USD | 0.0459 | 34.707 | 33.050 | +0.99% | -0.48% | 1.41x | 15.3 | 2026-12-03T19:59:03.176912+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 90.482 | 0.0503 | +0.74% | 0.47x |
| 2 | NEAR/USD | 79.116 | 3.2628 | +0.31% | 0.57x |
| 3 | PAXG/USD | 76.140 | 3743.4 | +0.19% | 0.82x |
| 4 | PEARL/USD | 74.897 | 1.5233 | +2.80% | 3.61x |
| 5 | TRUMP/USD | 68.505 | 0.8097 | +1.10% | 0.71x |
| 6 | XAUT/USD | 65.464 | 3741.5 | +0.12% | 0.90x |
| 7 | INJ/USD | 59.747 | 6.101 | +0.97% | 1.33x |
| 8 | TRIA/USD | 56.082 | 0.00256 | +1.54% | 0.95x |
| 9 | SHX/USD | 55.761 | 0.003343 | +0.21% | 1.17x |
| 10 | XPL/USD | 33.050 | 0.0459 | -0.48% | 1.41x |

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

- Persisted scans: 2902; predictions: 26516; observations: 1760279.
- Matured sampled outcomes across 1/6/24/48h: 73252; gap abstentions: 28203. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47190150992 · **Generation:** 2902 · **Legacy run:** 47190150992
**Main quote time:** 2026-12-03T19:59:07.533659+00:00 · **Legacy report time:** 2026-12-03T19:59:46.471905+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.5233 | 103.88 | +2.80% | 3.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.0503 | 88.82 | +0.74% | 0.47x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 3 | NEAR/USD | 3.2628 | 76.36 | +0.31% | 0.57x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 4 | PAXG/USD | 3743.4 | 75.29 | +0.19% | 0.82x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 5 | TRUMP/USD | 0.8097 | 71.10 | +1.10% | 0.71x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | INJ/USD ⭐ | 6.101 | 67.86 | +0.97% | 1.33x | STRONG 89/100 | HIGH 55/100 | Watch |
| 7 | XAUT/USD | 3741.5 | 65.07 | +0.12% | 0.90x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 8 | TRIA/USD | 0.00256 | 63.29 | +1.54% | 0.95x | MODERATE 47/100 | EXTREME 86/100 | Do nothing |
| 9 | SHX/USD ⭐ | 0.003343 | 58.50 | +0.21% | 1.17x | MODERATE 69/100 | VERY_HIGH 73/100 | Watch |
| 10 | XPL/USD | 0.0459 | 34.71 | -0.48% | 1.41x | WEAK 32/100 | VERY_HIGH 72/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.5233 | 100.00 | +2.80% | 3.61x | 18364 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SHX/USD ⭐ | 0.003343 | 72.48 | +0.21% | 1.17x | 2792 | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 3 | INJ/USD ⭐ | 6.097 | 57.55 | +0.97% | 1.33x | 14724 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEARL/USD, INJ/USD, SHX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
