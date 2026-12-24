# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T18:20:17.957669+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51641756127
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7340afaa629379f0ddf176b79a8ff488838b6b46 (atomic ledger/results publication)
**Ledger generation:** 5299 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 769.45 | 96.704 | 97.594 | +8.11% | -1.15% | 1.49x | 4.8 | 2026-12-24T18:20:11.472924+00:00 | Not calibrated | MODERATE 68/100 | HIGH 65/100 | Watch | WATCH |
| 2 | XBT/USD | 48953.4 | 93.893 | 83.981 | +4.15% | -0.62% | 2.30x | 0.1 | 2026-12-24T18:20:11.472924+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XMR/USD | 391 | 90.980 | 74.685 | +3.38% | +0.26% | 3.35x | 7.9 | 2026-12-24T18:20:11.472924+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.81134 | 89.397 | 87.837 | +4.79% | -0.37% | 1.34x | 1.4 | 2026-12-24T18:20:11.472924+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1559.39 | 84.424 | 70.965 | +2.29% | -0.31% | 2.53x | 0.1 | 2026-12-24T18:20:11.472924+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.003009 | 83.699 | 89.189 | +7.77% | -1.38% | 1.14x | 6.6 | 2026-12-24T18:20:11.472924+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 7 | XLM/USD | 0.119018 | 81.555 | 70.030 | +3.30% | -0.69% | 4.63x | 0.9 | 2026-12-24T18:20:11.472924+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 60.72 | 79.465 | 72.635 | +2.64% | -0.12% | 1.74x | 1.6 | 2026-12-24T18:20:11.472924+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | VVV/USD | 33.346 | 77.617 | 70.490 | +2.92% | -0.08% | 1.75x | 9.9 | 2026-12-24T18:20:11.472924+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XDG/USD | 0.050189 | 75.246 | 60.740 | +0.91% | -0.10% | 4.15x | 1.2 | 2026-12-24T18:20:11.472924+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 11 | WLFI/USD | 0.00697 | 67.320 | 69.065 | +6.90% | +0.14% | 0.75x | 14.3 | 2026-12-24T18:20:11.472924+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | CC/USD | 0.08213 | 67.054 | 61.959 | +3.96% | -0.75% | 1.88x | 1.2 | 2026-12-24T18:20:11.472924+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.594 | 769.45 | -1.15% | 1.49x |
| 2 | PUMP/USD | 89.189 | 0.003009 | -1.38% | 1.14x |
| 3 | XRP/USD | 87.837 | 0.81134 | -0.37% | 1.34x |
| 4 | XBT/USD | 83.981 | 48953.4 | -0.62% | 2.30x |
| 5 | XMR/USD | 74.685 | 391 | +0.26% | 3.35x |
| 6 | SOL/USD | 72.635 | 60.72 | -0.12% | 1.74x |
| 7 | ETH/USD | 70.965 | 1559.39 | -0.31% | 2.53x |
| 8 | VVV/USD | 70.490 | 33.346 | -0.08% | 1.75x |
| 9 | XLM/USD | 70.030 | 0.119018 | -0.69% | 4.63x |
| 10 | WLFI/USD | 69.065 | 0.00697 | +0.14% | 0.75x |
| 11 | CC/USD | 61.959 | 0.08213 | -0.75% | 1.88x |
| 12 | XDG/USD | 60.740 | 0.050189 | -0.10% | 4.15x |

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

- Persisted scans: 5299; predictions: 51330; observations: 3200109.
- Matured sampled outcomes across 1/6/24/48h: 151988; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1122 (sampled only; not a success-rate estimate).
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

**Writer:** 51641756127 · **Generation:** 5299 · **Legacy run:** 51641756127
**Main quote time:** 2026-12-24T18:20:17.957669+00:00 · **Legacy report time:** 2026-12-24T18:20:41.376758+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 769.45 | 96.70 | -1.15% | 1.49x | MODERATE 68/100 | HIGH 65/100 | Watch |
| 2 | XBT/USD | 48953.4 | 93.89 | -0.62% | 2.30x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | XMR/USD ⭐ | 391 | 90.98 | +0.26% | 3.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD | 0.81134 | 89.40 | -0.37% | 1.34x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1559.39 | 84.42 | -0.31% | 2.53x | STRONG 72/100 | HIGH 61/100 | Watch |
| 6 | PUMP/USD | 0.003009 | 83.70 | -1.38% | 1.14x | MODERATE 52/100 | VERY_HIGH 72/100 | Do nothing |
| 7 | XLM/USD | 0.119018 | 81.56 | -0.69% | 4.63x | STRONG 71/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 60.72 | 79.47 | -0.12% | 1.74x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | VVV/USD | 33.346 | 77.62 | -0.08% | 1.75x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 10 | XDG/USD | 0.050189 | 75.25 | -0.10% | 4.15x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 11 | WLFI/USD | 0.00697 | 67.32 | +0.14% | 0.75x | MODERATE 49/100 | VERY_HIGH 80/100 | Watch |
| 12 | CC/USD | 0.08213 | 67.05 | -0.75% | 1.88x | MODERATE 54/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 391.88 | 89.82 | +0.26% | 3.35x | 11932 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
