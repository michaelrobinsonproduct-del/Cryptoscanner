# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T16:48:54.701377+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50848508591
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8a3e036759f0d9548a1f95e0da4c128fbd8d099a (atomic ledger/results publication)
**Ledger generation:** 4900 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENSO/USD | 0.3215 | 44.755 | 44.863 | +3.08% | +0.09% | 0.94x | 15.6 | 2026-12-21T16:48:50.940524+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 2 | AKE/USD | 0.00040165 | 42.363 | 24.651 | +1.43% | +0.54% | 3.03x | 33.1 | 2026-12-21T16:48:50.940524+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | FUN/USD | 0.00835 | 40.280 | 53.574 | +4.11% | -2.90% | 1.12x | 12.0 | 2026-12-21T16:48:50.940524+00:00 | Not calibrated | WEAK 25/100 | EXTREME 90/100 | Do nothing | WATCH |
| 4 | AUD/USD | 0.64862 | 36.562 | 40.410 | +0.35% | +0.00% | 0.61x | 0.5 | 2026-12-21T16:48:50.940524+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04502 | 30.924 | 35.711 | +0.99% | +0.36% | 0.34x | 6.7 | 2026-12-21T16:48:50.940524+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 53.574 | 0.00835 | -2.90% | 1.12x |
| 2 | ENSO/USD | 44.863 | 0.3215 | +0.09% | 0.94x |
| 3 | AUD/USD | 40.410 | 0.64862 | +0.00% | 0.61x |
| 4 | SKY/USD | 35.711 | 0.04502 | +0.36% | 0.34x |
| 5 | AKE/USD | 24.651 | 0.00040165 | +0.54% | 3.03x |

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

- Persisted scans: 4900; predictions: 47913; observations: 2960720.
- Matured sampled outcomes across 1/6/24/48h: 141190; gap abstentions: 47778. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50848508591 · **Generation:** 4900 · **Legacy run:** 50848508591
**Main quote time:** 2026-12-21T16:48:54.701377+00:00 · **Legacy report time:** 2026-12-21T16:49:40.977122+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD | 0.3215 | 44.75 | +0.09% | 0.94x | WEAK 37/100 | VERY_HIGH 80/100 | Watch |
| 2 | AKE/USD ⭐ | 0.00040165 | 42.36 | +0.54% | 3.03x | STRONG 76/100 | VERY_HIGH 79/100 | Watch |
| 3 | FUN/USD | 0.00835 | 40.28 | -2.90% | 1.12x | WEAK 25/100 | EXTREME 90/100 | Do nothing |
| 4 | AUD/USD | 0.64862 | 36.56 | +0.00% | 0.61x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 5 | SKY/USD | 0.04502 | 30.92 | +0.36% | 0.34x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.02728 | 80.45 | +3.49% | 1.11x | 3664 | MODERATE 60/100 | EXTREME 99/100 | Do nothing |
| 2 | AKE/USD ⭐ | 0.00040421 | 57.27 | +0.54% | 3.03x | 2974 | STRONG 84/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
