# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T04:42:38.280412+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47750814012
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 41395c5db4b89a193968298c564cdefc4706cc31 (atomic ledger/results publication)
**Ledger generation:** 3342 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1473.06 | 82.843 | 75.692 | +2.96% | -0.09% | 1.76x | 0.1 | 2026-12-07T04:42:32.476896+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 47384.4 | 81.907 | 70.059 | +2.15% | +0.16% | 2.11x | 0.0 | 2026-12-07T04:42:32.476896+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LTC/USD | 35.18 | 78.244 | 63.670 | +1.44% | -0.09% | 5.54x | 2.8 | 2026-12-07T04:42:32.476896+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5925 | 77.297 | 61.197 | +1.01% | +0.22% | 2.54x | 1.7 | 2026-12-07T04:42:32.476896+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XDG/USD | 0.0496458 | 73.749 | 62.760 | +1.32% | +0.07% | 2.06x | 3.0 | 2026-12-07T04:42:32.476896+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04608 | 69.013 | 54.663 | +1.54% | -0.13% | 4.51x | 2.2 | 2026-12-07T04:42:32.476896+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.77967 | 64.206 | 64.464 | +1.36% | +0.14% | 0.90x | 0.1 | 2026-12-07T04:42:32.476896+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 8 | LINK/USD | 7.62146 | 63.710 | 61.482 | +1.01% | -0.01% | 1.23x | 1.2 | 2026-12-07T04:42:32.476896+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XMR/USD | 301.18 | 61.656 | 58.769 | +0.99% | -1.20% | 1.89x | 6.3 | 2026-12-07T04:42:32.476896+00:00 | Not calibrated | MODERATE 51/100 | HIGH 65/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.533e-06 | 54.101 | 58.373 | +0.68% | +0.60% | 0.27x | 2.8 | 2026-12-07T04:42:32.476896+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 61.46 | 50.698 | 57.735 | +0.51% | -0.07% | 0.33x | 1.6 | 2026-12-07T04:42:32.476896+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | HBAR/USD | 0.05006 | 48.004 | 53.939 | +0.36% | -0.16% | 0.49x | 4.0 | 2026-12-07T04:42:32.476896+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 75.692 | 1473.06 | -0.09% | 1.76x |
| 2 | XBT/USD | 70.059 | 47384.4 | +0.16% | 2.11x |
| 3 | XRP/USD | 64.464 | 0.77967 | +0.14% | 0.90x |
| 4 | LTC/USD | 63.670 | 35.18 | -0.09% | 5.54x |
| 5 | XDG/USD | 62.760 | 0.0496458 | +0.07% | 2.06x |
| 6 | LINK/USD | 61.482 | 7.62146 | -0.01% | 1.23x |
| 7 | SUI/USD | 61.197 | 0.5925 | +0.22% | 2.54x |
| 8 | XMR/USD | 58.769 | 301.18 | -1.20% | 1.89x |
| 9 | PEPE/USD | 58.373 | 3.533e-06 | +0.60% | 0.27x |
| 10 | SOL/USD | 57.735 | 61.46 | -0.07% | 0.33x |
| 11 | NIGHT/USD | 54.663 | 0.04608 | -0.13% | 4.51x |
| 12 | HBAR/USD | 53.939 | 0.05006 | -0.16% | 0.49x |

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

- Persisted scans: 3342; predictions: 31028; observations: 2027000.
- Matured sampled outcomes across 1/6/24/48h: 87654; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47750814012 · **Generation:** 3342 · **Legacy run:** 47750814012
**Main quote time:** 2026-12-07T04:42:38.280412+00:00 · **Legacy report time:** 2026-12-07T04:43:07.028333+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1473.06 | 82.84 | -0.09% | 1.76x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD ⭐ | 47384.4 | 81.91 | +0.16% | 2.11x | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | LTC/USD | 35.18 | 78.24 | -0.09% | 5.54x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5925 | 77.30 | +0.22% | 2.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0496458 | 73.75 | +0.07% | 2.06x | STRONG 92/100 | HIGH 55/100 | Watch |
| 6 | NIGHT/USD | 0.04608 | 69.01 | -0.13% | 4.51x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.77967 | 64.21 | +0.14% | 0.90x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 8 | LINK/USD | 7.62146 | 63.71 | -0.01% | 1.23x | WEAK 42/100 | HIGH 68/100 | Watch |
| 9 | XMR/USD | 301.18 | 61.66 | -1.20% | 1.89x | MODERATE 51/100 | HIGH 65/100 | Do nothing |
| 10 | PEPE/USD | 3.533e-06 | 54.10 | +0.60% | 0.27x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD | 61.46 | 50.70 | -0.07% | 0.33x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | HBAR/USD | 0.05006 | 48.00 | -0.16% | 0.49x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47384.4 | 82.69 | +0.16% | 2.11x | 189725 | STRONG 96/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0496413 | 71.99 | +0.07% | 2.06x | 15137 | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5927 | 64.53 | +0.22% | 2.54x | 11059 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XBT/USD, SUI/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
