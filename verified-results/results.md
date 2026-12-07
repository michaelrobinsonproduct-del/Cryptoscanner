# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T00:52:06.220466+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47724957721
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** cef93954da51e7462d104b83703a103bcc65b4e7 (atomic ledger/results publication)
**Ledger generation:** 3319 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0491411 | 71.363 | 56.898 | +0.29% | -0.11% | 4.78x | 0.3 | 2026-12-07T00:51:58.447891+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LTC/USD | 35.14 | 61.660 | 61.438 | +1.33% | +0.37% | 0.84x | 5.7 | 2026-12-07T00:51:58.447891+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1438.58 | 55.873 | 57.152 | +0.55% | +0.15% | 0.80x | 3.4 | 2026-12-07T00:51:58.447891+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XRP/USD | 0.77387 | 55.838 | 58.604 | +0.61% | -0.08% | 0.76x | 1.3 | 2026-12-07T00:51:58.447891+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | XBT/USD | 46535.9 | 51.665 | 57.254 | +0.32% | -0.30% | 0.59x | 0.0 | 2026-12-07T00:51:58.447891+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | TAO/USD | 155.647 | 50.488 | 52.925 | +0.31% | -0.01% | 0.76x | 8.5 | 2026-12-07T00:51:58.447891+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | CAP/USD | 0.086279 | 44.171 | 38.478 | +1.52% | +0.47% | 1.33x | 6.2 | 2026-12-07T00:51:58.447891+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.532e-06 | 43.779 | 56.762 | +0.66% | -0.98% | 0.19x | 5.7 | 2026-12-07T00:51:58.447891+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | NIGHT/USD | 0.04551 | 40.639 | 44.333 | +0.29% | +0.02% | 0.62x | 2.2 | 2026-12-07T00:51:58.447891+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | AAVE/USD | 85.58 | 35.932 | 42.420 | +0.41% | -0.05% | 0.37x | 5.8 | 2026-12-07T00:51:58.447891+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | AVAX/USD | 5.679 | 34.718 | 41.791 | +0.37% | -0.02% | 0.30x | 7.0 | 2026-12-07T00:51:58.447891+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PENGU/USD | 0.003501 | 32.184 | 33.312 | +0.29% | -0.03% | 0.90x | 8.6 | 2026-12-07T00:51:58.447891+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 61.438 | 35.14 | +0.37% | 0.84x |
| 2 | XRP/USD | 58.604 | 0.77387 | -0.08% | 0.76x |
| 3 | XBT/USD | 57.254 | 46535.9 | -0.30% | 0.59x |
| 4 | ETH/USD | 57.152 | 1438.58 | +0.15% | 0.80x |
| 5 | XDG/USD | 56.898 | 0.0491411 | -0.11% | 4.78x |
| 6 | PEPE/USD | 56.762 | 3.532e-06 | -0.98% | 0.19x |
| 7 | TAO/USD | 52.925 | 155.647 | -0.01% | 0.76x |
| 8 | NIGHT/USD | 44.333 | 0.04551 | +0.02% | 0.62x |
| 9 | AAVE/USD | 42.420 | 85.58 | -0.05% | 0.37x |
| 10 | AVAX/USD | 41.791 | 5.679 | -0.02% | 0.30x |
| 11 | CAP/USD | 38.478 | 0.086279 | +0.47% | 1.33x |
| 12 | PENGU/USD | 33.312 | 0.003501 | -0.03% | 0.90x |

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

- Persisted scans: 3319; predictions: 30784; observations: 2013016.
- Matured sampled outcomes across 1/6/24/48h: 86748; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 593 (sampled only; not a success-rate estimate).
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

**Writer:** 47724957721 · **Generation:** 3319 · **Legacy run:** 47724957721
**Main quote time:** 2026-12-07T00:52:06.220466+00:00 · **Legacy report time:** 2026-12-07T00:52:33.707488+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0491411 | 71.36 | -0.11% | 4.78x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | LTC/USD | 35.14 | 61.66 | +0.37% | 0.84x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD | 1438.58 | 55.87 | +0.15% | 0.80x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD | 0.77387 | 55.84 | -0.08% | 0.76x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 5 | XBT/USD | 46535.9 | 51.67 | -0.30% | 0.59x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | TAO/USD | 155.647 | 50.49 | -0.01% | 0.76x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 7 | CAP/USD ⭐ | 0.086279 | 44.17 | +0.47% | 1.33x | STRONG 77/100 | HIGH 67/100 | Watch |
| 8 | PEPE/USD | 3.532e-06 | 43.78 | -0.98% | 0.19x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | NIGHT/USD | 0.04551 | 40.64 | +0.02% | 0.62x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 10 | AAVE/USD | 85.58 | 35.93 | -0.05% | 0.37x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | AVAX/USD | 5.679 | 34.72 | -0.02% | 0.30x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PENGU/USD | 0.003501 | 32.18 | -0.03% | 0.90x | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.086279 | 46.23 | +0.47% | 1.33x | 3435 | STRONG 78/100 | HIGH 67/100 | Watch |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
