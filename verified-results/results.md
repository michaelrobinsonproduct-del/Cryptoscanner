# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T04:16:44.503295+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49209696852
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 73d27b45e7c7118ff08c281101d0489ecb833e07 (atomic ledger/results publication)
**Ledger generation:** 4069 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1043 | 66.098 | 52.053 | +3.58% | -0.19% | 3.08x | 19.2 | 2026-12-14T04:16:38.261720+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | CC/USD | 0.07222 | 60.613 | 51.240 | +2.98% | +0.35% | 1.76x | 6.9 | 2026-12-14T04:16:38.261720+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.7622 | 55.473 | 52.563 | +4.03% | +0.18% | 1.20x | 14.5 | 2026-12-14T04:16:38.261720+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | LTC/USD | 40.23 | 53.609 | 54.880 | +0.52% | +0.52% | 0.61x | 2.5 | 2026-12-14T04:16:38.261720+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TIA/USD | 0.2442 | 53.567 | 53.312 | +3.78% | -0.08% | 1.07x | 8.2 | 2026-12-14T04:16:38.261720+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | TRX/USD | 0.277179 | 51.389 | 36.293 | +0.35% | +0.02% | 9.05x | 1.4 | 2026-12-14T04:16:38.261720+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 7 | SOL/USD | 57.71 | 49.805 | 57.546 | +0.49% | +0.14% | 0.16x | 1.7 | 2026-12-14T04:16:38.261720+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | GRASS/USD | 0.3132 | 45.867 | 30.068 | +0.45% | +0.16% | 46.21x | 9.6 | 2026-12-14T04:16:38.261720+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5663 | 42.705 | 44.067 | +1.80% | -0.26% | 1.00x | 1.8 | 2026-12-14T04:16:38.261720+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | MON/USD | 0.00694 | 41.478 | 45.948 | +2.66% | -0.86% | 0.98x | 14.4 | 2026-12-14T04:16:38.261720+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.124791 | 41.474 | 44.021 | +0.89% | -0.17% | 0.83x | 3.8 | 2026-12-14T04:16:38.261720+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0480305 | 38.254 | 41.287 | +0.34% | -0.04% | 0.72x | 0.3 | 2026-12-14T04:16:38.261720+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 57.546 | 57.71 | +0.14% | 0.16x |
| 2 | LTC/USD | 54.880 | 40.23 | +0.52% | 0.61x |
| 3 | TIA/USD | 53.312 | 0.2442 | -0.08% | 1.07x |
| 4 | TRUMP/USD | 52.563 | 0.7622 | +0.18% | 1.20x |
| 5 | ENA/USD | 52.053 | 0.1043 | -0.19% | 3.08x |
| 6 | CC/USD | 51.240 | 0.07222 | +0.35% | 1.76x |
| 7 | MON/USD | 45.948 | 0.00694 | -0.86% | 0.98x |
| 8 | DOT/USD | 44.067 | 0.5663 | -0.26% | 1.00x |
| 9 | ADA/USD | 44.021 | 0.124791 | -0.17% | 0.83x |
| 10 | XDG/USD | 41.287 | 0.0480305 | -0.04% | 0.72x |
| 11 | TRX/USD | 36.293 | 0.277179 | +0.02% | 9.05x |
| 12 | GRASS/USD | 30.068 | 0.3132 | +0.16% | 46.21x |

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

- Persisted scans: 4069; predictions: 39026; observations: 2461894.
- Matured sampled outcomes across 1/6/24/48h: 115478; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49209696852 · **Generation:** 4069 · **Legacy run:** 49209696852
**Main quote time:** 2026-12-14T04:16:44.503295+00:00 · **Legacy report time:** 2026-12-14T04:17:43.236119+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.1043 | 66.10 | -0.19% | 3.08x | MODERATE 58/100 | VERY_HIGH 72/100 | Watch |
| 2 | CC/USD ⭐ | 0.07222 | 60.61 | +0.35% | 1.76x | STRONG 85/100 | HIGH 60/100 | Consider small entry |
| 3 | TRUMP/USD ⭐ | 0.7622 | 55.47 | +0.18% | 1.20x | MODERATE 58/100 | VERY_HIGH 80/100 | Watch |
| 4 | LTC/USD | 40.23 | 53.61 | +0.52% | 0.61x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 5 | TIA/USD | 0.2442 | 53.57 | -0.08% | 1.07x | WEAK 37/100 | VERY_HIGH 80/100 | Watch |
| 6 | TRX/USD | 0.277179 | 51.39 | +0.02% | 9.05x | STRONG 71/100 | HIGH 60/100 | Watch |
| 7 | SOL/USD | 57.71 | 49.80 | +0.14% | 0.16x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 8 | GRASS/USD | 0.3132 | 45.87 | +0.16% | 46.21x | MODERATE 68/100 | HIGH 60/100 | Watch |
| 9 | DOT/USD | 0.5663 | 42.71 | -0.26% | 1.00x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | MON/USD | 0.00694 | 41.48 | -0.86% | 0.98x | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing |
| 11 | ADA/USD | 0.124791 | 41.47 | -0.17% | 0.83x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 12 | XDG/USD | 0.0480305 | 38.25 | -0.04% | 0.72x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7622 | 65.03 | +0.18% | 1.20x | 1764 | MODERATE 63/100 | VERY_HIGH 80/100 | Watch |
| 2 | CC/USD ⭐ | 0.07219 | 63.65 | +0.35% | 1.76x | 3811 | STRONG 87/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CC/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
