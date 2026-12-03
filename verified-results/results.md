# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T00:38:59.229926+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47004398822
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** e31550028dbe8786f9ab40bf9abf48fe1b364ab0 (atomic ledger/results publication)
**Ledger generation:** 2795 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1654.86 | 75.431 | 59.007 | +0.58% | +0.28% | 2.67x | 0.1 | 2026-12-03T00:38:52.577865+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 70.78 | 73.621 | 57.273 | +0.43% | +0.27% | 4.09x | 1.4 | 2026-12-03T00:38:52.577865+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 3.1669 | 73.613 | 59.870 | +0.81% | +0.93% | 1.91x | 1.6 | 2026-12-03T00:38:52.577865+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 182.9018 | 69.205 | 50.048 | +0.70% | +0.83% | 4.77x | 8.9 | 2026-12-03T00:38:52.577865+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XMR/USD | 390.54 | 67.418 | 50.821 | +0.50% | +0.32% | 2.59x | 15.4 | 2026-12-03T00:38:52.577865+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ZEC/USD | 773.26 | 64.822 | 56.475 | +0.43% | +0.13% | 1.77x | 3.1 | 2026-12-03T00:38:52.577865+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.92931 | 60.556 | 57.206 | +0.32% | +0.20% | 1.23x | 0.1 | 2026-12-03T00:38:52.577865+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04783 | 59.022 | 44.440 | +0.31% | -0.08% | 3.62x | 2.1 | 2026-12-03T00:38:52.577865+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 59127.5 | 58.195 | 58.102 | +0.44% | +0.17% | 0.92x | 0.0 | 2026-12-03T00:38:52.577865+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 10 | BNB/USD | 560.1 | 54.417 | 41.248 | +0.29% | +0.28% | 2.18x | 0.7 | 2026-12-03T00:38:52.577865+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 11 | INJ/USD | 6.106 | 50.743 | 43.093 | +1.36% | +0.89% | 1.32x | 4.9 | 2026-12-03T00:38:52.577865+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6609 | 50.313 | 51.875 | +0.41% | +0.58% | 0.55x | 1.5 | 2026-12-03T00:38:52.577865+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 59.870 | 3.1669 | +0.93% | 1.91x |
| 2 | ETH/USD | 59.007 | 1654.86 | +0.28% | 2.67x |
| 3 | XBT/USD | 58.102 | 59127.5 | +0.17% | 0.92x |
| 4 | SOL/USD | 57.273 | 70.78 | +0.27% | 4.09x |
| 5 | XRP/USD | 57.206 | 0.92931 | +0.20% | 1.23x |
| 6 | ZEC/USD | 56.475 | 773.26 | +0.13% | 1.77x |
| 7 | SUI/USD | 51.875 | 0.6609 | +0.58% | 0.55x |
| 8 | XMR/USD | 50.821 | 390.54 | +0.32% | 2.59x |
| 9 | TAO/USD | 50.048 | 182.9018 | +0.83% | 4.77x |
| 10 | NIGHT/USD | 44.440 | 0.04783 | -0.08% | 3.62x |
| 11 | INJ/USD | 43.093 | 6.106 | +0.89% | 1.32x |
| 12 | BNB/USD | 41.248 | 560.1 | +0.28% | 2.18x |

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

- Persisted scans: 2795; predictions: 25581; observations: 1695039.
- Matured sampled outcomes across 1/6/24/48h: 71140; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 358 (sampled only; not a success-rate estimate).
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

**Writer:** 47004398822 · **Generation:** 2795 · **Legacy run:** 47004398822
**Main quote time:** 2026-12-03T00:38:59.229926+00:00 · **Legacy report time:** 2026-12-03T00:39:59.058557+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1654.86 | 75.43 | +0.28% | 2.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 70.78 | 73.62 | +0.27% | 4.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 3.1669 | 73.61 | +0.93% | 1.91x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD ⭐ | 182.9018 | 69.20 | +0.83% | 4.77x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XMR/USD ⭐ | 390.54 | 67.42 | +0.32% | 2.59x | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 6 | ZEC/USD ⭐ | 773.26 | 64.82 | +0.13% | 1.77x | STRONG 77/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD ⭐ | 0.92931 | 60.56 | +0.20% | 1.23x | STRONG 75/100 | HIGH 62/100 | Watch |
| 8 | NIGHT/USD | 0.04783 | 59.02 | -0.08% | 3.62x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD | 59127.5 | 58.20 | +0.17% | 0.92x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 10 | BNB/USD | 560.1 | 54.42 | +0.28% | 2.18x | STRONG 82/100 | HIGH 55/100 | Watch |
| 11 | INJ/USD ⭐ | 6.106 | 50.74 | +0.89% | 1.32x | STRONG 80/100 | HIGH 60/100 | Watch |
| 12 | SUI/USD | 0.6609 | 50.31 | +0.58% | 0.55x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1655.61 | 66.89 | +0.28% | 2.67x | 38917 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 70.82 | 63.77 | +0.27% | 4.09x | 33028 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 3.1721 | 61.29 | +0.93% | 1.91x | 17308 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.92953 | 57.48 | +0.20% | 1.23x | 20211 | STRONG 74/100 | HIGH 62/100 | Watch |
| 5 | TAO/USD ⭐ | 182.8988 | 56.43 | +0.83% | 4.77x | 5292 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 6 | XMR/USD ⭐ | 390.91 | 54.69 | +0.32% | 2.59x | 12150 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | XLM/USD | 0.121051 | 54.29 | +0.31% | 2.11x | 8227 | STRONG 82/100 | HIGH 55/100 | Watch |
| 8 | ZEC/USD ⭐ | 774.11 | 53.97 | +0.13% | 1.77x | 21187 | STRONG 72/100 | HIGH 55/100 | Watch |
| 9 | INJ/USD ⭐ | 6.11 | 51.87 | +0.89% | 1.32x | 4044 | STRONG 81/100 | HIGH 60/100 | Watch |
| 10 | PONS/USD | 0.1252 | 50.96 | +0.89% | 1.62x | 2582 | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 11 | XDG/USD | 0.0578425 | 50.68 | +0.31% | 1.67x | 5582 | STRONG 70/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, SOL/USD, NEAR/USD, TAO/USD, XMR/USD, ZEC/USD, XRP/USD, INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
