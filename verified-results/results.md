# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T14:49:52.641309+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47357160827
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 94c3071f106e4676d34663e5df0bea3c592efdad (atomic ledger/results publication)
**Ledger generation:** 3011 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 596; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10123 | 90.984 | 95.552 | +7.73% | -0.54% | 0.81x | 8.9 | 2026-12-04T14:49:48.554393+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XDC/USD | 0.02632 | 78.941 | 77.613 | +9.67% | -0.04% | 1.15x | 19.0 | 2026-12-04T14:49:48.554393+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | STRK/USD | 0.03458 | 44.991 | 47.268 | +1.17% | -0.56% | 1.05x | 31.8 | 2026-12-04T14:49:48.554393+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | S/USD | 0.02763 | 33.394 | 29.341 | +1.10% | -2.19% | 4.05x | 18.2 | 2026-12-04T14:49:48.554393+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 5 | DCR/USD | 9.828 | 31.837 | 32.621 | +0.27% | -0.08% | 0.96x | 1.0 | 2026-12-04T14:49:48.554393+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.552 | 0.10123 | -0.54% | 0.81x |
| 2 | XDC/USD | 77.613 | 0.02632 | -0.04% | 1.15x |
| 3 | STRK/USD | 47.268 | 0.03458 | -0.56% | 1.05x |
| 4 | DCR/USD | 32.621 | 9.828 | -0.08% | 0.96x |
| 5 | S/USD | 29.341 | 0.02763 | -2.19% | 4.05x |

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

- Persisted scans: 3011; predictions: 27436; observations: 1826379.
- Matured sampled outcomes across 1/6/24/48h: 75462; gap abstentions: 30042. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47357160827 · **Generation:** 3011 · **Legacy run:** 47357160827
**Main quote time:** 2026-12-04T14:49:52.641309+00:00 · **Legacy report time:** 2026-12-04T14:50:25.221974+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10123 | 90.98 | -0.54% | 0.81x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 2 | XDC/USD | 0.02632 | 78.94 | -0.04% | 1.15x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 3 | STRK/USD | 0.03458 | 44.99 | -0.56% | 1.05x | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | S/USD | 0.02763 | 33.39 | -2.19% | 4.05x | WEAK 42/100 | VERY_HIGH 83/100 | Do nothing |
| 5 | DCR/USD | 9.828 | 31.84 | -0.08% | 0.96x | WEAK 21/100 | VERY_HIGH 80/100 | Do nothing |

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
