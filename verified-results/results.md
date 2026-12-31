# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T13:41:39.191461+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52974027803
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a9ff43900c9ac2bc8ea5269b0c0bc5b81b728272 (atomic ledger/results publication)
**Ledger generation:** 6055 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DASH/USD | 36.348 | 109.911 | 90.320 | +6.23% | +0.92% | 3.00x | 7.7 | 2026-12-31T13:41:30.267338+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.08175 | 102.609 | 94.482 | +11.09% | +0.49% | 1.57x | 11.0 | 2026-12-31T13:41:30.267338+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 1058.85 | 98.428 | 97.875 | +8.78% | -0.05% | 1.08x | 4.3 | 2026-12-31T13:41:30.267338+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 4 | CC/USD | 0.10308 | 98.034 | 93.441 | +5.91% | -1.13% | 2.03x | 5.8 | 2026-12-31T13:41:30.267338+00:00 | Not calibrated | STRONG 79/100 | HIGH 65/100 | Watch | WATCH |
| 5 | HYPE/USD | 70.82 | 88.223 | 98.588 | +7.03% | -0.32% | 0.13x | 2.8 | 2026-12-31T13:41:30.267338+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.003733 | 83.279 | 94.692 | +7.21% | -1.87% | 0.79x | 5.3 | 2026-12-31T13:41:30.267338+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 7 | LTC/USD | 41.62 | 78.008 | 79.246 | +3.64% | +0.00% | 0.88x | 2.4 | 2026-12-31T13:41:30.267338+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.6523 | 77.085 | 80.132 | +4.05% | -0.15% | 0.77x | 6.4 | 2026-12-31T13:41:30.267338+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ETH/USD | 1635 | 76.664 | 72.722 | +2.54% | +0.03% | 1.38x | 0.1 | 2026-12-31T13:41:30.267338+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SOL/USD | 62.64 | 75.962 | 80.763 | +3.79% | +0.45% | 0.29x | 1.6 | 2026-12-31T13:41:30.267338+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XBT/USD | 50834.7 | 67.417 | 67.424 | +1.78% | -0.14% | 1.07x | 0.0 | 2026-12-31T13:41:30.267338+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5719 | 66.658 | 74.049 | +2.97% | +0.07% | 0.23x | 3.5 | 2026-12-31T13:41:30.267338+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.588 | 70.82 | -0.32% | 0.13x |
| 2 | ZEC/USD | 97.875 | 1058.85 | -0.05% | 1.08x |
| 3 | PUMP/USD | 94.692 | 0.003733 | -1.87% | 0.79x |
| 4 | STRK/USD | 94.482 | 0.08175 | +0.49% | 1.57x |
| 5 | CC/USD | 93.441 | 0.10308 | -1.13% | 2.03x |
| 6 | DASH/USD | 90.320 | 36.348 | +0.92% | 3.00x |
| 7 | SOL/USD | 80.763 | 62.64 | +0.45% | 0.29x |
| 8 | NEAR/USD | 80.132 | 2.6523 | -0.15% | 0.77x |
| 9 | LTC/USD | 79.246 | 41.62 | +0.00% | 0.88x |
| 10 | SUI/USD | 74.049 | 0.5719 | +0.07% | 0.23x |
| 11 | ETH/USD | 72.722 | 1635 | +0.03% | 1.38x |
| 12 | XBT/USD | 67.424 | 50834.7 | -0.14% | 1.07x |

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

- Persisted scans: 6055; predictions: 58680; observations: 3656817.
- Matured sampled outcomes across 1/6/24/48h: 180572; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1259 (sampled only; not a success-rate estimate).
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

**Writer:** 52974027803 · **Generation:** 6055 · **Legacy run:** 52974027803
**Main quote time:** 2026-12-31T13:41:39.191461+00:00 · **Legacy report time:** 2026-12-31T13:42:28.186090+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD ⭐ | 36.348 | 109.91 | +0.92% | 3.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.08175 | 102.61 | +0.49% | 1.57x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ZEC/USD | 1058.85 | 98.43 | -0.05% | 1.08x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 4 | CC/USD | 0.10308 | 98.03 | -1.13% | 2.03x | STRONG 79/100 | HIGH 65/100 | Watch |
| 5 | HYPE/USD | 70.82 | 88.22 | -0.32% | 0.13x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 6 | PUMP/USD | 0.003733 | 83.28 | -1.87% | 0.79x | MODERATE 47/100 | VERY_HIGH 72/100 | Do nothing |
| 7 | LTC/USD | 41.62 | 78.01 | +0.00% | 0.88x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 8 | NEAR/USD | 2.6523 | 77.09 | -0.15% | 0.77x | WEAK 44/100 | HIGH 68/100 | Watch |
| 9 | ETH/USD | 1635 | 76.66 | +0.03% | 1.38x | STRONG 73/100 | HIGH 55/100 | Watch |
| 10 | SOL/USD | 62.64 | 75.96 | +0.45% | 0.29x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 11 | XBT/USD | 50834.7 | 67.42 | -0.14% | 1.07x | WEAK 44/100 | HIGH 68/100 | Watch |
| 12 | SUI/USD | 0.5719 | 66.66 | +0.07% | 0.23x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD ⭐ | 36.343 | 93.22 | +0.92% | 3.00x | 6295 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.08166 | 88.74 | +0.49% | 1.57x | 20354 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | LIGHTER/USD | 2.5 | 87.00 | +0.20% | 2.84x | 7469 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | ADA/USD | 0.130312 | 83.51 | +0.10% | 2.23x | 9844 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** DASH/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
