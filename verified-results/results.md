# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T22:33:26.898086+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52627733987
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a216f3ab5aa457dae8f4754026993ba51d20968f (atomic ledger/results publication)
**Ledger generation:** 5860 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 875.75 | 110.983 | 97.486 | +7.19% | +0.82% | 1.94x | 5.0 | 2026-12-29T22:33:18.861609+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.0586 | 94.805 | 84.141 | +7.52% | +1.01% | 1.56x | 13.7 | 2026-12-29T22:33:18.861609+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.11266 | 82.975 | 92.059 | +5.67% | -1.12% | 0.65x | 5.3 | 2026-12-29T22:33:18.861609+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | CAP/USD | 0.104037 | 79.447 | 63.090 | +4.26% | +0.27% | 5.36x | 0.1 | 2026-12-29T22:33:18.861609+00:00 | Not calibrated | STRONG 95/100 | HIGH 60/100 | Consider small entry | WATCH |
| 5 | PENGU/USD | 0.003233 | 52.475 | 51.641 | +1.96% | +0.50% | 0.83x | 6.2 | 2026-12-29T22:33:18.861609+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.3983 | 42.770 | 54.741 | +2.97% | -0.74% | 0.17x | 6.4 | 2026-12-29T22:33:18.861609+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XMR/USD | 394.37 | 40.245 | 43.351 | +0.29% | +0.01% | 0.69x | 6.8 | 2026-12-29T22:33:18.861609+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TRX/USD | 0.285959 | 33.576 | 40.789 | +0.59% | -0.01% | 0.28x | 1.6 | 2026-12-29T22:33:18.861609+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | STBL/USD | 0.013372 | 28.315 | 26.759 | +0.54% | +0.03% | 1.14x | 15.7 | 2026-12-29T22:33:18.861609+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.486 | 875.75 | +0.82% | 1.94x |
| 2 | ALGO/USD | 92.059 | 0.11266 | -1.12% | 0.65x |
| 3 | STRK/USD | 84.141 | 0.0586 | +1.01% | 1.56x |
| 4 | CAP/USD | 63.090 | 0.104037 | +0.27% | 5.36x |
| 5 | PEARL/USD | 54.741 | 1.3983 | -0.74% | 0.17x |
| 6 | PENGU/USD | 51.641 | 0.003233 | +0.50% | 0.83x |
| 7 | XMR/USD | 43.351 | 394.37 | +0.01% | 0.69x |
| 8 | TRX/USD | 40.789 | 0.285959 | -0.01% | 0.28x |
| 9 | STBL/USD | 26.759 | 0.013372 | +0.03% | 1.14x |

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

- Persisted scans: 5860; predictions: 56372; observations: 3538900.
- Matured sampled outcomes across 1/6/24/48h: 171705; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52627733987 · **Generation:** 5860 · **Legacy run:** 52627733987
**Main quote time:** 2026-12-29T22:33:26.898086+00:00 · **Legacy report time:** 2026-12-29T22:34:01.690197+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 875.75 | 110.98 | +0.82% | 1.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.0586 | 94.81 | +1.01% | 1.56x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 3 | ALGO/USD | 0.11266 | 82.98 | -1.12% | 0.65x | MODERATE 46/100 | VERY_HIGH 80/100 | Watch |
| 4 | CAP/USD ⭐ | 0.104037 | 79.45 | +0.27% | 5.36x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 5 | PENGU/USD | 0.003233 | 52.48 | +0.50% | 0.83x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 6 | PEARL/USD | 1.3983 | 42.77 | -0.74% | 0.17x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XMR/USD | 394.37 | 40.24 | +0.01% | 0.69x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 8 | TRX/USD | 0.285959 | 33.58 | -0.01% | 0.28x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | STBL/USD | 0.013372 | 28.32 | +0.03% | 1.14x | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 873.8 | 97.52 | +0.82% | 1.94x | 47513 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.104035 | 95.62 | +0.27% | 5.36x | 5034 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.05858 | 84.85 | +1.01% | 1.56x | 10261 | STRONG 92/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, STRK/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
