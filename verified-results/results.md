# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T11:41:11.138830+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49104507267
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 583c9691351aa1bd01afd81743e2c0b1a039eb07 (atomic ledger/results publication)
**Ledger generation:** 4000 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TNSR/USD | 0.01694 | 90.501 | 71.337 | +6.07% | +0.83% | 3.68x | 5.9 | 2026-12-13T11:41:04.142542+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.78255 | 73.706 | 58.751 | +0.69% | -0.01% | 6.68x | 2.2 | 2026-12-13T11:41:04.142542+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 60.84 | 68.895 | 71.390 | +2.61% | -0.15% | 0.82x | 3.3 | 2026-12-13T11:41:04.142542+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1475.21 | 65.263 | 63.467 | +1.21% | -0.21% | 1.29x | 0.1 | 2026-12-13T11:41:04.142542+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 40.38 | 59.209 | 63.249 | +1.36% | +0.02% | 0.58x | 2.5 | 2026-12-13T11:41:04.142542+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 57.69 | 58.191 | 61.490 | +1.05% | +0.02% | 0.66x | 1.7 | 2026-12-13T11:41:04.142542+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | UNI/USD | 3.9425 | 57.437 | 65.023 | +4.12% | -0.12% | 0.30x | 7.1 | 2026-12-13T11:41:04.142542+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ZEC/USD | 719.15 | 54.763 | 58.877 | +0.72% | -0.27% | 0.72x | 2.4 | 2026-12-13T11:41:04.142542+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XLM/USD | 0.124677 | 48.484 | 51.989 | +1.44% | -0.13% | 0.71x | 1.4 | 2026-12-13T11:41:04.142542+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | AVAX/USD | 5.857 | 43.694 | 50.453 | +2.45% | -0.20% | 0.43x | 3.4 | 2026-12-13T11:41:04.142542+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | LINK/USD | 7.22168 | 41.003 | 51.670 | +1.33% | -0.33% | 0.10x | 3.0 | 2026-12-13T11:41:04.142542+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.124028 | 33.941 | 39.664 | +0.47% | -0.23% | 0.54x | 6.0 | 2026-12-13T11:41:04.142542+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 71.390 | 60.84 | -0.15% | 0.82x |
| 2 | TNSR/USD | 71.337 | 0.01694 | +0.83% | 3.68x |
| 3 | UNI/USD | 65.023 | 3.9425 | -0.12% | 0.30x |
| 4 | ETH/USD | 63.467 | 1475.21 | -0.21% | 1.29x |
| 5 | LTC/USD | 63.249 | 40.38 | +0.02% | 0.58x |
| 6 | SOL/USD | 61.490 | 57.69 | +0.02% | 0.66x |
| 7 | ZEC/USD | 58.877 | 719.15 | -0.27% | 0.72x |
| 8 | XRP/USD | 58.751 | 0.78255 | -0.01% | 6.68x |
| 9 | XLM/USD | 51.989 | 0.124677 | -0.13% | 0.71x |
| 10 | LINK/USD | 51.670 | 7.22168 | -0.33% | 0.10x |
| 11 | AVAX/USD | 50.453 | 5.857 | -0.20% | 0.43x |
| 12 | ADA/USD | 39.664 | 0.124028 | -0.23% | 0.54x |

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

- Persisted scans: 4000; predictions: 38228; observations: 2420356.
- Matured sampled outcomes across 1/6/24/48h: 112063; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 941 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49104507267 · **Generation:** 4000 · **Legacy run:** 49104507267
**Main quote time:** 2026-12-13T11:41:11.138830+00:00 · **Legacy report time:** 2026-12-13T11:42:01.250339+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TNSR/USD ⭐ | 0.01694 | 90.50 | +0.83% | 3.68x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | XRP/USD | 0.78255 | 73.71 | -0.01% | 6.68x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 60.84 | 68.89 | -0.15% | 0.82x | WEAK 39/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1475.21 | 65.26 | -0.21% | 1.29x | WEAK 43/100 | HIGH 61/100 | Watch |
| 5 | LTC/USD | 40.38 | 59.21 | +0.02% | 0.58x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 57.69 | 58.19 | +0.02% | 0.66x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | UNI/USD | 3.9425 | 57.44 | -0.12% | 0.30x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ZEC/USD | 719.15 | 54.76 | -0.27% | 0.72x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XLM/USD | 0.124677 | 48.48 | -0.13% | 0.71x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | AVAX/USD | 5.857 | 43.69 | -0.20% | 0.43x | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | LINK/USD | 7.22168 | 41.00 | -0.33% | 0.10x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ADA/USD | 0.124028 | 33.94 | -0.23% | 0.54x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TNSR/USD ⭐ | 0.01694 | 81.56 | +0.83% | 3.68x | 7868 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** TNSR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
