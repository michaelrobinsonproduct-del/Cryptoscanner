# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T16:05:38.566188+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51620050090
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dc6681a77d2ba438338cd283d4e1e9923296bfce (atomic ledger/results publication)
**Ledger generation:** 5289 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.81704 | 91.986 | 93.545 | +5.52% | +0.18% | 0.76x | 0.2 | 2026-12-24T16:05:31.907311+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XBT/USD | 49387.1 | 91.854 | 90.470 | +5.07% | +0.44% | 0.92x | 0.0 | 2026-12-24T16:05:31.907311+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ZEC/USD | 767.23 | 91.544 | 96.154 | +7.80% | +0.63% | 0.22x | 7.7 | 2026-12-24T16:05:31.907311+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003045 | 82.660 | 85.511 | +9.06% | +0.96% | 0.24x | 13.1 | 2026-12-24T16:05:31.907311+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | LIGHTER/USD | 2.447 | 80.656 | 73.890 | +6.07% | +0.78% | 1.29x | 8.2 | 2026-12-24T16:05:31.907311+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 6 | SOL/USD | 61.34 | 79.883 | 79.979 | +3.68% | +0.23% | 0.88x | 1.6 | 2026-12-24T16:05:31.907311+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1309 | 72.386 | 78.400 | +3.89% | +0.08% | 0.36x | 7.6 | 2026-12-24T16:05:31.907311+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | GBP/USD | 1.27953 | 72.373 | 57.553 | +0.37% | -0.04% | 4.62x | 0.1 | 2026-12-24T16:05:31.907311+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LINK/USD | 8.01279 | 72.148 | 72.683 | +3.92% | +0.17% | 0.86x | 6.5 | 2026-12-24T16:05:31.907311+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ETH/USD | 1574.73 | 70.688 | 76.293 | +3.29% | +0.11% | 0.38x | 3.5 | 2026-12-24T16:05:31.907311+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.04823 | 70.164 | 72.435 | +5.77% | +0.67% | 0.44x | 8.3 | 2026-12-24T16:05:31.907311+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | CC/USD | 0.08289 | 67.628 | 68.568 | +4.92% | +0.12% | 0.85x | 1.2 | 2026-12-24T16:05:31.907311+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.154 | 767.23 | +0.63% | 0.22x |
| 2 | XRP/USD | 93.545 | 0.81704 | +0.18% | 0.76x |
| 3 | XBT/USD | 90.470 | 49387.1 | +0.44% | 0.92x |
| 4 | PUMP/USD | 85.511 | 0.003045 | +0.96% | 0.24x |
| 5 | SOL/USD | 79.979 | 61.34 | +0.23% | 0.88x |
| 6 | ENA/USD | 78.400 | 0.1309 | +0.08% | 0.36x |
| 7 | ETH/USD | 76.293 | 1574.73 | +0.11% | 0.38x |
| 8 | LIGHTER/USD | 73.890 | 2.447 | +0.78% | 1.29x |
| 9 | LINK/USD | 72.683 | 8.01279 | +0.17% | 0.86x |
| 10 | HBAR/USD | 72.435 | 0.04823 | +0.67% | 0.44x |
| 11 | CC/USD | 68.568 | 0.08289 | +0.12% | 0.85x |
| 12 | GBP/USD | 57.553 | 1.27953 | -0.04% | 4.62x |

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

- Persisted scans: 5289; predictions: 51210; observations: 3194080.
- Matured sampled outcomes across 1/6/24/48h: 151524; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1117 (sampled only; not a success-rate estimate).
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

**Writer:** 51620050090 · **Generation:** 5289 · **Legacy run:** 51620050090
**Main quote time:** 2026-12-24T16:05:38.566188+00:00 · **Legacy report time:** 2026-12-24T16:06:01.915346+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.81704 | 91.99 | +0.18% | 0.76x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD | 49387.1 | 91.85 | +0.44% | 0.92x | STRONG 76/100 | HIGH 62/100 | Watch |
| 3 | ZEC/USD | 767.23 | 91.54 | +0.63% | 0.22x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 4 | PUMP/USD | 0.003045 | 82.66 | +0.96% | 0.24x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 5 | LIGHTER/USD | 2.447 | 80.66 | +0.78% | 1.29x | STRONG 75/100 | HIGH 60/100 | Watch |
| 6 | SOL/USD | 61.34 | 79.88 | +0.23% | 0.88x | STRONG 70/100 | HIGH 62/100 | Watch |
| 7 | ENA/USD | 0.1309 | 72.39 | +0.08% | 0.36x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | GBP/USD | 1.27953 | 72.37 | -0.04% | 4.62x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 9 | LINK/USD | 8.01279 | 72.15 | +0.17% | 0.86x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 10 | ETH/USD | 1574.73 | 70.69 | +0.11% | 0.38x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 11 | HBAR/USD | 0.04823 | 70.16 | +0.67% | 0.44x | MODERATE 65/100 | VERY_HIGH 75/100 | Watch |
| 12 | CC/USD | 0.08289 | 67.63 | +0.12% | 0.85x | MODERATE 54/100 | HIGH 67/100 | Watch |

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
