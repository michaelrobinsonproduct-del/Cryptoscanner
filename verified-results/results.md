# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T01:46:39.382733+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52203776957
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0cad0eb0d68abb679a9011d0c46456e2c2bca565 (atomic ledger/results publication)
**Ledger generation:** 5625 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.3584 | 47.612 | 34.144 | +2.06% | +0.21% | 2.24x | 25.7 | 2026-12-28T01:46:36.125649+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | GWEI/USD | 0.016701 | 42.993 | 27.303 | +1.13% | +0.14% | 16.36x | 23.4 | 2026-12-28T01:46:36.125649+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04431 | 23.923 | 32.202 | +0.59% | -0.16% | 0.25x | 6.8 | 2026-12-28T01:46:36.125649+00:00 | Not calibrated | WEAK 17/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | ICNT/USD | 0.23 | 21.956 | 26.743 | +1.77% | +0.09% | 0.48x | 34.7 | 2026-12-28T01:46:36.125649+00:00 | Not calibrated | WEAK 21/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | RIVER/USD | 34.144 | 1.3584 | +0.21% | 2.24x |
| 2 | SKY/USD | 32.202 | 0.04431 | -0.16% | 0.25x |
| 3 | GWEI/USD | 27.303 | 0.016701 | +0.14% | 16.36x |
| 4 | ICNT/USD | 26.743 | 0.23 | +0.09% | 0.48x |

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

- Persisted scans: 5625; predictions: 54284; observations: 3396795.
- Matured sampled outcomes across 1/6/24/48h: 165000; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52203776957 · **Generation:** 5625 · **Legacy run:** 52203776957
**Main quote time:** 2026-12-28T01:46:39.382733+00:00 · **Legacy report time:** 2026-12-28T01:47:13.406095+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.3584 | 47.61 | +0.21% | 2.24x | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 2 | GWEI/USD ⭐ | 0.016701 | 42.99 | +0.14% | 16.36x | MODERATE 66/100 | VERY_HIGH 79/100 | Watch |
| 3 | SKY/USD | 0.04431 | 23.92 | -0.16% | 0.25x | WEAK 17/100 | EXTREME 88/100 | Do nothing |
| 4 | ICNT/USD | 0.23 | 21.96 | +0.09% | 0.48x | WEAK 21/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.3584 | 53.86 | +0.21% | 2.24x | 2897 | STRONG 82/100 | VERY_HIGH 72/100 | Watch |
| 2 | GWEI/USD ⭐ | 0.016701 | 33.28 | +0.14% | 16.36x | 1282 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** RIVER/USD, GWEI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
