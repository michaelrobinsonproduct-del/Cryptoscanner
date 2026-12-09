# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T11:21:17.131328+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48289369758
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 37ef0cada8d2ff6fc13b37a5e0365c91aec065c7 (atomic ledger/results publication)
**Ledger generation:** 3537 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.45 | 91.409 | 78.507 | +3.59% | +0.00% | 2.29x | 3.3 | 2026-12-09T11:21:08.855886+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.329 | 90.153 | 75.153 | +9.16% | +0.00% | 5.69x | 9.1 | 2026-12-09T11:21:08.855886+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.08702 | 82.020 | 68.187 | +9.85% | +0.21% | 2.28x | 26.5 | 2026-12-09T11:21:08.855886+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | XBT/USD | 48471.9 | 62.130 | 70.817 | +2.49% | -0.18% | 0.22x | 3.2 | 2026-12-09T11:21:08.855886+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | LTC/USD | 35.37 | 59.135 | 62.202 | +1.23% | -0.20% | 0.79x | 2.8 | 2026-12-09T11:21:08.855886+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 60.49 | 57.074 | 63.674 | +1.36% | -0.10% | 0.39x | 1.7 | 2026-12-09T11:21:08.855886+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XMR/USD | 352.26 | 54.330 | 63.189 | +1.57% | -0.84% | 0.53x | 5.1 | 2026-12-09T11:21:08.855886+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | LINK/USD | 7.29206 | 54.191 | 55.084 | +0.36% | -0.12% | 0.97x | 4.9 | 2026-12-09T11:21:08.855886+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1441.94 | 50.599 | 61.611 | +0.95% | -0.40% | 0.10x | 0.1 | 2026-12-09T11:21:08.855886+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XRP/USD | 0.79594 | 49.747 | 60.654 | +0.94% | -0.44% | 0.13x | 1.9 | 2026-12-09T11:21:08.855886+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0487281 | 43.465 | 49.597 | +0.42% | -0.23% | 0.50x | 4.4 | 2026-12-09T11:21:08.855886+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.128318 | 42.893 | 54.078 | +0.62% | -0.45% | 0.11x | 4.9 | 2026-12-09T11:21:08.855886+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 78.507 | 61.45 | +0.00% | 2.29x |
| 2 | ANTS/USD | 75.153 | 0.329 | +0.00% | 5.69x |
| 3 | XBT/USD | 70.817 | 48471.9 | -0.18% | 0.22x |
| 4 | USELESS/USD | 68.187 | 0.08702 | +0.21% | 2.28x |
| 5 | SOL/USD | 63.674 | 60.49 | -0.10% | 0.39x |
| 6 | XMR/USD | 63.189 | 352.26 | -0.84% | 0.53x |
| 7 | LTC/USD | 62.202 | 35.37 | -0.20% | 0.79x |
| 8 | ETH/USD | 61.611 | 1441.94 | -0.40% | 0.10x |
| 9 | XRP/USD | 60.654 | 0.79594 | -0.44% | 0.13x |
| 10 | LINK/USD | 55.084 | 7.29206 | -0.12% | 0.97x |
| 11 | ADA/USD | 54.078 | 0.128318 | -0.45% | 0.11x |
| 12 | XDG/USD | 49.597 | 0.0487281 | -0.23% | 0.50x |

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

- Persisted scans: 3537; predictions: 33172; observations: 2143731.
- Matured sampled outcomes across 1/6/24/48h: 93428; gap abstentions: 35905. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48289369758 · **Generation:** 3537 · **Legacy run:** 48289369758
**Main quote time:** 2026-12-09T11:21:17.131328+00:00 · **Legacy report time:** 2026-12-09T11:21:53.398716+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.45 | 91.41 | +0.00% | 2.29x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | ANTS/USD | 0.329 | 90.15 | +0.00% | 5.69x | STRONG 90/100 | HIGH 60/100 | Watch |
| 3 | USELESS/USD ⭐ | 0.08702 | 82.02 | +0.21% | 2.28x | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 4 | XBT/USD | 48471.9 | 62.13 | -0.18% | 0.22x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 5 | LTC/USD | 35.37 | 59.13 | -0.20% | 0.79x | WEAK 35/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 60.49 | 57.07 | -0.10% | 0.39x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XMR/USD | 352.26 | 54.33 | -0.84% | 0.53x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | LINK/USD | 7.29206 | 54.19 | -0.12% | 0.97x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 9 | ETH/USD | 1441.94 | 50.60 | -0.40% | 0.10x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XRP/USD | 0.79594 | 49.75 | -0.44% | 0.13x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XDG/USD | 0.0487281 | 43.47 | -0.23% | 0.50x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ADA/USD | 0.128318 | 42.89 | -0.45% | 0.11x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.08669 | 79.00 | +0.21% | 2.28x | 2568 | STRONG 94/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
