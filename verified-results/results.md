# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T16:18:14.826787+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52996816260
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6679417b624fa798666c99ab4cff221514fdfd47 (atomic ledger/results publication)
**Ledger generation:** 6066 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.49 | 93.612 | 87.963 | +5.02% | -0.68% | 1.91x | 4.3 | 2026-12-31T16:18:06.576994+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STRK/USD | 0.07719 | 93.430 | 83.415 | +4.89% | -1.00% | 3.47x | 11.7 | 2026-12-31T16:18:06.576994+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ZEC/USD | 1008.05 | 86.075 | 76.266 | +3.56% | -1.04% | 3.83x | 7.3 | 2026-12-31T16:18:06.576994+00:00 | Not calibrated | STRONG 73/100 | HIGH 65/100 | Watch | WATCH |
| 4 | POPCAT/USD | 0.02671 | 76.968 | 52.817 | +5.82% | +5.54% | 0.92x | 41.4 | 2026-12-31T16:18:06.576994+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 99/100 | Do nothing | WATCH |
| 5 | LTC/USD | 40.33 | 70.734 | 56.723 | +0.42% | -0.20% | 3.46x | 2.5 | 2026-12-31T16:18:06.576994+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ATOM/USD | 0.9558 | 66.961 | 55.384 | +4.37% | -0.68% | 5.42x | 15.7 | 2026-12-31T16:18:06.576994+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | PAXG/USD | 3546.17 | 64.146 | 49.352 | +1.12% | -0.04% | 5.99x | 1.8 | 2026-12-31T16:18:06.576994+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.003591 | 61.258 | 66.897 | +3.13% | -0.14% | 0.51x | 11.1 | 2026-12-31T16:18:06.576994+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | DRV/USD | 0.32237 | 58.253 | 48.304 | +3.69% | -1.01% | 2.65x | 23.3 | 2026-12-31T16:18:06.576994+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | GRASS/USD | 0.3454 | 52.167 | 63.473 | +4.67% | -0.75% | 0.24x | 8.7 | 2026-12-31T16:18:06.576994+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | ACU/USD | 0.1102 | 51.942 | 63.946 | +4.85% | -2.21% | 0.91x | 9.1 | 2026-12-31T16:18:06.576994+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 12 | AUD/USD | 0.64896 | 43.130 | 38.936 | +0.28% | +0.02% | 1.41x | 1.2 | 2026-12-31T16:18:06.576994+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 87.963 | 69.49 | -0.68% | 1.91x |
| 2 | STRK/USD | 83.415 | 0.07719 | -1.00% | 3.47x |
| 3 | ZEC/USD | 76.266 | 1008.05 | -1.04% | 3.83x |
| 4 | PUMP/USD | 66.897 | 0.003591 | -0.14% | 0.51x |
| 5 | ACU/USD | 63.946 | 0.1102 | -2.21% | 0.91x |
| 6 | GRASS/USD | 63.473 | 0.3454 | -0.75% | 0.24x |
| 7 | LTC/USD | 56.723 | 40.33 | -0.20% | 3.46x |
| 8 | ATOM/USD | 55.384 | 0.9558 | -0.68% | 5.42x |
| 9 | POPCAT/USD | 52.817 | 0.02671 | +5.54% | 0.92x |
| 10 | PAXG/USD | 49.352 | 3546.17 | -0.04% | 5.99x |
| 11 | DRV/USD | 48.304 | 0.32237 | -1.01% | 2.65x |
| 12 | AUD/USD | 38.936 | 0.64896 | +0.02% | 1.41x |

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

- Persisted scans: 6066; predictions: 58812; observations: 3663473.
- Matured sampled outcomes across 1/6/24/48h: 181207; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1276 (sampled only; not a success-rate estimate).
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

**Writer:** 52996816260 · **Generation:** 6066 · **Legacy run:** 52996816260
**Main quote time:** 2026-12-31T16:18:14.826787+00:00 · **Legacy report time:** 2026-12-31T16:19:01.873733+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 69.49 | 93.61 | -0.68% | 1.91x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD | 0.07719 | 93.43 | -1.00% | 3.47x | STRONG 72/100 | HIGH 67/100 | Watch |
| 3 | ZEC/USD | 1008.05 | 86.07 | -1.04% | 3.83x | STRONG 73/100 | HIGH 65/100 | Watch |
| 4 | POPCAT/USD | 0.02671 | 76.97 | +5.54% | 0.92x | MODERATE 53/100 | EXTREME 99/100 | Do nothing |
| 5 | LTC/USD | 40.33 | 70.73 | -0.20% | 3.46x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | ATOM/USD | 0.9558 | 66.96 | -0.68% | 5.42x | MODERATE 58/100 | VERY_HIGH 72/100 | Watch |
| 7 | PAXG/USD | 3546.17 | 64.15 | -0.04% | 5.99x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | PUMP/USD | 0.003591 | 61.26 | -0.14% | 0.51x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | DRV/USD | 0.32237 | 58.25 | -1.01% | 2.65x | MODERATE 49/100 | VERY_HIGH 82/100 | Watch |
| 10 | GRASS/USD | 0.3454 | 52.17 | -0.75% | 0.24x | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | ACU/USD | 0.1102 | 51.94 | -2.21% | 0.91x | WEAK 31/100 | VERY_HIGH 77/100 | Do nothing |
| 12 | AUD/USD | 0.64896 | 43.13 | +0.02% | 1.41x | MODERATE 57/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
