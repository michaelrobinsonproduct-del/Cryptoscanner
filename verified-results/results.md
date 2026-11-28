# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T20:22:46.318648+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46185795491
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** fea305e1b6079025e98b4a609865895ab6629ca2 (atomic ledger/results publication)
**Ledger generation:** 2202 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05266 | 90.886 | 86.151 | +4.82% | +0.13% | 1.41x | 1.9 | 2026-11-28T20:22:41.575885+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 26.538 | 75.351 | 58.782 | +3.06% | +0.31% | 2.86x | 8.3 | 2026-11-28T20:22:41.575885+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 416.01 | 68.281 | 64.013 | +2.15% | -0.07% | 1.46x | 12.0 | 2026-11-28T20:22:41.575885+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 4 | MNT/USD | 0.3919 | 65.389 | 72.131 | +6.44% | -0.31% | 0.48x | 7.7 | 2026-11-28T20:22:41.575885+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | BCH/USD | 209.26 | 56.516 | 39.736 | +1.09% | +0.46% | 2.45x | 3.8 | 2026-11-28T20:22:41.575885+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 6 | TEL/USD | 0.00227 | 47.223 | 54.080 | +8.10% | -0.18% | 0.40x | 44.2 | 2026-11-28T20:22:41.575885+00:00 | Not calibrated | WEAK 14/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | AKE/USD | 0.00111033 | 44.590 | 38.306 | +2.19% | -0.09% | 1.67x | 22.3 | 2026-11-28T20:22:41.575885+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.07496 | 32.790 | 41.918 | +1.09% | -0.54% | 0.36x | 1.3 | 2026-11-28T20:22:41.575885+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | PONS/USD | 0.1026 | 29.496 | 22.995 | +0.29% | +1.18% | 1.06x | 19.5 | 2026-11-28T20:22:41.575885+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 86.151 | 0.05266 | +0.13% | 1.41x |
| 2 | MNT/USD | 72.131 | 0.3919 | -0.31% | 0.48x |
| 3 | XMR/USD | 64.013 | 416.01 | -0.07% | 1.46x |
| 4 | VVV/USD | 58.782 | 26.538 | +0.31% | 2.86x |
| 5 | TEL/USD | 54.080 | 0.00227 | -0.18% | 0.40x |
| 6 | CC/USD | 41.918 | 0.07496 | -0.54% | 0.36x |
| 7 | BCH/USD | 39.736 | 209.26 | +0.46% | 2.45x |
| 8 | AKE/USD | 38.306 | 0.00111033 | -0.09% | 1.67x |
| 9 | PONS/USD | 22.995 | 0.1026 | +1.18% | 1.06x |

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

- Persisted scans: 2202; predictions: 19444; observations: 1333484.
- Matured sampled outcomes across 1/6/24/48h: 47494; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 158 (sampled only; not a success-rate estimate).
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

**Writer:** 46185795491 · **Generation:** 2202 · **Legacy run:** 46185795491
**Main quote time:** 2026-11-28T20:22:46.318648+00:00 · **Legacy report time:** 2026-11-28T20:23:28.127003+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05266 | 90.89 | +0.13% | 1.41x | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD ⭐ | 26.538 | 75.35 | +0.31% | 2.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD | 416.01 | 68.28 | -0.07% | 1.46x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 4 | MNT/USD | 0.3919 | 65.39 | -0.31% | 0.48x | WEAK 38/100 | EXTREME 88/100 | Do nothing |
| 5 | BCH/USD ⭐ | 209.26 | 56.52 | +0.46% | 2.45x | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 6 | TEL/USD | 0.00227 | 47.22 | -0.18% | 0.40x | WEAK 14/100 | EXTREME 100/100 | Do nothing |
| 7 | AKE/USD | 0.00111033 | 44.59 | -0.09% | 1.67x | WEAK 32/100 | VERY_HIGH 78/100 | Do nothing |
| 8 | CC/USD | 0.07496 | 32.79 | -0.54% | 0.36x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | PONS/USD ⭐ | 0.1026 | 29.50 | +1.18% | 1.06x | MODERATE 55/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05266 | 97.26 | +0.13% | 1.41x | 17666 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD ⭐ | 26.521 | 73.26 | +0.31% | 2.86x | 6681 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | BCH/USD ⭐ | 209.26 | 43.46 | +0.46% | 2.45x | 2069 | STRONG 87/100 | HIGH 60/100 | Consider small entry |
| 4 | PONS/USD ⭐ | 0.1026 | 26.82 | +1.18% | 1.06x | 2292 | MODERATE 58/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** NIGHT/USD, VVV/USD, BCH/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
