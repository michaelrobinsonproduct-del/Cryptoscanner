# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T11:44:40.293808+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51779084385
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 36c47fcff2ef2a430b70cad04250860e2a8cd9d8 (atomic ledger/results publication)
**Ledger generation:** 5373 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.70463 | 84.818 | 83.770 | +7.05% | +0.30% | 0.95x | 8.8 | 2026-12-25T11:44:33.828948+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03896 | 83.407 | 87.253 | +7.30% | +0.52% | 0.36x | 2.6 | 2026-12-25T11:44:33.828948+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ETH/USD | 1607.54 | 69.972 | 76.111 | +3.02% | -0.04% | 0.40x | 0.1 | 2026-12-25T11:44:33.828948+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XRP/USD | 0.82718 | 67.265 | 69.096 | +2.07% | +0.05% | 0.79x | 0.7 | 2026-12-25T11:44:33.828948+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ADA/USD | 0.132773 | 67.129 | 59.411 | +1.35% | +0.19% | 1.68x | 2.0 | 2026-12-25T11:44:33.828948+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 6 | BAT/USD | 0.06952 | 63.961 | 70.343 | +11.00% | +0.39% | 0.17x | 15.8 | 2026-12-25T11:44:33.828948+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5982 | 63.924 | 72.045 | +2.55% | +0.05% | 0.16x | 1.7 | 2026-12-25T11:44:33.828948+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XBT/USD | 50305.7 | 62.690 | 70.969 | +2.28% | -0.09% | 0.22x | 0.0 | 2026-12-25T11:44:33.828948+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SOL/USD | 62.34 | 59.855 | 67.354 | +1.88% | +0.00% | 0.25x | 1.6 | 2026-12-25T11:44:33.828948+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | JTO/USD | 0.17958 | 58.680 | 66.356 | +8.50% | -0.80% | 0.63x | 20.0 | 2026-12-25T11:44:33.828948+00:00 | Not calibrated | WEAK 24/100 | EXTREME 100/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0508158 | 57.249 | 63.250 | +1.28% | -0.27% | 0.53x | 1.4 | 2026-12-25T11:44:33.828948+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XLM/USD | 0.120453 | 57.182 | 53.728 | +0.49% | +0.07% | 1.31x | 1.7 | 2026-12-25T11:44:33.828948+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 87.253 | 0.03896 | +0.52% | 0.36x |
| 2 | DGAI/USD | 83.770 | 0.70463 | +0.30% | 0.95x |
| 3 | ETH/USD | 76.111 | 1607.54 | -0.04% | 0.40x |
| 4 | SUI/USD | 72.045 | 0.5982 | +0.05% | 0.16x |
| 5 | XBT/USD | 70.969 | 50305.7 | -0.09% | 0.22x |
| 6 | BAT/USD | 70.343 | 0.06952 | +0.39% | 0.17x |
| 7 | XRP/USD | 69.096 | 0.82718 | +0.05% | 0.79x |
| 8 | SOL/USD | 67.354 | 62.34 | +0.00% | 0.25x |
| 9 | JTO/USD | 66.356 | 0.17958 | -0.80% | 0.63x |
| 10 | XDG/USD | 63.250 | 0.0508158 | -0.27% | 0.53x |
| 11 | ADA/USD | 59.411 | 0.132773 | +0.19% | 1.68x |
| 12 | XLM/USD | 53.728 | 0.120453 | +0.07% | 1.31x |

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

- Persisted scans: 5373; predictions: 52174; observations: 3244729.
- Matured sampled outcomes across 1/6/24/48h: 155263; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51779084385 · **Generation:** 5373 · **Legacy run:** 51779084385
**Main quote time:** 2026-12-25T11:44:40.293808+00:00 · **Legacy report time:** 2026-12-25T11:45:03.756591+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.70463 | 84.82 | +0.30% | 0.95x | STRONG 72/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD | 0.03896 | 83.41 | +0.52% | 0.36x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 3 | ETH/USD | 1607.54 | 69.97 | -0.04% | 0.40x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 4 | XRP/USD | 0.82718 | 67.26 | +0.05% | 0.79x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 5 | ADA/USD | 0.132773 | 67.13 | +0.19% | 1.68x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 6 | BAT/USD | 0.06952 | 63.96 | +0.39% | 0.17x | MODERATE 57/100 | VERY_HIGH 81/100 | Watch |
| 7 | SUI/USD | 0.5982 | 63.92 | +0.05% | 0.16x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 8 | XBT/USD | 50305.7 | 62.69 | -0.09% | 0.22x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | SOL/USD | 62.34 | 59.86 | +0.00% | 0.25x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 10 | JTO/USD | 0.17958 | 58.68 | -0.80% | 0.63x | WEAK 24/100 | EXTREME 100/100 | Do nothing |
| 11 | XDG/USD | 0.0508158 | 57.25 | -0.27% | 0.53x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XLM/USD | 0.120453 | 57.18 | +0.07% | 1.31x | MODERATE 64/100 | HIGH 55/100 | Watch |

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
