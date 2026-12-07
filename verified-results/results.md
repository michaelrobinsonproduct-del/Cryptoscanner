# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T14:33:47.557365+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47842527493
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0a1b1cd800fe309d0069794263ddde64ad78d23d (atomic ledger/results publication)
**Ledger generation:** 3400 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.594e-06 | 83.105 | 69.174 | +2.42% | +0.11% | 2.34x | 5.6 | 2026-12-07T14:33:41.122759+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 312.82 | 82.965 | 83.971 | +4.89% | -0.49% | 1.14x | 10.5 | 2026-12-07T14:33:41.122759+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | TRX/USD | 0.265401 | 72.203 | 56.904 | +0.60% | +0.06% | 3.03x | 4.6 | 2026-12-07T14:33:41.122759+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XPL/USD | 0.02414 | 69.922 | 50.132 | +3.07% | +0.96% | 7.67x | 12.5 | 2026-12-07T14:33:41.122759+00:00 | Not calibrated | STRONG 85/100 | HIGH 66/100 | Watch | WATCH |
| 5 | AKE/USD | 0.00053387 | 66.321 | 60.753 | +11.14% | -1.89% | 3.38x | 32.9 | 2026-12-07T14:33:41.122759+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | XRP/USD | 0.7739 | 63.703 | 58.050 | +0.61% | -0.49% | 1.81x | 2.5 | 2026-12-07T14:33:41.122759+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | A/USD | 0.05579 | 57.039 | 57.313 | +7.31% | -0.27% | 1.11x | 37.5 | 2026-12-07T14:33:41.122759+00:00 | Not calibrated | WEAK 24/100 | EXTREME 92/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1445.68 | 54.702 | 59.319 | +1.05% | -0.46% | 0.77x | 6.0 | 2026-12-07T14:33:41.122759+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | XLM/USD | 0.120806 | 51.031 | 53.947 | +0.96% | -1.11% | 1.26x | 4.4 | 2026-12-07T14:33:41.122759+00:00 | Not calibrated | WEAK 36/100 | HIGH 65/100 | Watch | WATCH |
| 10 | CRO/USD | 0.03453 | 50.182 | 36.874 | +1.71% | +0.09% | 2.29x | 11.6 | 2026-12-07T14:33:41.122759+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | DCR/USD | 9.503 | 42.589 | 38.253 | +1.13% | -0.03% | 1.45x | 1.1 | 2026-12-07T14:33:41.122759+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | BCH/USD | 183.41 | 35.821 | 47.749 | +1.67% | -0.68% | 0.15x | 8.2 | 2026-12-07T14:33:41.122759+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 83.971 | 312.82 | -0.49% | 1.14x |
| 2 | PEPE/USD | 69.174 | 3.594e-06 | +0.11% | 2.34x |
| 3 | AKE/USD | 60.753 | 0.00053387 | -1.89% | 3.38x |
| 4 | ETH/USD | 59.319 | 1445.68 | -0.46% | 0.77x |
| 5 | XRP/USD | 58.050 | 0.7739 | -0.49% | 1.81x |
| 6 | A/USD | 57.313 | 0.05579 | -0.27% | 1.11x |
| 7 | TRX/USD | 56.904 | 0.265401 | +0.06% | 3.03x |
| 8 | XLM/USD | 53.947 | 0.120806 | -1.11% | 1.26x |
| 9 | XPL/USD | 50.132 | 0.02414 | +0.96% | 7.67x |
| 10 | BCH/USD | 47.749 | 183.41 | -0.68% | 0.15x |
| 11 | DCR/USD | 38.253 | 9.503 | -0.03% | 1.45x |
| 12 | CRO/USD | 36.874 | 0.03453 | +0.09% | 2.29x |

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

- Persisted scans: 3400; predictions: 31724; observations: 2062264.
- Matured sampled outcomes across 1/6/24/48h: 90313; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 615 (sampled only; not a success-rate estimate).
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

**Writer:** 47842527493 · **Generation:** 3400 · **Legacy run:** 47842527493
**Main quote time:** 2026-12-07T14:33:47.557365+00:00 · **Legacy report time:** 2026-12-07T14:34:29.507647+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.594e-06 | 83.10 | +0.11% | 2.34x | STRONG 97/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD | 312.82 | 82.96 | -0.49% | 1.14x | MODERATE 46/100 | VERY_HIGH 74/100 | Watch |
| 3 | TRX/USD ⭐ | 0.265401 | 72.20 | +0.06% | 3.03x | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | XPL/USD ⭐ | 0.02414 | 69.92 | +0.96% | 7.67x | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 5 | AKE/USD | 0.00053387 | 66.32 | -1.89% | 3.38x | MODERATE 53/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | XRP/USD | 0.7739 | 63.70 | -0.49% | 1.81x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | A/USD | 0.05579 | 57.04 | -0.27% | 1.11x | WEAK 24/100 | EXTREME 92/100 | Do nothing |
| 8 | ETH/USD | 1445.68 | 54.70 | -0.46% | 0.77x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 9 | XLM/USD | 0.120806 | 51.03 | -1.11% | 1.26x | WEAK 36/100 | HIGH 65/100 | Watch |
| 10 | CRO/USD | 0.03453 | 50.18 | +0.09% | 2.29x | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 11 | DCR/USD | 9.503 | 42.59 | -0.03% | 1.45x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 12 | BCH/USD | 183.41 | 35.82 | -0.68% | 0.15x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.02256 | 87.58 | +3.73% | 2.40x | 4719 | STRONG 94/100 | VERY_HIGH 76/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.59e-06 | 74.25 | +0.11% | 2.34x | 9816 | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | XPL/USD ⭐ | 0.02397 | 63.94 | +0.96% | 7.67x | 6234 | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 4 | TRX/USD ⭐ | 0.265407 | 56.66 | +0.06% | 3.03x | 5277 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEPE/USD, TRX/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
