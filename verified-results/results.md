# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T08:53:13.186707+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47783957202
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d1a9b94fdbfb39a75c0a5bd1d22977f01f9d7da5 (atomic ledger/results publication)
**Ledger generation:** 3367 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.786e-06 | 104.069 | 92.068 | +7.89% | +0.70% | 1.85x | 15.9 | 2026-12-07T08:53:07.848926+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1502.72 | 102.771 | 90.037 | +5.03% | -0.45% | 3.92x | 0.4 | 2026-12-07T08:53:07.848926+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.80721 | 100.849 | 89.466 | +4.94% | +0.40% | 1.94x | 0.2 | 2026-12-07T08:53:07.848926+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 48332.7 | 88.810 | 83.718 | +4.20% | -0.39% | 1.70x | 1.3 | 2026-12-07T08:53:07.848926+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0506294 | 81.887 | 76.503 | +3.33% | +0.18% | 1.45x | 3.6 | 2026-12-07T08:53:07.848926+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 62.69 | 79.273 | 71.831 | +2.52% | -0.13% | 1.81x | 1.6 | 2026-12-07T08:53:07.848926+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04667 | 79.238 | 63.594 | +2.84% | +0.13% | 2.74x | 2.1 | 2026-12-07T08:53:07.848926+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6021 | 77.660 | 71.834 | +2.64% | +0.08% | 1.54x | 3.3 | 2026-12-07T08:53:07.848926+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XMR/USD | 310.06 | 76.630 | 77.768 | +3.97% | +0.53% | 0.62x | 10.0 | 2026-12-07T08:53:07.848926+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TAO/USD | 160.2845 | 69.777 | 73.713 | +3.30% | -0.26% | 0.74x | 8.7 | 2026-12-07T08:53:07.848926+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | VVV/USD | 24.558 | 67.119 | 77.283 | +4.65% | -0.45% | 0.21x | 8.6 | 2026-12-07T08:53:07.848926+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | LINK/USD | 7.74197 | 65.151 | 69.139 | +2.61% | +0.32% | 0.44x | 8.3 | 2026-12-07T08:53:07.848926+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 92.068 | 3.786e-06 | +0.70% | 1.85x |
| 2 | ETH/USD | 90.037 | 1502.72 | -0.45% | 3.92x |
| 3 | XRP/USD | 89.466 | 0.80721 | +0.40% | 1.94x |
| 4 | XBT/USD | 83.718 | 48332.7 | -0.39% | 1.70x |
| 5 | XMR/USD | 77.768 | 310.06 | +0.53% | 0.62x |
| 6 | VVV/USD | 77.283 | 24.558 | -0.45% | 0.21x |
| 7 | XDG/USD | 76.503 | 0.0506294 | +0.18% | 1.45x |
| 8 | TAO/USD | 73.713 | 160.2845 | -0.26% | 0.74x |
| 9 | SUI/USD | 71.834 | 0.6021 | +0.08% | 1.54x |
| 10 | SOL/USD | 71.831 | 62.69 | -0.13% | 1.81x |
| 11 | LINK/USD | 69.139 | 7.74197 | +0.32% | 0.44x |
| 12 | NIGHT/USD | 63.594 | 0.04667 | +0.13% | 2.74x |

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

- Persisted scans: 3367; predictions: 31328; observations: 2042200.
- Matured sampled outcomes across 1/6/24/48h: 88745; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47783957202 · **Generation:** 3367 · **Legacy run:** 47783957202
**Main quote time:** 2026-12-07T08:53:13.186707+00:00 · **Legacy report time:** 2026-12-07T08:53:53.726846+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.786e-06 | 104.07 | +0.70% | 1.85x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD | 1502.72 | 102.77 | -0.45% | 3.92x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD ⭐ | 0.80721 | 100.85 | +0.40% | 1.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD | 48332.7 | 88.81 | -0.39% | 1.70x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0506294 | 81.89 | +0.18% | 1.45x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 62.69 | 79.27 | -0.13% | 1.81x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.04667 | 79.24 | +0.13% | 2.74x | STRONG 95/100 | HIGH 55/100 | Watch |
| 8 | SUI/USD ⭐ | 0.6021 | 77.66 | +0.08% | 1.54x | STRONG 84/100 | HIGH 55/100 | Watch |
| 9 | XMR/USD | 310.06 | 76.63 | +0.53% | 0.62x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 10 | TAO/USD | 160.2845 | 69.78 | -0.26% | 0.74x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 11 | VVV/USD | 24.558 | 67.12 | -0.45% | 0.21x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | LINK/USD | 7.74197 | 65.15 | +0.32% | 0.44x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.80874 | 100.00 | +0.40% | 1.94x | 47056 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.794e-06 | 94.94 | +0.70% | 1.85x | 11194 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0506419 | 93.58 | +0.18% | 1.45x | 15417 | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.04667 | 83.01 | +0.13% | 2.74x | 19873 | STRONG 97/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.6016 | 78.45 | +0.08% | 1.54x | 11679 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEPE/USD, XRP/USD, XDG/USD, NIGHT/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
