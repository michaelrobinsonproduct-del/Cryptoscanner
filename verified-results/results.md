# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T16:27:38.280077+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52336262258
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5a489b5ab0425055e8c9ab173a18566ef39207d5 (atomic ledger/results publication)
**Ledger generation:** 5688 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.449 | 69.963 | 79.347 | +3.92% | -0.21% | 0.16x | 3.0 | 2026-12-28T16:27:35.010774+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.4332 | 59.070 | 66.141 | +7.68% | -0.41% | 0.50x | 23.1 | 2026-12-28T16:27:35.010774+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 3 | MON/USD | 0.00902 | 54.454 | 48.892 | +2.73% | -0.22% | 1.67x | 11.1 | 2026-12-28T16:27:35.010774+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | BLESS/USD | 0.011812 | 51.202 | 22.048 | +1.22% | +4.49% | 1.67x | 37.2 | 2026-12-28T16:27:35.010774+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04431 | 48.977 | 33.864 | +0.59% | +0.02% | 3.16x | 6.8 | 2026-12-28T16:27:35.010774+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 6 | AKE/USD | 0.00036502 | 46.278 | 38.991 | +3.23% | +0.35% | 1.55x | 29.9 | 2026-12-28T16:27:35.010774+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.10281 | 40.830 | 44.097 | +0.59% | -0.70% | 1.03x | 3.9 | 2026-12-28T16:27:35.010774+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | JTO/USD | 0.1644 | 34.817 | 37.647 | +1.64% | -0.42% | 0.93x | 9.1 | 2026-12-28T16:27:35.010774+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | GWEI/USD | 0.016762 | 24.504 | 28.971 | +1.50% | +0.13% | 0.49x | 25.7 | 2026-12-28T16:27:35.010774+00:00 | Not calibrated | WEAK 22/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 79.347 | 33.449 | -0.21% | 0.16x |
| 2 | RIVER/USD | 66.141 | 1.4332 | -0.41% | 0.50x |
| 3 | MON/USD | 48.892 | 0.00902 | -0.22% | 1.67x |
| 4 | ALGO/USD | 44.097 | 0.10281 | -0.70% | 1.03x |
| 5 | AKE/USD | 38.991 | 0.00036502 | +0.35% | 1.55x |
| 6 | JTO/USD | 37.647 | 0.1644 | -0.42% | 0.93x |
| 7 | SKY/USD | 33.864 | 0.04431 | +0.02% | 3.16x |
| 8 | GWEI/USD | 28.971 | 0.016762 | +0.13% | 0.49x |
| 9 | BLESS/USD | 22.048 | 0.011812 | +4.49% | 1.67x |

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

- Persisted scans: 5688; predictions: 54573; observations: 3434875.
- Matured sampled outcomes across 1/6/24/48h: 166513; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52336262258 · **Generation:** 5688 · **Legacy run:** 52336262258
**Main quote time:** 2026-12-28T16:27:38.280077+00:00 · **Legacy report time:** 2026-12-28T16:28:12.598950+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 33.449 | 69.96 | -0.21% | 0.16x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 2 | RIVER/USD | 1.4332 | 59.07 | -0.41% | 0.50x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 3 | MON/USD | 0.00902 | 54.45 | -0.22% | 1.67x | WEAK 42/100 | VERY_HIGH 72/100 | Watch |
| 4 | BLESS/USD ⭐ | 0.011812 | 51.20 | +4.49% | 1.67x | MODERATE 66/100 | VERY_HIGH 82/100 | Watch |
| 5 | SKY/USD | 0.04431 | 48.98 | +0.02% | 3.16x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 6 | AKE/USD ⭐ | 0.00036502 | 46.28 | +0.35% | 1.55x | MODERATE 68/100 | VERY_HIGH 79/100 | Watch |
| 7 | ALGO/USD | 0.10281 | 40.83 | -0.70% | 1.03x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 8 | JTO/USD | 0.1644 | 34.82 | -0.42% | 0.93x | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | GWEI/USD | 0.016762 | 24.50 | +0.13% | 0.49x | WEAK 22/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00036502 | 64.83 | +0.35% | 1.55x | 3484 | STRONG 77/100 | VERY_HIGH 79/100 | Watch |
| 2 | BLESS/USD ⭐ | 0.011812 | 38.05 | +4.49% | 1.67x | 1377 | MODERATE 64/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** BLESS/USD, AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
