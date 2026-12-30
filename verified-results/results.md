# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T17:26:29.022585+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52801037196
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e70ace9fca73e57ea38919ad29a01eef424eb146 (atomic ledger/results publication)
**Ledger generation:** 5966 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09498 | 106.658 | 96.144 | +6.03% | -0.84% | 2.47x | 2.1 | 2026-12-30T17:26:20.725999+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.12025 | 106.346 | 86.982 | +5.82% | +0.87% | 8.77x | 17.5 | 2026-12-30T17:26:20.725999+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 949 | 101.911 | 99.842 | +9.73% | +0.63% | 0.89x | 0.3 | 2026-12-30T17:26:20.725999+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.4497 | 98.488 | 97.754 | +7.47% | +0.45% | 0.85x | 4.5 | 2026-12-30T17:26:20.725999+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 5 | UNI/USD | 4.7409 | 92.487 | 87.696 | +5.05% | -0.67% | 1.82x | 5.3 | 2026-12-30T17:26:20.725999+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.00351 | 91.215 | 88.743 | +7.11% | -0.06% | 1.28x | 5.7 | 2026-12-30T17:26:20.725999+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1242 | 84.481 | 75.831 | +6.34% | +0.57% | 1.58x | 16.1 | 2026-12-30T17:26:20.725999+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Consider small entry | WATCH |
| 8 | AAVE/USD | 93.2 | 76.006 | 60.845 | +2.89% | +0.03% | 7.44x | 1.1 | 2026-12-30T17:26:20.725999+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.303 | 73.287 | 74.175 | +4.73% | -0.04% | 0.93x | 8.7 | 2026-12-30T17:26:20.725999+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.04217 | 72.687 | 72.401 | +3.33% | +0.38% | 0.84x | 11.9 | 2026-12-30T17:26:20.725999+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ETH/USD | 1565.62 | 68.493 | 68.379 | +1.92% | -0.22% | 1.12x | 0.1 | 2026-12-30T17:26:20.725999+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XBT/USD | 48597.4 | 65.252 | 63.362 | +1.20% | -0.16% | 1.27x | 0.0 | 2026-12-30T17:26:20.725999+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 99.842 | 949 | +0.63% | 0.89x |
| 2 | NEAR/USD | 97.754 | 2.4497 | +0.45% | 0.85x |
| 3 | CC/USD | 96.144 | 0.09498 | -0.84% | 2.47x |
| 4 | PENGU/USD | 88.743 | 0.00351 | -0.06% | 1.28x |
| 5 | UNI/USD | 87.696 | 4.7409 | -0.67% | 1.82x |
| 6 | ALGO/USD | 86.982 | 0.12025 | +0.87% | 8.77x |
| 7 | ENA/USD | 75.831 | 0.1242 | +0.57% | 1.58x |
| 8 | LIGHTER/USD | 74.175 | 2.303 | -0.04% | 0.93x |
| 9 | NIGHT/USD | 72.401 | 0.04217 | +0.38% | 0.84x |
| 10 | ETH/USD | 68.379 | 1565.62 | -0.22% | 1.12x |
| 11 | XBT/USD | 63.362 | 48597.4 | -0.16% | 1.27x |
| 12 | AAVE/USD | 60.845 | 93.2 | +0.03% | 7.44x |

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

- Persisted scans: 5966; predictions: 57622; observations: 3602955.
- Matured sampled outcomes across 1/6/24/48h: 175858; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52801037196 · **Generation:** 5966 · **Legacy run:** 52801037196
**Main quote time:** 2026-12-30T17:26:29.022585+00:00 · **Legacy report time:** 2026-12-30T17:27:20.299858+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09498 | 106.66 | -0.84% | 2.47x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.12025 | 106.35 | +0.87% | 8.77x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ZEC/USD | 949 | 101.91 | +0.63% | 0.89x | STRONG 80/100 | HIGH 62/100 | Watch |
| 4 | NEAR/USD | 2.4497 | 98.49 | +0.45% | 0.85x | STRONG 79/100 | HIGH 62/100 | Watch |
| 5 | UNI/USD | 4.7409 | 92.49 | -0.67% | 1.82x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | PENGU/USD | 0.00351 | 91.21 | -0.06% | 1.28x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 7 | ENA/USD ⭐ | 0.1242 | 84.48 | +0.57% | 1.58x | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 8 | AAVE/USD | 93.2 | 76.01 | +0.03% | 7.44x | STRONG 83/100 | HIGH 55/100 | Watch |
| 9 | LIGHTER/USD | 2.303 | 73.29 | -0.04% | 0.93x | WEAK 42/100 | HIGH 68/100 | Watch |
| 10 | NIGHT/USD | 0.04217 | 72.69 | +0.38% | 0.84x | MODERATE 61/100 | HIGH 68/100 | Watch |
| 11 | ETH/USD | 1565.62 | 68.49 | -0.22% | 1.12x | WEAK 44/100 | HIGH 68/100 | Watch |
| 12 | XBT/USD | 48597.4 | 65.25 | -0.16% | 1.27x | WEAK 43/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11991 | 95.62 | +0.87% | 8.77x | 14693 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1242 | 79.75 | +0.57% | 1.58x | 4343 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | AERO/USD | 0.3968 | 77.46 | +0.46% | 3.56x | 2318 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ALGO/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
