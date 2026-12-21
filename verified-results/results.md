# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T07:32:54.571618+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50751664267
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 06357cfbce48a95c76522406ac84fdc6eab9bfd8 (atomic ledger/results publication)
**Ledger generation:** 4858 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.038 | 56.221 | 51.630 | +2.82% | +0.26% | 1.33x | 8.0 | 2026-12-21T07:32:50.027740+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.8108 | 54.113 | 36.133 | +1.14% | +0.60% | 2.91x | 10.8 | 2026-12-21T07:32:50.027740+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 3 | TAO/USD | 169.8318 | 42.163 | 49.892 | +0.30% | -0.36% | 0.41x | 7.5 | 2026-12-21T07:32:50.027740+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | UNI/USD | 4.4558 | 40.827 | 45.313 | +1.09% | -0.02% | 0.56x | 3.4 | 2026-12-21T07:32:50.027740+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | SKY/USD | 0.04511 | 35.642 | 37.385 | +1.19% | -0.29% | 0.97x | 4.4 | 2026-12-21T07:32:50.027740+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | DCR/USD | 7.479 | 23.793 | 28.058 | +0.48% | -0.16% | 0.65x | 12.0 | 2026-12-21T07:32:50.027740+00:00 | Not calibrated | WEAK 12/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | INJ/USD | 51.630 | 5.038 | +0.26% | 1.33x |
| 2 | TAO/USD | 49.892 | 169.8318 | -0.36% | 0.41x |
| 3 | UNI/USD | 45.313 | 4.4558 | -0.02% | 0.56x |
| 4 | SKY/USD | 37.385 | 0.04511 | -0.29% | 0.97x |
| 5 | PIEVERSE/USD | 36.133 | 3.8108 | +0.60% | 2.91x |
| 6 | DCR/USD | 28.058 | 7.479 | -0.16% | 0.65x |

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

- Persisted scans: 4858; predictions: 47652; observations: 2935353.
- Matured sampled outcomes across 1/6/24/48h: 140690; gap abstentions: 46943. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50751664267 · **Generation:** 4858 · **Legacy run:** 50751664267
**Main quote time:** 2026-12-21T07:32:54.571618+00:00 · **Legacy report time:** 2026-12-21T07:33:37.805250+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.038 | 56.22 | +0.26% | 1.33x | STRONG 83/100 | HIGH 60/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 3.8108 | 54.11 | +0.60% | 2.91x | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 3 | TAO/USD | 169.8318 | 42.16 | -0.36% | 0.41x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | UNI/USD | 4.4558 | 40.83 | -0.02% | 0.56x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | SKY/USD | 0.04511 | 35.64 | -0.29% | 0.97x | WEAK 23/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | DCR/USD | 7.479 | 23.79 | -0.16% | 0.65x | WEAK 12/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.038 | 64.48 | +0.26% | 1.33x | 3574 | STRONG 87/100 | HIGH 60/100 | Watch |
| 2 | AUD/USD | 0.64782 | 49.66 | +0.05% | 3.25x | 4216 | STRONG 70/100 | HIGH 60/100 | Watch |
| 3 | PIEVERSE/USD ⭐ | 3.8038 | 45.03 | +0.60% | 2.91x | 3125 | STRONG 78/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** INJ/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
