# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T00:36:35.568219+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49045913056
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e4ead8ec2c3cd3a9650a6c12812e489c19c7e596 (atomic ledger/results publication)
**Ledger generation:** 3952 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 40.27 | 66.011 | 60.070 | +1.08% | -0.25% | 1.72x | 5.0 | 2026-12-13T00:36:26.725086+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.4876 | 64.349 | 51.638 | +0.58% | +0.08% | 2.23x | 3.6 | 2026-12-13T00:36:26.725086+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XRP/USD | 0.7812 | 62.525 | 58.493 | +0.52% | -0.02% | 1.41x | 0.3 | 2026-12-13T00:36:26.725086+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XMR/USD | 348.6 | 57.895 | 61.425 | +1.18% | +0.45% | 0.42x | 3.7 | 2026-12-13T00:36:26.725086+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SOL/USD | 57.36 | 55.388 | 57.439 | +0.47% | -0.03% | 0.81x | 1.7 | 2026-12-13T00:36:26.725086+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | DOT/USD | 0.5444 | 54.803 | 39.188 | +1.17% | +0.18% | 2.47x | 1.8 | 2026-12-13T00:36:26.725086+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 7 | UNI/USD | 3.808 | 54.645 | 38.777 | +0.57% | +0.17% | 3.84x | 3.2 | 2026-12-13T00:36:26.725086+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 8 | ETH/USD | 1462.23 | 54.146 | 57.233 | +0.32% | +0.01% | 0.69x | 0.1 | 2026-12-13T00:36:26.725086+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TAO/USD | 148.7036 | 54.081 | 46.289 | +0.63% | +0.24% | 1.66x | 5.7 | 2026-12-13T00:36:26.725086+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ADA/USD | 0.124179 | 53.450 | 44.385 | +0.59% | +0.21% | 1.80x | 3.1 | 2026-12-13T00:36:26.725086+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 11 | HYPE/USD | 59.52 | 50.380 | 56.875 | +0.39% | +0.30% | 0.20x | 1.7 | 2026-12-13T00:36:26.725086+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ZEC/USD | 719.75 | 49.156 | 58.211 | +0.81% | -0.03% | 0.11x | 4.9 | 2026-12-13T00:36:26.725086+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 61.425 | 348.6 | +0.45% | 0.42x |
| 2 | LTC/USD | 60.070 | 40.27 | -0.25% | 1.72x |
| 3 | XRP/USD | 58.493 | 0.7812 | -0.02% | 1.41x |
| 4 | ZEC/USD | 58.211 | 719.75 | -0.03% | 0.11x |
| 5 | SOL/USD | 57.439 | 57.36 | -0.03% | 0.81x |
| 6 | ETH/USD | 57.233 | 1462.23 | +0.01% | 0.69x |
| 7 | HYPE/USD | 56.875 | 59.52 | +0.30% | 0.20x |
| 8 | NEAR/USD | 51.638 | 2.4876 | +0.08% | 2.23x |
| 9 | TAO/USD | 46.289 | 148.7036 | +0.24% | 1.66x |
| 10 | ADA/USD | 44.385 | 0.124179 | +0.21% | 1.80x |
| 11 | DOT/USD | 39.188 | 0.5444 | +0.18% | 2.47x |
| 12 | UNI/USD | 38.777 | 3.808 | +0.17% | 3.84x |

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

- Persisted scans: 3952; predictions: 37652; observations: 2391460.
- Matured sampled outcomes across 1/6/24/48h: 109815; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 884 (sampled only; not a success-rate estimate).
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

**Writer:** 49045913056 · **Generation:** 3952 · **Legacy run:** 49045913056
**Main quote time:** 2026-12-13T00:36:35.568219+00:00 · **Legacy report time:** 2026-12-13T00:37:15.832907+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 40.27 | 66.01 | -0.25% | 1.72x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.4876 | 64.35 | +0.08% | 2.23x | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD | 0.7812 | 62.52 | -0.02% | 1.41x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 4 | XMR/USD | 348.6 | 57.89 | +0.45% | 0.42x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 5 | SOL/USD | 57.36 | 55.39 | -0.03% | 0.81x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 6 | DOT/USD ⭐ | 0.5444 | 54.80 | +0.18% | 2.47x | STRONG 82/100 | HIGH 60/100 | Watch |
| 7 | UNI/USD | 3.808 | 54.64 | +0.17% | 3.84x | STRONG 72/100 | HIGH 60/100 | Watch |
| 8 | ETH/USD | 1462.23 | 54.15 | +0.01% | 0.69x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | TAO/USD | 148.7036 | 54.08 | +0.24% | 1.66x | STRONG 72/100 | HIGH 55/100 | Watch |
| 10 | ADA/USD ⭐ | 0.124179 | 53.45 | +0.21% | 1.80x | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 11 | HYPE/USD | 59.52 | 50.38 | +0.30% | 0.20x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | ZEC/USD | 719.75 | 49.16 | -0.03% | 0.11x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD ⭐ | 0.5444 | 54.95 | +0.18% | 2.47x | 7351 | STRONG 82/100 | HIGH 60/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.4879 | 51.28 | +0.08% | 2.23x | 7497 | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | ADA/USD ⭐ | 0.12406 | 47.26 | +0.21% | 1.80x | 4343 | STRONG 79/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, DOT/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
