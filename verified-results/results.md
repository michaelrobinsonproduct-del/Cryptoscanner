# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T06:30:14.818920+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52915541269
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6b711c06b758ca9431b808c527dfc150b38ff323 (atomic ledger/results publication)
**Ledger generation:** 6024 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.08156 | 99.430 | 94.483 | +10.83% | -1.51% | 2.25x | 11.0 | 2026-12-31T06:30:07.214518+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | ZEC/USD | 1036.57 | 95.158 | 97.972 | +6.49% | -0.52% | 0.98x | 4.1 | 2026-12-31T06:30:07.214518+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ETH/USD | 1647.57 | 92.259 | 78.241 | +3.32% | -0.20% | 3.10x | 0.1 | 2026-12-31T06:30:07.214518+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CC/USD | 0.10398 | 88.533 | 96.143 | +6.83% | -0.16% | 0.32x | 7.7 | 2026-12-31T06:30:07.214518+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | DASH/USD | 36.53 | 88.235 | 95.748 | +6.77% | -0.59% | 0.54x | 8.5 | 2026-12-31T06:30:07.214518+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04409 | 87.862 | 71.610 | +2.53% | +0.25% | 2.69x | 2.3 | 2026-12-31T06:30:07.214518+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | HYPE/USD | 69.89 | 86.942 | 93.638 | +5.62% | -0.41% | 0.54x | 1.4 | 2026-12-31T06:30:07.214518+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 51133.9 | 73.377 | 71.617 | +2.38% | -0.27% | 1.31x | 0.0 | 2026-12-31T06:30:07.214518+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LTC/USD | 41.37 | 72.889 | 74.882 | +3.01% | -0.02% | 0.81x | 2.4 | 2026-12-31T06:30:07.214518+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0480733 | 68.373 | 69.070 | +2.22% | -0.49% | 1.17x | 0.5 | 2026-12-31T06:30:07.214518+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XRP/USD | 0.76664 | 63.613 | 64.084 | +1.33% | -0.16% | 1.03x | 0.5 | 2026-12-31T06:30:07.214518+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ALGO/USD | 0.11825 | 60.810 | 57.480 | +0.54% | +0.01% | 1.33x | 2.5 | 2026-12-31T06:30:07.214518+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.972 | 1036.57 | -0.52% | 0.98x |
| 2 | CC/USD | 96.143 | 0.10398 | -0.16% | 0.32x |
| 3 | DASH/USD | 95.748 | 36.53 | -0.59% | 0.54x |
| 4 | STRK/USD | 94.483 | 0.08156 | -1.51% | 2.25x |
| 5 | HYPE/USD | 93.638 | 69.89 | -0.41% | 0.54x |
| 6 | ETH/USD | 78.241 | 1647.57 | -0.20% | 3.10x |
| 7 | LTC/USD | 74.882 | 41.37 | -0.02% | 0.81x |
| 8 | XBT/USD | 71.617 | 51133.9 | -0.27% | 1.31x |
| 9 | NIGHT/USD | 71.610 | 0.04409 | +0.25% | 2.69x |
| 10 | XDG/USD | 69.070 | 0.0480733 | -0.49% | 1.17x |
| 11 | XRP/USD | 64.084 | 0.76664 | -0.16% | 1.03x |
| 12 | ALGO/USD | 57.480 | 0.11825 | +0.01% | 1.33x |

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

- Persisted scans: 6024; predictions: 58308; observations: 3638059.
- Matured sampled outcomes across 1/6/24/48h: 178863; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1205 (sampled only; not a success-rate estimate).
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

**Writer:** 52915541269 · **Generation:** 6024 · **Legacy run:** 52915541269
**Main quote time:** 2026-12-31T06:30:14.818920+00:00 · **Legacy report time:** 2026-12-31T06:30:49.313259+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.08156 | 99.43 | -1.51% | 2.25x | STRONG 75/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | ZEC/USD | 1036.57 | 95.16 | -0.52% | 0.98x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 3 | ETH/USD | 1647.57 | 92.26 | -0.20% | 3.10x | STRONG 76/100 | HIGH 61/100 | Watch |
| 4 | CC/USD | 0.10398 | 88.53 | -0.16% | 0.32x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 5 | DASH/USD | 36.53 | 88.23 | -0.59% | 0.54x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 6 | NIGHT/USD ⭐ | 0.04409 | 87.86 | +0.25% | 2.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | HYPE/USD | 69.89 | 86.94 | -0.41% | 0.54x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD | 51133.9 | 73.38 | -0.27% | 1.31x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 9 | LTC/USD | 41.37 | 72.89 | -0.02% | 0.81x | WEAK 41/100 | HIGH 68/100 | Watch |
| 10 | XDG/USD | 0.0480733 | 68.37 | -0.49% | 1.17x | WEAK 44/100 | HIGH 68/100 | Watch |
| 11 | XRP/USD | 0.76664 | 63.61 | -0.16% | 1.03x | WEAK 42/100 | HIGH 68/100 | Watch |
| 12 | ALGO/USD | 0.11825 | 60.81 | +0.01% | 1.33x | MODERATE 65/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04407 | 80.28 | +0.25% | 2.69x | 25148 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
