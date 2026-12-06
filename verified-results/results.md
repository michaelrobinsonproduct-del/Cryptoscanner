# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T02:25:22.172876+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47597628890
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 70a80f6aee6df90c7c4e8cc8a901c68287f8a972 (atomic ledger/results publication)
**Ledger generation:** 3189 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 59.09 | 98.396 | 85.595 | +4.49% | +0.34% | 2.11x | 1.7 | 2026-12-06T02:25:14.228550+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1359.1 | 74.765 | 71.416 | +2.35% | +0.10% | 1.28x | 0.1 | 2026-12-06T02:25:14.228550+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5664 | 73.387 | 59.971 | +0.96% | -0.32% | 3.45x | 3.5 | 2026-12-06T02:25:14.228550+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TAO/USD | 146.3562 | 64.379 | 61.966 | +1.55% | -0.56% | 1.52x | 7.7 | 2026-12-06T02:25:14.228550+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | BNB/USD | 433.64 | 62.642 | 65.626 | +2.09% | -0.40% | 0.90x | 1.8 | 2026-12-06T02:25:14.228550+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XBT/USD | 43571.1 | 62.228 | 63.827 | +1.26% | -0.11% | 0.89x | 0.0 | 2026-12-06T02:25:14.228550+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 7 | DCR/USD | 9.106 | 60.850 | 43.645 | +1.73% | +0.44% | 4.26x | 1.1 | 2026-12-06T02:25:14.228550+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 8 | LINK/USD | 7.38619 | 57.722 | 62.781 | +1.58% | -0.27% | 0.63x | 6.6 | 2026-12-06T02:25:14.228550+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.045081 | 57.353 | 64.242 | +1.33% | -0.37% | 0.49x | 0.1 | 2026-12-06T02:25:14.228550+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.255741 | 56.115 | 56.324 | +0.40% | +0.08% | 0.94x | 1.4 | 2026-12-06T02:25:14.228550+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XMR/USD | 252.25 | 56.036 | 64.182 | +1.91% | -0.51% | 0.44x | 8.3 | 2026-12-06T02:25:14.228550+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LTC/USD | 32.51 | 54.719 | 59.324 | +0.84% | +0.00% | 0.54x | 3.1 | 2026-12-06T02:25:14.228550+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 85.595 | 59.09 | +0.34% | 2.11x |
| 2 | ETH/USD | 71.416 | 1359.1 | +0.10% | 1.28x |
| 3 | BNB/USD | 65.626 | 433.64 | -0.40% | 0.90x |
| 4 | XDG/USD | 64.242 | 0.045081 | -0.37% | 0.49x |
| 5 | XMR/USD | 64.182 | 252.25 | -0.51% | 0.44x |
| 6 | XBT/USD | 63.827 | 43571.1 | -0.11% | 0.89x |
| 7 | LINK/USD | 62.781 | 7.38619 | -0.27% | 0.63x |
| 8 | TAO/USD | 61.966 | 146.3562 | -0.56% | 1.52x |
| 9 | SUI/USD | 59.971 | 0.5664 | -0.32% | 3.45x |
| 10 | LTC/USD | 59.324 | 32.51 | +0.00% | 0.54x |
| 11 | TRX/USD | 56.324 | 0.255741 | +0.08% | 0.94x |
| 12 | DCR/USD | 43.645 | 9.106 | +0.44% | 4.26x |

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

- Persisted scans: 3189; predictions: 29229; observations: 1934069.
- Matured sampled outcomes across 1/6/24/48h: 81653; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 457 (sampled only; not a success-rate estimate).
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

**Writer:** 47597628890 · **Generation:** 3189 · **Legacy run:** 47597628890
**Main quote time:** 2026-12-06T02:25:22.172876+00:00 · **Legacy report time:** 2026-12-06T02:25:46.329769+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 59.09 | 98.40 | +0.34% | 2.11x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1359.1 | 74.77 | +0.10% | 1.28x | STRONG 72/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD | 0.5664 | 73.39 | -0.32% | 3.45x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | TAO/USD | 146.3562 | 64.38 | -0.56% | 1.52x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 5 | BNB/USD | 433.64 | 62.64 | -0.40% | 0.90x | WEAK 36/100 | HIGH 68/100 | Watch |
| 6 | XBT/USD | 43571.1 | 62.23 | -0.11% | 0.89x | WEAK 36/100 | HIGH 68/100 | Watch |
| 7 | DCR/USD | 9.106 | 60.85 | +0.44% | 4.26x | STRONG 85/100 | HIGH 60/100 | Watch |
| 8 | LINK/USD | 7.38619 | 57.72 | -0.27% | 0.63x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XDG/USD | 0.045081 | 57.35 | -0.37% | 0.49x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.255741 | 56.12 | +0.08% | 0.94x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 11 | XMR/USD | 252.25 | 56.04 | -0.51% | 0.44x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LTC/USD | 32.51 | 54.72 | +0.00% | 0.54x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 59.16 | 100.00 | +0.34% | 2.11x | 78970 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1359.9 | 82.22 | +0.10% | 1.28x | 99730 | STRONG 76/100 | HIGH 55/100 | Watch |
| 3 | DRV/USD | 0.33878 | 69.82 | +0.31% | 5.33x | 8309 | STRONG 85/100 | HIGH 61/100 | Watch |

**Same-run overlap:** SOL/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
