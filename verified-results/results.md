# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T07:35:59.676630+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50001168297
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1e3706efd5f5813cffd25b55511da47d94a9da54 (atomic ledger/results publication)
**Ledger generation:** 4471 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 56.18 | 97.855 | 80.352 | +3.75% | +0.50% | 3.91x | 1.8 | 2026-12-17T07:35:51.123081+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LINK/USD | 7.40008 | 94.997 | 97.040 | +6.39% | +0.17% | 0.71x | 5.3 | 2026-12-17T07:35:51.123081+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | FARTCOIN/USD | 0.06737 | 85.097 | 80.857 | +7.19% | -0.59% | 1.72x | 10.4 | 2026-12-17T07:35:51.123081+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 4 | AAVE/USD | 92.66 | 81.967 | 89.631 | +7.37% | +0.39% | 0.04x | 5.4 | 2026-12-17T07:35:51.123081+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5469 | 81.907 | 80.656 | +3.80% | +0.05% | 1.10x | 1.8 | 2026-12-17T07:35:51.123081+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 6 | TAO/USD | 157.6877 | 77.484 | 81.039 | +4.28% | +0.31% | 0.49x | 6.6 | 2026-12-17T07:35:51.123081+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XLM/USD | 0.118406 | 74.867 | 82.048 | +4.40% | +0.33% | 0.12x | 7.4 | 2026-12-17T07:35:51.123081+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1069 | 74.324 | 76.379 | +4.50% | -0.93% | 1.26x | 9.4 | 2026-12-17T07:35:51.123081+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ETH/USD | 1405.13 | 72.535 | 78.328 | +3.41% | +0.03% | 0.40x | 1.1 | 2026-12-17T07:35:51.123081+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.75537 | 71.336 | 76.033 | +3.09% | +0.09% | 0.48x | 1.2 | 2026-12-17T07:35:51.123081+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XBT/USD | 45154.3 | 71.089 | 73.454 | +2.67% | +0.17% | 0.68x | 0.4 | 2026-12-17T07:35:51.123081+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | HYPE/USD | 65.66 | 70.821 | 76.832 | +3.34% | +0.00% | 0.40x | 3.0 | 2026-12-17T07:35:51.123081+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 97.040 | 7.40008 | +0.17% | 0.71x |
| 2 | AAVE/USD | 89.631 | 92.66 | +0.39% | 0.04x |
| 3 | XLM/USD | 82.048 | 0.118406 | +0.33% | 0.12x |
| 4 | TAO/USD | 81.039 | 157.6877 | +0.31% | 0.49x |
| 5 | FARTCOIN/USD | 80.857 | 0.06737 | -0.59% | 1.72x |
| 6 | SUI/USD | 80.656 | 0.5469 | +0.05% | 1.10x |
| 7 | SOL/USD | 80.352 | 56.18 | +0.50% | 3.91x |
| 8 | ETH/USD | 78.328 | 1405.13 | +0.03% | 0.40x |
| 9 | HYPE/USD | 76.832 | 65.66 | +0.00% | 0.40x |
| 10 | ENA/USD | 76.379 | 0.1069 | -0.93% | 1.26x |
| 11 | XRP/USD | 76.033 | 0.75537 | +0.09% | 0.48x |
| 12 | XBT/USD | 73.454 | 45154.3 | +0.17% | 0.68x |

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

- Persisted scans: 4471; predictions: 43524; observations: 2702724.
- Matured sampled outcomes across 1/6/24/48h: 128271; gap abstentions: 40908. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 50001168297 · **Generation:** 4471 · **Legacy run:** 50001168297
**Main quote time:** 2026-12-17T07:35:59.676630+00:00 · **Legacy report time:** 2026-12-17T07:36:39.039106+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 56.18 | 97.85 | +0.50% | 3.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD | 7.40008 | 95.00 | +0.17% | 0.71x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 3 | FARTCOIN/USD | 0.06737 | 85.10 | -0.59% | 1.72x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 4 | AAVE/USD | 92.66 | 81.97 | +0.39% | 0.04x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 5 | SUI/USD ⭐ | 0.5469 | 81.91 | +0.05% | 1.10x | STRONG 76/100 | HIGH 62/100 | Watch |
| 6 | TAO/USD | 157.6877 | 77.48 | +0.31% | 0.49x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 7 | XLM/USD | 0.118406 | 74.87 | +0.33% | 0.12x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 8 | ENA/USD | 0.1069 | 74.32 | -0.93% | 1.26x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 9 | ETH/USD | 1405.13 | 72.53 | +0.03% | 0.40x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.75537 | 71.34 | +0.09% | 0.48x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | XBT/USD | 45154.3 | 71.09 | +0.17% | 0.68x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | HYPE/USD | 65.66 | 70.82 | +0.00% | 0.40x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 56.2 | 100.00 | +0.50% | 3.91x | 30527 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD | 0.002549 | 94.33 | +0.43% | 16.89x | 5095 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5468 | 94.22 | +0.05% | 1.10x | 7901 | STRONG 82/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD | 0.045475 | 84.41 | +0.08% | 1.04x | 8838 | MODERATE 67/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SOL/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
