# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T14:08:05.843464+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50816793381
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8d7f585e87c9854a3c20c88a3dc42dcf874c4b33 (atomic ledger/results publication)
**Ledger generation:** 4889 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENSO/USD | 0.3235 | 57.171 | 55.462 | +3.72% | -1.37% | 1.86x | 3.1 | 2026-12-21T14:08:03.183697+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 2 | PIEVERSE/USD | 3.826 | 55.493 | 35.435 | +1.55% | +1.01% | 7.57x | 17.5 | 2026-12-21T14:08:03.183697+00:00 | Not calibrated | STRONG 78/100 | HIGH 66/100 | Watch | WATCH |
| 3 | AUD/USD | 0.64864 | 44.809 | 39.102 | +0.35% | +0.07% | 1.54x | 1.2 | 2026-12-21T14:08:03.183697+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PROS/USD | 0.684 | 42.528 | 42.284 | +2.49% | +0.06% | 1.00x | 14.6 | 2026-12-21T14:08:03.183697+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04541 | 40.229 | 43.742 | +1.86% | +0.91% | 0.20x | 2.2 | 2026-12-21T14:08:03.183697+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | BILL/USD | 0.00359 | 40.090 | 42.129 | +3.43% | -0.08% | 0.84x | 25.2 | 2026-12-21T14:08:03.183697+00:00 | Not calibrated | WEAK 15/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 55.462 | 0.3235 | -1.37% | 1.86x |
| 2 | SKY/USD | 43.742 | 0.04541 | +0.91% | 0.20x |
| 3 | PROS/USD | 42.284 | 0.684 | +0.06% | 1.00x |
| 4 | BILL/USD | 42.129 | 0.00359 | -0.08% | 0.84x |
| 5 | AUD/USD | 39.102 | 0.64864 | +0.07% | 1.54x |
| 6 | PIEVERSE/USD | 35.435 | 3.826 | +1.01% | 7.57x |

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

- Persisted scans: 4889; predictions: 47852; observations: 2954076.
- Matured sampled outcomes across 1/6/24/48h: 141043; gap abstentions: 47535. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50816793381 · **Generation:** 4889 · **Legacy run:** 50816793381
**Main quote time:** 2026-12-21T14:08:05.843464+00:00 · **Legacy report time:** 2026-12-21T14:08:50.137036+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD | 0.3235 | 57.17 | -1.37% | 1.86x | MODERATE 49/100 | VERY_HIGH 77/100 | Do nothing |
| 2 | PIEVERSE/USD ⭐ | 3.826 | 55.49 | +1.01% | 7.57x | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 3 | AUD/USD ⭐ | 0.64864 | 44.81 | +0.07% | 1.54x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 4 | PROS/USD | 0.684 | 42.53 | +0.06% | 1.00x | WEAK 36/100 | VERY_HIGH 73/100 | Watch |
| 5 | SKY/USD | 0.04541 | 40.23 | +0.91% | 0.20x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 6 | BILL/USD | 0.00359 | 40.09 | -0.08% | 0.84x | WEAK 15/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.02723 | 83.80 | +1.28% | 4.86x | 3756 | STRONG 82/100 | VERY_HIGH 82/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 3.8353 | 56.58 | +1.01% | 7.57x | 2840 | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 3 | AUD/USD ⭐ | 0.64851 | 44.58 | +0.07% | 1.54x | 3840 | MODERATE 67/100 | HIGH 55/100 | Watch |
| 4 | DRIFT/USD | 0.005912 | 29.45 | +0.94% | 1.44x | 3223 | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, AUD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
