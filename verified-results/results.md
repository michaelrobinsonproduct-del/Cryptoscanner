# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T18:31:58.618468+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50523281502
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 71d44aa619dec1344d1c50c143aa00a42a478b8e (atomic ledger/results publication)
**Ledger generation:** 4706 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 178.194 | 97.454 | 97.016 | +8.51% | +0.25% | 0.92x | 6.0 | 2026-12-19T18:31:50.484981+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03832 | 84.793 | 89.579 | +6.80% | -0.13% | 0.59x | 2.6 | 2026-12-19T18:31:50.484981+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | WLD/USD | 0.2616 | 83.138 | 83.494 | +11.51% | +0.65% | 0.64x | 7.6 | 2026-12-19T18:31:50.484981+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PEPE/USD | 4.1e-06 | 81.280 | 77.493 | +3.56% | +0.07% | 1.34x | 4.9 | 2026-12-19T18:31:50.484981+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XMR/USD | 370.24 | 76.908 | 75.886 | +3.43% | -0.48% | 1.34x | 6.2 | 2026-12-19T18:31:50.484981+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.786 | 76.793 | 69.054 | +2.07% | +0.15% | 1.70x | 0.9 | 2026-12-19T18:31:50.484981+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002878 | 76.288 | 76.256 | +4.92% | +0.14% | 0.93x | 7.0 | 2026-12-19T18:31:50.484981+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1258 | 74.159 | 75.573 | +4.57% | -0.32% | 1.02x | 8.0 | 2026-12-19T18:31:50.484981+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 9 | LTC/USD | 43.11 | 72.234 | 76.123 | +3.18% | +0.09% | 0.56x | 2.3 | 2026-12-19T18:31:50.484981+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 59.54 | 72.185 | 75.768 | +3.21% | +0.05% | 0.62x | 3.4 | 2026-12-19T18:31:50.484981+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ETH/USD | 1538.46 | 65.589 | 65.995 | +1.58% | +0.00% | 0.96x | 0.1 | 2026-12-19T18:31:50.484981+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XBT/USD | 46719.9 | 63.279 | 70.610 | +2.23% | -0.04% | 0.29x | 0.0 | 2026-12-19T18:31:50.484981+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.016 | 178.194 | +0.25% | 0.92x |
| 2 | NIGHT/USD | 89.579 | 0.03832 | -0.13% | 0.59x |
| 3 | WLD/USD | 83.494 | 0.2616 | +0.65% | 0.64x |
| 4 | PEPE/USD | 77.493 | 4.1e-06 | +0.07% | 1.34x |
| 5 | PUMP/USD | 76.256 | 0.002878 | +0.14% | 0.93x |
| 6 | LTC/USD | 76.123 | 43.11 | +0.09% | 0.56x |
| 7 | XMR/USD | 75.886 | 370.24 | -0.48% | 1.34x |
| 8 | SOL/USD | 75.768 | 59.54 | +0.05% | 0.62x |
| 9 | ENA/USD | 75.573 | 0.1258 | -0.32% | 1.02x |
| 10 | XBT/USD | 70.610 | 46719.9 | -0.04% | 0.29x |
| 11 | XRP/USD | 69.054 | 0.786 | +0.15% | 1.70x |
| 12 | ETH/USD | 65.995 | 1538.46 | +0.00% | 0.96x |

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

- Persisted scans: 4706; predictions: 46336; observations: 2843723.
- Matured sampled outcomes across 1/6/24/48h: 136606; gap abstentions: 44750. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50523281502 · **Generation:** 4706 · **Legacy run:** 50523281502
**Main quote time:** 2026-12-19T18:31:58.618468+00:00 · **Legacy report time:** 2026-12-19T18:32:29.328180+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 178.194 | 97.45 | +0.25% | 0.92x | STRONG 79/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD | 0.03832 | 84.79 | -0.13% | 0.59x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 3 | WLD/USD | 0.2616 | 83.14 | +0.65% | 0.64x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 4 | PEPE/USD ⭐ | 4.1e-06 | 81.28 | +0.07% | 1.34x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | XMR/USD | 370.24 | 76.91 | -0.48% | 1.34x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD ⭐ | 0.786 | 76.79 | +0.15% | 1.70x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | PUMP/USD | 0.002878 | 76.29 | +0.14% | 0.93x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 8 | ENA/USD | 0.1258 | 74.16 | -0.32% | 1.02x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 9 | LTC/USD | 43.11 | 72.23 | +0.09% | 0.56x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 59.54 | 72.19 | +0.05% | 0.62x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | ETH/USD | 1538.46 | 65.59 | +0.00% | 0.96x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 12 | XBT/USD | 46719.9 | 63.28 | -0.04% | 0.29x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.1e-06 | 91.45 | +0.07% | 1.34x | 11841 | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.78603 | 77.60 | +0.15% | 1.70x | 31077 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEPE/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
