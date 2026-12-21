# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T06:42:05.946453+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50744686304
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 17872153d631fbe0f390ec87d274837720f51bb9 (atomic ledger/results publication)
**Ledger generation:** 4855 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 170.466 | 61.607 | 52.920 | +0.67% | -0.08% | 1.91x | 7.5 | 2026-12-21T06:42:01.370653+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 2 | INJ/USD | 5.005 | 43.989 | 46.794 | +2.14% | +0.38% | 0.53x | 8.0 | 2026-12-21T06:42:01.370653+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 3 | UNI/USD | 4.4489 | 37.822 | 43.430 | +0.93% | +0.02% | 0.43x | 5.0 | 2026-12-21T06:42:01.370653+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | DCR/USD | 7.476 | 32.053 | 31.802 | +0.44% | +0.00% | 1.02x | 4.0 | 2026-12-21T06:42:01.370653+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04508 | 31.395 | 36.895 | +1.12% | -0.07% | 0.48x | 4.4 | 2026-12-21T06:42:01.370653+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | PIEVERSE/USD | 3.8142 | 31.244 | 35.875 | +1.23% | -0.76% | 0.91x | 12.3 | 2026-12-21T06:42:01.370653+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | GEN/USD | 0.02614 | 27.449 | 33.579 | +2.83% | -1.91% | 1.34x | 38.3 | 2026-12-21T06:42:01.370653+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 52.920 | 170.466 | -0.08% | 1.91x |
| 2 | INJ/USD | 46.794 | 5.005 | +0.38% | 0.53x |
| 3 | UNI/USD | 43.430 | 4.4489 | +0.02% | 0.43x |
| 4 | SKY/USD | 36.895 | 0.04508 | -0.07% | 0.48x |
| 5 | PIEVERSE/USD | 35.875 | 3.8142 | -0.76% | 0.91x |
| 6 | GEN/USD | 33.579 | 0.02614 | -1.91% | 1.34x |
| 7 | DCR/USD | 31.802 | 7.476 | +0.00% | 1.02x |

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

- Persisted scans: 4855; predictions: 47634; observations: 2933541.
- Matured sampled outcomes across 1/6/24/48h: 140667; gap abstentions: 46857. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50744686304 · **Generation:** 4855 · **Legacy run:** 50744686304
**Main quote time:** 2026-12-21T06:42:05.946453+00:00 · **Legacy report time:** 2026-12-21T06:42:39.195933+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 170.466 | 61.61 | -0.08% | 1.91x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 2 | INJ/USD | 5.005 | 43.99 | +0.38% | 0.53x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |
| 3 | UNI/USD | 4.4489 | 37.82 | +0.02% | 0.43x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 4 | DCR/USD | 7.476 | 32.05 | +0.00% | 1.02x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 5 | SKY/USD | 0.04508 | 31.40 | -0.07% | 0.48x | WEAK 21/100 | EXTREME 88/100 | Do nothing |
| 6 | PIEVERSE/USD | 3.8142 | 31.24 | -0.76% | 0.91x | WEAK 16/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | GEN/USD | 0.02614 | 27.45 | -1.91% | 1.34x | WEAK 19/100 | VERY_HIGH 82/100 | Do nothing |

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
