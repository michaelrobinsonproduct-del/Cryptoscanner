# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T14:56:11.910990+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51963652805
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 06328d10df0b0c3b6f2f3508b3fdbd2c52a2b8d9 (atomic ledger/results publication)
**Ledger generation:** 5483 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00917 | 70.882 | 70.533 | +6.63% | +0.33% | 0.87x | 10.9 | 2026-12-26T14:56:08.242283+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 2 | TAO/USD | 177.7553 | 68.023 | 67.417 | +2.32% | -0.25% | 1.18x | 7.6 | 2026-12-26T14:56:08.242283+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 3 | VVV/USD | 33.195 | 64.702 | 47.964 | +2.31% | +0.35% | 3.03x | 7.2 | 2026-12-26T14:56:08.242283+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 4.2921 | 59.181 | 65.986 | +6.89% | -0.44% | 0.54x | 21.8 | 2026-12-26T14:56:08.242283+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.108495 | 54.172 | 61.359 | +3.55% | +0.33% | 0.11x | 5.6 | 2026-12-26T14:56:08.242283+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DCR/USD | 7.686 | 50.249 | 30.984 | +1.07% | +0.85% | 12.50x | 14.3 | 2026-12-26T14:56:08.242283+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | CC/USD | 0.09022 | 43.670 | 44.976 | +1.70% | -0.46% | 1.10x | 10.0 | 2026-12-26T14:56:08.242283+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | AI/USD | 0.01205 | 33.641 | 34.606 | +1.09% | -1.23% | 1.52x | 8.3 | 2026-12-26T14:56:08.242283+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 77/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.533 | 0.00917 | +0.33% | 0.87x |
| 2 | TAO/USD | 67.417 | 177.7553 | -0.25% | 1.18x |
| 3 | PIEVERSE/USD | 65.986 | 4.2921 | -0.44% | 0.54x |
| 4 | CAP/USD | 61.359 | 0.108495 | +0.33% | 0.11x |
| 5 | VVV/USD | 47.964 | 33.195 | +0.35% | 3.03x |
| 6 | CC/USD | 44.976 | 0.09022 | -0.46% | 1.10x |
| 7 | AI/USD | 34.606 | 0.01205 | -1.23% | 1.52x |
| 8 | DCR/USD | 30.984 | 7.686 | +0.85% | 12.50x |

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

- Persisted scans: 5483; predictions: 53100; observations: 3311057.
- Matured sampled outcomes across 1/6/24/48h: 159969; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51963652805 · **Generation:** 5483 · **Legacy run:** 51963652805
**Main quote time:** 2026-12-26T14:56:11.910990+00:00 · **Legacy report time:** 2026-12-26T14:56:37.589809+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00917 | 70.88 | +0.33% | 0.87x | MODERATE 60/100 | VERY_HIGH 80/100 | Watch |
| 2 | TAO/USD | 177.7553 | 68.02 | -0.25% | 1.18x | WEAK 44/100 | HIGH 68/100 | Watch |
| 3 | VVV/USD ⭐ | 33.195 | 64.70 | +0.35% | 3.03x | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 4 | PIEVERSE/USD | 4.2921 | 59.18 | -0.44% | 0.54x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 5 | CAP/USD | 0.108495 | 54.17 | +0.33% | 0.11x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | DCR/USD ⭐ | 7.686 | 50.25 | +0.85% | 12.50x | STRONG 85/100 | VERY_HIGH 73/100 | Watch |
| 7 | CC/USD | 0.09022 | 43.67 | -0.46% | 1.10x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 8 | AI/USD | 0.01205 | 33.64 | -1.23% | 1.52x | WEAK 37/100 | VERY_HIGH 77/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 33.195 | 62.05 | +0.35% | 3.03x | 3005 | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 2 | DCR/USD ⭐ | 7.697 | 41.15 | +0.85% | 12.50x | 1880 | STRONG 81/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** VVV/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
