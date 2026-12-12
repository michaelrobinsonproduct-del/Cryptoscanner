# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T20:40:38.289545+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49023062914
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1e5de69fbd6f5f3898ad87b1b1844d07c53e6557 (atomic ledger/results publication)
**Ledger generation:** 3936 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 121.97 | 84.172 | 81.841 | +7.11% | +0.56% | 0.95x | 8.2 | 2026-12-12T20:40:31.817927+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 2 | LTC/USD | 39.59 | 83.234 | 70.576 | +2.41% | -0.08% | 2.30x | 2.5 | 2026-12-12T20:40:31.817927+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1462.28 | 75.880 | 61.034 | +0.93% | -0.03% | 2.57x | 1.0 | 2026-12-12T20:40:31.817927+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 724.07 | 75.456 | 60.787 | +0.99% | -0.07% | 3.62x | 2.3 | 2026-12-12T20:40:31.817927+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.82524 | 71.846 | 70.700 | +7.45% | +0.00% | 1.11x | 37.3 | 2026-12-12T20:40:31.817927+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | XBT/USD | 47761.2 | 67.588 | 67.347 | +1.77% | -0.07% | 1.06x | 0.0 | 2026-12-12T20:40:31.817927+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SOL/USD | 57.51 | 63.922 | 56.819 | +0.38% | +0.09% | 1.67x | 1.7 | 2026-12-12T20:40:31.817927+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 8 | JUP/USD | 0.20413 | 58.424 | 58.130 | +4.52% | +0.34% | 0.86x | 13.2 | 2026-12-12T20:40:31.817927+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | XRP/USD | 0.78136 | 55.423 | 61.254 | +0.94% | +0.07% | 0.38x | 0.6 | 2026-12-12T20:40:31.817927+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.272172 | 53.203 | 46.771 | +1.69% | -0.00% | 1.64x | 1.9 | 2026-12-12T20:40:31.817927+00:00 | Not calibrated | MODERATE 47/100 | HIGH 66/100 | Watch | WATCH |
| 11 | CC/USD | 0.06964 | 47.019 | 34.448 | +0.32% | -0.49% | 4.17x | 1.4 | 2026-12-12T20:40:31.817927+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 12 | MON/USD | 0.00709 | 44.370 | 62.029 | +9.08% | -3.88% | 1.17x | 42.5 | 2026-12-12T20:40:31.817927+00:00 | Not calibrated | WEAK 17/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 81.841 | 121.97 | +0.56% | 0.95x |
| 2 | DGAI/USD | 70.700 | 0.82524 | +0.00% | 1.11x |
| 3 | LTC/USD | 70.576 | 39.59 | -0.08% | 2.30x |
| 4 | XBT/USD | 67.347 | 47761.2 | -0.07% | 1.06x |
| 5 | MON/USD | 62.029 | 0.00709 | -3.88% | 1.17x |
| 6 | XRP/USD | 61.254 | 0.78136 | +0.07% | 0.38x |
| 7 | ETH/USD | 61.034 | 1462.28 | -0.03% | 2.57x |
| 8 | ZEC/USD | 60.787 | 724.07 | -0.07% | 3.62x |
| 9 | JUP/USD | 58.130 | 0.20413 | +0.34% | 0.86x |
| 10 | SOL/USD | 56.819 | 57.51 | +0.09% | 1.67x |
| 11 | TRX/USD | 46.771 | 0.272172 | -0.00% | 1.64x |
| 12 | CC/USD | 34.448 | 0.06964 | -0.49% | 4.17x |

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

- Persisted scans: 3936; predictions: 37469; observations: 2381828.
- Matured sampled outcomes across 1/6/24/48h: 108997; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 868 (sampled only; not a success-rate estimate).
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

**Writer:** 49023062914 · **Generation:** 3936 · **Legacy run:** 49023062914
**Main quote time:** 2026-12-12T20:40:38.289545+00:00 · **Legacy report time:** 2026-12-12T20:41:19.630172+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD | 121.97 | 84.17 | +0.56% | 0.95x | STRONG 72/100 | HIGH 62/100 | Watch |
| 2 | LTC/USD | 39.59 | 83.23 | -0.08% | 2.30x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1462.28 | 75.88 | -0.03% | 2.57x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 724.07 | 75.46 | -0.07% | 3.62x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 5 | DGAI/USD | 0.82524 | 71.85 | +0.00% | 1.11x | MODERATE 46/100 | VERY_HIGH 74/100 | Watch |
| 6 | XBT/USD | 47761.2 | 67.59 | -0.07% | 1.06x | WEAK 44/100 | HIGH 68/100 | Watch |
| 7 | SOL/USD | 57.51 | 63.92 | +0.09% | 1.67x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 8 | JUP/USD | 0.20413 | 58.42 | +0.34% | 0.86x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 9 | XRP/USD | 0.78136 | 55.42 | +0.07% | 0.38x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.272172 | 53.20 | -0.00% | 1.64x | MODERATE 47/100 | HIGH 66/100 | Watch |
| 11 | CC/USD | 0.06964 | 47.02 | -0.49% | 4.17x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 12 | MON/USD | 0.00709 | 44.37 | -3.88% | 1.17x | WEAK 17/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
