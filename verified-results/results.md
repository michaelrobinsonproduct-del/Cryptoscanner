# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T00:04:57.024798+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49936920307
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1526091cf6666e18f2d84b093ffae98223fb1e77 (atomic ledger/results publication)
**Ledger generation:** 4436 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 653.69 | 69.603 | 53.980 | +0.30% | +0.12% | 3.18x | 6.3 | 2026-12-17T00:04:52.202288+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | STRK/USD | 0.0391 | 48.543 | 33.672 | +0.51% | -0.03% | 4.12x | 20.5 | 2026-12-17T00:04:52.202288+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | BAT/USD | 0.05825 | 38.373 | 21.127 | +0.31% | +0.45% | 14.88x | 24.1 | 2026-12-17T00:04:52.202288+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04184 | 31.712 | 31.299 | +0.29% | +0.24% | 0.92x | 4.8 | 2026-12-17T00:04:52.202288+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 5 | FARTCOIN/USD | 0.06321 | 30.881 | 38.686 | +0.57% | -0.10% | 0.27x | 9.5 | 2026-12-17T00:04:52.202288+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 53.980 | 653.69 | +0.12% | 3.18x |
| 2 | FARTCOIN/USD | 38.686 | 0.06321 | -0.10% | 0.27x |
| 3 | STRK/USD | 33.672 | 0.0391 | -0.03% | 4.12x |
| 4 | SKY/USD | 31.299 | 0.04184 | +0.24% | 0.92x |
| 5 | BAT/USD | 21.127 | 0.05825 | +0.45% | 14.88x |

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

- Persisted scans: 4436; predictions: 43106; observations: 2681689.
- Matured sampled outcomes across 1/6/24/48h: 126960; gap abstentions: 40474. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49936920307 · **Generation:** 4436 · **Legacy run:** 49936920307
**Main quote time:** 2026-12-17T00:04:57.024798+00:00 · **Legacy report time:** 2026-12-17T00:05:22.480414+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 653.69 | 69.60 | +0.12% | 3.18x | STRONG 80/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD ⭐ | 0.0391 | 48.54 | -0.03% | 4.12x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 3 | BAT/USD | 0.05825 | 38.37 | +0.45% | 14.88x | MODERATE 64/100 | VERY_HIGH 79/100 | Watch |
| 4 | SKY/USD | 0.04184 | 31.71 | +0.24% | 0.92x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 5 | FARTCOIN/USD | 0.06321 | 30.88 | -0.10% | 0.27x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AAVE/USD | 86.42 | 49.47 | +0.69% | 9.52x | 4291 | STRONG 80/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD ⭐ | 0.0391 | 43.67 | +0.44% | 5.63x | 6155 | STRONG 77/100 | HIGH 67/100 | Consider small entry |
| 3 | NIGHT/USD | 0.03258 | 42.78 | +0.28% | 1.09x | 18565 | MODERATE 56/100 | HIGH 62/100 | Watch |
| 4 | PUMP/USD | 0.002425 | 39.77 | +0.62% | 1.94x | 3030 | MODERATE 65/100 | HIGH 60/100 | Watch |
| 5 | UNI/USD | 3.855 | 34.35 | +0.19% | 1.76x | 5578 | MODERATE 52/100 | HIGH 55/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
