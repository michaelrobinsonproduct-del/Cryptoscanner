# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T07:20:50.675647+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48945862725
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 51412657defd9084020651fcf8eb9c5a01e43cab (atomic ledger/results publication)
**Ledger generation:** 3877 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 747.11 | 98.581 | 82.918 | +4.21% | +0.13% | 4.61x | 3.1 | 2026-12-12T07:20:43.461711+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 60.56 | 81.108 | 62.951 | +1.25% | +0.63% | 20.07x | 1.7 | 2026-12-12T07:20:43.461711+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 58.06 | 71.572 | 63.547 | +1.34% | +0.31% | 1.65x | 1.7 | 2026-12-12T07:20:43.461711+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | STRN/USD | 0.076845 | 68.813 | 71.326 | +6.19% | +0.88% | 0.31x | 6.9 | 2026-12-12T07:20:43.461711+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | ETH/USD | 1463.6 | 68.107 | 62.117 | +1.02% | +0.21% | 1.49x | 0.1 | 2026-12-12T07:20:43.461711+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 47667.4 | 67.210 | 65.948 | +1.57% | +0.27% | 0.99x | 0.0 | 2026-12-12T07:20:43.461711+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1294 | 64.098 | 72.526 | +8.28% | -1.07% | 0.69x | 7.7 | 2026-12-12T07:20:43.461711+00:00 | Not calibrated | WEAK 37/100 | EXTREME 92/100 | Do nothing | WATCH |
| 8 | LINK/USD | 7.279 | 63.766 | 58.008 | +0.71% | +0.11% | 1.52x | 3.9 | 2026-12-12T07:20:43.461711+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XRP/USD | 0.78139 | 60.585 | 61.537 | +0.94% | +0.31% | 0.75x | 0.1 | 2026-12-12T07:20:43.461711+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XLM/USD | 0.124356 | 56.931 | 54.484 | +0.80% | -0.11% | 1.30x | 3.1 | 2026-12-12T07:20:43.461711+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0478411 | 53.683 | 55.867 | +1.19% | +0.21% | 0.68x | 0.1 | 2026-12-12T07:20:43.461711+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.874 | 52.899 | 62.320 | +3.42% | -0.52% | 0.32x | 3.4 | 2026-12-12T07:20:43.461711+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 82.918 | 747.11 | +0.13% | 4.61x |
| 2 | PONS/USD | 72.526 | 0.1294 | -1.07% | 0.69x |
| 3 | STRN/USD | 71.326 | 0.076845 | +0.88% | 0.31x |
| 4 | XBT/USD | 65.948 | 47667.4 | +0.27% | 0.99x |
| 5 | SOL/USD | 63.547 | 58.06 | +0.31% | 1.65x |
| 6 | HYPE/USD | 62.951 | 60.56 | +0.63% | 20.07x |
| 7 | AVAX/USD | 62.320 | 5.874 | -0.52% | 0.32x |
| 8 | ETH/USD | 62.117 | 1463.6 | +0.21% | 1.49x |
| 9 | XRP/USD | 61.537 | 0.78139 | +0.31% | 0.75x |
| 10 | LINK/USD | 58.008 | 7.279 | +0.11% | 1.52x |
| 11 | XDG/USD | 55.867 | 0.0478411 | +0.21% | 0.68x |
| 12 | XLM/USD | 54.484 | 0.124356 | -0.11% | 1.30x |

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

- Persisted scans: 3877; predictions: 36761; observations: 2346362.
- Matured sampled outcomes across 1/6/24/48h: 106258; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 789 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48945862725 · **Generation:** 3877 · **Legacy run:** 48945862725
**Main quote time:** 2026-12-12T07:20:50.675647+00:00 · **Legacy report time:** 2026-12-12T07:21:42.592533+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 747.11 | 98.58 | +0.13% | 4.61x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD | 60.56 | 81.11 | +0.63% | 20.07x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 58.06 | 71.57 | +0.31% | 1.65x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | STRN/USD | 0.076845 | 68.81 | +0.88% | 0.31x | MODERATE 64/100 | VERY_HIGH 82/100 | Watch |
| 5 | ETH/USD ⭐ | 1463.6 | 68.11 | +0.21% | 1.49x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD | 47667.4 | 67.21 | +0.27% | 0.99x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 7 | PONS/USD | 0.1294 | 64.10 | -1.07% | 0.69x | WEAK 37/100 | EXTREME 92/100 | Do nothing |
| 8 | LINK/USD | 7.279 | 63.77 | +0.11% | 1.52x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 9 | XRP/USD | 0.78139 | 60.58 | +0.31% | 0.75x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 10 | XLM/USD | 0.124356 | 56.93 | -0.11% | 1.30x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 11 | XDG/USD | 0.0478411 | 53.68 | +0.21% | 0.68x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | AVAX/USD | 5.874 | 52.90 | -0.52% | 0.32x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 748.34 | 100.00 | +0.13% | 4.61x | 25477 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PIEVERSE/USD | 4.7569 | 74.04 | +0.82% | 4.57x | 1945 | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 58.05 | 67.99 | +0.31% | 1.65x | 35870 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1463.83 | 66.92 | +0.21% | 1.49x | 36559 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, SOL/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
