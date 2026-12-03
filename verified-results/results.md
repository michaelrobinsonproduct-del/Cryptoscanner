# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T03:23:16.793178+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47026764802
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 30cdf9f426f6d7210ced6640c65d05450e93fa20 (atomic ledger/results publication)
**Ledger generation:** 2811 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 782.75 | 75.548 | 65.312 | +1.67% | +0.16% | 1.94x | 2.7 | 2026-12-03T03:23:09.027898+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 393.18 | 75.007 | 58.692 | +1.18% | +0.26% | 3.48x | 9.2 | 2026-12-03T03:23:09.027898+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.6654 | 70.762 | 55.385 | +1.09% | +0.08% | 3.49x | 3.0 | 2026-12-03T03:23:09.027898+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 3.203 | 70.206 | 67.453 | +1.96% | +0.50% | 1.02x | 2.5 | 2026-12-03T03:23:09.027898+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1662.05 | 69.352 | 62.066 | +1.01% | +0.12% | 1.67x | 0.1 | 2026-12-03T03:23:09.027898+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 59352.8 | 62.934 | 60.782 | +0.83% | +0.13% | 1.15x | 0.0 | 2026-12-03T03:23:09.027898+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 71.07 | 62.303 | 60.156 | +0.84% | +0.23% | 1.10x | 1.4 | 2026-12-03T03:23:09.027898+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 8 | LINK/USD | 8.87058 | 56.410 | 43.818 | +0.30% | -0.09% | 2.31x | 1.7 | 2026-12-03T03:23:09.027898+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ADA/USD | 0.144909 | 54.917 | 50.767 | +0.90% | +0.07% | 1.38x | 6.4 | 2026-12-03T03:23:09.027898+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 10 | AVAX/USD | 6.396 | 48.347 | 33.347 | +0.31% | +0.00% | 5.19x | 6.2 | 2026-12-03T03:23:09.027898+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.5165 | 44.559 | 51.922 | +3.62% | +0.23% | 0.15x | 13.9 | 2026-12-03T03:23:09.027898+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0579577 | 38.656 | 47.333 | +0.40% | -0.12% | 0.19x | 0.6 | 2026-12-03T03:23:09.027898+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 67.453 | 3.203 | +0.50% | 1.02x |
| 2 | ZEC/USD | 65.312 | 782.75 | +0.16% | 1.94x |
| 3 | ETH/USD | 62.066 | 1662.05 | +0.12% | 1.67x |
| 4 | XBT/USD | 60.782 | 59352.8 | +0.13% | 1.15x |
| 5 | SOL/USD | 60.156 | 71.07 | +0.23% | 1.10x |
| 6 | XMR/USD | 58.692 | 393.18 | +0.26% | 3.48x |
| 7 | SUI/USD | 55.385 | 0.6654 | +0.08% | 3.49x |
| 8 | PEARL/USD | 51.922 | 1.5165 | +0.23% | 0.15x |
| 9 | ADA/USD | 50.767 | 0.144909 | +0.07% | 1.38x |
| 10 | XDG/USD | 47.333 | 0.0579577 | -0.12% | 0.19x |
| 11 | LINK/USD | 43.818 | 8.87058 | -0.09% | 2.31x |
| 12 | AVAX/USD | 33.347 | 6.396 | +0.00% | 5.19x |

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

- Persisted scans: 2811; predictions: 25773; observations: 1704799.
- Matured sampled outcomes across 1/6/24/48h: 71693; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 367 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47026764802 · **Generation:** 2811 · **Legacy run:** 47026764802
**Main quote time:** 2026-12-03T03:23:16.793178+00:00 · **Legacy report time:** 2026-12-03T03:23:57.187279+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 782.75 | 75.55 | +0.16% | 1.94x | STRONG 83/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 393.18 | 75.01 | +0.26% | 3.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.6654 | 70.76 | +0.08% | 3.49x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD ⭐ | 3.203 | 70.21 | +0.50% | 1.02x | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD ⭐ | 1662.05 | 69.35 | +0.12% | 1.67x | STRONG 80/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD ⭐ | 59352.8 | 62.93 | +0.13% | 1.15x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD ⭐ | 71.07 | 62.30 | +0.23% | 1.10x | STRONG 76/100 | HIGH 62/100 | Watch |
| 8 | LINK/USD | 8.87058 | 56.41 | -0.09% | 2.31x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | ADA/USD ⭐ | 0.144909 | 54.92 | +0.07% | 1.38x | STRONG 72/100 | HIGH 55/100 | Watch |
| 10 | AVAX/USD | 6.396 | 48.35 | +0.00% | 5.19x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 11 | PEARL/USD | 1.5165 | 44.56 | +0.23% | 0.15x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 12 | XDG/USD | 0.0579577 | 38.66 | -0.12% | 0.19x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 781.63 | 69.63 | +0.16% | 1.94x | 19533 | STRONG 80/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 3.1976 | 67.53 | +0.50% | 1.02x | 17585 | STRONG 79/100 | HIGH 62/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6654 | 66.89 | +0.08% | 3.49x | 4318 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1661.72 | 66.84 | +0.12% | 1.67x | 38101 | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD ⭐ | 59353.4 | 62.90 | +0.13% | 1.15x | 127783 | MODERATE 66/100 | HIGH 62/100 | Watch |
| 6 | XMR/USD ⭐ | 393.18 | 62.26 | +0.26% | 3.48x | 12196 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD ⭐ | 71.09 | 60.66 | +0.23% | 1.10x | 32839 | STRONG 75/100 | HIGH 62/100 | Watch |
| 8 | ADA/USD ⭐ | 0.144929 | 52.82 | +0.07% | 1.38x | 7914 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, XMR/USD, SUI/USD, NEAR/USD, ETH/USD, XBT/USD, SOL/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
