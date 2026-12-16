# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T18:57:02.536735+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49876595733
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b6afbd72cd2045b707580f988c1d5f58fc009342 (atomic ledger/results publication)
**Ledger generation:** 4411 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.614e-06 | 96.424 | 74.882 | +4.54% | +2.06% | 2.12x | 5.5 | 2026-12-16T18:56:54.177360+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1001 | 92.522 | 66.681 | +3.84% | +2.97% | 2.10x | 10.0 | 2026-12-16T18:56:54.177360+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SENT/USD | 0.024702 | 91.821 | 69.693 | +8.93% | +1.43% | 7.16x | 12.6 | 2026-12-16T18:56:54.177360+00:00 | Not calibrated | STRONG 96/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | FARTCOIN/USD | 0.06145 | 89.084 | 72.276 | +5.66% | +2.27% | 1.54x | 9.8 | 2026-12-16T18:56:54.177360+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | WLD/USD | 0.2018 | 88.988 | 73.247 | +8.38% | +2.08% | 1.54x | 10.0 | 2026-12-16T18:56:54.177360+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Consider small entry | WATCH |
| 6 | ZEC/USD | 625.45 | 85.399 | 61.705 | +1.37% | +1.74% | 3.54x | 5.8 | 2026-12-16T18:56:54.177360+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | FIL/USD | 0.3896 | 80.615 | 55.274 | +3.87% | +2.07% | 3.34x | 7.7 | 2026-12-16T18:56:54.177360+00:00 | Not calibrated | STRONG 95/100 | HIGH 60/100 | Consider small entry | WATCH |
| 8 | TAO/USD | 149.7528 | 80.543 | 75.675 | +3.70% | +1.93% | 0.52x | 10.4 | 2026-12-16T18:56:54.177360+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ZRO/USD | 0.639 | 69.725 | 61.395 | +5.97% | +2.56% | 0.55x | 31.3 | 2026-12-16T18:56:54.177360+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | AVAX/USD | 5.561 | 68.630 | 46.631 | +1.29% | +1.40% | 8.45x | 5.4 | 2026-12-16T18:56:54.177360+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 11 | LTC/USD | 40.82 | 68.354 | 56.168 | +0.52% | +1.17% | 1.64x | 4.9 | 2026-12-16T18:56:54.177360+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 12 | HYPE/USD | 63.12 | 66.448 | 66.508 | +1.76% | +0.72% | 0.63x | 1.6 | 2026-12-16T18:56:54.177360+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 75.675 | 149.7528 | +1.93% | 0.52x |
| 2 | PEPE/USD | 74.882 | 3.614e-06 | +2.06% | 2.12x |
| 3 | WLD/USD | 73.247 | 0.2018 | +2.08% | 1.54x |
| 4 | FARTCOIN/USD | 72.276 | 0.06145 | +2.27% | 1.54x |
| 5 | SENT/USD | 69.693 | 0.024702 | +1.43% | 7.16x |
| 6 | ENA/USD | 66.681 | 0.1001 | +2.97% | 2.10x |
| 7 | HYPE/USD | 66.508 | 63.12 | +0.72% | 0.63x |
| 8 | ZEC/USD | 61.705 | 625.45 | +1.74% | 3.54x |
| 9 | ZRO/USD | 61.395 | 0.639 | +2.56% | 0.55x |
| 10 | LTC/USD | 56.168 | 40.82 | +1.17% | 1.64x |
| 11 | FIL/USD | 55.274 | 0.3896 | +2.07% | 3.34x |
| 12 | AVAX/USD | 46.631 | 5.561 | +1.40% | 8.45x |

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

- Persisted scans: 4411; predictions: 42817; observations: 2666664.
- Matured sampled outcomes across 1/6/24/48h: 126011; gap abstentions: 40231. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49876595733 · **Generation:** 4411 · **Legacy run:** 49876595733
**Main quote time:** 2026-12-16T18:57:02.536735+00:00 · **Legacy report time:** 2026-12-16T18:57:41.585965+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.614e-06 | 96.42 | +2.06% | 2.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1001 | 92.52 | +2.97% | 2.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SENT/USD ⭐ | 0.024702 | 91.82 | +1.43% | 7.16x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 4 | FARTCOIN/USD ⭐ | 0.06145 | 89.08 | +2.27% | 1.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | WLD/USD ⭐ | 0.2018 | 88.99 | +2.08% | 1.54x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 6 | ZEC/USD | 625.45 | 85.40 | +1.74% | 3.54x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 7 | FIL/USD ⭐ | 0.3896 | 80.61 | +2.07% | 3.34x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 8 | TAO/USD | 149.7528 | 80.54 | +1.93% | 0.52x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 9 | ZRO/USD | 0.639 | 69.73 | +2.56% | 0.55x | MODERATE 55/100 | EXTREME 87/100 | Do nothing |
| 10 | AVAX/USD | 5.561 | 68.63 | +1.40% | 8.45x | STRONG 89/100 | HIGH 55/100 | Watch |
| 11 | LTC/USD | 40.82 | 68.35 | +1.17% | 1.64x | STRONG 79/100 | HIGH 55/100 | Watch |
| 12 | HYPE/USD | 63.12 | 66.45 | +0.72% | 0.63x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.62e-06 | 94.16 | +2.06% | 2.12x | 4921 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1001 | 89.35 | +2.97% | 2.10x | 4945 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FARTCOIN/USD ⭐ | 0.06141 | 83.54 | +2.27% | 1.54x | 3197 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 4 | FIL/USD ⭐ | 0.3896 | 82.49 | +2.07% | 3.34x | 1909 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 5 | WLD/USD ⭐ | 0.2005 | 80.30 | +2.08% | 1.54x | 3953 | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 6 | SENT/USD ⭐ | 0.024702 | 79.13 | +1.43% | 7.16x | 2193 | STRONG 100/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** PEPE/USD, ENA/USD, SENT/USD, FARTCOIN/USD, WLD/USD, FIL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
