# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T01:08:23.132495+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53226402076
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c4aa0279cc9355fc081526b9416296e0cbdec4da (atomic ledger/results publication)
**Ledger generation:** 6202 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 7.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5975 | 65.784 | 53.452 | +0.44% | +0.37% | 2.05x | 9.2 | 2027-01-02T01:08:20.959263+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZAMA/USD | 0.03717 | 47.646 | 51.108 | +2.94% | -0.43% | 0.87x | 5.4 | 2027-01-02T01:08:20.959263+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 3 | FARTCOIN/USD | 0.06745 | 39.828 | 51.146 | +0.30% | -1.08% | 0.41x | 11.9 | 2027-01-02T01:08:20.959263+00:00 | Not calibrated | WEAK 20/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | POPCAT/USD | 0.03061 | 35.549 | 42.632 | +2.14% | -0.52% | 0.55x | 16.4 | 2027-01-02T01:08:20.959263+00:00 | Not calibrated | WEAK 18/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | XPL/USD | 0.02291 | 29.668 | 32.354 | +0.79% | +0.75% | 0.36x | 8.8 | 2027-01-02T01:08:20.959263+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | ACU/USD | 0.1082 | 22.022 | 27.353 | +0.65% | +0.47% | 0.23x | 18.5 | 2027-01-02T01:08:20.959263+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | RUNE/USD | 0.4532 | 18.748 | 27.531 | +1.09% | +0.07% | 0.09x | 22.1 | 2027-01-02T01:08:20.959263+00:00 | Not calibrated | WEAK 19/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 53.452 | 2.5975 | +0.37% | 2.05x |
| 2 | FARTCOIN/USD | 51.146 | 0.06745 | -1.08% | 0.41x |
| 3 | ZAMA/USD | 51.108 | 0.03717 | -0.43% | 0.87x |
| 4 | POPCAT/USD | 42.632 | 0.03061 | -0.52% | 0.55x |
| 5 | XPL/USD | 32.354 | 0.02291 | +0.75% | 0.36x |
| 6 | RUNE/USD | 27.531 | 0.4532 | +0.07% | 0.09x |
| 7 | ACU/USD | 27.353 | 0.1082 | +0.47% | 0.23x |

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

- Persisted scans: 6202; predictions: 60264; observations: 3745851.
- Matured sampled outcomes across 1/6/24/48h: 187900; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 0; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53226402076 · **Generation:** 6202 · **Legacy run:** 53226402076
**Main quote time:** 2027-01-02T01:08:23.132495+00:00 · **Legacy report time:** 2027-01-02T01:09:08.990979+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5975 | 65.78 | +0.37% | 2.05x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | ZAMA/USD | 0.03717 | 47.65 | -0.43% | 0.87x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 3 | FARTCOIN/USD | 0.06745 | 39.83 | -1.08% | 0.41x | WEAK 20/100 | EXTREME 86/100 | Do nothing |
| 4 | POPCAT/USD | 0.03061 | 35.55 | -0.52% | 0.55x | WEAK 18/100 | EXTREME 87/100 | Do nothing |
| 5 | XPL/USD | 0.02291 | 29.67 | +0.75% | 0.36x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 6 | ACU/USD | 0.1082 | 22.02 | +0.47% | 0.23x | WEAK 36/100 | VERY_HIGH 81/100 | Watch |
| 7 | RUNE/USD | 0.4532 | 18.75 | +0.07% | 0.09x | WEAK 19/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6102 | 53.44 | +0.37% | 2.05x | 23324 | STRONG 87/100 | HIGH 61/100 | Consider small entry |
| 2 | ZBCN/USD | 0.001286 | 39.29 | +1.43% | 1.31x | 2291 | MODERATE 65/100 | HIGH 67/100 | Watch |

**Same-run overlap:** NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
