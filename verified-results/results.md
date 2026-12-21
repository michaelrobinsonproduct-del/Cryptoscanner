# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T03:12:07.446324+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50717986712
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ddf5aa70a9e4894a00272e7247fb69d94b2e15dd (atomic ledger/results publication)
**Ledger generation:** 4840 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.19146 | 62.328 | 56.739 | +1.81% | +1.41% | 0.85x | 10.4 | 2026-12-21T03:12:03.257945+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 2 | HYPE/USD | 67.78 | 59.578 | 59.565 | +0.86% | +0.48% | 0.76x | 3.0 | 2026-12-21T03:12:03.257945+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 3 | MON/USD | 0.00817 | 53.453 | 39.605 | +1.74% | +0.00% | 2.38x | 12.2 | 2026-12-21T03:12:03.257945+00:00 | Not calibrated | MODERATE 67/100 | HIGH 66/100 | Watch | WATCH |
| 4 | AKE/USD | 0.00040094 | 29.057 | 21.828 | +1.25% | -0.37% | 1.91x | 37.6 | 2026-12-21T03:12:03.257945+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 5 | DCR/USD | 7.511 | 26.940 | 36.459 | +0.91% | -0.05% | 0.07x | 1.3 | 2026-12-21T03:12:03.257945+00:00 | Not calibrated | WEAK 18/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 59.565 | 67.78 | +0.48% | 0.76x |
| 2 | ONDO/USD | 56.739 | 0.19146 | +1.41% | 0.85x |
| 3 | MON/USD | 39.605 | 0.00817 | +0.00% | 2.38x |
| 4 | DCR/USD | 36.459 | 7.511 | -0.05% | 0.07x |
| 5 | AKE/USD | 21.828 | 0.00040094 | -0.37% | 1.91x |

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

- Persisted scans: 4840; predictions: 47552; observations: 2924481.
- Matured sampled outcomes across 1/6/24/48h: 140584; gap abstentions: 46514. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50717986712 · **Generation:** 4840 · **Legacy run:** 50717986712
**Main quote time:** 2026-12-21T03:12:07.446324+00:00 · **Legacy report time:** 2026-12-21T03:12:44.056936+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.19146 | 62.33 | +1.41% | 0.85x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 2 | HYPE/USD | 67.78 | 59.58 | +0.48% | 0.76x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 3 | MON/USD | 0.00817 | 53.45 | +0.00% | 2.38x | MODERATE 67/100 | HIGH 66/100 | Watch |
| 4 | AKE/USD | 0.00040094 | 29.06 | -0.37% | 1.91x | WEAK 20/100 | VERY_HIGH 78/100 | Do nothing |
| 5 | DCR/USD | 7.511 | 26.94 | -0.05% | 0.07x | WEAK 18/100 | EXTREME 88/100 | Do nothing |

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
