# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T15:13:25.277485+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49317970549
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bcd0273cb9443611d57b985d5060f404bafae0a0 (atomic ledger/results publication)
**Ledger generation:** 4124 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 158.9358 | 105.984 | 95.535 | +7.19% | +0.62% | 1.73x | 8.9 | 2026-12-14T15:13:15.970754+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00738 | 86.745 | 78.070 | +9.17% | +0.55% | 1.59x | 13.6 | 2026-12-14T15:13:15.970754+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 62.76 | 78.365 | 68.329 | +2.13% | +1.03% | 1.49x | 3.2 | 2026-12-14T15:13:15.970754+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | MOG/USD | 6.166e-08 | 75.209 | 59.049 | +11.66% | +2.98% | 1.12x | 37.3 | 2026-12-14T15:13:15.970754+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | SOL/USD | 57.59 | 73.863 | 56.082 | +0.28% | +0.56% | 2.62x | 1.7 | 2026-12-14T15:13:15.970754+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | MORPHO/USD | 1.37107 | 63.940 | 57.890 | +4.62% | +0.96% | 1.12x | 11.1 | 2026-12-14T15:13:15.970754+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | TIA/USD | 0.2422 | 61.954 | 50.793 | +2.93% | +0.12% | 2.05x | 4.1 | 2026-12-14T15:13:15.970754+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5794 | 59.331 | 42.774 | +0.38% | +0.31% | 2.63x | 1.7 | 2026-12-14T15:13:15.970754+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TRUMP/USD | 0.7923 | 59.194 | 68.475 | +8.13% | -2.31% | 1.23x | 21.5 | 2026-12-14T15:13:15.970754+00:00 | Not calibrated | WEAK 30/100 | EXTREME 89/100 | Do nothing | WATCH |
| 10 | WLFI/USD | 0.00684 | 58.448 | 61.528 | +7.55% | +0.59% | 0.40x | 29.3 | 2026-12-14T15:13:15.970754+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | OP/USD | 0.06301 | 56.338 | 45.366 | +2.44% | +0.05% | 2.07x | 4.8 | 2026-12-14T15:13:15.970754+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XDC/USD | 0.02481 | 47.243 | 53.750 | +3.68% | -0.28% | 0.49x | 8.1 | 2026-12-14T15:13:15.970754+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 95.535 | 158.9358 | +0.62% | 1.73x |
| 2 | MON/USD | 78.070 | 0.00738 | +0.55% | 1.59x |
| 3 | TRUMP/USD | 68.475 | 0.7923 | -2.31% | 1.23x |
| 4 | HYPE/USD | 68.329 | 62.76 | +1.03% | 1.49x |
| 5 | WLFI/USD | 61.528 | 0.00684 | +0.59% | 0.40x |
| 6 | MOG/USD | 59.049 | 6.166e-08 | +2.98% | 1.12x |
| 7 | MORPHO/USD | 57.890 | 1.37107 | +0.96% | 1.12x |
| 8 | SOL/USD | 56.082 | 57.59 | +0.56% | 2.62x |
| 9 | XDC/USD | 53.750 | 0.02481 | -0.28% | 0.49x |
| 10 | TIA/USD | 50.793 | 0.2422 | +0.12% | 2.05x |
| 11 | OP/USD | 45.366 | 0.06301 | +0.05% | 2.07x |
| 12 | SUI/USD | 42.774 | 0.5794 | +0.31% | 2.63x |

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

- Persisted scans: 4124; predictions: 39660; observations: 2495003.
- Matured sampled outcomes across 1/6/24/48h: 117702; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49317970549 · **Generation:** 4124 · **Legacy run:** 49317970549
**Main quote time:** 2026-12-14T15:13:25.277485+00:00 · **Legacy report time:** 2026-12-14T15:14:08.783359+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 158.9358 | 105.98 | +0.62% | 1.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00738 | 86.75 | +0.55% | 1.59x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 62.76 | 78.37 | +1.03% | 1.49x | STRONG 94/100 | HIGH 55/100 | Watch |
| 4 | MOG/USD ⭐ | 6.166e-08 | 75.21 | +2.98% | 1.12x | MODERATE 68/100 | VERY_HIGH 79/100 | Watch |
| 5 | SOL/USD | 57.59 | 73.86 | +0.56% | 2.62x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 6 | MORPHO/USD ⭐ | 1.37107 | 63.94 | +0.96% | 1.12x | STRONG 72/100 | VERY_HIGH 80/100 | Watch |
| 7 | TIA/USD ⭐ | 0.2422 | 61.95 | +0.12% | 2.05x | STRONG 86/100 | HIGH 60/100 | Watch |
| 8 | SUI/USD | 0.5794 | 59.33 | +0.31% | 2.63x | STRONG 85/100 | HIGH 55/100 | Watch |
| 9 | TRUMP/USD | 0.7923 | 59.19 | -2.31% | 1.23x | WEAK 30/100 | EXTREME 89/100 | Do nothing |
| 10 | WLFI/USD | 0.00684 | 58.45 | +0.59% | 0.40x | MODERATE 49/100 | EXTREME 94/100 | Do nothing |
| 11 | OP/USD | 0.06301 | 56.34 | +0.05% | 2.07x | STRONG 73/100 | HIGH 67/100 | Watch |
| 12 | XDC/USD | 0.02481 | 47.24 | -0.28% | 0.49x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 158.8624 | 89.80 | +0.62% | 1.73x | 7850 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00739 | 79.94 | +0.55% | 1.59x | 5656 | STRONG 85/100 | HIGH 67/100 | Consider small entry |
| 3 | MOG/USD ⭐ | 6.166e-08 | 78.86 | +2.98% | 1.12x | 2490 | MODERATE 69/100 | EXTREME 89/100 | Do nothing |
| 4 | HYPE/USD ⭐ | 62.71 | 75.27 | +1.03% | 1.49x | 11770 | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | CC/USD | 0.07173 | 67.42 | +0.17% | 2.46x | 3251 | STRONG 79/100 | HIGH 60/100 | Watch |
| 6 | MORPHO/USD ⭐ | 1.37107 | 66.56 | +0.96% | 1.12x | 1741 | STRONG 78/100 | VERY_HIGH 74/100 | Watch |
| 7 | TIA/USD ⭐ | 0.2422 | 65.61 | +0.12% | 2.05x | 2123 | STRONG 88/100 | HIGH 60/100 | Watch |

**Same-run overlap:** TAO/USD, MON/USD, HYPE/USD, MOG/USD, MORPHO/USD, TIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
