# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T18:20:24.496688+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48845111286
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e66a6e57518db39c5920e60e5e8145415482bfb3 (atomic ledger/results publication)
**Ledger generation:** 3819 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.05549 | 103.671 | 64.290 | +8.87% | +4.88% | 5.44x | 23.5 | 2026-12-11T18:20:18.457441+00:00 | Not calibrated | STRONG 95/100 | EXTREME 89/100 | Do nothing | WATCH |
| 2 | ALGO/USD | 0.10236 | 98.856 | 92.156 | +6.01% | -1.66% | 6.29x | 9.8 | 2026-12-11T18:20:18.457441+00:00 | Not calibrated | STRONG 79/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | LTC/USD | 39.76 | 89.722 | 97.485 | +10.35% | -0.77% | 0.61x | 5.0 | 2026-12-11T18:20:18.457441+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.07988 | 88.769 | 74.174 | +6.75% | +0.03% | 2.45x | 17.6 | 2026-12-11T18:20:18.457441+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 5 | GRASS/USD | 0.3277 | 78.491 | 75.580 | +7.83% | +1.36% | 0.61x | 18.3 | 2026-12-11T18:20:18.457441+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XLM/USD | 0.121905 | 75.484 | 75.781 | +3.93% | -0.73% | 1.33x | 3.7 | 2026-12-11T18:20:18.457441+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5516 | 70.817 | 57.893 | +3.47% | -0.42% | 3.95x | 1.8 | 2026-12-11T18:20:18.457441+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 8 | BCH/USD | 189.48 | 60.211 | 64.529 | +4.26% | -0.30% | 0.72x | 3.7 | 2026-12-11T18:20:18.457441+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | PONS/USD | 0.1168 | 59.478 | 67.567 | +10.61% | -0.34% | 0.36x | 17.2 | 2026-12-11T18:20:18.457441+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | PAXG/USD | 3697.04 | 58.827 | 44.043 | +1.33% | -0.04% | 4.40x | 1.2 | 2026-12-11T18:20:18.457441+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5795 | 58.153 | 65.553 | +1.63% | -0.33% | 0.42x | 1.7 | 2026-12-11T18:20:18.457441+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3700.9 | 57.182 | 42.465 | +1.20% | -0.06% | 26.78x | 0.3 | 2026-12-11T18:20:18.457441+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.485 | 39.76 | -0.77% | 0.61x |
| 2 | ALGO/USD | 92.156 | 0.10236 | -1.66% | 6.29x |
| 3 | XLM/USD | 75.781 | 0.121905 | -0.73% | 1.33x |
| 4 | GRASS/USD | 75.580 | 0.3277 | +1.36% | 0.61x |
| 5 | TRUST/USD | 74.174 | 0.07988 | +0.03% | 2.45x |
| 6 | PONS/USD | 67.567 | 0.1168 | -0.34% | 0.36x |
| 7 | SUI/USD | 65.553 | 0.5795 | -0.33% | 0.42x |
| 8 | BCH/USD | 64.529 | 189.48 | -0.30% | 0.72x |
| 9 | APE/USD | 64.290 | 0.05549 | +4.88% | 5.44x |
| 10 | DOT/USD | 57.893 | 0.5516 | -0.42% | 3.95x |
| 11 | PAXG/USD | 44.043 | 3697.04 | -0.04% | 4.40x |
| 12 | XAUT/USD | 42.465 | 3700.9 | -0.06% | 26.78x |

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

- Persisted scans: 3819; predictions: 36079; observations: 2311534.
- Matured sampled outcomes across 1/6/24/48h: 103470; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 715 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48845111286 · **Generation:** 3819 · **Legacy run:** 48845111286
**Main quote time:** 2026-12-11T18:20:24.496688+00:00 · **Legacy report time:** 2026-12-11T18:21:01.436948+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05549 | 103.67 | +4.88% | 5.44x | STRONG 100/100 | EXTREME 89/100 | Do nothing |
| 2 | ALGO/USD | 0.10236 | 98.86 | -1.66% | 6.29x | STRONG 79/100 | HIGH 65/100 | Do nothing |
| 3 | LTC/USD | 39.76 | 89.72 | -0.77% | 0.61x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 4 | TRUST/USD | 0.07988 | 88.77 | +0.03% | 2.45x | STRONG 84/100 | HIGH 61/100 | Watch |
| 5 | GRASS/USD | 0.3277 | 78.49 | +1.36% | 0.61x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 6 | XLM/USD | 0.121905 | 75.48 | -0.73% | 1.33x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 7 | DOT/USD | 0.5516 | 70.82 | -0.42% | 3.95x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 8 | BCH/USD | 189.48 | 60.21 | -0.30% | 0.72x | WEAK 35/100 | VERY_HIGH 81/100 | Watch |
| 9 | PONS/USD | 0.1168 | 59.48 | -0.34% | 0.36x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 10 | PAXG/USD | 3697.04 | 58.83 | -0.04% | 4.40x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 11 | SUI/USD | 0.5795 | 58.15 | -0.33% | 0.42x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XAUT/USD | 3700.9 | 57.18 | -0.06% | 26.78x | MODERATE 59/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05532 | 86.62 | +4.88% | 5.44x | 3669 | STRONG 100/100 | VERY_HIGH 83/100 | Watch |
| 2 | MORPHO/USD | 1.32162 | 76.82 | +0.68% | 2.56x | 2393 | STRONG 88/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** APE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
