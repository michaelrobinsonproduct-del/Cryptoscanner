# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T15:21:08.976439+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46912170106
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** d0605ef5fe9faf4e15f4f6eefb69edf61f31972a (atomic ledger/results publication)
**Ledger generation:** 2744 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.026807 | 68.711 | 63.132 | +4.53% | -1.88% | 5.06x | 0.4 | 2026-12-02T15:21:01.122044+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 2 | QNT/USD | 146.83 | 60.837 | 50.914 | +2.39% | -1.02% | 8.84x | 9.5 | 2026-12-02T15:21:01.122044+00:00 | Not calibrated | MODERATE 60/100 | HIGH 65/100 | Watch | WATCH |
| 3 | XAUT/USD | 3634.9 | 55.856 | 41.639 | +1.27% | -0.16% | 3.61x | 1.1 | 2026-12-02T15:21:01.122044+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 4 | TRX/USD | 0.29196 | 55.306 | 48.082 | +1.28% | -0.02% | 1.73x | 0.4 | 2026-12-02T15:21:01.122044+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 5 | BILL/USD | 0.004472 | 53.019 | 60.514 | +4.88% | -1.04% | 0.77x | 8.9 | 2026-12-02T15:21:01.122044+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.07748 | 48.983 | 54.804 | +3.29% | -0.83% | 0.83x | 7.7 | 2026-12-02T15:21:01.122044+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | FIL/USD | 0.5314 | 38.868 | 48.829 | +2.94% | -1.04% | 0.53x | 7.5 | 2026-12-02T15:21:01.122044+00:00 | Not calibrated | WEAK 24/100 | EXTREME 85/100 | Do nothing | WATCH |
| 8 | PNUT/USD | 0.0289 | 38.418 | 48.357 | +4.48% | -1.23% | 0.62x | 27.7 | 2026-12-02T15:21:01.122044+00:00 | Not calibrated | WEAK 14/100 | EXTREME 100/100 | Do nothing | WATCH |
| 9 | MON/USD | 0.00871 | 37.710 | 44.807 | +1.04% | -4.28% | 2.43x | 11.5 | 2026-12-02T15:21:01.122044+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 10 | PENGU/USD | 0.004445 | 36.132 | 32.669 | +0.50% | -1.18% | 1.94x | 4.5 | 2026-12-02T15:21:01.122044+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 11 | UNI/USD | 4.837 | 29.017 | 36.565 | +0.53% | -1.24% | 0.87x | 6.8 | 2026-12-02T15:21:01.122044+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 12 | WIF/USD | 0.1385 | 28.965 | 36.025 | +1.24% | -1.00% | 0.79x | 7.2 | 2026-12-02T15:21:01.122044+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 84/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 63.132 | 0.026807 | -1.88% | 5.06x |
| 2 | BILL/USD | 60.514 | 0.004472 | -1.04% | 0.77x |
| 3 | CC/USD | 54.804 | 0.07748 | -0.83% | 0.83x |
| 4 | QNT/USD | 50.914 | 146.83 | -1.02% | 8.84x |
| 5 | FIL/USD | 48.829 | 0.5314 | -1.04% | 0.53x |
| 6 | PNUT/USD | 48.357 | 0.0289 | -1.23% | 0.62x |
| 7 | TRX/USD | 48.082 | 0.29196 | -0.02% | 1.73x |
| 8 | MON/USD | 44.807 | 0.00871 | -4.28% | 2.43x |
| 9 | XAUT/USD | 41.639 | 3634.9 | -0.16% | 3.61x |
| 10 | UNI/USD | 36.565 | 4.837 | -1.24% | 0.87x |
| 11 | WIF/USD | 36.025 | 0.1385 | -1.00% | 0.79x |
| 12 | PENGU/USD | 32.669 | 0.004445 | -1.18% | 1.94x |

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

- Persisted scans: 2744; predictions: 24994; observations: 1663920.
- Matured sampled outcomes across 1/6/24/48h: 68662; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 325 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46912170106 · **Generation:** 2744 · **Legacy run:** 46912170106
**Main quote time:** 2026-12-02T15:21:08.976439+00:00 · **Legacy report time:** 2026-12-02T15:22:00.903526+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD | 0.026807 | 68.71 | -1.88% | 5.06x | MODERATE 64/100 | VERY_HIGH 77/100 | Do nothing |
| 2 | QNT/USD | 146.83 | 60.84 | -1.02% | 8.84x | MODERATE 60/100 | HIGH 65/100 | Watch |
| 3 | XAUT/USD | 3634.9 | 55.86 | -0.16% | 3.61x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 4 | TRX/USD | 0.29196 | 55.31 | -0.02% | 1.73x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 5 | BILL/USD | 0.004472 | 53.02 | -1.04% | 0.77x | WEAK 32/100 | VERY_HIGH 84/100 | Do nothing |
| 6 | CC/USD | 0.07748 | 48.98 | -0.83% | 0.83x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | FIL/USD | 0.5314 | 38.87 | -1.04% | 0.53x | WEAK 24/100 | EXTREME 85/100 | Do nothing |
| 8 | PNUT/USD | 0.0289 | 38.42 | -1.23% | 0.62x | WEAK 14/100 | EXTREME 100/100 | Do nothing |
| 9 | MON/USD | 0.00871 | 37.71 | -4.28% | 2.43x | WEAK 44/100 | VERY_HIGH 71/100 | Do nothing |
| 10 | PENGU/USD | 0.004445 | 36.13 | -1.18% | 1.94x | WEAK 38/100 | VERY_HIGH 77/100 | Watch |
| 11 | UNI/USD | 4.837 | 29.02 | -1.24% | 0.87x | WEAK 20/100 | VERY_HIGH 77/100 | Do nothing |
| 12 | WIF/USD | 0.1385 | 28.96 | -1.00% | 0.79x | WEAK 19/100 | VERY_HIGH 84/100 | Do nothing |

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
