# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T19:08:57.788445+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48380486154
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ba12935e5cc8f19f4b228a47dfc96322954034c4 (atomic ledger/results publication)
**Ledger generation:** 3578 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49907.5 | 100.483 | 90.709 | +5.53% | -1.05% | 2.94x | 6.0 | 2026-12-09T19:08:49.873756+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Watch | WATCH |
| 2 | ETH/USD | 1487.23 | 91.772 | 80.811 | +4.12% | -0.81% | 3.07x | 6.1 | 2026-12-09T19:08:49.873756+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 62.33 | 91.511 | 88.115 | +5.07% | -0.68% | 1.68x | 4.8 | 2026-12-09T19:08:49.873756+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 61.56 | 86.494 | 75.425 | +3.15% | -0.79% | 2.83x | 3.3 | 2026-12-09T19:08:49.873756+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRUST/USD | 0.07755 | 85.691 | 80.140 | +10.23% | +0.60% | 1.26x | 21.9 | 2026-12-09T19:08:49.873756+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 6 | XRP/USD | 0.80084 | 74.394 | 63.510 | +1.56% | -0.74% | 2.46x | 4.9 | 2026-12-09T19:08:49.873756+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ADA/USD | 0.129218 | 63.530 | 60.205 | +1.33% | -0.49% | 1.58x | 8.2 | 2026-12-09T19:08:49.873756+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 8 | AERO/USD | 0.3272 | 60.892 | 60.430 | +4.91% | -1.16% | 1.63x | 15.3 | 2026-12-09T19:08:49.873756+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.3781 | 56.052 | 41.015 | +1.39% | +0.01% | 13.59x | 0.7 | 2026-12-09T19:08:49.873756+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 10 | XLM/USD | 0.121699 | 55.786 | 44.089 | +0.35% | -0.66% | 2.90x | 0.1 | 2026-12-09T19:08:49.873756+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TRX/USD | 0.270659 | 55.422 | 41.150 | +0.59% | -0.13% | 2.49x | 2.5 | 2026-12-09T19:08:49.873756+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | LINK/USD | 7.32452 | 52.685 | 55.526 | +0.81% | -0.93% | 1.18x | 10.2 | 2026-12-09T19:08:49.873756+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 90.709 | 49907.5 | -1.05% | 2.94x |
| 2 | HYPE/USD | 88.115 | 62.33 | -0.68% | 1.68x |
| 3 | ETH/USD | 80.811 | 1487.23 | -0.81% | 3.07x |
| 4 | TRUST/USD | 80.140 | 0.07755 | +0.60% | 1.26x |
| 5 | SOL/USD | 75.425 | 61.56 | -0.79% | 2.83x |
| 6 | XRP/USD | 63.510 | 0.80084 | -0.74% | 2.46x |
| 7 | AERO/USD | 60.430 | 0.3272 | -1.16% | 1.63x |
| 8 | ADA/USD | 60.205 | 0.129218 | -0.49% | 1.58x |
| 9 | LINK/USD | 55.526 | 7.32452 | -0.93% | 1.18x |
| 10 | XLM/USD | 44.089 | 0.121699 | -0.66% | 2.90x |
| 11 | TRX/USD | 41.150 | 0.270659 | -0.13% | 2.49x |
| 12 | PEARL/USD | 41.015 | 1.3781 | +0.01% | 13.59x |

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

- Persisted scans: 3578; predictions: 33664; observations: 2168210.
- Matured sampled outcomes across 1/6/24/48h: 94471; gap abstentions: 36469. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48380486154 · **Generation:** 3578 · **Legacy run:** 48380486154
**Main quote time:** 2026-12-09T19:08:57.788445+00:00 · **Legacy report time:** 2026-12-09T19:09:37.641503+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 49907.5 | 100.48 | -1.05% | 2.94x | STRONG 80/100 | HIGH 65/100 | Watch |
| 2 | ETH/USD | 1487.23 | 91.77 | -0.81% | 3.07x | STRONG 76/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 62.33 | 91.51 | -0.68% | 1.68x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 61.56 | 86.49 | -0.79% | 2.83x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | TRUST/USD ⭐ | 0.07755 | 85.69 | +0.60% | 1.26x | STRONG 78/100 | HIGH 67/100 | Watch |
| 6 | XRP/USD | 0.80084 | 74.39 | -0.74% | 2.46x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | ADA/USD | 0.129218 | 63.53 | -0.49% | 1.58x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 8 | AERO/USD | 0.3272 | 60.89 | -1.16% | 1.63x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 9 | PEARL/USD | 1.3781 | 56.05 | +0.01% | 13.59x | STRONG 73/100 | HIGH 67/100 | Watch |
| 10 | XLM/USD | 0.121699 | 55.79 | -0.66% | 2.90x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 11 | TRX/USD | 0.270659 | 55.42 | -0.13% | 2.49x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | LINK/USD | 7.32452 | 52.69 | -0.93% | 1.18x | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.07806 | 82.55 | +0.60% | 1.26x | 16708 | STRONG 76/100 | HIGH 67/100 | Watch |
| 2 | PIEVERSE/USD | 4.3858 | 64.70 | +0.28% | 1.40x | 1501 | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
