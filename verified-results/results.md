# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T08:27:51.628418+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50758945777
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6547ea32d583c4c3b579bfe1b555035c2ccad822 (atomic ledger/results publication)
**Ledger generation:** 4862 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.04527 | 54.686 | 40.015 | +1.55% | -0.07% | 9.09x | 4.4 | 2026-12-21T08:27:47.757580+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | UNI/USD | 4.4302 | 51.560 | 39.554 | +0.51% | -0.60% | 6.39x | 7.2 | 2026-12-21T08:27:47.757580+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DCR/USD | 7.523 | 49.736 | 35.466 | +1.07% | -0.15% | 23.05x | 6.7 | 2026-12-21T08:27:47.757580+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | INJ/USD | 5.045 | 47.672 | 53.871 | +2.96% | -0.30% | 0.53x | 5.9 | 2026-12-21T08:27:47.757580+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | AKE/USD | 0.00040048 | 34.782 | 22.576 | +1.14% | +2.16% | 1.14x | 34.9 | 2026-12-21T08:27:47.757580+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 3.8048 | 24.469 | 31.537 | +0.98% | +0.18% | 0.20x | 17.6 | 2026-12-21T08:27:47.757580+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | INJ/USD | 53.871 | 5.045 | -0.30% | 0.53x |
| 2 | SKY/USD | 40.015 | 0.04527 | -0.07% | 9.09x |
| 3 | UNI/USD | 39.554 | 4.4302 | -0.60% | 6.39x |
| 4 | DCR/USD | 35.466 | 7.523 | -0.15% | 23.05x |
| 5 | PIEVERSE/USD | 31.537 | 3.8048 | +0.18% | 0.20x |
| 6 | AKE/USD | 22.576 | 0.00040048 | +2.16% | 1.14x |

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

- Persisted scans: 4862; predictions: 47676; observations: 2937769.
- Matured sampled outcomes across 1/6/24/48h: 140735; gap abstentions: 47011. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50758945777 · **Generation:** 4862 · **Legacy run:** 50758945777
**Main quote time:** 2026-12-21T08:27:51.628418+00:00 · **Legacy report time:** 2026-12-21T08:28:35.756995+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD | 0.04527 | 54.69 | -0.07% | 9.09x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 2 | UNI/USD | 4.4302 | 51.56 | -0.60% | 6.39x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 3 | DCR/USD | 7.523 | 49.74 | -0.15% | 23.05x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 4 | INJ/USD | 5.045 | 47.67 | -0.30% | 0.53x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | AKE/USD ⭐ | 0.00040048 | 34.78 | +2.16% | 1.14x | MODERATE 52/100 | VERY_HIGH 79/100 | Watch |
| 6 | PIEVERSE/USD | 3.8048 | 24.47 | +0.18% | 0.20x | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00040048 | 43.93 | +2.16% | 1.14x | 5998 | MODERATE 57/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
