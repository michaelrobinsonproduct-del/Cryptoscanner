# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T06:51:42.835466+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49228761879
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7e478edf1e7913e7dda88f75a7f97ae3c3160bf7 (atomic ledger/results publication)
**Ledger generation:** 4080 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09487 | 60.503 | 50.853 | +2.07% | +0.87% | 1.53x | 11.6 | 2026-12-14T06:51:34.082509+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.7755 | 59.368 | 66.739 | +5.84% | +0.09% | 0.22x | 11.7 | 2026-12-14T06:51:34.082509+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5201 | 57.599 | 58.514 | +0.56% | -0.26% | 1.04x | 0.8 | 2026-12-14T06:51:34.082509+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 4 | UNI/USD | 4.0411 | 57.335 | 51.895 | +2.16% | +0.38% | 1.35x | 3.7 | 2026-12-14T06:51:34.082509+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1485.02 | 54.104 | 62.533 | +1.08% | -0.06% | 0.19x | 0.1 | 2026-12-14T06:51:34.082509+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | SOL/USD | 58.03 | 52.634 | 61.451 | +1.04% | -0.19% | 0.21x | 1.7 | 2026-12-14T06:51:34.082509+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | NIGHT/USD | 0.03853 | 50.493 | 48.011 | +1.29% | -0.31% | 1.40x | 2.6 | 2026-12-14T06:51:34.082509+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 8 | MORPHO/USD | 1.35608 | 48.207 | 50.356 | +3.47% | +0.33% | 0.62x | 9.6 | 2026-12-14T06:51:34.082509+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.04825 | 42.695 | 47.092 | +2.20% | +0.12% | 0.50x | 2.1 | 2026-12-14T06:51:34.082509+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | XDC/USD | 0.02493 | 40.325 | 50.566 | +4.18% | -0.24% | 0.10x | 20.1 | 2026-12-14T06:51:34.082509+00:00 | Not calibrated | WEAK 15/100 | EXTREME 100/100 | Do nothing | WATCH |
| 11 | LINK/USD | 7.32069 | 38.725 | 46.738 | +1.57% | -0.27% | 0.33x | 1.6 | 2026-12-14T06:51:34.082509+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0481987 | 33.406 | 41.860 | +0.70% | -0.01% | 0.16x | 0.5 | 2026-12-14T06:51:34.082509+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 66.739 | 0.7755 | +0.09% | 0.22x |
| 2 | ETH/USD | 62.533 | 1485.02 | -0.06% | 0.19x |
| 3 | SOL/USD | 61.451 | 58.03 | -0.19% | 0.21x |
| 4 | NEAR/USD | 58.514 | 2.5201 | -0.26% | 1.04x |
| 5 | UNI/USD | 51.895 | 4.0411 | +0.38% | 1.35x |
| 6 | ALGO/USD | 50.853 | 0.09487 | +0.87% | 1.53x |
| 7 | XDC/USD | 50.566 | 0.02493 | -0.24% | 0.10x |
| 8 | MORPHO/USD | 50.356 | 1.35608 | +0.33% | 0.62x |
| 9 | NIGHT/USD | 48.011 | 0.03853 | -0.31% | 1.40x |
| 10 | HBAR/USD | 47.092 | 0.04825 | +0.12% | 0.50x |
| 11 | LINK/USD | 46.738 | 7.32069 | -0.27% | 0.33x |
| 12 | XDG/USD | 41.860 | 0.0481987 | -0.01% | 0.16x |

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

- Persisted scans: 4080; predictions: 39158; observations: 2468516.
- Matured sampled outcomes across 1/6/24/48h: 115982; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49228761879 · **Generation:** 4080 · **Legacy run:** 49228761879
**Main quote time:** 2026-12-14T06:51:42.835466+00:00 · **Legacy report time:** 2026-12-14T06:52:21.858842+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09487 | 60.50 | +0.87% | 1.53x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | TRUMP/USD | 0.7755 | 59.37 | +0.09% | 0.22x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |
| 3 | NEAR/USD | 2.5201 | 57.60 | -0.26% | 1.04x | WEAK 39/100 | HIGH 68/100 | Watch |
| 4 | UNI/USD ⭐ | 4.0411 | 57.34 | +0.38% | 1.35x | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1485.02 | 54.10 | -0.06% | 0.19x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | SOL/USD | 58.03 | 52.63 | -0.19% | 0.21x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | NIGHT/USD | 0.03853 | 50.49 | -0.31% | 1.40x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 8 | MORPHO/USD | 1.35608 | 48.21 | +0.33% | 0.62x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 9 | HBAR/USD | 0.04825 | 42.70 | +0.12% | 0.50x | WEAK 41/100 | VERY_HIGH 75/100 | Watch |
| 10 | XDC/USD | 0.02493 | 40.32 | -0.24% | 0.10x | WEAK 15/100 | EXTREME 100/100 | Do nothing |
| 11 | LINK/USD | 7.32069 | 38.72 | -0.27% | 0.33x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | XDG/USD | 0.0481987 | 33.41 | -0.01% | 0.16x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00766 | 77.66 | +0.91% | 1.22x | 3551 | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 2 | UNI/USD ⭐ | 4.0411 | 67.16 | +0.38% | 1.35x | 5159 | STRONG 89/100 | HIGH 55/100 | Watch |

**Same-run overlap:** UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
