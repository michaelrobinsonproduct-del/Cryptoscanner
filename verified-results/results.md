# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T12:09:30.658711+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51781558778
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 98b7757e4d48ade89a22201df3c1b9b4991aebad (atomic ledger/results publication)
**Ledger generation:** 5375 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03906 | 97.903 | 79.684 | +7.57% | +0.64% | 3.08x | 15.4 | 2026-12-25T12:09:22.859445+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | DGAI/USD | 0.70166 | 77.766 | 78.602 | +6.60% | -0.70% | 1.26x | 19.3 | 2026-12-25T12:09:22.859445+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ETH/USD | 1612.76 | 75.777 | 77.926 | +3.35% | +0.28% | 0.65x | 1.1 | 2026-12-25T12:09:22.859445+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XMR/USD | 394.09 | 72.186 | 72.967 | +2.58% | +0.66% | 0.59x | 0.3 | 2026-12-25T12:09:22.859445+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XRP/USD | 0.83137 | 71.417 | 72.356 | +2.58% | +0.52% | 0.65x | 1.4 | 2026-12-25T12:09:22.859445+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6006 | 70.392 | 74.928 | +2.97% | +0.23% | 0.43x | 1.7 | 2026-12-25T12:09:22.859445+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 62.37 | 69.941 | 67.697 | +1.93% | +0.10% | 1.18x | 1.6 | 2026-12-25T12:09:22.859445+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | AAVE/USD | 99.34 | 68.296 | 71.605 | +5.31% | +0.98% | 0.18x | 7.0 | 2026-12-25T12:09:22.859445+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XBT/USD | 50338.9 | 64.990 | 71.442 | +2.35% | +0.06% | 0.32x | 0.0 | 2026-12-25T12:09:22.859445+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5792 | 60.386 | 59.891 | +3.61% | +0.38% | 0.86x | 1.7 | 2026-12-25T12:09:22.859445+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 11 | PEPE/USD | 4.018e-06 | 55.508 | 60.896 | +2.76% | -0.25% | 0.59x | 2.5 | 2026-12-25T12:09:22.859445+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | HBAR/USD | 0.04837 | 53.075 | 40.773 | +0.92% | +0.37% | 2.04x | 2.1 | 2026-12-25T12:09:22.859445+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 79.684 | 0.03906 | +0.64% | 3.08x |
| 2 | DGAI/USD | 78.602 | 0.70166 | -0.70% | 1.26x |
| 3 | ETH/USD | 77.926 | 1612.76 | +0.28% | 0.65x |
| 4 | SUI/USD | 74.928 | 0.6006 | +0.23% | 0.43x |
| 5 | XMR/USD | 72.967 | 394.09 | +0.66% | 0.59x |
| 6 | XRP/USD | 72.356 | 0.83137 | +0.52% | 0.65x |
| 7 | AAVE/USD | 71.605 | 99.34 | +0.98% | 0.18x |
| 8 | XBT/USD | 71.442 | 50338.9 | +0.06% | 0.32x |
| 9 | SOL/USD | 67.697 | 62.37 | +0.10% | 1.18x |
| 10 | PEPE/USD | 60.896 | 4.018e-06 | -0.25% | 0.59x |
| 11 | DOT/USD | 59.891 | 0.5792 | +0.38% | 0.86x |
| 12 | HBAR/USD | 40.773 | 0.04837 | +0.37% | 2.04x |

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

- Persisted scans: 5375; predictions: 52198; observations: 3245935.
- Matured sampled outcomes across 1/6/24/48h: 155340; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51781558778 · **Generation:** 5375 · **Legacy run:** 51781558778
**Main quote time:** 2026-12-25T12:09:30.658711+00:00 · **Legacy report time:** 2026-12-25T12:09:50.392096+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03906 | 97.90 | +0.64% | 3.08x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | DGAI/USD | 0.70166 | 77.77 | -0.70% | 1.26x | WEAK 44/100 | HIGH 67/100 | Watch |
| 3 | ETH/USD | 1612.76 | 75.78 | +0.28% | 0.65x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 4 | XMR/USD | 394.09 | 72.19 | +0.66% | 0.59x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 5 | XRP/USD | 0.83137 | 71.42 | +0.52% | 0.65x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | SUI/USD | 0.6006 | 70.39 | +0.23% | 0.43x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD ⭐ | 62.37 | 69.94 | +0.10% | 1.18x | STRONG 70/100 | HIGH 62/100 | Watch |
| 8 | AAVE/USD | 99.34 | 68.30 | +0.98% | 0.18x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 9 | XBT/USD | 50338.9 | 64.99 | +0.06% | 0.32x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 10 | DOT/USD | 0.5792 | 60.39 | +0.38% | 0.86x | MODERATE 60/100 | HIGH 67/100 | Watch |
| 11 | PEPE/USD | 4.018e-06 | 55.51 | -0.25% | 0.59x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | HBAR/USD | 0.04837 | 53.07 | +0.37% | 2.04x | STRONG 82/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0391 | 97.25 | +0.64% | 3.08x | 16550 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BAT/USD | 0.0705 | 85.52 | +1.90% | 2.93x | 4365 | STRONG 88/100 | VERY_HIGH 72/100 | Watch |
| 3 | SOL/USD ⭐ | 62.42 | 73.91 | +0.10% | 1.18x | 33709 | STRONG 72/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
