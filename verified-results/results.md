# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T23:26:29.602836+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49177997972
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 687304a6cc1caad7566b45ea6b45a2df2c7adcc8 (atomic ledger/results publication)
**Ledger generation:** 4050 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 370 | 106.855 | 82.447 | +7.40% | +1.88% | 3.41x | 33.6 | 2026-12-13T23:26:21.019649+00:00 | Not calibrated | STRONG 95/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | KAS/USD | 0.02407 | 78.811 | 71.467 | +8.03% | -0.41% | 1.94x | 16.6 | 2026-12-13T23:26:21.019649+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ETH/USD | 1472.43 | 76.051 | 62.132 | +1.02% | -0.22% | 3.11x | 0.1 | 2026-12-13T23:26:21.019649+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.5031 | 74.495 | 61.465 | +1.21% | -0.39% | 9.34x | 4.0 | 2026-12-13T23:26:21.019649+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 61.45 | 74.135 | 78.874 | +3.64% | -0.34% | 0.70x | 3.3 | 2026-12-13T23:26:21.019649+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | VVV/USD | 23.445 | 64.940 | 72.839 | +5.29% | -0.04% | 0.23x | 8.1 | 2026-12-13T23:26:21.019649+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | LTC/USD | 39.98 | 61.365 | 53.829 | +0.35% | -0.05% | 1.78x | 5.0 | 2026-12-13T23:26:21.019649+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.78639 | 60.718 | 62.405 | +1.19% | -0.21% | 0.94x | 1.8 | 2026-12-13T23:26:21.019649+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TRX/USD | 0.27637 | 55.285 | 43.278 | +1.33% | -0.01% | 2.20x | 2.0 | 2026-12-13T23:26:21.019649+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 10 | SOL/USD | 57.52 | 53.212 | 59.403 | +0.75% | -0.19% | 0.48x | 1.7 | 2026-12-13T23:26:21.019649+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ZEC/USD | 723.4 | 50.822 | 61.873 | +1.32% | -0.33% | 0.06x | 4.7 | 2026-12-13T23:26:21.019649+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PEPE/USD | 3.624e-06 | 42.251 | 52.380 | +2.52% | -0.25% | 0.11x | 2.8 | 2026-12-13T23:26:21.019649+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 82.447 | 370 | +1.88% | 3.41x |
| 2 | HYPE/USD | 78.874 | 61.45 | -0.34% | 0.70x |
| 3 | VVV/USD | 72.839 | 23.445 | -0.04% | 0.23x |
| 4 | KAS/USD | 71.467 | 0.02407 | -0.41% | 1.94x |
| 5 | XRP/USD | 62.405 | 0.78639 | -0.21% | 0.94x |
| 6 | ETH/USD | 62.132 | 1472.43 | -0.22% | 3.11x |
| 7 | ZEC/USD | 61.873 | 723.4 | -0.33% | 0.06x |
| 8 | NEAR/USD | 61.465 | 2.5031 | -0.39% | 9.34x |
| 9 | SOL/USD | 59.403 | 57.52 | -0.19% | 0.48x |
| 10 | LTC/USD | 53.829 | 39.98 | -0.05% | 1.78x |
| 11 | PEPE/USD | 52.380 | 3.624e-06 | -0.25% | 0.11x |
| 12 | TRX/USD | 43.278 | 0.27637 | -0.01% | 2.20x |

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

- Persisted scans: 4050; predictions: 38828; observations: 2450456.
- Matured sampled outcomes across 1/6/24/48h: 114535; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 974 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49177997972 · **Generation:** 4050 · **Legacy run:** 49177997972
**Main quote time:** 2026-12-13T23:26:29.602836+00:00 · **Legacy report time:** 2026-12-13T23:27:23.836731+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 370 | 106.85 | +1.88% | 3.41x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | KAS/USD | 0.02407 | 78.81 | -0.41% | 1.94x | MODERATE 54/100 | VERY_HIGH 72/100 | Watch |
| 3 | ETH/USD | 1472.43 | 76.05 | -0.22% | 3.11x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 2.5031 | 74.49 | -0.39% | 9.34x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 61.45 | 74.13 | -0.34% | 0.70x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 6 | VVV/USD | 23.445 | 64.94 | -0.04% | 0.23x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 7 | LTC/USD | 39.98 | 61.36 | -0.05% | 1.78x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.78639 | 60.72 | -0.21% | 0.94x | WEAK 35/100 | HIGH 68/100 | Watch |
| 9 | TRX/USD | 0.27637 | 55.28 | -0.01% | 2.20x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 10 | SOL/USD | 57.52 | 53.21 | -0.19% | 0.48x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ZEC/USD | 723.4 | 50.82 | -0.33% | 0.06x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PEPE/USD | 3.624e-06 | 42.25 | -0.25% | 0.11x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 369.13 | 98.17 | +1.88% | 3.41x | 9698 | STRONG 100/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
