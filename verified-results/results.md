# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T03:57:08.677346+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50723800005
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 809967114d37850888a8554188c452f313857e49 (atomic ledger/results publication)
**Ledger generation:** 4843 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DCR/USD | 7.503 | 43.948 | 33.035 | +0.81% | +0.03% | 2.08x | 6.7 | 2026-12-21T03:57:04.423448+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 2 | STRK/USD | 0.05421 | 40.815 | 51.748 | +0.69% | -0.61% | 0.21x | 11.1 | 2026-12-21T03:57:04.423448+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | ONDO/USD | 0.18912 | 39.875 | 47.803 | +0.57% | -1.04% | 0.73x | 11.1 | 2026-12-21T03:57:04.423448+00:00 | Not calibrated | WEAK 20/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | MON/USD | 0.00808 | 19.211 | 31.746 | +0.62% | -1.22% | 0.36x | 12.4 | 2026-12-21T03:57:04.423448+00:00 | Not calibrated | WEAK 10/100 | EXTREME 91/100 | Do nothing | WATCH |
| 5 | AKE/USD | 0.00039968 | 15.274 | 22.513 | +0.93% | -0.10% | 0.33x | 31.8 | 2026-12-21T03:57:04.423448+00:00 | Not calibrated | WEAK 3/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 51.748 | 0.05421 | -0.61% | 0.21x |
| 2 | ONDO/USD | 47.803 | 0.18912 | -1.04% | 0.73x |
| 3 | DCR/USD | 33.035 | 7.503 | +0.03% | 2.08x |
| 4 | MON/USD | 31.746 | 0.00808 | -1.22% | 0.36x |
| 5 | AKE/USD | 22.513 | 0.00039968 | -0.10% | 0.33x |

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

- Persisted scans: 4843; predictions: 47566; observations: 2926293.
- Matured sampled outcomes across 1/6/24/48h: 140600; gap abstentions: 46597. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50723800005 · **Generation:** 4843 · **Legacy run:** 50723800005
**Main quote time:** 2026-12-21T03:57:08.677346+00:00 · **Legacy report time:** 2026-12-21T03:57:47.205813+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DCR/USD | 7.503 | 43.95 | +0.03% | 2.08x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 2 | STRK/USD | 0.05421 | 40.82 | -0.61% | 0.21x | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | ONDO/USD | 0.18912 | 39.88 | -1.04% | 0.73x | WEAK 20/100 | EXTREME 86/100 | Do nothing |
| 4 | MON/USD | 0.00808 | 19.21 | -1.22% | 0.36x | WEAK 10/100 | EXTREME 91/100 | Do nothing |
| 5 | AKE/USD | 0.00039968 | 15.27 | -0.10% | 0.33x | WEAK 3/100 | EXTREME 93/100 | Do nothing |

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
