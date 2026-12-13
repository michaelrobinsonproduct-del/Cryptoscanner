# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T10:26:08.615161+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49097570988
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fadb145c53513ca7d89e3e7e01f50b3f94a50e02 (atomic ledger/results publication)
**Ledger generation:** 3995 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1479.57 | 80.108 | 65.561 | +1.51% | -0.09% | 3.50x | 0.1 | 2026-12-13T10:26:01.138821+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ICNT/USD | 0.308 | 79.605 | 68.478 | +8.76% | -0.77% | 5.04x | 22.8 | 2026-12-13T10:26:01.138821+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | KAS/USD | 0.02458 | 78.206 | 75.011 | +10.32% | +0.24% | 1.20x | 16.3 | 2026-12-13T10:26:01.138821+00:00 | Not calibrated | MODERATE 69/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78277 | 74.268 | 59.460 | +0.72% | -0.04% | 3.65x | 1.1 | 2026-12-13T10:26:01.138821+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 47900.4 | 73.976 | 59.367 | +0.63% | -0.08% | 5.71x | 0.0 | 2026-12-13T10:26:01.138821+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 6 | UNI/USD | 3.9741 | 69.909 | 72.016 | +4.95% | -0.07% | 0.82x | 5.0 | 2026-12-13T10:26:01.138821+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 4.5565 | 69.764 | 70.229 | +6.75% | -0.10% | 1.01x | 15.4 | 2026-12-13T10:26:01.138821+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | XDG/USD | 0.04846 | 68.393 | 53.501 | +1.89% | -0.02% | 34.20x | 0.9 | 2026-12-13T10:26:01.138821+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 9 | VVV/USD | 23.453 | 66.695 | 71.745 | +5.32% | -0.08% | 0.53x | 6.8 | 2026-12-13T10:26:01.138821+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | HYPE/USD | 60.87 | 65.240 | 72.009 | +2.66% | +0.07% | 0.29x | 3.3 | 2026-12-13T10:26:01.138821+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.5151 | 63.907 | 64.273 | +1.69% | -0.22% | 1.07x | 5.2 | 2026-12-13T10:26:01.138821+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SOL/USD | 57.77 | 60.662 | 62.472 | +1.19% | -0.05% | 0.84x | 1.7 | 2026-12-13T10:26:01.138821+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | KAS/USD | 75.011 | 0.02458 | +0.24% | 1.20x |
| 2 | UNI/USD | 72.016 | 3.9741 | -0.07% | 0.82x |
| 3 | HYPE/USD | 72.009 | 60.87 | +0.07% | 0.29x |
| 4 | VVV/USD | 71.745 | 23.453 | -0.08% | 0.53x |
| 5 | PIEVERSE/USD | 70.229 | 4.5565 | -0.10% | 1.01x |
| 6 | ICNT/USD | 68.478 | 0.308 | -0.77% | 5.04x |
| 7 | ETH/USD | 65.561 | 1479.57 | -0.09% | 3.50x |
| 8 | NEAR/USD | 64.273 | 2.5151 | -0.22% | 1.07x |
| 9 | SOL/USD | 62.472 | 57.77 | -0.05% | 0.84x |
| 10 | XRP/USD | 59.460 | 0.78277 | -0.04% | 3.65x |
| 11 | XBT/USD | 59.367 | 47900.4 | -0.08% | 5.71x |
| 12 | XDG/USD | 53.501 | 0.04846 | -0.02% | 34.20x |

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

- Persisted scans: 3995; predictions: 38168; observations: 2417346.
- Matured sampled outcomes across 1/6/24/48h: 111811; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 933 (sampled only; not a success-rate estimate).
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

**Writer:** 49097570988 · **Generation:** 3995 · **Legacy run:** 49097570988
**Main quote time:** 2026-12-13T10:26:08.615161+00:00 · **Legacy report time:** 2026-12-13T10:27:01.569507+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1479.57 | 80.11 | -0.09% | 3.50x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | ICNT/USD | 0.308 | 79.61 | -0.77% | 5.04x | MODERATE 60/100 | VERY_HIGH 78/100 | Watch |
| 3 | KAS/USD ⭐ | 0.02458 | 78.21 | +0.24% | 1.20x | STRONG 79/100 | HIGH 68/100 | Watch |
| 4 | XRP/USD | 0.78277 | 74.27 | -0.04% | 3.65x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 47900.4 | 73.98 | -0.08% | 5.71x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 6 | UNI/USD | 3.9741 | 69.91 | -0.07% | 0.82x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | PIEVERSE/USD | 4.5565 | 69.76 | -0.10% | 1.01x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |
| 8 | XDG/USD | 0.04846 | 68.39 | -0.02% | 34.20x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 9 | VVV/USD | 23.453 | 66.69 | -0.08% | 0.53x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 10 | HYPE/USD | 60.87 | 65.24 | +0.07% | 0.29x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 11 | NEAR/USD | 2.5151 | 63.91 | -0.22% | 1.07x | WEAK 42/100 | HIGH 68/100 | Watch |
| 12 | SOL/USD | 57.77 | 60.66 | -0.05% | 0.84x | WEAK 35/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.02459 | 76.41 | +0.24% | 1.20x | 4289 | STRONG 73/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** KAS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
