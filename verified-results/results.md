# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T02:59:28.141668+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49962496218
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6790b4bb2b6aaf2db5d88aae5dad8ed657879f57 (atomic ledger/results publication)
**Ledger generation:** 4450 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 66.46 | 80.750 | 85.664 | +4.60% | +0.41% | 0.30x | 3.0 | 2026-12-17T02:59:19.200840+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ETH/USD | 1390.29 | 72.624 | 70.642 | +2.32% | -0.30% | 1.35x | 1.2 | 2026-12-17T02:59:19.200840+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 657.82 | 71.413 | 59.493 | +0.94% | -0.62% | 4.82x | 4.1 | 2026-12-17T02:59:19.200840+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 44705.4 | 63.267 | 66.520 | +1.65% | -0.47% | 0.91x | 0.0 | 2026-12-17T02:59:19.200840+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03362 | 60.333 | 68.038 | +3.41% | -0.56% | 0.51x | 5.9 | 2026-12-17T02:59:19.200840+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SOL/USD | 55.14 | 59.647 | 66.891 | +1.83% | -0.49% | 0.52x | 1.8 | 2026-12-17T02:59:19.200840+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XMR/USD | 353.69 | 56.976 | 69.604 | +2.94% | -0.68% | 0.08x | 6.2 | 2026-12-17T02:59:19.200840+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XRP/USD | 0.74 | 55.539 | 61.878 | +0.99% | -0.40% | 0.57x | 0.1 | 2026-12-17T02:59:19.200840+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | AUD/USD | 0.64108 | 54.754 | 40.019 | +0.30% | -0.05% | 2.77x | 2.3 | 2026-12-17T02:59:19.200840+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 10 | TAO/USD | 153.5018 | 52.614 | 62.836 | +1.51% | -0.50% | 0.23x | 5.5 | 2026-12-17T02:59:19.200840+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5336 | 51.555 | 59.156 | +1.27% | -0.21% | 0.34x | 3.7 | 2026-12-17T02:59:19.200840+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.07262 | 48.063 | 40.061 | +0.53% | -0.22% | 1.91x | 4.1 | 2026-12-17T02:59:19.200840+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 85.664 | 66.46 | +0.41% | 0.30x |
| 2 | ETH/USD | 70.642 | 1390.29 | -0.30% | 1.35x |
| 3 | XMR/USD | 69.604 | 353.69 | -0.68% | 0.08x |
| 4 | NIGHT/USD | 68.038 | 0.03362 | -0.56% | 0.51x |
| 5 | SOL/USD | 66.891 | 55.14 | -0.49% | 0.52x |
| 6 | XBT/USD | 66.520 | 44705.4 | -0.47% | 0.91x |
| 7 | TAO/USD | 62.836 | 153.5018 | -0.50% | 0.23x |
| 8 | XRP/USD | 61.878 | 0.74 | -0.40% | 0.57x |
| 9 | ZEC/USD | 59.493 | 657.82 | -0.62% | 4.82x |
| 10 | SUI/USD | 59.156 | 0.5336 | -0.21% | 0.34x |
| 11 | CC/USD | 40.061 | 0.07262 | -0.22% | 1.91x |
| 12 | AUD/USD | 40.019 | 0.64108 | -0.05% | 2.77x |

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

- Persisted scans: 4450; predictions: 43272; observations: 2690103.
- Matured sampled outcomes across 1/6/24/48h: 127480; gap abstentions: 40602. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49962496218 · **Generation:** 4450 · **Legacy run:** 49962496218
**Main quote time:** 2026-12-17T02:59:28.141668+00:00 · **Legacy report time:** 2026-12-17T02:59:57.598501+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 66.46 | 80.75 | +0.41% | 0.30x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 2 | ETH/USD | 1390.29 | 72.62 | -0.30% | 1.35x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 657.82 | 71.41 | -0.62% | 4.82x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 44705.4 | 63.27 | -0.47% | 0.91x | WEAK 37/100 | HIGH 68/100 | Watch |
| 5 | NIGHT/USD | 0.03362 | 60.33 | -0.56% | 0.51x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 6 | SOL/USD | 55.14 | 59.65 | -0.49% | 0.52x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | XMR/USD | 353.69 | 56.98 | -0.68% | 0.08x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XRP/USD | 0.74 | 55.54 | -0.40% | 0.57x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | AUD/USD | 0.64108 | 54.75 | -0.05% | 2.77x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 10 | TAO/USD | 153.5018 | 52.61 | -0.50% | 0.23x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SUI/USD | 0.5336 | 51.56 | -0.21% | 0.34x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | CC/USD | 0.07262 | 48.06 | -0.22% | 1.91x | WEAK 44/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.1049 | 66.41 | +0.48% | 1.82x | 5132 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
