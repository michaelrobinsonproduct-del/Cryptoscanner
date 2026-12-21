# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T19:03:00.011247+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50875287136
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f92d0b17c1c802869db81a8ba1b58b22fcfb92fa (atomic ledger/results publication)
**Ledger generation:** 4913 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GEN/USD | 0.0278 | 77.912 | 76.611 | +9.36% | +0.11% | 1.08x | 3.6 | 2026-12-21T19:02:55.321073+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 2 | FUN/USD | 0.0088 | 64.305 | 64.526 | +9.73% | +0.58% | 0.69x | 22.7 | 2026-12-21T19:02:55.321073+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | AUD/USD | 0.64874 | 57.241 | 42.318 | +0.37% | -0.02% | 91.33x | 0.9 | 2026-12-21T19:02:55.321073+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04605 | 43.600 | 54.679 | +3.30% | -1.05% | 0.42x | 2.2 | 2026-12-21T19:02:55.321073+00:00 | Not calibrated | WEAK 27/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.07691 | 31.743 | 35.147 | +1.05% | -0.17% | 0.74x | 9.1 | 2026-12-21T19:02:55.321073+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.093129 | 23.526 | 29.784 | +1.51% | -0.34% | 0.54x | 23.5 | 2026-12-21T19:02:55.321073+00:00 | Not calibrated | WEAK 7/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | BILL/USD | 0.003495 | 22.303 | 24.303 | +0.69% | -0.17% | 0.89x | 22.9 | 2026-12-21T19:02:55.321073+00:00 | Not calibrated | WEAK 6/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GEN/USD | 76.611 | 0.0278 | +0.11% | 1.08x |
| 2 | FUN/USD | 64.526 | 0.0088 | +0.58% | 0.69x |
| 3 | SKY/USD | 54.679 | 0.04605 | -1.05% | 0.42x |
| 4 | AUD/USD | 42.318 | 0.64874 | -0.02% | 91.33x |
| 5 | CC/USD | 35.147 | 0.07691 | -0.17% | 0.74x |
| 6 | CAP/USD | 29.784 | 0.093129 | -0.34% | 0.54x |
| 7 | BILL/USD | 24.303 | 0.003495 | -0.17% | 0.89x |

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

- Persisted scans: 4913; predictions: 47998; observations: 2968572.
- Matured sampled outcomes across 1/6/24/48h: 141327; gap abstentions: 47998. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50875287136 · **Generation:** 4913 · **Legacy run:** 50875287136
**Main quote time:** 2026-12-21T19:03:00.011247+00:00 · **Legacy report time:** 2026-12-21T19:03:42.783623+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD ⭐ | 0.0278 | 77.91 | +0.11% | 1.08x | STRONG 74/100 | HIGH 67/100 | Watch |
| 2 | FUN/USD | 0.0088 | 64.31 | +0.58% | 0.69x | MODERATE 52/100 | EXTREME 94/100 | Do nothing |
| 3 | AUD/USD | 0.64874 | 57.24 | -0.02% | 91.33x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | SKY/USD | 0.04605 | 43.60 | -1.05% | 0.42x | WEAK 27/100 | EXTREME 85/100 | Do nothing |
| 5 | CC/USD | 0.07691 | 31.74 | -0.17% | 0.74x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 6 | CAP/USD | 0.093129 | 23.53 | -0.34% | 0.54x | WEAK 7/100 | EXTREME 100/100 | Do nothing |
| 7 | BILL/USD | 0.003495 | 22.30 | -0.17% | 0.89x | WEAK 6/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD ⭐ | 0.0278 | 72.68 | +0.11% | 1.08x | 3659 | MODERATE 61/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** GEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
