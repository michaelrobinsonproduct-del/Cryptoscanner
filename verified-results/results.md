# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T04:43:57.811766+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47268183012
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2f951f648b4ef6b71ee668075cb4be03dd12d8a7 (atomic ledger/results publication)
**Ledger generation:** 2952 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CT/USD | 0.1456 | 58.017 | 43.869 | +2.68% | +1.03% | 1.90x | 13.7 | 2026-12-04T04:43:53.415431+00:00 | Not calibrated | MODERATE 69/100 | HIGH 66/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09597 | 57.125 | 64.688 | +2.13% | -0.82% | 0.65x | 10.4 | 2026-12-04T04:43:53.415431+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | PEARL/USD | 1.5737 | 55.184 | 55.345 | +1.13% | +0.59% | 0.69x | 0.6 | 2026-12-04T04:43:53.415431+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TRIA/USD | 0.00256 | 50.222 | 29.316 | +2.03% | +1.18% | 2.89x | 31.2 | 2026-12-04T04:43:53.415431+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | FLR/USD | 0.004442 | 46.201 | 30.883 | +0.38% | +0.14% | 2.46x | 11.3 | 2026-12-04T04:43:53.415431+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 6 | WIF/USD | 0.1356 | 27.665 | 28.023 | +0.44% | +0.59% | 0.67x | 14.7 | 2026-12-04T04:43:53.415431+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 64.688 | 0.09597 | -0.82% | 0.65x |
| 2 | PEARL/USD | 55.345 | 1.5737 | +0.59% | 0.69x |
| 3 | CT/USD | 43.869 | 0.1456 | +1.03% | 1.90x |
| 4 | FLR/USD | 30.883 | 0.004442 | +0.14% | 2.46x |
| 5 | TRIA/USD | 29.316 | 0.00256 | +1.18% | 2.89x |
| 6 | WIF/USD | 28.023 | 0.1356 | +0.59% | 0.67x |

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

- Persisted scans: 2952; predictions: 27024; observations: 1790729.
- Matured sampled outcomes across 1/6/24/48h: 74363; gap abstentions: 29282. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47268183012 · **Generation:** 2952 · **Legacy run:** 47268183012
**Main quote time:** 2026-12-04T04:43:57.811766+00:00 · **Legacy report time:** 2026-12-04T04:44:38.218775+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1456 | 58.02 | +1.03% | 1.90x | STRONG 79/100 | HIGH 66/100 | Consider small entry |
| 2 | ALGO/USD | 0.09597 | 57.12 | -0.82% | 0.65x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | PEARL/USD | 1.5737 | 55.18 | +0.59% | 0.69x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 4 | TRIA/USD ⭐ | 0.00256 | 50.22 | +1.18% | 2.89x | STRONG 80/100 | VERY_HIGH 79/100 | Watch |
| 5 | FLR/USD ⭐ | 0.004442 | 46.20 | +0.14% | 2.46x | STRONG 73/100 | HIGH 66/100 | Watch |
| 6 | WIF/USD | 0.1356 | 27.67 | +0.59% | 0.67x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1458 | 63.73 | +1.03% | 1.90x | 3414 | STRONG 82/100 | HIGH 66/100 | Consider small entry |
| 2 | TRIA/USD ⭐ | 0.00256 | 57.94 | +1.18% | 2.89x | 2805 | STRONG 84/100 | VERY_HIGH 79/100 | Watch |
| 3 | FLR/USD ⭐ | 0.004442 | 35.16 | +0.14% | 2.46x | 3994 | STRONG 73/100 | HIGH 60/100 | Watch |
| 4 | POL/USD | 0.06841 | 32.47 | +0.18% | 1.87x | 5823 | MODERATE 51/100 | HIGH 60/100 | Watch |

**Same-run overlap:** CT/USD, TRIA/USD, FLR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
