# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T19:19:14.388738+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48383521685
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** af622ecec8286e857f289eea64b2552be75c7e34 (atomic ledger/results publication)
**Ledger generation:** 3579 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.2 | 92.593 | 87.377 | +4.86% | -1.96% | 3.38x | 3.2 | 2026-12-09T19:19:05.088053+00:00 | Not calibrated | STRONG 76/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | XBT/USD | 49658.4 | 90.560 | 87.914 | +5.00% | -2.47% | 7.25x | 4.2 | 2026-12-09T19:19:05.088053+00:00 | Not calibrated | STRONG 75/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | ETH/USD | 1479.42 | 82.897 | 78.424 | +3.57% | -2.11% | 5.40x | 3.2 | 2026-12-09T19:19:05.088053+00:00 | Not calibrated | STRONG 71/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | TRUST/USD | 0.07801 | 82.680 | 78.821 | +10.89% | +0.64% | 1.07x | 24.3 | 2026-12-09T19:19:05.088053+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | SOL/USD | 61.12 | 74.927 | 70.253 | +2.41% | -2.07% | 6.47x | 3.3 | 2026-12-09T19:19:05.088053+00:00 | Not calibrated | MODERATE 67/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | ADA/USD | 0.129075 | 67.917 | 61.044 | +1.22% | -1.63% | 3.27x | 5.0 | 2026-12-09T19:19:05.088053+00:00 | Not calibrated | MODERATE 64/100 | HIGH 65/100 | Do nothing | WATCH |
| 7 | XRP/USD | 0.79918 | 67.536 | 62.908 | +1.35% | -2.07% | 9.49x | 3.1 | 2026-12-09T19:19:05.088053+00:00 | Not calibrated | MODERATE 64/100 | HIGH 65/100 | Do nothing | WATCH |
| 8 | VVV/USD | 23.742 | 64.894 | 63.210 | +3.24% | -1.98% | 2.16x | 9.3 | 2026-12-09T19:19:05.088053+00:00 | Not calibrated | MODERATE 62/100 | HIGH 65/100 | Do nothing | WATCH |
| 9 | AERO/USD | 0.3261 | 61.601 | 59.456 | +4.55% | -2.57% | 6.46x | 12.3 | 2026-12-09T19:19:05.088053+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PEARL/USD | 1.3795 | 56.839 | 41.912 | +1.49% | -0.01% | 11.85x | 0.7 | 2026-12-09T19:19:05.088053+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 11 | TRX/USD | 0.270527 | 54.921 | 41.314 | +0.54% | -0.28% | 3.17x | 1.3 | 2026-12-09T19:19:05.088053+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5282 | 53.961 | 45.955 | +0.65% | -1.40% | 4.27x | 1.9 | 2026-12-09T19:19:05.088053+00:00 | Not calibrated | MODERATE 57/100 | HIGH 65/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 87.914 | 49658.4 | -2.47% | 7.25x |
| 2 | HYPE/USD | 87.377 | 62.2 | -1.96% | 3.38x |
| 3 | TRUST/USD | 78.821 | 0.07801 | +0.64% | 1.07x |
| 4 | ETH/USD | 78.424 | 1479.42 | -2.11% | 5.40x |
| 5 | SOL/USD | 70.253 | 61.12 | -2.07% | 6.47x |
| 6 | VVV/USD | 63.210 | 23.742 | -1.98% | 2.16x |
| 7 | XRP/USD | 62.908 | 0.79918 | -2.07% | 9.49x |
| 8 | ADA/USD | 61.044 | 0.129075 | -1.63% | 3.27x |
| 9 | AERO/USD | 59.456 | 0.3261 | -2.57% | 6.46x |
| 10 | DOT/USD | 45.955 | 0.5282 | -1.40% | 4.27x |
| 11 | PEARL/USD | 41.912 | 1.3795 | -0.01% | 11.85x |
| 12 | TRX/USD | 41.314 | 0.270527 | -0.28% | 3.17x |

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

- Persisted scans: 3579; predictions: 33676; observations: 2168808.
- Matured sampled outcomes across 1/6/24/48h: 94519; gap abstentions: 36493. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48383521685 · **Generation:** 3579 · **Legacy run:** 48383521685
**Main quote time:** 2026-12-09T19:19:14.388738+00:00 · **Legacy report time:** 2026-12-09T19:19:46.540490+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 62.2 | 92.59 | -1.96% | 3.38x | STRONG 76/100 | HIGH 65/100 | Do nothing |
| 2 | XBT/USD | 49658.4 | 90.56 | -2.47% | 7.25x | STRONG 75/100 | HIGH 65/100 | Do nothing |
| 3 | ETH/USD | 1479.42 | 82.90 | -2.11% | 5.40x | STRONG 71/100 | HIGH 65/100 | Do nothing |
| 4 | TRUST/USD ⭐ | 0.07801 | 82.68 | +0.64% | 1.07x | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 5 | SOL/USD | 61.12 | 74.93 | -2.07% | 6.47x | MODERATE 67/100 | HIGH 65/100 | Do nothing |
| 6 | ADA/USD | 0.129075 | 67.92 | -1.63% | 3.27x | MODERATE 64/100 | HIGH 65/100 | Do nothing |
| 7 | XRP/USD | 0.79918 | 67.54 | -2.07% | 9.49x | MODERATE 64/100 | HIGH 65/100 | Do nothing |
| 8 | VVV/USD | 23.742 | 64.89 | -1.98% | 2.16x | MODERATE 62/100 | HIGH 65/100 | Do nothing |
| 9 | AERO/USD | 0.3261 | 61.60 | -2.57% | 6.46x | MODERATE 56/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PEARL/USD | 1.3795 | 56.84 | -0.01% | 11.85x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 11 | TRX/USD | 0.270527 | 54.92 | -0.28% | 3.17x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 12 | DOT/USD | 0.5282 | 53.96 | -1.40% | 4.27x | MODERATE 57/100 | HIGH 65/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.07801 | 81.77 | +0.64% | 1.07x | 16575 | STRONG 76/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
