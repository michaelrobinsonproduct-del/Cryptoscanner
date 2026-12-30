# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T13:09:55.795363+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52755853117
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 89f390d8e2c186b7ab0a85e18021ebbab0d1be0e (atomic ledger/results publication)
**Ledger generation:** 5943 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09977 | 111.998 | 97.699 | +11.38% | -0.14% | 2.69x | 2.0 | 2026-12-30T13:09:50.063713+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04268 | 100.081 | 84.731 | +4.58% | +0.07% | 7.34x | 4.7 | 2026-12-30T13:09:50.063713+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 955.19 | 99.892 | 97.538 | +10.45% | +0.08% | 1.19x | 4.9 | 2026-12-30T13:09:50.063713+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.4706 | 95.897 | 97.369 | +8.38% | +0.08% | 0.81x | 5.3 | 2026-12-30T13:09:50.063713+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.11725 | 94.282 | 76.810 | +3.18% | +0.49% | 3.35x | 0.9 | 2026-12-30T13:09:50.063713+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | PENGU/USD | 0.003525 | 93.965 | 92.555 | +7.57% | -0.56% | 1.42x | 5.7 | 2026-12-30T13:09:50.063713+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | UNI/USD | 4.6622 | 87.113 | 70.523 | +3.30% | +0.32% | 3.99x | 7.1 | 2026-12-30T13:09:50.063713+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | VVV/USD | 36.401 | 84.008 | 69.529 | +2.10% | -0.10% | 3.68x | 0.3 | 2026-12-30T13:09:50.063713+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1253 | 78.267 | 79.441 | +7.28% | +0.08% | 0.84x | 8.0 | 2026-12-30T13:09:50.063713+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XBT/USD | 48551.3 | 76.999 | 62.690 | +1.10% | -0.14% | 4.25x | 0.0 | 2026-12-30T13:09:50.063713+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SOL/USD | 60.18 | 70.869 | 64.557 | +1.48% | -0.12% | 1.69x | 1.7 | 2026-12-30T13:09:50.063713+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ETH/USD | 1574.02 | 65.171 | 72.206 | +2.46% | -0.10% | 0.34x | 0.1 | 2026-12-30T13:09:50.063713+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 97.699 | 0.09977 | -0.14% | 2.69x |
| 2 | ZEC/USD | 97.538 | 955.19 | +0.08% | 1.19x |
| 3 | NEAR/USD | 97.369 | 2.4706 | +0.08% | 0.81x |
| 4 | PENGU/USD | 92.555 | 0.003525 | -0.56% | 1.42x |
| 5 | NIGHT/USD | 84.731 | 0.04268 | +0.07% | 7.34x |
| 6 | ENA/USD | 79.441 | 0.1253 | +0.08% | 0.84x |
| 7 | ALGO/USD | 76.810 | 0.11725 | +0.49% | 3.35x |
| 8 | ETH/USD | 72.206 | 1574.02 | -0.10% | 0.34x |
| 9 | UNI/USD | 70.523 | 4.6622 | +0.32% | 3.99x |
| 10 | VVV/USD | 69.529 | 36.401 | -0.10% | 3.68x |
| 11 | SOL/USD | 64.557 | 60.18 | -0.12% | 1.69x |
| 12 | XBT/USD | 62.690 | 48551.3 | -0.14% | 4.25x |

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

- Persisted scans: 5943; predictions: 57346; observations: 3589053.
- Matured sampled outcomes across 1/6/24/48h: 174874; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52755853117 · **Generation:** 5943 · **Legacy run:** 52755853117
**Main quote time:** 2026-12-30T13:09:55.795363+00:00 · **Legacy report time:** 2026-12-30T13:10:30.879291+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09977 | 112.00 | -0.14% | 2.69x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD | 0.04268 | 100.08 | +0.07% | 7.34x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD ⭐ | 955.19 | 99.89 | +0.08% | 1.19x | STRONG 85/100 | HIGH 62/100 | Watch |
| 4 | NEAR/USD | 2.4706 | 95.90 | +0.08% | 0.81x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 5 | ALGO/USD | 0.11725 | 94.28 | +0.49% | 3.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | PENGU/USD | 0.003525 | 93.97 | -0.56% | 1.42x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | UNI/USD ⭐ | 4.6622 | 87.11 | +0.32% | 3.99x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | VVV/USD | 36.401 | 84.01 | -0.10% | 3.68x | STRONG 72/100 | HIGH 61/100 | Watch |
| 9 | ENA/USD | 0.1253 | 78.27 | +0.08% | 0.84x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 10 | XBT/USD | 48551.3 | 77.00 | -0.14% | 4.25x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 11 | SOL/USD | 60.18 | 70.87 | -0.12% | 1.69x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 12 | ETH/USD | 1574.02 | 65.17 | -0.10% | 0.34x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 954.27 | 99.01 | +0.22% | 1.48x | 61249 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | UNI/USD ⭐ | 4.6575 | 86.34 | +0.09% | 3.60x | 5170 | STRONG 98/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
