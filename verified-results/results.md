# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T04:04:42.023281+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48225024092
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0c6582d3e690754c5aea529994cc910c2d485ae8 (atomic ledger/results publication)
**Ledger generation:** 3494 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.04303 | 74.842 | 75.919 | +6.85% | +0.12% | 0.83x | 4.6 | 2026-12-09T04:04:36.933600+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 2 | KAT/USD | 0.002456 | 55.684 | 59.801 | +9.69% | -0.04% | 0.61x | 32.5 | 2026-12-09T04:04:36.933600+00:00 | Not calibrated | WEAK 23/100 | EXTREME 100/100 | Do nothing | WATCH |
| 3 | PAXG/USD | 3756 | 48.157 | 41.197 | +0.72% | +0.03% | 1.68x | 1.0 | 2026-12-09T04:04:36.933600+00:00 | Not calibrated | MODERATE 59/100 | HIGH 60/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1102 | 47.698 | 40.211 | +1.94% | +0.55% | 1.48x | 9.1 | 2026-12-09T04:04:36.933600+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 5 | XAUT/USD | 3759.3 | 29.641 | 37.009 | +0.76% | +0.07% | 0.23x | 0.3 | 2026-12-09T04:04:36.933600+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | CAP/USD | 0.084222 | 28.731 | 27.126 | +1.01% | +0.59% | 0.87x | 21.6 | 2026-12-09T04:04:36.933600+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | W/USD | 0.00707 | 27.016 | 26.365 | +0.37% | +0.31% | 0.91x | 14.2 | 2026-12-09T04:04:36.933600+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | TRUST/USD | 0.07139 | 23.511 | 39.777 | +1.48% | -2.46% | 0.60x | 26.7 | 2026-12-09T04:04:36.933600+00:00 | Not calibrated | WEAK 7/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 75.919 | 0.04303 | +0.12% | 0.83x |
| 2 | KAT/USD | 59.801 | 0.002456 | -0.04% | 0.61x |
| 3 | PAXG/USD | 41.197 | 3756 | +0.03% | 1.68x |
| 4 | PONS/USD | 40.211 | 0.1102 | +0.55% | 1.48x |
| 5 | TRUST/USD | 39.777 | 0.07139 | -2.46% | 0.60x |
| 6 | XAUT/USD | 37.009 | 3759.3 | +0.07% | 0.23x |
| 7 | CAP/USD | 27.126 | 0.084222 | +0.59% | 0.87x |
| 8 | W/USD | 26.365 | 0.00707 | +0.31% | 0.91x |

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

- Persisted scans: 3494; predictions: 32751; observations: 2118111.
- Matured sampled outcomes across 1/6/24/48h: 92644; gap abstentions: 35389. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48225024092 · **Generation:** 3494 · **Legacy run:** 48225024092
**Main quote time:** 2026-12-09T04:04:42.023281+00:00 · **Legacy report time:** 2026-12-09T04:05:15.542497+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.04303 | 74.84 | +0.12% | 0.83x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 2 | KAT/USD | 0.002456 | 55.68 | -0.04% | 0.61x | WEAK 23/100 | EXTREME 100/100 | Do nothing |
| 3 | PAXG/USD ⭐ | 3756 | 48.16 | +0.03% | 1.68x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 4 | PONS/USD | 0.1102 | 47.70 | +0.55% | 1.48x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 5 | XAUT/USD | 3759.3 | 29.64 | +0.07% | 0.23x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 6 | CAP/USD | 0.084222 | 28.73 | +0.59% | 0.87x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 7 | W/USD | 0.00707 | 27.02 | +0.31% | 0.91x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 8 | TRUST/USD | 0.07139 | 23.51 | -2.46% | 0.60x | WEAK 7/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AZTEC/USD | 0.008777 | 58.93 | +0.77% | 1.62x | 2867 | MODERATE 59/100 | VERY_HIGH 79/100 | Watch |
| 2 | PAXG/USD ⭐ | 3756 | 49.48 | +0.08% | 1.60x | 4012 | STRONG 70/100 | HIGH 60/100 | Watch |

**Same-run overlap:** PAXG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
