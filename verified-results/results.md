# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T14:43:50.493192+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48326532498
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b8fad7a685f6ce6a904d1a6dab3a60bb9f4a0ecb (atomic ledger/results publication)
**Ledger generation:** 3555 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1506.06 | 114.575 | 93.035 | +5.44% | +1.31% | 3.07x | 0.1 | 2026-12-09T14:43:41.077245+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 50170 | 114.515 | 94.471 | +6.08% | +1.01% | 3.05x | 6.2 | 2026-12-09T14:43:41.077245+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 64 | 99.692 | 97.655 | +7.89% | +0.19% | 1.11x | 4.7 | 2026-12-09T14:43:41.077245+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ADA/USD | 0.13182 | 95.071 | 74.952 | +3.37% | +1.02% | 2.52x | 7.3 | 2026-12-09T14:43:41.077245+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 62.6 | 92.217 | 87.652 | +4.89% | +0.57% | 1.17x | 3.2 | 2026-12-09T14:43:41.077245+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 6 | LTC/USD | 36.4 | 88.792 | 81.500 | +4.18% | +1.09% | 1.19x | 5.5 | 2026-12-09T14:43:41.077245+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 7 | CC/USD | 0.07261 | 88.591 | 76.072 | +7.02% | +1.30% | 1.60x | 8.3 | 2026-12-09T14:43:41.077245+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Consider small entry | WATCH |
| 8 | SUI/USD | 0.6069 | 86.784 | 68.030 | +2.76% | +0.75% | 4.40x | 3.3 | 2026-12-09T14:43:41.077245+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | XRP/USD | 0.81903 | 85.892 | 81.056 | +3.87% | +0.93% | 1.02x | 2.1 | 2026-12-09T14:43:41.077245+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LINK/USD | 7.55145 | 85.130 | 78.080 | +3.93% | +0.95% | 1.23x | 8.8 | 2026-12-09T14:43:41.077245+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ONDO/USD | 0.238 | 79.243 | 72.852 | +5.82% | +0.57% | 1.35x | 8.4 | 2026-12-09T14:43:41.077245+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0502074 | 78.412 | 77.673 | +3.47% | +1.01% | 0.57x | 3.2 | 2026-12-09T14:43:41.077245+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 97.655 | 64 | +0.19% | 1.11x |
| 2 | XBT/USD | 94.471 | 50170 | +1.01% | 3.05x |
| 3 | ETH/USD | 93.035 | 1506.06 | +1.31% | 3.07x |
| 4 | SOL/USD | 87.652 | 62.6 | +0.57% | 1.17x |
| 5 | LTC/USD | 81.500 | 36.4 | +1.09% | 1.19x |
| 6 | XRP/USD | 81.056 | 0.81903 | +0.93% | 1.02x |
| 7 | LINK/USD | 78.080 | 7.55145 | +0.95% | 1.23x |
| 8 | XDG/USD | 77.673 | 0.0502074 | +1.01% | 0.57x |
| 9 | CC/USD | 76.072 | 0.07261 | +1.30% | 1.60x |
| 10 | ADA/USD | 74.952 | 0.13182 | +1.02% | 2.52x |
| 11 | ONDO/USD | 72.852 | 0.238 | +0.57% | 1.35x |
| 12 | SUI/USD | 68.030 | 0.6069 | +0.75% | 4.40x |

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

- Persisted scans: 3555; predictions: 33388; observations: 2154471.
- Matured sampled outcomes across 1/6/24/48h: 93811; gap abstentions: 36157. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 48326532498 · **Generation:** 3555 · **Legacy run:** 48326532498
**Main quote time:** 2026-12-09T14:43:50.493192+00:00 · **Legacy report time:** 2026-12-09T14:44:17.498843+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1506.06 | 114.57 | +1.31% | 3.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 50170 | 114.51 | +1.01% | 3.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 64 | 99.69 | +0.19% | 1.11x | STRONG 85/100 | HIGH 62/100 | Watch |
| 4 | ADA/USD ⭐ | 0.13182 | 95.07 | +1.02% | 2.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 62.6 | 92.22 | +0.57% | 1.17x | STRONG 91/100 | HIGH 62/100 | Watch |
| 6 | LTC/USD ⭐ | 36.4 | 88.79 | +1.09% | 1.19x | STRONG 89/100 | HIGH 62/100 | Watch |
| 7 | CC/USD | 0.07261 | 88.59 | +1.30% | 1.60x | STRONG 89/100 | HIGH 60/100 | Consider small entry |
| 8 | SUI/USD ⭐ | 0.6069 | 86.78 | +0.75% | 4.40x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | XRP/USD ⭐ | 0.81903 | 85.89 | +0.93% | 1.02x | STRONG 88/100 | HIGH 62/100 | Watch |
| 10 | LINK/USD ⭐ | 7.55145 | 85.13 | +0.95% | 1.23x | STRONG 88/100 | HIGH 62/100 | Watch |
| 11 | ONDO/USD | 0.238 | 79.24 | +0.57% | 1.35x | STRONG 85/100 | HIGH 60/100 | Watch |
| 12 | XDG/USD | 0.0502074 | 78.41 | +1.01% | 0.57x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1507.51 | 100.00 | +1.31% | 3.07x | 49243 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 62.6 | 99.20 | +0.57% | 1.17x | 45313 | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD ⭐ | 50152 | 98.62 | +1.01% | 3.05x | 149980 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD ⭐ | 7.55614 | 95.09 | +0.95% | 1.23x | 7111 | STRONG 93/100 | HIGH 62/100 | Watch |
| 5 | LTC/USD ⭐ | 36.41 | 93.01 | +1.09% | 1.19x | 13838 | STRONG 92/100 | HIGH 62/100 | Watch |
| 6 | HYPE/USD ⭐ | 63.9 | 91.61 | +0.19% | 1.11x | 15625 | STRONG 81/100 | HIGH 62/100 | Watch |
| 7 | XRP/USD ⭐ | 0.81862 | 91.40 | +0.93% | 1.02x | 29053 | STRONG 91/100 | HIGH 62/100 | Watch |
| 8 | TRUST/USD | 0.08053 | 87.38 | +0.50% | 2.30x | 17738 | STRONG 84/100 | VERY_HIGH 77/100 | Watch |
| 9 | ADA/USD ⭐ | 0.131892 | 87.26 | +1.02% | 2.52x | 7956 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 10 | SUI/USD ⭐ | 0.6068 | 85.83 | +0.75% | 4.40x | 4941 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | BNB/USD | 461.73 | 83.51 | +0.57% | 2.71x | 3736 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 12 | TON/USD | 0.79 | 83.30 | +0.90% | 2.59x | 2604 | STRONG 87/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** ETH/USD, XBT/USD, HYPE/USD, ADA/USD, SOL/USD, LTC/USD, SUI/USD, XRP/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
