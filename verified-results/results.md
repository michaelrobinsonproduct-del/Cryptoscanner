# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T05:21:03.644016+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48935126096
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 409e1b5bb05827755a68db77cc961875f82e7d03 (atomic ledger/results publication)
**Ledger generation:** 3869 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ARB/USD | 0.1038 | 96.236 | 74.407 | +6.57% | +1.37% | 4.73x | 19.3 | 2026-12-12T05:20:55.039971+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 737.67 | 88.189 | 74.089 | +2.89% | -0.18% | 4.81x | 2.3 | 2026-12-12T05:20:55.039971+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SYRUP/USD | 0.07183 | 86.928 | 65.923 | +7.02% | +1.20% | 5.52x | 20.9 | 2026-12-12T05:20:55.039971+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1015 | 79.911 | 79.293 | +5.40% | -0.39% | 1.26x | 9.8 | 2026-12-12T05:20:55.039971+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0478402 | 70.586 | 56.353 | +1.18% | -0.15% | 9.04x | 0.4 | 2026-12-12T05:20:55.039971+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1324 | 67.478 | 72.615 | +10.79% | -0.60% | 0.79x | 7.5 | 2026-12-12T05:20:55.039971+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | LINK/USD | 7.25365 | 61.514 | 57.429 | +0.36% | -0.27% | 1.55x | 0.1 | 2026-12-12T05:20:55.039971+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | AVAX/USD | 5.899 | 60.839 | 63.330 | +3.86% | -0.64% | 1.07x | 5.1 | 2026-12-12T05:20:55.039971+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TRX/USD | 0.268783 | 60.038 | 44.976 | +0.42% | +0.01% | 11.47x | 1.2 | 2026-12-12T05:20:55.039971+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SOL/USD | 57.93 | 59.863 | 61.957 | +1.12% | -0.24% | 0.91x | 1.7 | 2026-12-12T05:20:55.039971+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XBT/USD | 47504.5 | 57.240 | 63.518 | +1.22% | -0.20% | 0.47x | 0.0 | 2026-12-12T05:20:55.039971+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ETH/USD | 1457.28 | 55.987 | 59.063 | +0.59% | -0.16% | 0.77x | 0.1 | 2026-12-12T05:20:55.039971+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 79.293 | 0.1015 | -0.39% | 1.26x |
| 2 | ARB/USD | 74.407 | 0.1038 | +1.37% | 4.73x |
| 3 | ZEC/USD | 74.089 | 737.67 | -0.18% | 4.81x |
| 4 | PONS/USD | 72.615 | 0.1324 | -0.60% | 0.79x |
| 5 | SYRUP/USD | 65.923 | 0.07183 | +1.20% | 5.52x |
| 6 | XBT/USD | 63.518 | 47504.5 | -0.20% | 0.47x |
| 7 | AVAX/USD | 63.330 | 5.899 | -0.64% | 1.07x |
| 8 | SOL/USD | 61.957 | 57.93 | -0.24% | 0.91x |
| 9 | ETH/USD | 59.063 | 1457.28 | -0.16% | 0.77x |
| 10 | LINK/USD | 57.429 | 7.25365 | -0.27% | 1.55x |
| 11 | XDG/USD | 56.353 | 0.0478402 | -0.15% | 9.04x |
| 12 | TRX/USD | 44.976 | 0.268783 | +0.01% | 11.47x |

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

- Persisted scans: 3869; predictions: 36665; observations: 2341554.
- Matured sampled outcomes across 1/6/24/48h: 105792; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 773 (sampled only; not a success-rate estimate).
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

**Writer:** 48935126096 · **Generation:** 3869 · **Legacy run:** 48935126096
**Main quote time:** 2026-12-12T05:21:03.644016+00:00 · **Legacy report time:** 2026-12-12T05:21:54.080517+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ARB/USD ⭐ | 0.1038 | 96.24 | +1.37% | 4.73x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD | 737.67 | 88.19 | -0.18% | 4.81x | STRONG 74/100 | HIGH 61/100 | Watch |
| 3 | SYRUP/USD ⭐ | 0.07183 | 86.93 | +1.20% | 5.52x | STRONG 98/100 | VERY_HIGH 79/100 | Watch |
| 4 | ENA/USD | 0.1015 | 79.91 | -0.39% | 1.26x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD | 0.0478402 | 70.59 | -0.15% | 9.04x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | PONS/USD | 0.1324 | 67.48 | -0.60% | 0.79x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 7 | LINK/USD | 7.25365 | 61.51 | -0.27% | 1.55x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | AVAX/USD | 5.899 | 60.84 | -0.64% | 1.07x | WEAK 40/100 | HIGH 68/100 | Watch |
| 9 | TRX/USD | 0.268783 | 60.04 | +0.01% | 11.47x | STRONG 75/100 | HIGH 55/100 | Watch |
| 10 | SOL/USD | 57.93 | 59.86 | -0.24% | 0.91x | WEAK 35/100 | HIGH 68/100 | Watch |
| 11 | XBT/USD | 47504.5 | 57.24 | -0.20% | 0.47x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ETH/USD | 1457.28 | 55.99 | -0.16% | 0.77x | WEAK 33/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ARB/USD ⭐ | 0.104 | 83.98 | +1.37% | 4.73x | 2213 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SYRUP/USD ⭐ | 0.07187 | 80.35 | +1.20% | 5.52x | 2390 | STRONG 95/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ARB/USD, SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
