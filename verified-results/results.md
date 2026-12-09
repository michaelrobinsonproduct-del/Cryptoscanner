# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T05:14:07.395983+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48233858967
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dc3d3292cf93c021c015a6672d2e6681cc5b7a0a (atomic ledger/results publication)
**Ledger generation:** 3501 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.04381 | 94.049 | 70.234 | +8.79% | +1.76% | 3.27x | 16.0 | 2026-12-09T05:14:02.006637+00:00 | Not calibrated | STRONG 97/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | TRUST/USD | 0.07263 | 61.349 | 56.914 | +3.24% | +1.72% | 0.58x | 17.9 | 2026-12-09T05:14:02.006637+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XBT/USD | 47504.2 | 59.895 | 58.104 | +0.44% | -0.10% | 1.23x | 0.0 | 2026-12-09T05:14:02.006637+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XLM/USD | 0.121842 | 44.160 | 46.765 | +0.47% | +0.30% | 0.59x | 4.4 | 2026-12-09T05:14:02.006637+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XAUT/USD | 3750.1 | 32.520 | 35.145 | +0.51% | -0.21% | 0.84x | 0.5 | 2026-12-09T05:14:02.006637+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 6 | PAXG/USD | 3746.19 | 31.076 | 39.444 | +0.46% | -0.24% | 0.28x | 1.4 | 2026-12-09T05:14:02.006637+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | CAP/USD | 0.083694 | 22.777 | 30.522 | +0.38% | -0.40% | 0.42x | 6.1 | 2026-12-09T05:14:02.006637+00:00 | Not calibrated | WEAK 16/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 70.234 | 0.04381 | +1.76% | 3.27x |
| 2 | XBT/USD | 58.104 | 47504.2 | -0.10% | 1.23x |
| 3 | TRUST/USD | 56.914 | 0.07263 | +1.72% | 0.58x |
| 4 | XLM/USD | 46.765 | 0.121842 | +0.30% | 0.59x |
| 5 | PAXG/USD | 39.444 | 3746.19 | -0.24% | 0.28x |
| 6 | XAUT/USD | 35.145 | 3750.1 | -0.21% | 0.84x |
| 7 | CAP/USD | 30.522 | 0.083694 | -0.40% | 0.42x |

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

- Persisted scans: 3501; predictions: 32806; observations: 2122283.
- Matured sampled outcomes across 1/6/24/48h: 92750; gap abstentions: 35473. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48233858967 · **Generation:** 3501 · **Legacy run:** 48233858967
**Main quote time:** 2026-12-09T05:14:07.395983+00:00 · **Legacy report time:** 2026-12-09T05:14:43.229023+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.04381 | 94.05 | +1.76% | 3.27x | STRONG 97/100 | HIGH 66/100 | Consider small entry |
| 2 | TRUST/USD | 0.07263 | 61.35 | +1.72% | 0.58x | MODERATE 56/100 | VERY_HIGH 76/100 | Watch |
| 3 | XBT/USD | 47504.2 | 59.90 | -0.10% | 1.23x | WEAK 40/100 | HIGH 68/100 | Watch |
| 4 | XLM/USD | 0.121842 | 44.16 | +0.30% | 0.59x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 5 | XAUT/USD | 3750.1 | 32.52 | -0.21% | 0.84x | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing |
| 6 | PAXG/USD | 3746.19 | 31.08 | -0.24% | 0.28x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | CAP/USD | 0.083694 | 22.78 | -0.40% | 0.42x | WEAK 16/100 | EXTREME 88/100 | Do nothing |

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
