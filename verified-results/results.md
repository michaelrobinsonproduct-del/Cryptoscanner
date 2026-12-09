# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T03:43:49.705691+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48222537727
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 18b2d48e3608bb31e1a6865ca1f2b931edd61dbc (atomic ledger/results publication)
**Ledger generation:** 3492 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.04217 | 60.983 | 57.943 | +4.72% | +0.48% | 1.07x | 16.6 | 2026-12-09T03:43:44.662282+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | XAUT/USD | 3754 | 52.144 | 36.010 | +0.62% | +0.23% | 4.30x | 0.3 | 2026-12-09T03:43:44.662282+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 3 | PAXG/USD | 3753.24 | 51.450 | 40.423 | +0.65% | +0.03% | 2.09x | 1.4 | 2026-12-09T03:43:44.662282+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 4 | KAT/USD | 0.002456 | 47.774 | 59.701 | +9.69% | -1.71% | 0.66x | 32.7 | 2026-12-09T03:43:44.662282+00:00 | Not calibrated | WEAK 19/100 | EXTREME 100/100 | Do nothing | WATCH |
| 5 | AUD/USD | 0.65923 | 39.829 | 45.033 | +0.28% | -0.00% | 0.48x | 0.6 | 2026-12-09T03:43:44.662282+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | DGAI/USD | 0.74025 | 39.633 | 37.257 | +0.35% | +0.97% | 0.75x | 19.2 | 2026-12-09T03:43:44.662282+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 7 | CAP/USD | 0.084076 | 36.231 | 22.990 | +0.83% | -0.35% | 7.54x | 27.4 | 2026-12-09T03:43:44.662282+00:00 | Not calibrated | WEAK 38/100 | EXTREME 85/100 | Do nothing | WATCH |
| 8 | PONS/USD | 0.1108 | 35.717 | 44.102 | +2.50% | -0.81% | 0.57x | 9.1 | 2026-12-09T03:43:44.662282+00:00 | Not calibrated | WEAK 23/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | AZTEC/USD | 0.008685 | 32.991 | 32.616 | +1.56% | -0.69% | 1.38x | 18.4 | 2026-12-09T03:43:44.662282+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | W/USD | 0.007091 | 27.727 | 28.473 | +0.67% | +0.10% | 0.88x | 14.1 | 2026-12-09T03:43:44.662282+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | KAT/USD | 59.701 | 0.002456 | -1.71% | 0.66x |
| 2 | APE/USD | 57.943 | 0.04217 | +0.48% | 1.07x |
| 3 | AUD/USD | 45.033 | 0.65923 | -0.00% | 0.48x |
| 4 | PONS/USD | 44.102 | 0.1108 | -0.81% | 0.57x |
| 5 | PAXG/USD | 40.423 | 3753.24 | +0.03% | 2.09x |
| 6 | DGAI/USD | 37.257 | 0.74025 | +0.97% | 0.75x |
| 7 | XAUT/USD | 36.010 | 3754 | +0.23% | 4.30x |
| 8 | AZTEC/USD | 32.616 | 0.008685 | -0.69% | 1.38x |
| 9 | W/USD | 28.473 | 0.007091 | +0.10% | 0.88x |
| 10 | CAP/USD | 22.990 | 0.084076 | -0.35% | 7.54x |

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

- Persisted scans: 3492; predictions: 32733; observations: 2116919.
- Matured sampled outcomes across 1/6/24/48h: 92609; gap abstentions: 35365. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48222537727 · **Generation:** 3492 · **Legacy run:** 48222537727
**Main quote time:** 2026-12-09T03:43:49.705691+00:00 · **Legacy report time:** 2026-12-09T03:44:18.137795+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.04217 | 60.98 | +0.48% | 1.07x | STRONG 70/100 | VERY_HIGH 73/100 | Watch |
| 2 | XAUT/USD ⭐ | 3754 | 52.14 | +0.23% | 4.30x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 3 | PAXG/USD | 3753.24 | 51.45 | +0.03% | 2.09x | STRONG 71/100 | HIGH 60/100 | Watch |
| 4 | KAT/USD | 0.002456 | 47.77 | -1.71% | 0.66x | WEAK 19/100 | EXTREME 100/100 | Do nothing |
| 5 | AUD/USD | 0.65923 | 39.83 | -0.00% | 0.48x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | DGAI/USD | 0.74025 | 39.63 | +0.97% | 0.75x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 7 | CAP/USD | 0.084076 | 36.23 | -0.35% | 7.54x | WEAK 38/100 | EXTREME 85/100 | Do nothing |
| 8 | PONS/USD | 0.1108 | 35.72 | -0.81% | 0.57x | WEAK 23/100 | EXTREME 88/100 | Do nothing |
| 9 | AZTEC/USD | 0.008685 | 32.99 | -0.69% | 1.38x | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | W/USD | 0.007091 | 27.73 | +0.10% | 0.88x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.04227 | 73.62 | +0.48% | 1.07x | 8868 | STRONG 72/100 | VERY_HIGH 79/100 | Watch |
| 2 | XAUT/USD ⭐ | 3754 | 44.68 | +0.23% | 4.30x | 1690 | STRONG 87/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** APE/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
