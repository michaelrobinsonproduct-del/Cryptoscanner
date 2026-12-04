# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T20:04:49.498277+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47413971765
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6bef42a4596b22740e43a4e8673d45b7aefcd2ca (atomic ledger/results publication)
**Ledger generation:** 3038 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 601; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02568 | 74.626 | 80.388 | +7.00% | +0.04% | 0.40x | 11.7 | 2026-12-04T20:04:46.291249+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | VVV/USD | 23.07 | 57.584 | 58.643 | +1.77% | +0.90% | 0.45x | 12.6 | 2026-12-04T20:04:46.291249+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PAXG/USD | 3755.63 | 57.012 | 59.771 | +1.27% | +0.00% | 0.72x | 1.9 | 2026-12-04T20:04:46.291249+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XAUT/USD | 3759.2 | 46.536 | 54.154 | +1.40% | +0.11% | 0.18x | 0.3 | 2026-12-04T20:04:46.291249+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | STABLE/USD | 0.02255 | 35.608 | 41.344 | +4.16% | -0.31% | 0.58x | 40.0 | 2026-12-04T20:04:46.291249+00:00 | Not calibrated | WEAK 8/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 80.388 | 0.02568 | +0.04% | 0.40x |
| 2 | PAXG/USD | 59.771 | 3755.63 | +0.00% | 0.72x |
| 3 | VVV/USD | 58.643 | 23.07 | +0.90% | 0.45x |
| 4 | XAUT/USD | 54.154 | 3759.2 | +0.11% | 0.18x |
| 5 | STABLE/USD | 41.344 | 0.02255 | -0.31% | 0.58x |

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

- Persisted scans: 3038; predictions: 27645; observations: 1842568.
- Matured sampled outcomes across 1/6/24/48h: 76277; gap abstentions: 30414. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47413971765 · **Generation:** 3038 · **Legacy run:** 47413971765
**Main quote time:** 2026-12-04T20:04:49.498277+00:00 · **Legacy report time:** 2026-12-04T20:05:16.279680+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02568 | 74.63 | +0.04% | 0.40x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 2 | VVV/USD | 23.07 | 57.58 | +0.90% | 0.45x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 3 | PAXG/USD | 3755.63 | 57.01 | +0.00% | 0.72x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 4 | XAUT/USD | 3759.2 | 46.54 | +0.11% | 0.18x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 5 | STABLE/USD | 0.02255 | 35.61 | -0.31% | 0.58x | WEAK 8/100 | EXTREME 100/100 | Do nothing |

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
