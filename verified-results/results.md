# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T21:27:45.067068+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49396484811
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 76e485d6fb0437994da337ae3972dc1b352a3954 (atomic ledger/results publication)
**Ledger generation:** 4161 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00735 | 86.786 | 78.931 | +8.73% | -0.14% | 1.85x | 13.6 | 2026-12-14T21:27:38.212531+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04054 | 59.578 | 72.149 | +5.55% | -1.85% | 0.67x | 17.3 | 2026-12-14T21:27:38.212531+00:00 | Not calibrated | WEAK 30/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | SAPIEN/USD | 0.03796 | 59.131 | 64.257 | +5.53% | -0.68% | 0.83x | 13.2 | 2026-12-14T21:27:38.212531+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 4 | TRX/USD | 0.277782 | 55.886 | 41.099 | +0.57% | +0.01% | 2.47x | 0.9 | 2026-12-14T21:27:38.212531+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 61.74 | 54.955 | 56.682 | +0.47% | -0.26% | 0.96x | 3.2 | 2026-12-14T21:27:38.212531+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | XDC/USD | 0.0246 | 49.401 | 46.103 | +2.80% | +0.08% | 1.29x | 12.2 | 2026-12-14T21:27:38.212531+00:00 | Not calibrated | MODERATE 45/100 | HIGH 66/100 | Watch | WATCH |
| 7 | SYN/USD | 0.07 | 48.612 | 54.537 | +6.71% | +0.43% | 0.19x | 42.4 | 2026-12-14T21:27:38.212531+00:00 | Not calibrated | WEAK 39/100 | EXTREME 100/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.07085 | 32.975 | 39.012 | +1.03% | +0.08% | 0.35x | 7.1 | 2026-12-14T21:27:38.212531+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 78.931 | 0.00735 | -0.14% | 1.85x |
| 2 | STRK/USD | 72.149 | 0.04054 | -1.85% | 0.67x |
| 3 | SAPIEN/USD | 64.257 | 0.03796 | -0.68% | 0.83x |
| 4 | HYPE/USD | 56.682 | 61.74 | -0.26% | 0.96x |
| 5 | SYN/USD | 54.537 | 0.07 | +0.43% | 0.19x |
| 6 | XDC/USD | 46.103 | 0.0246 | +0.08% | 1.29x |
| 7 | TRX/USD | 41.099 | 0.277782 | +0.01% | 2.47x |
| 8 | CC/USD | 39.012 | 0.07085 | +0.08% | 0.35x |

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

- Persisted scans: 4161; predictions: 40040; observations: 2517268.
- Matured sampled outcomes across 1/6/24/48h: 119176; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49396484811 · **Generation:** 4161 · **Legacy run:** 49396484811
**Main quote time:** 2026-12-14T21:27:45.067068+00:00 · **Legacy report time:** 2026-12-14T21:28:14.582402+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00735 | 86.79 | -0.14% | 1.85x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 2 | STRK/USD | 0.04054 | 59.58 | -1.85% | 0.67x | WEAK 30/100 | EXTREME 86/100 | Do nothing |
| 3 | SAPIEN/USD | 0.03796 | 59.13 | -0.68% | 0.83x | WEAK 30/100 | VERY_HIGH 79/100 | Do nothing |
| 4 | TRX/USD | 0.277782 | 55.89 | +0.01% | 2.47x | STRONG 73/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD | 61.74 | 54.95 | -0.26% | 0.96x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 6 | XDC/USD ⭐ | 0.0246 | 49.40 | +0.08% | 1.29x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 7 | SYN/USD | 0.07 | 48.61 | +0.43% | 0.19x | WEAK 39/100 | EXTREME 100/100 | Do nothing |
| 8 | CC/USD | 0.07085 | 32.97 | +0.08% | 0.35x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02466 | 61.57 | +0.08% | 1.29x | 3217 | MODERATE 61/100 | HIGH 66/100 | Watch |

**Same-run overlap:** XDC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
