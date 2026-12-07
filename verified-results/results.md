# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T00:42:23.156813+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47723856860
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6bef387ab849234ec03cbe98f5340e34233639f6 (atomic ledger/results publication)
**Ledger generation:** 3318 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HBAR/USD | 0.05047 | 72.743 | 60.307 | +1.18% | -0.51% | 4.51x | 5.9 | 2026-12-07T00:42:16.583614+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.77214 | 67.993 | 57.611 | +0.38% | -0.34% | 2.21x | 0.1 | 2026-12-07T00:42:16.583614+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.569e-06 | 59.807 | 65.569 | +1.71% | +0.20% | 0.33x | 2.8 | 2026-12-07T00:42:16.583614+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | LTC/USD | 34.86 | 53.562 | 55.765 | +0.52% | -0.09% | 0.82x | 5.7 | 2026-12-07T00:42:16.583614+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | XBT/USD | 46529.2 | 53.540 | 57.153 | +0.31% | -0.17% | 0.72x | 0.0 | 2026-12-07T00:42:16.583614+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | SHX/USD | 0.003014 | 50.832 | 35.168 | +0.47% | +0.13% | 6.29x | 3.3 | 2026-12-07T00:42:16.583614+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 7 | AAVE/USD | 85.49 | 44.838 | 41.922 | +0.31% | -0.24% | 1.41x | 5.8 | 2026-12-07T00:42:16.583614+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 8 | CAP/USD | 0.085861 | 41.472 | 32.859 | +1.03% | +0.39% | 1.67x | 10.5 | 2026-12-07T00:42:16.583614+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.0456 | 40.174 | 45.031 | +0.48% | -0.13% | 0.58x | 4.4 | 2026-12-07T00:42:16.583614+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SHIB/USD | 3.249e-06 | 39.647 | 31.823 | +0.43% | -0.09% | 1.83x | 9.2 | 2026-12-07T00:42:16.583614+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.003503 | 34.973 | 35.178 | +0.34% | -0.54% | 1.25x | 5.7 | 2026-12-07T00:42:16.583614+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.677 | 30.320 | 41.634 | +0.34% | -0.37% | 0.05x | 7.0 | 2026-12-07T00:42:16.583614+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 65.569 | 3.569e-06 | +0.20% | 0.33x |
| 2 | HBAR/USD | 60.307 | 0.05047 | -0.51% | 4.51x |
| 3 | XRP/USD | 57.611 | 0.77214 | -0.34% | 2.21x |
| 4 | XBT/USD | 57.153 | 46529.2 | -0.17% | 0.72x |
| 5 | LTC/USD | 55.765 | 34.86 | -0.09% | 0.82x |
| 6 | NIGHT/USD | 45.031 | 0.0456 | -0.13% | 0.58x |
| 7 | AAVE/USD | 41.922 | 85.49 | -0.24% | 1.41x |
| 8 | AVAX/USD | 41.634 | 5.677 | -0.37% | 0.05x |
| 9 | PENGU/USD | 35.178 | 0.003503 | -0.54% | 1.25x |
| 10 | SHX/USD | 35.168 | 0.003014 | +0.13% | 6.29x |
| 11 | CAP/USD | 32.859 | 0.085861 | +0.39% | 1.67x |
| 12 | SHIB/USD | 31.823 | 3.249e-06 | -0.09% | 1.83x |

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

- Persisted scans: 3318; predictions: 30772; observations: 2012408.
- Matured sampled outcomes across 1/6/24/48h: 86724; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 593 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47723856860 · **Generation:** 3318 · **Legacy run:** 47723856860
**Main quote time:** 2026-12-07T00:42:23.156813+00:00 · **Legacy report time:** 2026-12-07T00:42:54.787463+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD | 0.05047 | 72.74 | -0.51% | 4.51x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD | 0.77214 | 67.99 | -0.34% | 2.21x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD | 3.569e-06 | 59.81 | +0.20% | 0.33x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 4 | LTC/USD | 34.86 | 53.56 | -0.09% | 0.82x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 5 | XBT/USD | 46529.2 | 53.54 | -0.17% | 0.72x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | SHX/USD ⭐ | 0.003014 | 50.83 | +0.13% | 6.29x | STRONG 80/100 | HIGH 60/100 | Watch |
| 7 | AAVE/USD | 85.49 | 44.84 | -0.24% | 1.41x | WEAK 42/100 | HIGH 61/100 | Watch |
| 8 | CAP/USD | 0.085861 | 41.47 | +0.39% | 1.67x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 9 | NIGHT/USD | 0.0456 | 40.17 | -0.13% | 0.58x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SHIB/USD | 3.249e-06 | 39.65 | -0.09% | 1.83x | WEAK 40/100 | HIGH 66/100 | Watch |
| 11 | PENGU/USD | 0.003503 | 34.97 | -0.54% | 1.25x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | AVAX/USD | 5.677 | 30.32 | -0.37% | 0.05x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SHX/USD ⭐ | 0.003014 | 46.50 | +0.13% | 6.29x | 4801 | STRONG 78/100 | HIGH 60/100 | Watch |

**Same-run overlap:** SHX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
