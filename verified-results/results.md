# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T23:17:33.857479+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53214180368
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 83edc438fed42c647d8ac62a0602502fbd5876e1 (atomic ledger/results publication)
**Ledger generation:** 6194 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FARTCOIN/USD | 0.06615 | 84.496 | 91.702 | +10.92% | -1.06% | 0.81x | 16.6 | 2027-01-01T23:17:29.247694+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 2 | VVV/USD | 36.49 | 84.463 | 87.423 | +5.04% | -0.76% | 1.09x | 5.8 | 2027-01-01T23:17:29.247694+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5794 | 80.338 | 73.166 | +3.29% | -0.10% | 1.77x | 9.7 | 2027-01-01T23:17:29.247694+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | QNT/USD | 119.88 | 72.329 | 83.942 | +4.91% | -0.60% | 0.14x | 10.8 | 2027-01-01T23:17:29.247694+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | HYPE/USD | 70.62 | 53.775 | 59.985 | +0.91% | -0.58% | 0.67x | 2.8 | 2027-01-01T23:17:29.247694+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.04083 | 48.135 | 39.254 | +0.64% | -0.51% | 2.14x | 2.4 | 2027-01-01T23:17:29.247694+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.7516 | 45.824 | 45.992 | +3.04% | -0.14% | 1.05x | 40.0 | 2027-01-01T23:17:29.247694+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | ENA/USD | 0.1233 | 37.745 | 48.270 | +0.90% | -0.73% | 0.31x | 8.1 | 2027-01-01T23:17:29.247694+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | MON/USD | 0.00872 | 28.149 | 34.019 | +0.69% | +0.11% | 0.36x | 11.5 | 2027-01-01T23:17:29.247694+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | SKY/USD | 0.04271 | 27.446 | 36.038 | +1.09% | +0.00% | 0.14x | 7.0 | 2027-01-01T23:17:29.247694+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FARTCOIN/USD | 91.702 | 0.06615 | -1.06% | 0.81x |
| 2 | VVV/USD | 87.423 | 36.49 | -0.76% | 1.09x |
| 3 | QNT/USD | 83.942 | 119.88 | -0.60% | 0.14x |
| 4 | NEAR/USD | 73.166 | 2.5794 | -0.10% | 1.77x |
| 5 | HYPE/USD | 59.985 | 70.62 | -0.58% | 0.67x |
| 6 | ENA/USD | 48.270 | 0.1233 | -0.73% | 0.31x |
| 7 | DGAI/USD | 45.992 | 0.7516 | -0.14% | 1.05x |
| 8 | NIGHT/USD | 39.254 | 0.04083 | -0.51% | 2.14x |
| 9 | SKY/USD | 36.038 | 0.04271 | +0.00% | 0.14x |
| 10 | MON/USD | 34.019 | 0.00872 | +0.11% | 0.36x |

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

- Persisted scans: 6194; predictions: 60214; observations: 3741003.
- Matured sampled outcomes across 1/6/24/48h: 187571; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53214180368 · **Generation:** 6194 · **Legacy run:** 53214180368
**Main quote time:** 2027-01-01T23:17:33.857479+00:00 · **Legacy report time:** 2027-01-01T23:18:24.705468+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FARTCOIN/USD | 0.06615 | 84.50 | -1.06% | 0.81x | WEAK 42/100 | VERY_HIGH 78/100 | Watch |
| 2 | VVV/USD | 36.49 | 84.46 | -0.76% | 1.09x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 3 | NEAR/USD | 2.5794 | 80.34 | -0.10% | 1.77x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | QNT/USD | 119.88 | 72.33 | -0.60% | 0.14x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 5 | HYPE/USD | 70.62 | 53.78 | -0.58% | 0.67x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | NIGHT/USD | 0.04083 | 48.14 | -0.51% | 2.14x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 7 | DGAI/USD | 0.7516 | 45.82 | -0.14% | 1.05x | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | ENA/USD | 0.1233 | 37.74 | -0.73% | 0.31x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | MON/USD | 0.00872 | 28.15 | +0.11% | 0.36x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | SKY/USD | 0.04271 | 27.45 | +0.00% | 0.14x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
