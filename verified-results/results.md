# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T19:33:11.729931+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51652381315
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ef35bc5a96270dc6eeb663de916b67dd7c2eb2e8 (atomic ledger/results publication)
**Ledger generation:** 5305 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 752.59 | 96.510 | 91.733 | +5.74% | -0.20% | 1.58x | 6.9 | 2026-12-24T19:33:03.187801+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002992 | 83.731 | 88.361 | +7.16% | +0.23% | 0.42x | 6.7 | 2026-12-24T19:33:03.187801+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ETH/USD | 1536.16 | 75.082 | 60.298 | +0.76% | -0.02% | 2.49x | 0.1 | 2026-12-24T19:33:03.187801+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 33.178 | 75.002 | 63.501 | +2.40% | -0.16% | 2.23x | 16.6 | 2026-12-24T19:33:03.187801+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 5 | XBT/USD | 48399.1 | 73.539 | 75.757 | +2.97% | +0.01% | 0.78x | 0.0 | 2026-12-24T19:33:03.187801+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 6 | CC/USD | 0.08231 | 70.480 | 63.801 | +4.19% | -0.17% | 1.75x | 1.2 | 2026-12-24T19:33:03.187801+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79626 | 65.983 | 74.378 | +2.84% | -0.40% | 0.36x | 1.0 | 2026-12-24T19:33:03.187801+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | MON/USD | 0.00879 | 58.774 | 64.960 | +5.14% | +0.57% | 0.10x | 11.4 | 2026-12-24T19:33:03.187801+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | HYPE/USD | 68.49 | 56.959 | 57.239 | +0.53% | +0.47% | 0.74x | 2.9 | 2026-12-24T19:33:03.187801+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 59.81 | 56.173 | 61.855 | +1.10% | +0.00% | 0.43x | 1.7 | 2026-12-24T19:33:03.187801+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | GBP/USD | 1.27929 | 48.566 | 57.421 | +0.35% | +0.00% | 0.11x | 0.1 | 2026-12-24T19:33:03.187801+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRX/USD | 0.286386 | 45.356 | 45.352 | +0.73% | -0.06% | 1.03x | 2.0 | 2026-12-24T19:33:03.187801+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 91.733 | 752.59 | -0.20% | 1.58x |
| 2 | PUMP/USD | 88.361 | 0.002992 | +0.23% | 0.42x |
| 3 | XBT/USD | 75.757 | 48399.1 | +0.01% | 0.78x |
| 4 | XRP/USD | 74.378 | 0.79626 | -0.40% | 0.36x |
| 5 | MON/USD | 64.960 | 0.00879 | +0.57% | 0.10x |
| 6 | CC/USD | 63.801 | 0.08231 | -0.17% | 1.75x |
| 7 | VVV/USD | 63.501 | 33.178 | -0.16% | 2.23x |
| 8 | SOL/USD | 61.855 | 59.81 | +0.00% | 0.43x |
| 9 | ETH/USD | 60.298 | 1536.16 | -0.02% | 2.49x |
| 10 | GBP/USD | 57.421 | 1.27929 | +0.00% | 0.11x |
| 11 | HYPE/USD | 57.239 | 68.49 | +0.47% | 0.74x |
| 12 | TRX/USD | 45.352 | 0.286386 | -0.06% | 1.03x |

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

- Persisted scans: 5305; predictions: 51402; observations: 3203727.
- Matured sampled outcomes across 1/6/24/48h: 152246; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1124 (sampled only; not a success-rate estimate).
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

**Writer:** 51652381315 · **Generation:** 5305 · **Legacy run:** 51652381315
**Main quote time:** 2026-12-24T19:33:11.729931+00:00 · **Legacy report time:** 2026-12-24T19:33:35.225365+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 752.59 | 96.51 | -0.20% | 1.58x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | PUMP/USD | 0.002992 | 83.73 | +0.23% | 0.42x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 3 | ETH/USD | 1536.16 | 75.08 | -0.02% | 2.49x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 33.178 | 75.00 | -0.16% | 2.23x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 5 | XBT/USD | 48399.1 | 73.54 | +0.01% | 0.78x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 6 | CC/USD | 0.08231 | 70.48 | -0.17% | 1.75x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 7 | XRP/USD | 0.79626 | 65.98 | -0.40% | 0.36x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | MON/USD | 0.00879 | 58.77 | +0.57% | 0.10x | MODERATE 54/100 | VERY_HIGH 81/100 | Watch |
| 9 | HYPE/USD | 68.49 | 56.96 | +0.47% | 0.74x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 59.81 | 56.17 | +0.00% | 0.43x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | GBP/USD | 1.27929 | 48.57 | +0.00% | 0.11x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRX/USD | 0.286386 | 45.36 | -0.06% | 1.03x | WEAK 33/100 | HIGH 68/100 | Do nothing |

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
