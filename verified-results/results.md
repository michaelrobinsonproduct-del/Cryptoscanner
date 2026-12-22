# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T11:55:06.644573+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51049933340
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9bb56a2965f5fd53b77b4bfc18d7db233d466d0d (atomic ledger/results publication)
**Ledger generation:** 5013 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 579; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.1551 | 90.971 | 86.302 | +5.02% | -0.87% | 1.90x | 7.7 | 2026-12-22T11:54:58.693266+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.1022 | 89.842 | 89.858 | +6.03% | -1.67% | 1.83x | 14.7 | 2026-12-22T11:54:58.693266+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | WLD/USD | 0.2517 | 75.789 | 72.016 | +5.27% | -2.25% | 5.96x | 8.0 | 2026-12-22T11:54:58.693266+00:00 | Not calibrated | MODERATE 68/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | CC/USD | 0.08454 | 74.758 | 70.722 | +5.33% | +0.13% | 1.34x | 9.5 | 2026-12-22T11:54:58.693266+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XBT/USD | 45335.2 | 59.387 | 60.238 | +0.75% | -0.14% | 0.98x | 0.0 | 2026-12-22T11:54:58.693266+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ZEC/USD | 615.5 | 54.656 | 60.161 | +1.03% | -0.18% | 0.54x | 4.1 | 2026-12-22T11:54:58.693266+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | HYPE/USD | 65.92 | 53.800 | 61.538 | +1.15% | -0.18% | 0.32x | 3.0 | 2026-12-22T11:54:58.693266+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | LTC/USD | 42.1 | 49.746 | 56.521 | +1.06% | -0.17% | 0.41x | 2.4 | 2026-12-22T11:54:58.693266+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | INJ/USD | 4.922 | 48.413 | 33.920 | +0.35% | -0.10% | 12.87x | 10.2 | 2026-12-22T11:54:58.693266+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | TRX/USD | 0.278644 | 47.919 | 49.212 | +0.43% | -0.10% | 0.92x | 1.8 | 2026-12-22T11:54:58.693266+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0478513 | 41.643 | 44.014 | +0.33% | -0.09% | 0.81x | 0.0 | 2026-12-22T11:54:58.693266+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | BCH/USD | 178.07 | 39.031 | 41.280 | +0.92% | +0.12% | 0.72x | 3.4 | 2026-12-22T11:54:58.693266+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 89.858 | 0.1022 | -1.67% | 1.83x |
| 2 | ONDO/USD | 86.302 | 0.1551 | -0.87% | 1.90x |
| 3 | WLD/USD | 72.016 | 0.2517 | -2.25% | 5.96x |
| 4 | CC/USD | 70.722 | 0.08454 | +0.13% | 1.34x |
| 5 | HYPE/USD | 61.538 | 65.92 | -0.18% | 0.32x |
| 6 | XBT/USD | 60.238 | 45335.2 | -0.14% | 0.98x |
| 7 | ZEC/USD | 60.161 | 615.5 | -0.18% | 0.54x |
| 8 | LTC/USD | 56.521 | 42.1 | -0.17% | 0.41x |
| 9 | TRX/USD | 49.212 | 0.278644 | -0.10% | 0.92x |
| 10 | XDG/USD | 44.014 | 0.0478513 | -0.09% | 0.81x |
| 11 | BCH/USD | 41.280 | 178.07 | +0.12% | 0.72x |
| 12 | INJ/USD | 33.920 | 4.922 | -0.10% | 12.87x |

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

- Persisted scans: 5013; predictions: 48811; observations: 3028724.
- Matured sampled outcomes across 1/6/24/48h: 142944; gap abstentions: 48854. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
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

**Writer:** 51049933340 · **Generation:** 5013 · **Legacy run:** 51049933340
**Main quote time:** 2026-12-22T11:55:06.644573+00:00 · **Legacy report time:** 2026-12-22T11:55:45.041229+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.1551 | 90.97 | -0.87% | 1.90x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.1022 | 89.84 | -1.67% | 1.83x | MODERATE 60/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | WLD/USD ⭐ | 0.2517 | 75.79 | -2.25% | 5.96x | STRONG 78/100 | HIGH 65/100 | Do nothing |
| 4 | CC/USD | 0.08454 | 74.76 | +0.13% | 1.34x | STRONG 72/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD | 45335.2 | 59.39 | -0.14% | 0.98x | WEAK 35/100 | HIGH 68/100 | Watch |
| 6 | ZEC/USD | 615.5 | 54.66 | -0.18% | 0.54x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | HYPE/USD | 65.92 | 53.80 | -0.18% | 0.32x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | LTC/USD | 42.1 | 49.75 | -0.17% | 0.41x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | INJ/USD | 4.922 | 48.41 | -0.10% | 12.87x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |
| 10 | TRX/USD | 0.278644 | 47.92 | -0.10% | 0.92x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 11 | XDG/USD | 0.0478513 | 41.64 | -0.09% | 0.81x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 12 | BCH/USD | 178.07 | 39.03 | +0.12% | 0.72x | WEAK 40/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2515 | 86.84 | +1.13% | 5.44x | 6269 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** WLD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
