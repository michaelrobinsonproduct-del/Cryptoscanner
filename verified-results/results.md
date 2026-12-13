# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T03:21:26.095131+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49060495677
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6d8296ddaff0db9dfbe754f1bf480466de93457a (atomic ledger/results publication)
**Ledger generation:** 3965 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 722.67 | 77.403 | 62.541 | +1.22% | -0.03% | 3.22x | 1.9 | 2026-12-13T03:21:17.655584+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1471.1 | 76.153 | 61.493 | +0.93% | -0.07% | 3.70x | 0.1 | 2026-12-13T03:21:17.655584+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.78236 | 74.078 | 59.474 | +0.67% | -0.08% | 3.11x | 0.4 | 2026-12-13T03:21:17.655584+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 57.66 | 65.372 | 61.122 | +1.00% | -0.23% | 1.54x | 1.7 | 2026-12-13T03:21:17.655584+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 5 | MOG/USD | 4.897e-08 | 64.700 | 65.479 | +10.32% | -0.62% | 1.23x | 24.3 | 2026-12-13T03:21:17.655584+00:00 | Not calibrated | WEAK 32/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | TNSR/USD | 0.01775 | 63.198 | 65.127 | +11.15% | -1.00% | 1.31x | 22.6 | 2026-12-13T03:21:17.655584+00:00 | Not calibrated | WEAK 42/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | HYPE/USD | 60.23 | 62.567 | 64.438 | +1.59% | +0.20% | 0.71x | 3.3 | 2026-12-13T03:21:17.655584+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XBT/USD | 47984.3 | 61.400 | 60.601 | +0.80% | +0.04% | 1.06x | 0.0 | 2026-12-13T03:21:17.655584+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.0388 | 56.290 | 42.318 | +0.65% | -0.21% | 2.86x | 2.6 | 2026-12-13T03:21:17.655584+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 10 | TRX/USD | 0.273798 | 52.689 | 37.220 | +0.39% | +0.09% | 15.58x | 0.0 | 2026-12-13T03:21:17.655584+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 11 | XLM/USD | 0.12399 | 51.588 | 44.377 | +0.88% | +0.00% | 1.72x | 2.7 | 2026-12-13T03:21:17.655584+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 12 | UNI/USD | 3.9093 | 47.848 | 58.139 | +3.24% | -0.43% | 0.19x | 5.1 | 2026-12-13T03:21:17.655584+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MOG/USD | 65.479 | 4.897e-08 | -0.62% | 1.23x |
| 2 | TNSR/USD | 65.127 | 0.01775 | -1.00% | 1.31x |
| 3 | HYPE/USD | 64.438 | 60.23 | +0.20% | 0.71x |
| 4 | ZEC/USD | 62.541 | 722.67 | -0.03% | 3.22x |
| 5 | ETH/USD | 61.493 | 1471.1 | -0.07% | 3.70x |
| 6 | SOL/USD | 61.122 | 57.66 | -0.23% | 1.54x |
| 7 | XBT/USD | 60.601 | 47984.3 | +0.04% | 1.06x |
| 8 | XRP/USD | 59.474 | 0.78236 | -0.08% | 3.11x |
| 9 | UNI/USD | 58.139 | 3.9093 | -0.43% | 0.19x |
| 10 | XLM/USD | 44.377 | 0.12399 | +0.00% | 1.72x |
| 11 | NIGHT/USD | 42.318 | 0.0388 | -0.21% | 2.86x |
| 12 | TRX/USD | 37.220 | 0.273798 | +0.09% | 15.58x |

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

- Persisted scans: 3965; predictions: 37808; observations: 2399286.
- Matured sampled outcomes across 1/6/24/48h: 110331; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 889 (sampled only; not a success-rate estimate).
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

**Writer:** 49060495677 · **Generation:** 3965 · **Legacy run:** 49060495677
**Main quote time:** 2026-12-13T03:21:26.095131+00:00 · **Legacy report time:** 2026-12-13T03:22:05.441187+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 722.67 | 77.40 | -0.03% | 3.22x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1471.1 | 76.15 | -0.07% | 3.70x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD | 0.78236 | 74.08 | -0.08% | 3.11x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 57.66 | 65.37 | -0.23% | 1.54x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 5 | MOG/USD | 4.897e-08 | 64.70 | -0.62% | 1.23x | WEAK 32/100 | EXTREME 85/100 | Do nothing |
| 6 | TNSR/USD | 0.01775 | 63.20 | -1.00% | 1.31x | WEAK 42/100 | EXTREME 85/100 | Do nothing |
| 7 | HYPE/USD | 60.23 | 62.57 | +0.20% | 0.71x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | XBT/USD | 47984.3 | 61.40 | +0.04% | 1.06x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 9 | NIGHT/USD | 0.0388 | 56.29 | -0.21% | 2.86x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 10 | TRX/USD | 0.273798 | 52.69 | +0.09% | 15.58x | STRONG 71/100 | HIGH 60/100 | Watch |
| 11 | XLM/USD | 0.12399 | 51.59 | +0.00% | 1.72x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 12 | UNI/USD | 3.9093 | 47.85 | -0.43% | 0.19x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.8628 | 83.71 | +1.48% | 1.09x | 36759 | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
