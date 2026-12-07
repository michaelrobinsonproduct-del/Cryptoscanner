# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T00:12:58.312974+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47720511193
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f3b3eede8256f7cbbf00b1b8bc508154aa9aa348 (atomic ledger/results publication)
**Ledger generation:** 3315 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.555e-06 | 84.354 | 62.770 | +1.31% | +1.32% | 9.18x | 2.8 | 2026-12-07T00:12:49.475281+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 34.97 | 77.761 | 57.992 | +0.84% | +0.95% | 6.24x | 5.7 | 2026-12-07T00:12:49.475281+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XLM/USD | 0.120311 | 72.895 | 56.526 | +0.54% | +0.38% | 2.45x | 4.6 | 2026-12-07T00:12:49.475281+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 2.896 | 71.985 | 57.211 | +0.56% | -0.04% | 4.51x | 3.5 | 2026-12-07T00:12:49.475281+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HBAR/USD | 0.0502 | 66.223 | 57.496 | +0.64% | +0.56% | 1.59x | 4.0 | 2026-12-07T00:12:49.475281+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.049299 | 66.146 | 59.113 | +0.62% | +0.39% | 1.51x | 0.4 | 2026-12-07T00:12:49.475281+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04571 | 64.767 | 47.895 | +0.73% | +0.37% | 3.43x | 2.2 | 2026-12-07T00:12:49.475281+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XBT/USD | 46539.8 | 58.094 | 57.313 | +0.33% | +0.36% | 0.90x | 0.0 | 2026-12-07T00:12:49.475281+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.676 | 57.560 | 42.472 | +0.32% | +0.02% | 3.74x | 5.3 | 2026-12-07T00:12:49.475281+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LINK/USD | 7.56483 | 57.556 | 53.906 | +0.26% | -0.02% | 1.38x | 5.9 | 2026-12-07T00:12:49.475281+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 11 | UNI/USD | 4.0197 | 55.864 | 49.621 | +0.38% | +0.16% | 1.54x | 3.7 | 2026-12-07T00:12:49.475281+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XRP/USD | 0.77351 | 55.058 | 58.017 | +0.56% | +0.38% | 0.51x | 1.8 | 2026-12-07T00:12:49.475281+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 62.770 | 3.555e-06 | +1.32% | 9.18x |
| 2 | XDG/USD | 59.113 | 0.049299 | +0.39% | 1.51x |
| 3 | XRP/USD | 58.017 | 0.77351 | +0.38% | 0.51x |
| 4 | LTC/USD | 57.992 | 34.97 | +0.95% | 6.24x |
| 5 | HBAR/USD | 57.496 | 0.0502 | +0.56% | 1.59x |
| 6 | XBT/USD | 57.313 | 46539.8 | +0.36% | 0.90x |
| 7 | NEAR/USD | 57.211 | 2.896 | -0.04% | 4.51x |
| 8 | XLM/USD | 56.526 | 0.120311 | +0.38% | 2.45x |
| 9 | LINK/USD | 53.906 | 7.56483 | -0.02% | 1.38x |
| 10 | UNI/USD | 49.621 | 4.0197 | +0.16% | 1.54x |
| 11 | NIGHT/USD | 47.895 | 0.04571 | +0.37% | 3.43x |
| 12 | AVAX/USD | 42.472 | 5.676 | +0.02% | 3.74x |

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

- Persisted scans: 3315; predictions: 30736; observations: 2010584.
- Matured sampled outcomes across 1/6/24/48h: 86603; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 591 (sampled only; not a success-rate estimate).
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

**Writer:** 47720511193 · **Generation:** 3315 · **Legacy run:** 47720511193
**Main quote time:** 2026-12-07T00:12:58.312974+00:00 · **Legacy report time:** 2026-12-07T00:13:36.171608+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.555e-06 | 84.35 | +1.32% | 9.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 34.97 | 77.76 | +0.95% | 6.24x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.120311 | 72.90 | +0.38% | 2.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD | 2.896 | 71.99 | -0.04% | 4.51x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | HBAR/USD ⭐ | 0.0502 | 66.22 | +0.56% | 1.59x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 6 | XDG/USD ⭐ | 0.049299 | 66.15 | +0.39% | 1.51x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 7 | NIGHT/USD | 0.04571 | 64.77 | +0.37% | 3.43x | STRONG 87/100 | HIGH 55/100 | Watch |
| 8 | XBT/USD | 46539.8 | 58.09 | +0.36% | 0.90x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 9 | AVAX/USD | 5.676 | 57.56 | +0.02% | 3.74x | STRONG 74/100 | HIGH 55/100 | Watch |
| 10 | LINK/USD | 7.56483 | 57.56 | -0.02% | 1.38x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 11 | UNI/USD | 4.0197 | 55.86 | +0.16% | 1.54x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 12 | XRP/USD | 0.77351 | 55.06 | +0.38% | 0.51x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.557e-06 | 69.09 | +1.32% | 9.18x | 10838 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD ⭐ | 34.95 | 60.75 | +0.95% | 6.24x | 19906 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.049299 | 59.87 | +0.39% | 1.51x | 16514 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD | 155.8671 | 54.80 | +0.20% | 2.97x | 10961 | STRONG 72/100 | HIGH 55/100 | Watch |
| 5 | HBAR/USD ⭐ | 0.05012 | 53.85 | +0.56% | 1.59x | 20001 | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 6 | XLM/USD ⭐ | 0.120311 | 52.48 | +0.38% | 2.45x | 13548 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD | 1432.44 | 52.34 | +0.05% | 1.69x | 60049 | MODERATE 61/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEPE/USD, LTC/USD, XLM/USD, HBAR/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
