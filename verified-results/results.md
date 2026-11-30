# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T11:29:34.670470+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46409053868
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 62ad3f83f83e559ad8e26ceb916bc7c13f427a58 (atomic ledger/results publication)
**Ledger generation:** 2438 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 773.03 | 84.449 | 73.889 | +3.01% | +0.25% | 1.93x | 4.4 | 2026-11-30T11:29:27.992987+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0583038 | 79.796 | 65.226 | +1.51% | -0.09% | 2.67x | 0.7 | 2026-11-30T11:29:27.992987+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04917 | 72.716 | 64.346 | +4.95% | -1.33% | 2.75x | 8.1 | 2026-11-30T11:29:27.992987+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 4 | ETH/USD | 1662.22 | 68.188 | 58.219 | +0.46% | -0.20% | 2.10x | 0.1 | 2026-11-30T11:29:27.992987+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SHIB/USD | 3.689e-06 | 65.353 | 50.217 | +2.79% | +0.03% | 3.26x | 5.4 | 2026-11-30T11:29:27.992987+00:00 | Not calibrated | STRONG 78/100 | HIGH 60/100 | Watch | WATCH |
| 6 | XCN/USD | 0.00329 | 59.273 | 67.508 | +11.90% | -0.30% | 0.33x | 30.4 | 2026-11-30T11:29:27.992987+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | XRP/USD | 0.94077 | 58.602 | 57.201 | +0.32% | +0.00% | 1.14x | 0.1 | 2026-11-30T11:29:27.992987+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 8 | DOT/USD | 0.6439 | 57.211 | 46.445 | +2.09% | +0.00% | 2.08x | 1.6 | 2026-11-30T11:29:27.992987+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.9962 | 57.134 | 63.140 | +1.43% | -0.19% | 0.49x | 3.7 | 2026-11-30T11:29:27.992987+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XLM/USD | 0.123357 | 51.208 | 52.860 | +1.10% | +0.12% | 0.77x | 1.3 | 2026-11-30T11:29:27.992987+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 2.871 | 48.407 | 24.190 | +0.35% | +1.84% | 10.91x | 24.4 | 2026-11-30T11:29:27.992987+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 12 | ADA/USD | 0.144772 | 45.543 | 45.441 | +0.45% | +0.13% | 0.94x | 5.7 | 2026-11-30T11:29:27.992987+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 73.889 | 773.03 | +0.25% | 1.93x |
| 2 | XCN/USD | 67.508 | 0.00329 | -0.30% | 0.33x |
| 3 | XDG/USD | 65.226 | 0.0583038 | -0.09% | 2.67x |
| 4 | SKY/USD | 64.346 | 0.04917 | -1.33% | 2.75x |
| 5 | NEAR/USD | 63.140 | 2.9962 | -0.19% | 0.49x |
| 6 | ETH/USD | 58.219 | 1662.22 | -0.20% | 2.10x |
| 7 | XRP/USD | 57.201 | 0.94077 | +0.00% | 1.14x |
| 8 | XLM/USD | 52.860 | 0.123357 | +0.12% | 0.77x |
| 9 | SHIB/USD | 50.217 | 3.689e-06 | +0.03% | 3.26x |
| 10 | DOT/USD | 46.445 | 0.6439 | +0.00% | 2.08x |
| 11 | ADA/USD | 45.441 | 0.144772 | +0.13% | 0.94x |
| 12 | LIGHTER/USD | 24.190 | 2.871 | +1.84% | 10.91x |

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

- Persisted scans: 2438; predictions: 21602; observations: 1477150.
- Matured sampled outcomes across 1/6/24/48h: 55743; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46409053868 · **Generation:** 2438 · **Legacy run:** 46409053868
**Main quote time:** 2026-11-30T11:29:34.670470+00:00 · **Legacy report time:** 2026-11-30T11:30:41.410167+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 773.03 | 84.45 | +0.25% | 1.93x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD | 0.0583038 | 79.80 | -0.09% | 2.67x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | SKY/USD | 0.04917 | 72.72 | -1.33% | 2.75x | MODERATE 66/100 | VERY_HIGH 70/100 | Do nothing |
| 4 | ETH/USD | 1662.22 | 68.19 | -0.20% | 2.10x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | SHIB/USD ⭐ | 3.689e-06 | 65.35 | +0.03% | 3.26x | STRONG 88/100 | HIGH 60/100 | Watch |
| 6 | XCN/USD | 0.00329 | 59.27 | -0.30% | 0.33x | WEAK 25/100 | EXTREME 88/100 | Do nothing |
| 7 | XRP/USD | 0.94077 | 58.60 | +0.00% | 1.14x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 8 | DOT/USD ⭐ | 0.6439 | 57.21 | +0.00% | 2.08x | STRONG 84/100 | HIGH 60/100 | Watch |
| 9 | NEAR/USD ⭐ | 2.9962 | 57.13 | -0.19% | 0.49x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 10 | XLM/USD | 0.123357 | 51.21 | +0.12% | 0.77x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 11 | LIGHTER/USD | 2.871 | 48.41 | +1.84% | 10.91x | MODERATE 69/100 | VERY_HIGH 72/100 | Watch |
| 12 | ADA/USD | 0.144772 | 45.54 | +0.13% | 0.94x | WEAK 43/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.9931 | 70.47 | +0.21% | 5.67x | 12128 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SHIB/USD ⭐ | 3.681e-06 | 65.70 | +0.22% | 3.60x | 2413 | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 3 | 2Z/USD | 0.01623 | 61.13 | +0.74% | 1.97x | 1481 | STRONG 71/100 | VERY_HIGH 73/100 | Watch |
| 4 | DOT/USD ⭐ | 0.643 | 56.33 | +0.19% | 1.01x | 8209 | MODERATE 63/100 | HIGH 67/100 | Watch |

**Same-run overlap:** SHIB/USD, DOT/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
