# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T19:01:03.030783+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46945155954
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 8d50e9e6c66fbece4704f5fbd856bc79ac448f03 (atomic ledger/results publication)
**Ledger generation:** 2766 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 11s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00891 | 69.268 | 56.650 | +3.36% | +0.68% | 1.92x | 22.5 | 2026-12-02T19:00:52.046627+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 2 | SPACE/USD | 0.006377 | 62.525 | 52.751 | +4.23% | -1.05% | 4.17x | 17.3 | 2026-12-02T19:00:52.046627+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | LINK/USD | 8.92955 | 59.732 | 49.202 | +0.27% | -0.09% | 2.10x | 0.7 | 2026-12-02T19:00:52.046627+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.09956 | 59.642 | 70.985 | +7.67% | -0.62% | 0.18x | 22.1 | 2026-12-02T19:00:52.046627+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | SENT/USD | 0.026582 | 58.208 | 56.705 | +3.65% | -0.28% | 1.29x | 0.8 | 2026-12-02T19:00:52.046627+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | XAUT/USD | 3643.2 | 58.152 | 43.331 | +1.50% | -0.04% | 5.87x | 0.3 | 2026-12-02T19:00:52.046627+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 7 | TAO/USD | 183.0431 | 53.881 | 52.677 | +0.78% | +0.04% | 1.10x | 5.3 | 2026-12-02T19:00:52.046627+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 8 | QNT/USD | 143.98 | 51.312 | 41.291 | +0.40% | +0.08% | 1.96x | 4.9 | 2026-12-02T19:00:52.046627+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CC/USD | 0.07669 | 51.029 | 47.957 | +2.24% | -0.14% | 1.38x | 6.5 | 2026-12-02T19:00:52.046627+00:00 | Not calibrated | MODERATE 46/100 | HIGH 66/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1202 | 43.025 | 53.992 | +3.89% | -0.91% | 0.36x | 8.3 | 2026-12-02T19:00:52.046627+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.291189 | 40.840 | 46.270 | +1.01% | -0.00% | 0.46x | 1.5 | 2026-12-02T19:00:52.046627+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PENGU/USD | 0.004451 | 26.091 | 34.293 | +0.63% | +0.23% | 0.07x | 4.5 | 2026-12-02T19:00:52.046627+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 70.985 | 0.09956 | -0.62% | 0.18x |
| 2 | SENT/USD | 56.705 | 0.026582 | -0.28% | 1.29x |
| 3 | MON/USD | 56.650 | 0.00891 | +0.68% | 1.92x |
| 4 | PONS/USD | 53.992 | 0.1202 | -0.91% | 0.36x |
| 5 | SPACE/USD | 52.751 | 0.006377 | -1.05% | 4.17x |
| 6 | TAO/USD | 52.677 | 183.0431 | +0.04% | 1.10x |
| 7 | LINK/USD | 49.202 | 8.92955 | -0.09% | 2.10x |
| 8 | CC/USD | 47.957 | 0.07669 | -0.14% | 1.38x |
| 9 | TRX/USD | 46.270 | 0.291189 | -0.00% | 0.46x |
| 10 | XAUT/USD | 43.331 | 3643.2 | -0.04% | 5.87x |
| 11 | QNT/USD | 41.291 | 143.98 | +0.08% | 1.96x |
| 12 | PENGU/USD | 34.293 | 0.004451 | +0.23% | 0.07x |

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

- Persisted scans: 2766; predictions: 25258; observations: 1677349.
- Matured sampled outcomes across 1/6/24/48h: 69635; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 334 (sampled only; not a success-rate estimate).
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

**Writer:** 46945155954 · **Generation:** 2766 · **Legacy run:** 46945155954
**Main quote time:** 2026-12-02T19:01:03.030783+00:00 · **Legacy report time:** 2026-12-02T19:02:17.940314+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00891 | 69.27 | +0.68% | 1.92x | STRONG 80/100 | HIGH 67/100 | Consider small entry |
| 2 | SPACE/USD | 0.006377 | 62.53 | -1.05% | 4.17x | MODERATE 56/100 | VERY_HIGH 76/100 | Watch |
| 3 | LINK/USD | 8.92955 | 59.73 | -0.09% | 2.10x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | USELESS/USD | 0.09956 | 59.64 | -0.62% | 0.18x | WEAK 25/100 | EXTREME 88/100 | Do nothing |
| 5 | SENT/USD | 0.026582 | 58.21 | -0.28% | 1.29x | WEAK 39/100 | VERY_HIGH 73/100 | Watch |
| 6 | XAUT/USD | 3643.2 | 58.15 | -0.04% | 5.87x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 7 | TAO/USD | 183.0431 | 53.88 | +0.04% | 1.10x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 8 | QNT/USD | 143.98 | 51.31 | +0.08% | 1.96x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 9 | CC/USD | 0.07669 | 51.03 | -0.14% | 1.38x | MODERATE 46/100 | HIGH 66/100 | Watch |
| 10 | PONS/USD | 0.1202 | 43.02 | -0.91% | 0.36x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 11 | TRX/USD | 0.291189 | 40.84 | -0.00% | 0.46x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PENGU/USD | 0.004451 | 26.09 | +0.23% | 0.07x | WEAK 43/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00891 | 76.70 | +0.68% | 1.92x | 14457 | STRONG 83/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
