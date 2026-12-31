# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T01:47:34.461376+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52880269293
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ed5e09e3d2dde4dd6c0b949d113097b8753af4d8 (atomic ledger/results publication)
**Ledger generation:** 6003 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.80019 | 76.688 | 68.316 | +2.21% | -1.33% | 3.13x | 4.3 | 2026-12-31T01:47:26.121600+00:00 | Not calibrated | MODERATE 68/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | HYPE/USD | 68.07 | 76.109 | 74.365 | +2.87% | -0.56% | 1.45x | 1.5 | 2026-12-31T01:47:26.121600+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003647 | 70.853 | 79.126 | +4.74% | +0.06% | 0.15x | 8.2 | 2026-12-31T01:47:26.121600+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | STRK/USD | 0.07662 | 70.505 | 72.054 | +4.12% | +0.40% | 0.65x | 23.5 | 2026-12-31T01:47:26.121600+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0475408 | 69.727 | 60.784 | +1.08% | -1.21% | 2.81x | 1.1 | 2026-12-31T01:47:26.121600+00:00 | Not calibrated | MODERATE 65/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.04413 | 67.730 | 69.995 | +2.63% | -1.56% | 1.55x | 6.8 | 2026-12-31T01:47:26.121600+00:00 | Not calibrated | MODERATE 54/100 | HIGH 65/100 | Do nothing | WATCH |
| 7 | PENGU/USD | 0.003675 | 62.348 | 67.655 | +3.46% | +0.05% | 0.44x | 5.4 | 2026-12-31T01:47:26.121600+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XBT/USD | 50708.8 | 60.145 | 65.659 | +1.52% | -1.27% | 1.08x | 0.0 | 2026-12-31T01:47:26.121600+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 9 | UNI/USD | 4.9937 | 59.980 | 64.524 | +1.66% | -0.99% | 1.04x | 4.2 | 2026-12-31T01:47:26.121600+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SUI/USD | 0.566 | 58.480 | 67.475 | +1.91% | -1.50% | 0.85x | 1.8 | 2026-12-31T01:47:26.121600+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 11 | LTC/USD | 40.98 | 58.295 | 66.852 | +2.04% | -0.89% | 0.59x | 4.9 | 2026-12-31T01:47:26.121600+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ETH/USD | 1634.73 | 57.099 | 71.778 | +2.52% | -1.09% | 0.08x | 1.7 | 2026-12-31T01:47:26.121600+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 79.126 | 0.003647 | +0.06% | 0.15x |
| 2 | HYPE/USD | 74.365 | 68.07 | -0.56% | 1.45x |
| 3 | STRK/USD | 72.054 | 0.07662 | +0.40% | 0.65x |
| 4 | ETH/USD | 71.778 | 1634.73 | -1.09% | 0.08x |
| 5 | NIGHT/USD | 69.995 | 0.04413 | -1.56% | 1.55x |
| 6 | LINK/USD | 68.316 | 7.80019 | -1.33% | 3.13x |
| 7 | PENGU/USD | 67.655 | 0.003675 | +0.05% | 0.44x |
| 8 | SUI/USD | 67.475 | 0.566 | -1.50% | 0.85x |
| 9 | LTC/USD | 66.852 | 40.98 | -0.89% | 0.59x |
| 10 | XBT/USD | 65.659 | 50708.8 | -1.27% | 1.08x |
| 11 | UNI/USD | 64.524 | 4.9937 | -0.99% | 1.04x |
| 12 | XDG/USD | 60.784 | 0.0475408 | -1.21% | 2.81x |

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

- Persisted scans: 6003; predictions: 58056; observations: 3625346.
- Matured sampled outcomes across 1/6/24/48h: 177731; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1182 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 0; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52880269293 · **Generation:** 6003 · **Legacy run:** 52880269293
**Main quote time:** 2026-12-31T01:47:34.461376+00:00 · **Legacy report time:** 2026-12-31T01:48:17.220775+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD | 7.80019 | 76.69 | -1.33% | 3.13x | MODERATE 68/100 | HIGH 65/100 | Do nothing |
| 2 | HYPE/USD | 68.07 | 76.11 | -0.56% | 1.45x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 3 | PUMP/USD | 0.003647 | 70.85 | +0.06% | 0.15x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 4 | STRK/USD | 0.07662 | 70.51 | +0.40% | 0.65x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 5 | XDG/USD | 0.0475408 | 69.73 | -1.21% | 2.81x | MODERATE 65/100 | HIGH 65/100 | Do nothing |
| 6 | NIGHT/USD | 0.04413 | 67.73 | -1.56% | 1.55x | MODERATE 54/100 | HIGH 65/100 | Do nothing |
| 7 | PENGU/USD | 0.003675 | 62.35 | +0.05% | 0.44x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | XBT/USD | 50708.8 | 60.15 | -1.27% | 1.08x | WEAK 40/100 | VERY_HIGH 72/100 | Do nothing |
| 9 | UNI/USD | 4.9937 | 59.98 | -0.99% | 1.04x | WEAK 40/100 | HIGH 68/100 | Watch |
| 10 | SUI/USD | 0.566 | 58.48 | -1.50% | 0.85x | WEAK 34/100 | VERY_HIGH 72/100 | Do nothing |
| 11 | LTC/USD | 40.98 | 58.29 | -0.89% | 0.59x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ETH/USD | 1634.73 | 57.10 | -1.09% | 0.08x | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing |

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
