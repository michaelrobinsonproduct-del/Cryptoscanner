# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T12:01:25.241304+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48971130281
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b685e89365b46f05f0f602557e40b6558525920f (atomic ledger/results publication)
**Ledger generation:** 3897 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 746.56 | 78.853 | 80.573 | +4.13% | -0.13% | 0.89x | 6.7 | 2026-12-12T12:01:16.308900+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XBT/USD | 47635.2 | 72.798 | 65.467 | +1.50% | -0.04% | 1.75x | 0.0 | 2026-12-12T12:01:16.308900+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SOL/USD | 58.01 | 66.803 | 62.073 | +1.26% | -0.07% | 1.51x | 3.4 | 2026-12-12T12:01:16.308900+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 60.14 | 61.395 | 58.031 | +0.55% | -0.02% | 1.34x | 1.7 | 2026-12-12T12:01:16.308900+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 38.84 | 60.288 | 56.972 | +0.47% | +0.62% | 1.02x | 2.6 | 2026-12-12T12:01:16.308900+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78065 | 58.525 | 60.612 | +0.85% | +0.00% | 0.79x | 0.6 | 2026-12-12T12:01:16.308900+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1463.32 | 56.960 | 61.981 | +1.00% | -0.01% | 0.50x | 0.1 | 2026-12-12T12:01:16.308900+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | BNB/USD | 449.5 | 54.598 | 40.272 | +0.89% | +0.01% | 2.43x | 2.2 | 2026-12-12T12:01:16.308900+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 9 | TRX/USD | 0.271608 | 54.330 | 49.762 | +1.48% | +0.21% | 1.35x | 2.2 | 2026-12-12T12:01:16.308900+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5826 | 50.476 | 53.386 | +0.94% | +0.10% | 0.66x | 1.7 | 2026-12-12T12:01:16.308900+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.796 | 47.306 | 52.323 | +2.04% | -0.19% | 0.59x | 5.2 | 2026-12-12T12:01:16.308900+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0475435 | 46.631 | 42.768 | +0.56% | +0.05% | 1.36x | 0.2 | 2026-12-12T12:01:16.308900+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 80.573 | 746.56 | -0.13% | 0.89x |
| 2 | XBT/USD | 65.467 | 47635.2 | -0.04% | 1.75x |
| 3 | SOL/USD | 62.073 | 58.01 | -0.07% | 1.51x |
| 4 | ETH/USD | 61.981 | 1463.32 | -0.01% | 0.50x |
| 5 | XRP/USD | 60.612 | 0.78065 | +0.00% | 0.79x |
| 6 | HYPE/USD | 58.031 | 60.14 | -0.02% | 1.34x |
| 7 | LTC/USD | 56.972 | 38.84 | +0.62% | 1.02x |
| 8 | SUI/USD | 53.386 | 0.5826 | +0.10% | 0.66x |
| 9 | AVAX/USD | 52.323 | 5.796 | -0.19% | 0.59x |
| 10 | TRX/USD | 49.762 | 0.271608 | +0.21% | 1.35x |
| 11 | XDG/USD | 42.768 | 0.0475435 | +0.05% | 1.36x |
| 12 | BNB/USD | 40.272 | 449.5 | +0.01% | 2.43x |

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

- Persisted scans: 3897; predictions: 37001; observations: 2358382.
- Matured sampled outcomes across 1/6/24/48h: 107128; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 810 (sampled only; not a success-rate estimate).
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

**Writer:** 48971130281 · **Generation:** 3897 · **Legacy run:** 48971130281
**Main quote time:** 2026-12-12T12:01:25.241304+00:00 · **Legacy report time:** 2026-12-12T12:02:04.166660+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 746.56 | 78.85 | -0.13% | 0.89x | WEAK 44/100 | HIGH 68/100 | Watch |
| 2 | XBT/USD | 47635.2 | 72.80 | -0.04% | 1.75x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 3 | SOL/USD | 58.01 | 66.80 | -0.07% | 1.51x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 60.14 | 61.40 | -0.02% | 1.34x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | LTC/USD ⭐ | 38.84 | 60.29 | +0.62% | 1.02x | STRONG 75/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD | 0.78065 | 58.52 | +0.00% | 0.79x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1463.32 | 56.96 | -0.01% | 0.50x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | BNB/USD | 449.5 | 54.60 | +0.01% | 2.43x | STRONG 72/100 | HIGH 60/100 | Watch |
| 9 | TRX/USD ⭐ | 0.271608 | 54.33 | +0.21% | 1.35x | STRONG 82/100 | HIGH 55/100 | Watch |
| 10 | SUI/USD | 0.5826 | 50.48 | +0.10% | 0.66x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 11 | AVAX/USD | 5.796 | 47.31 | -0.19% | 0.59x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XDG/USD | 0.0475435 | 46.63 | +0.05% | 1.36x | MODERATE 58/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD ⭐ | 0.271801 | 57.31 | +0.21% | 1.35x | 4619 | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD ⭐ | 38.89 | 50.80 | +0.62% | 1.02x | 21573 | STRONG 70/100 | HIGH 62/100 | Watch |

**Same-run overlap:** LTC/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
