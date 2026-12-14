# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T19:47:40.842183+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49376237496
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6303781d97ce6b2487198a58774a83d4611f1a64 (atomic ledger/results publication)
**Ledger generation:** 4151 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.16 | 79.457 | 61.479 | +1.16% | +0.60% | 3.50x | 3.2 | 2026-12-14T19:47:34.871254+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.04117 | 71.740 | 79.128 | +7.19% | -0.77% | 0.64x | 14.6 | 2026-12-14T19:47:34.871254+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | CRO/USD | 0.03681 | 65.759 | 63.276 | +11.65% | +1.18% | 0.66x | 30.0 | 2026-12-14T19:47:34.871254+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | TRUMP/USD | 0.7628 | 60.670 | 55.135 | +4.11% | +0.57% | 1.27x | 14.5 | 2026-12-14T19:47:34.871254+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 5 | TAO/USD | 148.9329 | 52.550 | 53.482 | +0.45% | +0.12% | 0.85x | 9.3 | 2026-12-14T19:47:34.871254+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 6 | FIGHT/USD | 0.03962 | 51.258 | 50.381 | +4.76% | +0.76% | 0.71x | 32.8 | 2026-12-14T19:47:34.871254+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | LTC/USD | 40.3 | 49.797 | 58.171 | +0.70% | -0.96% | 0.64x | 2.5 | 2026-12-14T19:47:34.871254+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ALGO/USD | 0.094 | 45.446 | 46.477 | +1.13% | +0.72% | 0.54x | 6.4 | 2026-12-14T19:47:34.871254+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRX/USD | 0.277939 | 39.163 | 41.989 | +0.63% | -0.01% | 0.72x | 0.0 | 2026-12-14T19:47:34.871254+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.0705 | 38.970 | 34.681 | +0.53% | -0.38% | 1.62x | 8.5 | 2026-12-14T19:47:34.871254+00:00 | Not calibrated | WEAK 39/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 79.128 | 0.04117 | -0.77% | 0.64x |
| 2 | CRO/USD | 63.276 | 0.03681 | +1.18% | 0.66x |
| 3 | HYPE/USD | 61.479 | 62.16 | +0.60% | 3.50x |
| 4 | LTC/USD | 58.171 | 40.3 | -0.96% | 0.64x |
| 5 | TRUMP/USD | 55.135 | 0.7628 | +0.57% | 1.27x |
| 6 | TAO/USD | 53.482 | 148.9329 | +0.12% | 0.85x |
| 7 | FIGHT/USD | 50.381 | 0.03962 | +0.76% | 0.71x |
| 8 | ALGO/USD | 46.477 | 0.094 | +0.72% | 0.54x |
| 9 | TRX/USD | 41.989 | 0.277939 | -0.01% | 0.72x |
| 10 | CC/USD | 34.681 | 0.0705 | -0.38% | 1.62x |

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

- Persisted scans: 4151; predictions: 39970; observations: 2511249.
- Matured sampled outcomes across 1/6/24/48h: 118793; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49376237496 · **Generation:** 4151 · **Legacy run:** 49376237496
**Main quote time:** 2026-12-14T19:47:40.842183+00:00 · **Legacy report time:** 2026-12-14T19:48:08.368860+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.16 | 79.46 | +0.60% | 3.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD | 0.04117 | 71.74 | -0.77% | 0.64x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 3 | CRO/USD | 0.03681 | 65.76 | +1.18% | 0.66x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 4 | TRUMP/USD ⭐ | 0.7628 | 60.67 | +0.57% | 1.27x | STRONG 70/100 | HIGH 66/100 | Watch |
| 5 | TAO/USD | 148.9329 | 52.55 | +0.12% | 0.85x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 6 | FIGHT/USD | 0.03962 | 51.26 | +0.76% | 0.71x | MODERATE 46/100 | EXTREME 87/100 | Do nothing |
| 7 | LTC/USD | 40.3 | 49.80 | -0.96% | 0.64x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ALGO/USD | 0.094 | 45.45 | +0.72% | 0.54x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRX/USD | 0.277939 | 39.16 | -0.01% | 0.72x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | CC/USD | 0.0705 | 38.97 | -0.38% | 1.62x | WEAK 39/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7592 | 70.34 | +0.57% | 1.27x | 3405 | STRONG 75/100 | HIGH 66/100 | Watch |
| 2 | HYPE/USD ⭐ | 62.13 | 68.63 | +0.60% | 3.50x | 13147 | STRONG 99/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
