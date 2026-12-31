# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T23:41:48.676482+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53056193610
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4490d19b810fb00a29ad85309cf089a88b36783b (atomic ledger/results publication)
**Ledger generation:** 6097 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.01 | 90.817 | 94.194 | +5.80% | +0.20% | 0.56x | 2.9 | 2026-12-31T23:41:43.281348+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | STRK/USD | 0.07728 | 85.099 | 86.869 | +5.01% | +0.03% | 0.81x | 6.5 | 2026-12-31T23:41:43.281348+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003672 | 77.431 | 87.372 | +5.46% | -0.08% | 0.05x | 5.5 | 2026-12-31T23:41:43.281348+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ZEC/USD | 1010.66 | 74.150 | 79.236 | +3.83% | -0.08% | 0.53x | 5.1 | 2026-12-31T23:41:43.281348+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PAXG/USD | 3554 | 57.537 | 50.512 | +1.34% | +0.01% | 1.70x | 0.2 | 2026-12-31T23:41:43.281348+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.72887 | 46.091 | 45.541 | +1.70% | +0.24% | 0.94x | 21.9 | 2026-12-31T23:41:43.281348+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 94.194 | 70.01 | +0.20% | 0.56x |
| 2 | PUMP/USD | 87.372 | 0.003672 | -0.08% | 0.05x |
| 3 | STRK/USD | 86.869 | 0.07728 | +0.03% | 0.81x |
| 4 | ZEC/USD | 79.236 | 1010.66 | -0.08% | 0.53x |
| 5 | PAXG/USD | 50.512 | 3554 | +0.01% | 1.70x |
| 6 | DGAI/USD | 45.541 | 0.72887 | +0.24% | 0.94x |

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

- Persisted scans: 6097; predictions: 59116; observations: 3682233.
- Matured sampled outcomes across 1/6/24/48h: 182772; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1336 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53056193610 · **Generation:** 6097 · **Legacy run:** 53056193610
**Main quote time:** 2026-12-31T23:41:48.676482+00:00 · **Legacy report time:** 2026-12-31T23:42:38.853659+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 70.01 | 90.82 | +0.20% | 0.56x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 2 | STRK/USD | 0.07728 | 85.10 | +0.03% | 0.81x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 3 | PUMP/USD | 0.003672 | 77.43 | -0.08% | 0.05x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 4 | ZEC/USD | 1010.66 | 74.15 | -0.08% | 0.53x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 5 | PAXG/USD | 3554 | 57.54 | +0.01% | 1.70x | MODERATE 64/100 | HIGH 55/100 | Watch |
| 6 | DGAI/USD | 0.72887 | 46.09 | +0.24% | 0.94x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.1099 | 95.39 | +3.75% | 1.60x | 23435 | STRONG 88/100 | VERY_HIGH 71/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
