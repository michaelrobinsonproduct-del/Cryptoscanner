# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T08:16:59.980850+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46605142546
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 990e821e12a0b49f7cc369871392b694ffa29a76 (atomic ledger/results publication)
**Ledger generation:** 2561 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2554 | 89.044 | 75.771 | +3.76% | -0.35% | 6.72x | 11.1 | 2026-12-01T08:16:50.648791+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ADA/USD | 0.150136 | 78.815 | 64.625 | +2.01% | -0.16% | 3.49x | 2.2 | 2026-12-01T08:16:50.648791+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002914 | 74.029 | 78.752 | +3.96% | -0.68% | 0.87x | 3.4 | 2026-12-01T08:16:50.648791+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1697.79 | 70.608 | 69.408 | +2.06% | -0.23% | 1.23x | 0.1 | 2026-12-01T08:16:50.648791+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XBT/USD | 60544.5 | 67.525 | 66.825 | +1.69% | -0.13% | 1.14x | 0.0 | 2026-12-01T08:16:50.648791+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6771 | 67.405 | 61.786 | +1.18% | -0.38% | 1.75x | 3.0 | 2026-12-01T08:16:50.648791+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SYRUP/USD | 0.07563 | 64.704 | 70.724 | +7.98% | -0.98% | 0.89x | 13.2 | 2026-12-01T08:16:50.648791+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | TRUMP/USD | 0.7787 | 64.405 | 62.955 | +4.43% | -0.15% | 1.22x | 10.3 | 2026-12-01T08:16:50.648791+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | HYPE/USD | 68.68 | 64.113 | 61.584 | +1.04% | -0.52% | 1.51x | 1.5 | 2026-12-01T08:16:50.648791+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.95155 | 60.472 | 61.759 | +1.03% | -0.29% | 1.01x | 0.8 | 2026-12-01T08:16:50.648791+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ONDO/USD | 0.28348 | 57.974 | 44.925 | +1.41% | -0.39% | 9.21x | 0.4 | 2026-12-01T08:16:50.648791+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XAUT/USD | 3635.3 | 56.782 | 42.593 | +0.63% | -0.16% | 136.64x | 0.3 | 2026-12-01T08:16:50.648791+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 78.752 | 0.002914 | -0.68% | 0.87x |
| 2 | NEAR/USD | 75.771 | 3.2554 | -0.35% | 6.72x |
| 3 | SYRUP/USD | 70.724 | 0.07563 | -0.98% | 0.89x |
| 4 | ETH/USD | 69.408 | 1697.79 | -0.23% | 1.23x |
| 5 | XBT/USD | 66.825 | 60544.5 | -0.13% | 1.14x |
| 6 | ADA/USD | 64.625 | 0.150136 | -0.16% | 3.49x |
| 7 | TRUMP/USD | 62.955 | 0.7787 | -0.15% | 1.22x |
| 8 | SUI/USD | 61.786 | 0.6771 | -0.38% | 1.75x |
| 9 | XRP/USD | 61.759 | 0.95155 | -0.29% | 1.01x |
| 10 | HYPE/USD | 61.584 | 68.68 | -0.52% | 1.51x |
| 11 | ONDO/USD | 44.925 | 0.28348 | -0.39% | 9.21x |
| 12 | XAUT/USD | 42.593 | 3635.3 | -0.16% | 136.64x |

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

- Persisted scans: 2561; predictions: 22928; observations: 1552154.
- Matured sampled outcomes across 1/6/24/48h: 60508; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46605142546 · **Generation:** 2561 · **Legacy run:** 46605142546
**Main quote time:** 2026-12-01T08:16:59.980850+00:00 · **Legacy report time:** 2026-12-01T08:17:55.804515+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.2554 | 89.04 | -0.35% | 6.72x | STRONG 70/100 | HIGH 67/100 | Watch |
| 2 | ADA/USD | 0.150136 | 78.81 | -0.16% | 3.49x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | PUMP/USD | 0.002914 | 74.03 | -0.68% | 0.87x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1697.79 | 70.61 | -0.23% | 1.23x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD | 60544.5 | 67.52 | -0.13% | 1.14x | WEAK 44/100 | HIGH 68/100 | Watch |
| 6 | SUI/USD | 0.6771 | 67.41 | -0.38% | 1.75x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 7 | SYRUP/USD | 0.07563 | 64.70 | -0.98% | 0.89x | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing |
| 8 | TRUMP/USD | 0.7787 | 64.41 | -0.15% | 1.22x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 9 | HYPE/USD | 68.68 | 64.11 | -0.52% | 1.51x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.95155 | 60.47 | -0.29% | 1.01x | WEAK 40/100 | HIGH 68/100 | Watch |
| 11 | ONDO/USD | 0.28348 | 57.97 | -0.39% | 9.21x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 12 | XAUT/USD | 3635.3 | 56.78 | -0.16% | 136.64x | MODERATE 58/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD | 0.1473 | 91.40 | +1.82% | 1.24x | 14978 | MODERATE 66/100 | VERY_HIGH 84/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
