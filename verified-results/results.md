# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T01:41:55.782749+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51702669094
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ea5a83a30d69cd2754a23470895de9c9ca26f7c2 (atomic ledger/results publication)
**Ledger generation:** 5331 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03692 | 68.784 | 58.798 | +1.68% | +0.57% | 1.71x | 2.7 | 2026-12-25T01:41:47.695835+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 2 | BAT/USD | 0.06617 | 65.813 | 59.946 | +5.65% | +1.66% | 0.76x | 22.7 | 2026-12-25T01:41:47.695835+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | XRP/USD | 0.81369 | 61.452 | 57.746 | +0.40% | +0.17% | 1.28x | 0.1 | 2026-12-25T01:41:47.695835+00:00 | Not calibrated | MODERATE 56/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 49394.6 | 59.420 | 58.002 | +0.43% | +0.02% | 1.13x | 0.0 | 2026-12-25T01:41:47.695835+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003197 | 58.868 | 48.481 | +0.41% | +0.38% | 1.85x | 9.4 | 2026-12-25T01:41:47.695835+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1316 | 55.510 | 55.479 | +0.61% | +0.38% | 0.81x | 7.6 | 2026-12-25T01:41:47.695835+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ANTS/USD | 0.5167 | 52.369 | 58.421 | +4.03% | +0.00% | 0.39x | 5.8 | 2026-12-25T01:41:47.695835+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | XLM/USD | 0.120291 | 52.293 | 53.022 | +0.36% | +0.41% | 0.72x | 0.5 | 2026-12-25T01:41:47.695835+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LINK/USD | 7.9463 | 50.912 | 55.136 | +0.30% | +0.13% | 0.51x | 2.9 | 2026-12-25T01:41:47.695835+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.2548 | 49.675 | 55.932 | +0.45% | +0.09% | 0.33x | 4.4 | 2026-12-25T01:41:47.695835+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | UNI/USD | 4.4633 | 38.486 | 39.615 | +0.32% | -0.17% | 0.97x | 3.4 | 2026-12-25T01:41:47.695835+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | DGAI/USD | 0.66046 | 26.003 | 27.914 | +0.34% | -0.51% | 1.06x | 32.9 | 2026-12-25T01:41:47.695835+00:00 | Not calibrated | WEAK 13/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | BAT/USD | 59.946 | 0.06617 | +1.66% | 0.76x |
| 2 | NIGHT/USD | 58.798 | 0.03692 | +0.57% | 1.71x |
| 3 | ANTS/USD | 58.421 | 0.5167 | +0.00% | 0.39x |
| 4 | XBT/USD | 58.002 | 49394.6 | +0.02% | 1.13x |
| 5 | XRP/USD | 57.746 | 0.81369 | +0.17% | 1.28x |
| 6 | NEAR/USD | 55.932 | 2.2548 | +0.09% | 0.33x |
| 7 | ENA/USD | 55.479 | 0.1316 | +0.38% | 0.81x |
| 8 | LINK/USD | 55.136 | 7.9463 | +0.13% | 0.51x |
| 9 | XLM/USD | 53.022 | 0.120291 | +0.41% | 0.72x |
| 10 | PUMP/USD | 48.481 | 0.003197 | +0.38% | 1.85x |
| 11 | UNI/USD | 39.615 | 4.4633 | -0.17% | 0.97x |
| 12 | DGAI/USD | 27.914 | 0.66046 | -0.51% | 1.06x |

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

- Persisted scans: 5331; predictions: 51682; observations: 3219403.
- Matured sampled outcomes across 1/6/24/48h: 153625; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51702669094 · **Generation:** 5331 · **Legacy run:** 51702669094
**Main quote time:** 2026-12-25T01:41:55.782749+00:00 · **Legacy report time:** 2026-12-25T01:42:26.281771+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03692 | 68.78 | +0.57% | 1.71x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 2 | BAT/USD | 0.06617 | 65.81 | +1.66% | 0.76x | MODERATE 53/100 | VERY_HIGH 79/100 | Watch |
| 3 | XRP/USD ⭐ | 0.81369 | 61.45 | +0.17% | 1.28x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 49394.6 | 59.42 | +0.02% | 1.13x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 5 | PUMP/USD ⭐ | 0.003197 | 58.87 | +0.38% | 1.85x | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 6 | ENA/USD | 0.1316 | 55.51 | +0.38% | 0.81x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 7 | ANTS/USD | 0.5167 | 52.37 | +0.00% | 0.39x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 8 | XLM/USD | 0.120291 | 52.29 | +0.41% | 0.72x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 9 | LINK/USD | 7.9463 | 50.91 | +0.13% | 0.51x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 10 | NEAR/USD | 2.2548 | 49.67 | +0.09% | 0.33x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 11 | UNI/USD | 4.4633 | 38.49 | -0.17% | 0.97x | WEAK 24/100 | HIGH 68/100 | Do nothing |
| 12 | DGAI/USD | 0.66046 | 26.00 | -0.51% | 1.06x | WEAK 13/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03692 | 67.34 | +0.57% | 1.71x | 18826 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.81369 | 58.22 | +0.17% | 1.28x | 50433 | MODERATE 64/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD | 0.5842 | 52.98 | +0.29% | 1.48x | 7375 | STRONG 71/100 | HIGH 55/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.003201 | 47.63 | +0.38% | 1.85x | 8461 | STRONG 79/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, XRP/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
