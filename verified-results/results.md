# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T06:53:03.876116+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50993991488
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 93f528fb1588489be0db78b448eb9f8352e9be38 (atomic ledger/results publication)
**Ledger generation:** 4983 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.08215 | 63.438 | 47.403 | +2.35% | +0.21% | 3.12x | 11.0 | 2026-12-22T06:52:57.463866+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15033 | 62.892 | 62.242 | +1.79% | +0.34% | 0.90x | 10.6 | 2026-12-22T06:52:57.463866+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.73631 | 62.441 | 64.280 | +4.52% | -0.37% | 1.00x | 22.0 | 2026-12-22T06:52:57.463866+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | FET/USD | 0.081 | 58.209 | 40.718 | +2.53% | +0.50% | 5.35x | 24.7 | 2026-12-22T06:52:57.463866+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | BCH/USD | 178.1 | 36.718 | 41.362 | +0.94% | -0.71% | 0.89x | 5.6 | 2026-12-22T06:52:57.463866+00:00 | Not calibrated | WEAK 23/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | DCR/USD | 7.433 | 32.975 | 39.800 | +1.82% | -0.03% | 0.33x | 9.4 | 2026-12-22T06:52:57.463866+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 7 | GEN/USD | 0.0312 | 28.318 | 27.896 | +2.03% | +0.61% | 0.74x | 44.9 | 2026-12-22T06:52:57.463866+00:00 | Not calibrated | WEAK 29/100 | EXTREME 97/100 | Do nothing | WATCH |
| 8 | WLD/USD | 0.2397 | 25.348 | 31.265 | +0.25% | -0.58% | 0.70x | 12.5 | 2026-12-22T06:52:57.463866+00:00 | Not calibrated | WEAK 13/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.09656 | 24.636 | 27.449 | +1.10% | +0.17% | 0.63x | 23.9 | 2026-12-22T06:52:57.463866+00:00 | Not calibrated | WEAK 22/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | GRASS/USD | 0.2999 | 24.210 | 38.967 | +2.18% | -1.28% | 0.17x | 16.6 | 2026-12-22T06:52:57.463866+00:00 | Not calibrated | WEAK 12/100 | EXTREME 91/100 | Do nothing | WATCH |
| 11 | PROS/USD | 0.6794 | 23.848 | 31.541 | +2.03% | -0.93% | 0.69x | 27.9 | 2026-12-22T06:52:57.463866+00:00 | Not calibrated | WEAK 7/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 64.280 | 0.73631 | -0.37% | 1.00x |
| 2 | ONDO/USD | 62.242 | 0.15033 | +0.34% | 0.90x |
| 3 | CC/USD | 47.403 | 0.08215 | +0.21% | 3.12x |
| 4 | BCH/USD | 41.362 | 178.1 | -0.71% | 0.89x |
| 5 | FET/USD | 40.718 | 0.081 | +0.50% | 5.35x |
| 6 | DCR/USD | 39.800 | 7.433 | -0.03% | 0.33x |
| 7 | GRASS/USD | 38.967 | 0.2999 | -1.28% | 0.17x |
| 8 | PROS/USD | 31.541 | 0.6794 | -0.93% | 0.69x |
| 9 | WLD/USD | 31.265 | 0.2397 | -0.58% | 0.70x |
| 10 | GEN/USD | 27.896 | 0.0312 | +0.61% | 0.74x |
| 11 | CAP/USD | 27.449 | 0.09656 | +0.17% | 0.63x |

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

- Persisted scans: 4983; predictions: 48487; observations: 3010846.
- Matured sampled outcomes across 1/6/24/48h: 142239; gap abstentions: 48662. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50993991488 · **Generation:** 4983 · **Legacy run:** 50993991488
**Main quote time:** 2026-12-22T06:53:03.876116+00:00 · **Legacy report time:** 2026-12-22T06:53:35.623001+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08215 | 63.44 | +0.21% | 3.12x | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 2 | ONDO/USD | 0.15033 | 62.89 | +0.34% | 0.90x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 3 | DGAI/USD | 0.73631 | 62.44 | -0.37% | 1.00x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | FET/USD ⭐ | 0.081 | 58.21 | +0.50% | 5.35x | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 5 | BCH/USD | 178.1 | 36.72 | -0.71% | 0.89x | WEAK 23/100 | HIGH 68/100 | Do nothing |
| 6 | DCR/USD | 7.433 | 32.98 | -0.03% | 0.33x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 7 | GEN/USD | 0.0312 | 28.32 | +0.61% | 0.74x | WEAK 29/100 | EXTREME 97/100 | Do nothing |
| 8 | WLD/USD | 0.2397 | 25.35 | -0.58% | 0.70x | WEAK 13/100 | EXTREME 87/100 | Do nothing |
| 9 | CAP/USD | 0.09656 | 24.64 | +0.17% | 0.63x | WEAK 22/100 | EXTREME 87/100 | Do nothing |
| 10 | GRASS/USD | 0.2999 | 24.21 | -1.28% | 0.17x | WEAK 12/100 | EXTREME 91/100 | Do nothing |
| 11 | PROS/USD | 0.6794 | 23.85 | -0.93% | 0.69x | WEAK 7/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0813 | 69.64 | +0.50% | 5.35x | 4453 | STRONG 90/100 | VERY_HIGH 72/100 | Watch |
| 2 | CC/USD ⭐ | 0.08219 | 63.32 | +0.21% | 3.12x | 5153 | STRONG 97/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CC/USD, FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
