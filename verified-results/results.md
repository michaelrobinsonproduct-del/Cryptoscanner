# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T13:46:29.834818+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49810036646
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e814d13b1311805506f95b45c37a7c76a0722bb2 (atomic ledger/results publication)
**Ledger generation:** 4387 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 149.7554 | 83.831 | 77.037 | +3.70% | -0.70% | 2.03x | 7.7 | 2026-12-16T13:46:21.348513+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 350.73 | 73.959 | 57.703 | +0.41% | +0.25% | 3.15x | 0.3 | 2026-12-16T13:46:21.348513+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 23.606 | 72.309 | 64.522 | +2.55% | -1.32% | 2.44x | 9.7 | 2026-12-16T13:46:21.348513+00:00 | Not calibrated | MODERATE 66/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | TRUMP/USD | 0.8085 | 70.914 | 75.502 | +6.66% | -0.25% | 0.66x | 8.7 | 2026-12-16T13:46:21.348513+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | LTC/USD | 40.91 | 70.655 | 57.726 | +0.74% | -0.41% | 9.08x | 4.9 | 2026-12-16T13:46:21.348513+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | AVAX/USD | 5.601 | 66.593 | 52.486 | +2.02% | -0.18% | 43.89x | 5.4 | 2026-12-16T13:46:21.348513+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.61e-06 | 65.226 | 71.961 | +4.43% | +0.03% | 0.31x | 5.6 | 2026-12-16T13:46:21.348513+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | BASED/USD | 0.05202 | 60.841 | 64.204 | +5.24% | +0.54% | 0.39x | 17.3 | 2026-12-16T13:46:21.348513+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | TRX/USD | 0.280965 | 59.760 | 45.186 | +0.80% | -0.09% | 2.84x | 1.1 | 2026-12-16T13:46:21.348513+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 10 | CC/USD | 0.07594 | 56.864 | 65.833 | +4.20% | -0.20% | 0.20x | 5.3 | 2026-12-16T13:46:21.348513+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ZBCN/USD | 0.001519 | 53.453 | 65.754 | +8.97% | -0.98% | 0.26x | 26.4 | 2026-12-16T13:46:21.348513+00:00 | Not calibrated | WEAK 22/100 | EXTREME 93/100 | Do nothing | WATCH |
| 12 | ENA/USD | 0.1002 | 53.344 | 61.965 | +3.94% | +0.10% | 0.09x | 20.0 | 2026-12-16T13:46:21.348513+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 77.037 | 149.7554 | -0.70% | 2.03x |
| 2 | TRUMP/USD | 75.502 | 0.8085 | -0.25% | 0.66x |
| 3 | PEPE/USD | 71.961 | 3.61e-06 | +0.03% | 0.31x |
| 4 | CC/USD | 65.833 | 0.07594 | -0.20% | 0.20x |
| 5 | ZBCN/USD | 65.754 | 0.001519 | -0.98% | 0.26x |
| 6 | VVV/USD | 64.522 | 23.606 | -1.32% | 2.44x |
| 7 | BASED/USD | 64.204 | 0.05202 | +0.54% | 0.39x |
| 8 | ENA/USD | 61.965 | 0.1002 | +0.10% | 0.09x |
| 9 | LTC/USD | 57.726 | 40.91 | -0.41% | 9.08x |
| 10 | XMR/USD | 57.703 | 350.73 | +0.25% | 3.15x |
| 11 | AVAX/USD | 52.486 | 5.601 | -0.18% | 43.89x |
| 12 | TRX/USD | 45.186 | 0.280965 | -0.09% | 2.84x |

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

- Persisted scans: 4387; predictions: 42538; observations: 2652240.
- Matured sampled outcomes across 1/6/24/48h: 125021; gap abstentions: 39860. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49810036646 · **Generation:** 4387 · **Legacy run:** 49810036646
**Main quote time:** 2026-12-16T13:46:29.834818+00:00 · **Legacy report time:** 2026-12-16T13:47:03.068479+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 149.7554 | 83.83 | -0.70% | 2.03x | STRONG 72/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD | 350.73 | 73.96 | +0.25% | 3.15x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 23.606 | 72.31 | -1.32% | 2.44x | MODERATE 66/100 | HIGH 65/100 | Do nothing |
| 4 | TRUMP/USD | 0.8085 | 70.91 | -0.25% | 0.66x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 5 | LTC/USD | 40.91 | 70.66 | -0.41% | 9.08x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | AVAX/USD | 5.601 | 66.59 | -0.18% | 43.89x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 7 | PEPE/USD | 3.61e-06 | 65.23 | +0.03% | 0.31x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 8 | BASED/USD | 0.05202 | 60.84 | +0.54% | 0.39x | MODERATE 55/100 | VERY_HIGH 81/100 | Watch |
| 9 | TRX/USD | 0.280965 | 59.76 | -0.09% | 2.84x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 10 | CC/USD | 0.07594 | 56.86 | -0.20% | 0.20x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ZBCN/USD | 0.001519 | 53.45 | -0.98% | 0.26x | WEAK 22/100 | EXTREME 93/100 | Do nothing |
| 12 | ENA/USD | 0.1002 | 53.34 | +0.10% | 0.09x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |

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
