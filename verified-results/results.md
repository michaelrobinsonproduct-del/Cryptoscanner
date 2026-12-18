# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T10:12:02.300092+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50272336888
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 17aa5aa03c67e6b9deef6a63bd5db398291c4db3 (atomic ledger/results publication)
**Ledger generation:** 4579 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRV/USD | 0.35038 | 78.594 | 69.656 | +10.29% | -1.21% | 3.82x | 18.3 | 2026-12-18T10:11:56.034788+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 2 | HYPE/USD | 63.38 | 78.402 | 63.953 | +1.39% | -0.11% | 4.10x | 1.6 | 2026-12-18T10:11:56.034788+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | MON/USD | 0.00837 | 71.984 | 75.068 | +5.02% | +0.60% | 0.39x | 24.0 | 2026-12-18T10:11:56.034788+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10419 | 71.737 | 66.728 | +2.09% | +0.69% | 1.15x | 5.8 | 2026-12-18T10:11:56.034788+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 5 | LINK/USD | 7.50306 | 70.562 | 56.406 | +0.72% | -0.17% | 6.29x | 4.9 | 2026-12-18T10:11:56.034788+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CC/USD | 0.07453 | 58.911 | 51.026 | +1.83% | +0.11% | 1.73x | 2.7 | 2026-12-18T10:11:56.034788+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 7 | WLD/USD | 0.223 | 56.581 | 45.127 | +0.77% | +0.09% | 2.10x | 9.0 | 2026-12-18T10:11:56.034788+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2355 | 55.513 | 55.447 | +0.26% | -0.17% | 1.09x | 2.7 | 2026-12-18T10:11:56.034788+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 9 | AUD/USD | 0.64641 | 55.466 | 40.512 | +0.28% | -0.01% | 4.21x | 1.5 | 2026-12-18T10:11:56.034788+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 10 | QNT/USD | 115.68 | 49.685 | 40.507 | +0.26% | -0.11% | 1.97x | 4.3 | 2026-12-18T10:11:56.034788+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 11 | VVV/USD | 26.262 | 45.576 | 47.242 | +0.67% | +0.01% | 0.83x | 7.6 | 2026-12-18T10:11:56.034788+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |
| 12 | TRX/USD | 0.280394 | 43.363 | 46.210 | +0.78% | -0.02% | 0.72x | 0.4 | 2026-12-18T10:11:56.034788+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 75.068 | 0.00837 | +0.60% | 0.39x |
| 2 | DRV/USD | 69.656 | 0.35038 | -1.21% | 3.82x |
| 3 | ALGO/USD | 66.728 | 0.10419 | +0.69% | 1.15x |
| 4 | HYPE/USD | 63.953 | 63.38 | -0.11% | 4.10x |
| 5 | LINK/USD | 56.406 | 7.50306 | -0.17% | 6.29x |
| 6 | NEAR/USD | 55.447 | 2.2355 | -0.17% | 1.09x |
| 7 | CC/USD | 51.026 | 0.07453 | +0.11% | 1.73x |
| 8 | VVV/USD | 47.242 | 26.262 | +0.01% | 0.83x |
| 9 | TRX/USD | 46.210 | 0.280394 | -0.02% | 0.72x |
| 10 | WLD/USD | 45.127 | 0.223 | +0.09% | 2.10x |
| 11 | AUD/USD | 40.512 | 0.64641 | -0.01% | 4.21x |
| 12 | QNT/USD | 40.507 | 115.68 | -0.11% | 1.97x |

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

- Persisted scans: 4579; predictions: 44817; observations: 2767323.
- Matured sampled outcomes across 1/6/24/48h: 134060; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50272336888 · **Generation:** 4579 · **Legacy run:** 50272336888
**Main quote time:** 2026-12-18T10:12:02.300092+00:00 · **Legacy report time:** 2026-12-18T10:12:40.236451+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD | 0.35038 | 78.59 | -1.21% | 3.82x | MODERATE 64/100 | VERY_HIGH 76/100 | Do nothing |
| 2 | HYPE/USD | 63.38 | 78.40 | -0.11% | 4.10x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | MON/USD | 0.00837 | 71.98 | +0.60% | 0.39x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.10419 | 71.74 | +0.69% | 1.15x | STRONG 81/100 | HIGH 62/100 | Watch |
| 5 | LINK/USD | 7.50306 | 70.56 | -0.17% | 6.29x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | CC/USD ⭐ | 0.07453 | 58.91 | +0.11% | 1.73x | STRONG 74/100 | HIGH 55/100 | Watch |
| 7 | WLD/USD | 0.223 | 56.58 | +0.09% | 2.10x | STRONG 73/100 | HIGH 55/100 | Watch |
| 8 | NEAR/USD | 2.2355 | 55.51 | -0.17% | 1.09x | WEAK 38/100 | HIGH 68/100 | Watch |
| 9 | AUD/USD | 0.64641 | 55.47 | -0.01% | 4.21x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 10 | QNT/USD | 115.68 | 49.68 | -0.11% | 1.97x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 11 | VVV/USD | 26.262 | 45.58 | +0.01% | 0.83x | WEAK 43/100 | HIGH 62/100 | Watch |
| 12 | TRX/USD | 0.280394 | 43.36 | -0.02% | 0.72x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10408 | 76.53 | +0.69% | 1.15x | 11888 | STRONG 83/100 | HIGH 62/100 | Watch |
| 2 | CC/USD ⭐ | 0.07451 | 64.95 | +0.11% | 1.73x | 7289 | STRONG 77/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
