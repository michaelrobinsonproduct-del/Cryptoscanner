# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T18:31:48.404239+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48846935092
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5e6819cb600d9ae6de19b6bbdce6f3561c9abba6 (atomic ledger/results publication)
**Ledger generation:** 3820 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10183 | 99.861 | 86.809 | +5.46% | -0.39% | 3.18x | 12.8 | 2026-12-11T18:31:40.281100+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | APE/USD | 0.05467 | 84.487 | 72.416 | +7.26% | -0.59% | 17.48x | 7.3 | 2026-12-11T18:31:40.281100+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | DOT/USD | 0.5534 | 76.034 | 60.310 | +3.81% | +0.14% | 3.30x | 1.8 | 2026-12-11T18:31:40.281100+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 4 | GRASS/USD | 0.3294 | 75.459 | 74.168 | +8.39% | +0.03% | 1.11x | 21.3 | 2026-12-11T18:31:40.281100+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | XLM/USD | 0.122092 | 73.906 | 76.846 | +4.09% | +0.27% | 0.57x | 4.0 | 2026-12-11T18:31:40.281100+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0472293 | 72.627 | 55.662 | +0.71% | +0.39% | 3.09x | 0.1 | 2026-12-11T18:31:40.281100+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SUI/USD | 0.5818 | 64.720 | 68.382 | +2.03% | +0.36% | 0.45x | 1.7 | 2026-12-11T18:31:40.281100+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | BCH/USD | 190.18 | 62.438 | 66.533 | +4.65% | +0.21% | 0.49x | 5.3 | 2026-12-11T18:31:40.281100+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | TAO/USD | 147.2052 | 60.550 | 60.734 | +1.76% | +0.44% | 0.76x | 9.8 | 2026-12-11T18:31:40.281100+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PAXG/USD | 3697.76 | 59.508 | 44.457 | +1.35% | +0.01% | 2.90x | 0.5 | 2026-12-11T18:31:40.281100+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1166 | 58.695 | 67.510 | +10.42% | -0.43% | 0.33x | 17.2 | 2026-12-11T18:31:40.281100+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3700.6 | 57.429 | 42.416 | +1.19% | +0.00% | 70.25x | 0.3 | 2026-12-11T18:31:40.281100+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 86.809 | 0.10183 | -0.39% | 3.18x |
| 2 | XLM/USD | 76.846 | 0.122092 | +0.27% | 0.57x |
| 3 | GRASS/USD | 74.168 | 0.3294 | +0.03% | 1.11x |
| 4 | APE/USD | 72.416 | 0.05467 | -0.59% | 17.48x |
| 5 | SUI/USD | 68.382 | 0.5818 | +0.36% | 0.45x |
| 6 | PONS/USD | 67.510 | 0.1166 | -0.43% | 0.33x |
| 7 | BCH/USD | 66.533 | 190.18 | +0.21% | 0.49x |
| 8 | TAO/USD | 60.734 | 147.2052 | +0.44% | 0.76x |
| 9 | DOT/USD | 60.310 | 0.5534 | +0.14% | 3.30x |
| 10 | XDG/USD | 55.662 | 0.0472293 | +0.39% | 3.09x |
| 11 | PAXG/USD | 44.457 | 3697.76 | +0.01% | 2.90x |
| 12 | XAUT/USD | 42.416 | 3700.6 | +0.00% | 70.25x |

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

- Persisted scans: 3820; predictions: 36091; observations: 2312133.
- Matured sampled outcomes across 1/6/24/48h: 103506; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 716 (sampled only; not a success-rate estimate).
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

**Writer:** 48846935092 · **Generation:** 3820 · **Legacy run:** 48846935092
**Main quote time:** 2026-12-11T18:31:48.404239+00:00 · **Legacy report time:** 2026-12-11T18:32:37.665933+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10183 | 99.86 | -0.39% | 3.18x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | APE/USD | 0.05467 | 84.49 | -0.59% | 17.48x | STRONG 72/100 | VERY_HIGH 73/100 | Watch |
| 3 | DOT/USD ⭐ | 0.5534 | 76.03 | +0.14% | 3.30x | STRONG 93/100 | HIGH 60/100 | Watch |
| 4 | GRASS/USD | 0.3294 | 75.46 | +0.03% | 1.11x | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |
| 5 | XLM/USD | 0.122092 | 73.91 | +0.27% | 0.57x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 6 | XDG/USD | 0.0472293 | 72.63 | +0.39% | 3.09x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD | 0.5818 | 64.72 | +0.36% | 0.45x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 8 | BCH/USD | 190.18 | 62.44 | +0.21% | 0.49x | MODERATE 61/100 | VERY_HIGH 75/100 | Watch |
| 9 | TAO/USD | 147.2052 | 60.55 | +0.44% | 0.76x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 10 | PAXG/USD | 3697.76 | 59.51 | +0.01% | 2.90x | STRONG 75/100 | HIGH 60/100 | Watch |
| 11 | PONS/USD | 0.1166 | 58.69 | -0.43% | 0.33x | WEAK 29/100 | EXTREME 94/100 | Do nothing |
| 12 | XAUT/USD | 3700.6 | 57.43 | +0.00% | 70.25x | STRONG 74/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD ⭐ | 0.5517 | 82.78 | +0.14% | 3.30x | 13558 | STRONG 96/100 | HIGH 60/100 | Watch |
| 2 | MORPHO/USD | 1.32324 | 71.44 | +0.51% | 1.32x | 2401 | STRONG 76/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
