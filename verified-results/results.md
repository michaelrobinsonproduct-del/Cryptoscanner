# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T04:01:57.751806+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53085005322
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 569e4d23237ae00616b42f743f7b4be627a53d5b (atomic ledger/results publication)
**Ledger generation:** 6115 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 35.094 | 67.096 | 57.182 | +1.02% | -1.02% | 9.58x | 10.0 | 2027-01-01T04:01:52.002670+00:00 | Not calibrated | MODERATE 64/100 | HIGH 65/100 | Watch | WATCH |
| 2 | XMR/USD | 397.84 | 57.228 | 45.785 | +0.56% | -0.18% | 2.23x | 10.6 | 2027-01-01T04:01:52.002670+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 3 | TAO/USD | 153.286 | 56.665 | 53.204 | +0.52% | -0.18% | 1.44x | 10.8 | 2027-01-01T04:01:52.002670+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 4 | SOL/USD | 59.95 | 56.167 | 56.744 | +0.37% | -0.13% | 1.01x | 1.7 | 2027-01-01T04:01:52.002670+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 5 | STRK/USD | 0.07846 | 50.217 | 58.041 | +1.71% | +0.19% | 0.12x | 17.9 | 2027-01-01T04:01:52.002670+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | MON/USD | 0.00887 | 48.868 | 48.832 | +2.42% | +0.45% | 0.78x | 11.3 | 2027-01-01T04:01:52.002670+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003557 | 48.776 | 38.252 | +0.68% | +0.31% | 1.90x | 2.8 | 2027-01-01T04:01:52.002670+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 8 | ONDO/USD | 0.13785 | 44.980 | 51.362 | +2.61% | +0.31% | 0.20x | 9.4 | 2027-01-01T04:01:52.002670+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | BNB/USD | 464.82 | 38.058 | 37.523 | +0.41% | -0.02% | 1.06x | 1.9 | 2027-01-01T04:01:52.002670+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.728e-06 | 37.888 | 40.107 | +0.35% | +0.13% | 0.71x | 2.7 | 2027-01-01T04:01:52.002670+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5247 | 33.975 | 41.066 | +0.61% | -0.02% | 0.30x | 1.9 | 2027-01-01T04:01:52.002670+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 58.041 | 0.07846 | +0.19% | 0.12x |
| 2 | VVV/USD | 57.182 | 35.094 | -1.02% | 9.58x |
| 3 | SOL/USD | 56.744 | 59.95 | -0.13% | 1.01x |
| 4 | TAO/USD | 53.204 | 153.286 | -0.18% | 1.44x |
| 5 | ONDO/USD | 51.362 | 0.13785 | +0.31% | 0.20x |
| 6 | MON/USD | 48.832 | 0.00887 | +0.45% | 0.78x |
| 7 | XMR/USD | 45.785 | 397.84 | -0.18% | 2.23x |
| 8 | DOT/USD | 41.066 | 0.5247 | -0.02% | 0.30x |
| 9 | PEPE/USD | 40.107 | 3.728e-06 | +0.13% | 0.71x |
| 10 | PENGU/USD | 38.252 | 0.003557 | +0.31% | 1.90x |
| 11 | BNB/USD | 37.523 | 464.82 | -0.02% | 1.06x |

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

- Persisted scans: 6115; predictions: 59284; observations: 3693133.
- Matured sampled outcomes across 1/6/24/48h: 183623; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1369 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53085005322 · **Generation:** 6115 · **Legacy run:** 53085005322
**Main quote time:** 2027-01-01T04:01:57.751806+00:00 · **Legacy report time:** 2027-01-01T04:02:47.243411+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 35.094 | 67.10 | -1.02% | 9.58x | MODERATE 64/100 | HIGH 65/100 | Watch |
| 2 | XMR/USD | 397.84 | 57.23 | -0.18% | 2.23x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 3 | TAO/USD | 153.286 | 56.67 | -0.18% | 1.44x | WEAK 43/100 | HIGH 67/100 | Watch |
| 4 | SOL/USD | 59.95 | 56.17 | -0.13% | 1.01x | WEAK 38/100 | HIGH 68/100 | Watch |
| 5 | STRK/USD | 0.07846 | 50.22 | +0.19% | 0.12x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 6 | MON/USD | 0.00887 | 48.87 | +0.45% | 0.78x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 7 | PENGU/USD ⭐ | 0.003557 | 48.78 | +0.31% | 1.90x | STRONG 79/100 | HIGH 60/100 | Consider small entry |
| 8 | ONDO/USD | 0.13785 | 44.98 | +0.31% | 0.20x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | BNB/USD | 464.82 | 38.06 | -0.02% | 1.06x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | PEPE/USD | 3.728e-06 | 37.89 | +0.13% | 0.71x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 11 | DOT/USD | 0.5247 | 33.98 | -0.02% | 0.30x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD | 0.006828 | 83.05 | +3.04% | 2.11x | 3873 | STRONG 87/100 | EXTREME 89/100 | Do nothing |
| 2 | PENGU/USD ⭐ | 0.003557 | 46.98 | +0.31% | 1.90x | 3298 | STRONG 78/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
