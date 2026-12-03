# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T13:28:43.503845+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47115384450
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 624307d0659bf3fbf1e15d1aecc505f994ab23e8 (atomic ledger/results publication)
**Ledger generation:** 2865 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PAXG/USD | 3748.47 | 74.450 | 77.693 | +3.28% | -0.02% | 0.68x | 0.6 | 2026-12-03T13:28:40.642633+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.1766 | 71.154 | 59.987 | +1.12% | -0.77% | 3.00x | 5.7 | 2026-12-03T13:28:40.642633+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CT/USD | 0.1435 | 59.824 | 62.621 | +6.69% | +0.69% | 0.37x | 27.9 | 2026-12-03T13:28:40.642633+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | XAUT/USD | 3746 | 57.287 | 59.525 | +3.14% | +0.09% | 0.73x | 0.3 | 2026-12-03T13:28:40.642633+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | INJ/USD | 6.087 | 52.349 | 47.107 | +1.05% | -1.95% | 5.86x | 8.2 | 2026-12-03T13:28:40.642633+00:00 | Not calibrated | MODERATE 56/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | SHX/USD | 0.003292 | 45.223 | 48.851 | +2.88% | +0.31% | 0.48x | 6.1 | 2026-12-03T13:28:40.642633+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | XPL/USD | 0.04597 | 43.863 | 38.595 | +1.14% | -1.08% | 2.07x | 4.4 | 2026-12-03T13:28:40.642633+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | BAT/USD | 0.07208 | 34.801 | 35.259 | +1.76% | +0.13% | 0.89x | 18.0 | 2026-12-03T13:28:40.642633+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PAXG/USD | 77.693 | 3748.47 | -0.02% | 0.68x |
| 2 | CT/USD | 62.621 | 0.1435 | +0.69% | 0.37x |
| 3 | NEAR/USD | 59.987 | 3.1766 | -0.77% | 3.00x |
| 4 | XAUT/USD | 59.525 | 3746 | +0.09% | 0.73x |
| 5 | SHX/USD | 48.851 | 0.003292 | +0.31% | 0.48x |
| 6 | INJ/USD | 47.107 | 6.087 | -1.95% | 5.86x |
| 7 | XPL/USD | 38.595 | 0.04597 | -1.08% | 2.07x |
| 8 | BAT/USD | 35.259 | 0.07208 | +0.13% | 0.89x |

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

- Persisted scans: 2865; predictions: 26087; observations: 1737737.
- Matured sampled outcomes across 1/6/24/48h: 72727; gap abstentions: 27279. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47115384450 · **Generation:** 2865 · **Legacy run:** 47115384450
**Main quote time:** 2026-12-03T13:28:43.503845+00:00 · **Legacy report time:** 2026-12-03T13:29:43.794607+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD | 3748.47 | 74.45 | -0.02% | 0.68x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 2 | NEAR/USD | 3.1766 | 71.15 | -0.77% | 3.00x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | CT/USD | 0.1435 | 59.82 | +0.69% | 0.37x | MODERATE 50/100 | EXTREME 94/100 | Do nothing |
| 4 | XAUT/USD | 3746 | 57.29 | +0.09% | 0.73x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 5 | INJ/USD | 6.087 | 52.35 | -1.95% | 5.86x | MODERATE 56/100 | HIGH 65/100 | Do nothing |
| 6 | SHX/USD | 0.003292 | 45.22 | +0.31% | 0.48x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 7 | XPL/USD | 0.04597 | 43.86 | -1.08% | 2.07x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 8 | BAT/USD | 0.07208 | 34.80 | +0.13% | 0.89x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |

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
