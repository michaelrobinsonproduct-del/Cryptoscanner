# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T20:10:09.429802+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48864937354
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f99996e1439ffd7392c1541ced4f19e1f9054054 (atomic ledger/results publication)
**Ledger generation:** 3827 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39.16 | 93.010 | 96.162 | +8.69% | -0.53% | 0.95x | 7.7 | 2026-12-11T20:10:01.495379+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XLM/USD | 0.12146 | 88.462 | 74.237 | +3.55% | +0.10% | 2.37x | 2.9 | 2026-12-11T20:10:01.495379+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3207 | 86.001 | 71.791 | +5.53% | +0.25% | 2.30x | 12.4 | 2026-12-11T20:10:01.495379+00:00 | Not calibrated | STRONG 93/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | ALGO/USD | 0.10075 | 72.210 | 82.395 | +4.34% | -0.54% | 0.25x | 6.0 | 2026-12-11T20:10:01.495379+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SENT/USD | 0.025328 | 69.816 | 72.501 | +9.13% | -0.09% | 0.78x | 7.1 | 2026-12-11T20:10:01.495379+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.5229 | 60.350 | 60.567 | +3.88% | +0.71% | 0.62x | 3.9 | 2026-12-11T20:10:01.495379+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | FIGHT/USD | 0.03353 | 58.170 | 64.791 | +6.99% | -0.97% | 0.83x | 30.0 | 2026-12-11T20:10:01.495379+00:00 | Not calibrated | WEAK 24/100 | EXTREME 85/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.5732 | 55.161 | 57.810 | +0.53% | -0.30% | 0.88x | 1.7 | 2026-12-11T20:10:01.495379+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | DOT/USD | 0.5399 | 40.428 | 39.944 | +1.28% | -0.55% | 1.32x | 7.4 | 2026-12-11T20:10:01.495379+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 10 | PAXG/USD | 3694.74 | 40.053 | 50.159 | +1.26% | -0.04% | 0.01x | 0.1 | 2026-12-11T20:10:01.495379+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | BNB/USD | 442.76 | 39.808 | 39.452 | +0.55% | -0.08% | 1.08x | 2.3 | 2026-12-11T20:10:01.495379+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.642 | 38.709 | 40.496 | +1.06% | -0.25% | 0.94x | 3.5 | 2026-12-11T20:10:01.495379+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 96.162 | 39.16 | -0.53% | 0.95x |
| 2 | ALGO/USD | 82.395 | 0.10075 | -0.54% | 0.25x |
| 3 | XLM/USD | 74.237 | 0.12146 | +0.10% | 2.37x |
| 4 | SENT/USD | 72.501 | 0.025328 | -0.09% | 0.78x |
| 5 | GRASS/USD | 71.791 | 0.3207 | +0.25% | 2.30x |
| 6 | FIGHT/USD | 64.791 | 0.03353 | -0.97% | 0.83x |
| 7 | PEARL/USD | 60.567 | 1.5229 | +0.71% | 0.62x |
| 8 | SUI/USD | 57.810 | 0.5732 | -0.30% | 0.88x |
| 9 | PAXG/USD | 50.159 | 3694.74 | -0.04% | 0.01x |
| 10 | AVAX/USD | 40.496 | 5.642 | -0.25% | 0.94x |
| 11 | DOT/USD | 39.944 | 0.5399 | -0.55% | 1.32x |
| 12 | BNB/USD | 39.452 | 442.76 | -0.08% | 1.08x |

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

- Persisted scans: 3827; predictions: 36175; observations: 2316327.
- Matured sampled outcomes across 1/6/24/48h: 103900; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 732 (sampled only; not a success-rate estimate).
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

**Writer:** 48864937354 · **Generation:** 3827 · **Legacy run:** 48864937354
**Main quote time:** 2026-12-11T20:10:09.429802+00:00 · **Legacy report time:** 2026-12-11T20:10:44.558302+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 39.16 | 93.01 | -0.53% | 0.95x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 2 | XLM/USD ⭐ | 0.12146 | 88.46 | +0.10% | 2.37x | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | GRASS/USD ⭐ | 0.3207 | 86.00 | +0.25% | 2.30x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | ALGO/USD | 0.10075 | 72.21 | -0.54% | 0.25x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 5 | SENT/USD | 0.025328 | 69.82 | -0.09% | 0.78x | WEAK 40/100 | VERY_HIGH 80/100 | Watch |
| 6 | PEARL/USD | 1.5229 | 60.35 | +0.71% | 0.62x | MODERATE 60/100 | VERY_HIGH 75/100 | Watch |
| 7 | FIGHT/USD | 0.03353 | 58.17 | -0.97% | 0.83x | WEAK 24/100 | EXTREME 85/100 | Do nothing |
| 8 | SUI/USD | 0.5732 | 55.16 | -0.30% | 0.88x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | DOT/USD | 0.5399 | 40.43 | -0.55% | 1.32x | WEAK 40/100 | HIGH 66/100 | Watch |
| 10 | PAXG/USD | 3694.74 | 40.05 | -0.04% | 0.01x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | BNB/USD | 442.76 | 39.81 | -0.08% | 1.08x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 12 | AVAX/USD | 5.642 | 38.71 | -0.25% | 0.94x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.12146 | 89.50 | +0.10% | 2.37x | 10257 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | GRASS/USD ⭐ | 0.3207 | 81.50 | +0.25% | 2.30x | 2975 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** XLM/USD, GRASS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
