# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T16:04:57.953145+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47370921435
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** bb555eb93f88d699a6a908aeea429b041eb28554 (atomic ledger/results publication)
**Ledger generation:** 3018 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 597; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09782 | 74.742 | 78.564 | +4.10% | -1.55% | 1.39x | 10.2 | 2026-12-04T16:04:54.845978+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | XDC/USD | 0.0261 | 74.593 | 81.282 | +8.75% | -0.50% | 0.58x | 11.5 | 2026-12-04T16:04:54.845978+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | STABLE/USD | 0.02259 | 63.284 | 53.895 | +4.34% | -0.31% | 2.09x | 17.7 | 2026-12-04T16:04:54.845978+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | PAXG/USD | 3719.87 | 58.274 | 51.781 | +0.30% | +0.07% | 1.62x | 0.0 | 2026-12-04T16:04:54.845978+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 5 | GBP/USD | 1.29994 | 56.920 | 56.797 | +0.26% | +0.02% | 1.00x | 0.1 | 2026-12-04T16:04:54.845978+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XAUT/USD | 3723 | 47.379 | 48.031 | +0.43% | +0.05% | 0.91x | 0.3 | 2026-12-04T16:04:54.845978+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |
| 7 | MEGA/USD | 0.03738 | 21.191 | 28.117 | +1.49% | +0.29% | 0.16x | 26.8 | 2026-12-04T16:04:54.845978+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 81.282 | 0.0261 | -0.50% | 0.58x |
| 2 | ALGO/USD | 78.564 | 0.09782 | -1.55% | 1.39x |
| 3 | GBP/USD | 56.797 | 1.29994 | +0.02% | 1.00x |
| 4 | STABLE/USD | 53.895 | 0.02259 | -0.31% | 2.09x |
| 5 | PAXG/USD | 51.781 | 3719.87 | +0.07% | 1.62x |
| 6 | XAUT/USD | 48.031 | 3723 | +0.05% | 0.91x |
| 7 | MEGA/USD | 28.117 | 0.03738 | +0.29% | 0.16x |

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

- Persisted scans: 3018; predictions: 27477; observations: 1830557.
- Matured sampled outcomes across 1/6/24/48h: 75662; gap abstentions: 30126. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47370921435 · **Generation:** 3018 · **Legacy run:** 47370921435
**Main quote time:** 2026-12-04T16:04:57.953145+00:00 · **Legacy report time:** 2026-12-04T16:05:29.387816+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09782 | 74.74 | -1.55% | 1.39x | MODERATE 52/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | XDC/USD | 0.0261 | 74.59 | -0.50% | 0.58x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 3 | STABLE/USD | 0.02259 | 63.28 | -0.31% | 2.09x | MODERATE 57/100 | VERY_HIGH 72/100 | Watch |
| 4 | PAXG/USD ⭐ | 3719.87 | 58.27 | +0.07% | 1.62x | STRONG 74/100 | HIGH 55/100 | Watch |
| 5 | GBP/USD | 1.29994 | 56.92 | +0.02% | 1.00x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 6 | XAUT/USD ⭐ | 3723 | 47.38 | +0.05% | 0.91x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 7 | MEGA/USD | 0.03738 | 21.19 | +0.29% | 0.16x | WEAK 31/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XAUT/USD ⭐ | 3726.4 | 53.70 | +0.23% | 1.30x | 5120 | STRONG 72/100 | HIGH 55/100 | Watch |
| 2 | PAXG/USD ⭐ | 3720.65 | 51.57 | +0.09% | 1.56x | 5477 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PAXG/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
