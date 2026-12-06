# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T01:55:32.922818+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47595056175
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 7e4c140da23b1b071b1d48774589661ca5e69603 (atomic ledger/results publication)
**Ledger generation:** 3187 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.07013 | 84.774 | 79.324 | +10.39% | +1.54% | 0.78x | 41.4 | 2026-12-06T01:55:26.991692+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 2 | XMR/USD | 253.69 | 82.007 | 67.089 | +2.49% | +0.68% | 2.15x | 10.7 | 2026-12-06T01:55:26.991692+00:00 | Not calibrated | STRONG 91/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 58.2 | 72.916 | 73.706 | +2.92% | +0.02% | 0.91x | 3.4 | 2026-12-06T01:55:26.991692+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 4 | HYPE/USD | 58.88 | 71.023 | 55.938 | +0.26% | +0.02% | 2.59x | 1.7 | 2026-12-06T01:55:26.991692+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LINK/USD | 7.33473 | 69.208 | 58.260 | +0.87% | -0.29% | 2.24x | 5.7 | 2026-12-06T01:55:26.991692+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | BNB/USD | 432.7 | 64.190 | 63.199 | +1.87% | +0.16% | 1.02x | 4.2 | 2026-12-06T01:55:26.991692+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XRP/USD | 0.74175 | 59.452 | 59.368 | +0.63% | -0.23% | 1.12x | 0.1 | 2026-12-06T01:55:26.991692+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0449428 | 58.116 | 61.233 | +1.02% | -0.31% | 0.84x | 1.8 | 2026-12-06T01:55:26.991692+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1344.06 | 56.473 | 60.698 | +1.22% | -0.24% | 0.70x | 5.7 | 2026-12-06T01:55:26.991692+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XBT/USD | 43306.6 | 56.464 | 59.524 | +0.65% | -0.34% | 0.87x | 0.0 | 2026-12-06T01:55:26.991692+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | TAO/USD | 145.9733 | 50.171 | 58.564 | +1.28% | -0.36% | 0.34x | 10.8 | 2026-12-06T01:55:26.991692+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5638 | 48.276 | 56.720 | +0.50% | -0.41% | 0.36x | 3.5 | 2026-12-06T01:55:26.991692+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 79.324 | 0.07013 | +1.54% | 0.78x |
| 2 | SOL/USD | 73.706 | 58.2 | +0.02% | 0.91x |
| 3 | XMR/USD | 67.089 | 253.69 | +0.68% | 2.15x |
| 4 | BNB/USD | 63.199 | 432.7 | +0.16% | 1.02x |
| 5 | XDG/USD | 61.233 | 0.0449428 | -0.31% | 0.84x |
| 6 | ETH/USD | 60.698 | 1344.06 | -0.24% | 0.70x |
| 7 | XBT/USD | 59.524 | 43306.6 | -0.34% | 0.87x |
| 8 | XRP/USD | 59.368 | 0.74175 | -0.23% | 1.12x |
| 9 | TAO/USD | 58.564 | 145.9733 | -0.36% | 0.34x |
| 10 | LINK/USD | 58.260 | 7.33473 | -0.29% | 2.24x |
| 11 | SUI/USD | 56.720 | 0.5638 | -0.41% | 0.36x |
| 12 | HYPE/USD | 55.938 | 58.88 | +0.02% | 2.59x |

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

- Persisted scans: 3187; predictions: 29205; observations: 1932855.
- Matured sampled outcomes across 1/6/24/48h: 81542; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 451 (sampled only; not a success-rate estimate).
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

**Writer:** 47595056175 · **Generation:** 3187 · **Legacy run:** 47595056175
**Main quote time:** 2026-12-06T01:55:32.922818+00:00 · **Legacy report time:** 2026-12-06T01:55:58.588948+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.07013 | 84.77 | +1.54% | 0.78x | MODERATE 57/100 | VERY_HIGH 84/100 | Watch |
| 2 | XMR/USD ⭐ | 253.69 | 82.01 | +0.68% | 2.15x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | SOL/USD | 58.2 | 72.92 | +0.02% | 0.91x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 4 | HYPE/USD | 58.88 | 71.02 | +0.02% | 2.59x | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | LINK/USD | 7.33473 | 69.21 | -0.29% | 2.24x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | BNB/USD ⭐ | 432.7 | 64.19 | +0.16% | 1.02x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 7 | XRP/USD | 0.74175 | 59.45 | -0.23% | 1.12x | WEAK 40/100 | HIGH 68/100 | Watch |
| 8 | XDG/USD | 0.0449428 | 58.12 | -0.31% | 0.84x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | ETH/USD | 1344.06 | 56.47 | -0.24% | 0.70x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XBT/USD | 43306.6 | 56.46 | -0.34% | 0.87x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | TAO/USD | 145.9733 | 50.17 | -0.36% | 0.34x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | SUI/USD | 0.5638 | 48.28 | -0.41% | 0.36x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 253.58 | 72.98 | +0.68% | 2.15x | 15783 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 2 | BNB/USD ⭐ | 432.7 | 69.16 | +0.16% | 1.02x | 15971 | STRONG 70/100 | HIGH 62/100 | Watch |
| 3 | XCN/USD | 0.002605 | 68.26 | +0.19% | 1.05x | 6188 | MODERATE 49/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** XMR/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
