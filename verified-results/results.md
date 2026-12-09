# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T15:49:25.492323+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48340148271
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4643817c07ff62db8ef1f822ed9407491c86c689 (atomic ledger/results publication)
**Ledger generation:** 3560 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1526.45 | 97.129 | 99.967 | +6.87% | +0.52% | 0.46x | 0.1 | 2026-12-09T15:49:19.326990+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XBT/USD | 50573.5 | 93.892 | 99.990 | +6.93% | -0.04% | 0.41x | 0.0 | 2026-12-09T15:49:19.326990+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | LINK/USD | 7.61033 | 92.973 | 85.376 | +4.74% | +0.48% | 1.52x | 5.6 | 2026-12-09T15:49:19.326990+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 63.86 | 89.989 | 98.434 | +7.65% | -0.12% | 0.22x | 3.1 | 2026-12-09T15:49:19.326990+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SOL/USD | 62.66 | 85.210 | 89.155 | +4.99% | +0.26% | 0.48x | 1.6 | 2026-12-09T15:49:19.326990+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XRP/USD | 0.82635 | 81.770 | 88.230 | +4.80% | -0.07% | 0.39x | 0.7 | 2026-12-09T15:49:19.326990+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | CC/USD | 0.07219 | 79.785 | 77.346 | +6.40% | -0.56% | 1.53x | 5.5 | 2026-12-09T15:49:19.326990+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 8 | LTC/USD | 36.45 | 77.333 | 82.508 | +4.32% | +0.22% | 0.37x | 5.5 | 2026-12-09T15:49:19.326990+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XMR/USD | 360.67 | 75.417 | 74.194 | +3.99% | -0.06% | 1.15x | 17.5 | 2026-12-09T15:49:19.326990+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | AAVE/USD | 93.12 | 72.641 | 79.020 | +5.21% | -0.15% | 0.44x | 5.4 | 2026-12-09T15:49:19.326990+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0502373 | 70.051 | 79.112 | +3.53% | -0.09% | 0.14x | 1.2 | 2026-12-09T15:49:19.326990+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ADA/USD | 0.131843 | 68.275 | 76.407 | +3.39% | +0.12% | 0.13x | 4.6 | 2026-12-09T15:49:19.326990+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50573.5 | -0.04% | 0.41x |
| 2 | ETH/USD | 99.967 | 1526.45 | +0.52% | 0.46x |
| 3 | HYPE/USD | 98.434 | 63.86 | -0.12% | 0.22x |
| 4 | SOL/USD | 89.155 | 62.66 | +0.26% | 0.48x |
| 5 | XRP/USD | 88.230 | 0.82635 | -0.07% | 0.39x |
| 6 | LINK/USD | 85.376 | 7.61033 | +0.48% | 1.52x |
| 7 | LTC/USD | 82.508 | 36.45 | +0.22% | 0.37x |
| 8 | XDG/USD | 79.112 | 0.0502373 | -0.09% | 0.14x |
| 9 | AAVE/USD | 79.020 | 93.12 | -0.15% | 0.44x |
| 10 | CC/USD | 77.346 | 0.07219 | -0.56% | 1.53x |
| 11 | ADA/USD | 76.407 | 0.131843 | +0.12% | 0.13x |
| 12 | XMR/USD | 74.194 | 360.67 | -0.06% | 1.15x |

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

- Persisted scans: 3560; predictions: 33448; observations: 2157455.
- Matured sampled outcomes across 1/6/24/48h: 93955; gap abstentions: 36241. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48340148271 · **Generation:** 3560 · **Legacy run:** 48340148271
**Main quote time:** 2026-12-09T15:49:25.492323+00:00 · **Legacy report time:** 2026-12-09T15:50:01.189437+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1526.45 | 97.13 | +0.52% | 0.46x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 2 | XBT/USD | 50573.5 | 93.89 | -0.04% | 0.41x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 3 | LINK/USD ⭐ | 7.61033 | 92.97 | +0.48% | 1.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD | 63.86 | 89.99 | -0.12% | 0.22x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | SOL/USD | 62.66 | 85.21 | +0.26% | 0.48x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 6 | XRP/USD | 0.82635 | 81.77 | -0.07% | 0.39x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 7 | CC/USD | 0.07219 | 79.79 | -0.56% | 1.53x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 8 | LTC/USD | 36.45 | 77.33 | +0.22% | 0.37x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 9 | XMR/USD | 360.67 | 75.42 | -0.06% | 1.15x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 10 | AAVE/USD | 93.12 | 72.64 | -0.15% | 0.44x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 11 | XDG/USD | 0.0502373 | 70.05 | -0.09% | 0.14x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | ADA/USD | 0.131843 | 68.27 | +0.12% | 0.13x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.61498 | 91.62 | +0.48% | 1.52x | 7420 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD | 0.7671 | 82.60 | +1.02% | 1.13x | 40296 | MODERATE 61/100 | VERY_HIGH 84/100 | Watch |

**Same-run overlap:** LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
