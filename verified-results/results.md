# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T02:43:02.138510+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52434769321
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2eda2bc0f4a5bca5dfaada4677f18412b4a2bacb (atomic ledger/results publication)
**Ledger generation:** 5743 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.6674 | 63.651 | 42.602 | +0.66% | +1.21% | 3.90x | 6.0 | 2026-12-29T02:42:55.364693+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.2165 | 62.907 | 54.559 | +0.47% | +0.59% | 1.54x | 4.5 | 2026-12-29T02:42:55.364693+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04141 | 62.767 | 49.341 | +1.40% | +0.56% | 2.06x | 7.2 | 2026-12-29T02:42:55.364693+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 37.01 | 61.864 | 56.281 | +0.80% | +0.49% | 1.31x | 8.6 | 2026-12-29T02:42:55.364693+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HBAR/USD | 0.04576 | 60.726 | 43.974 | +0.70% | +0.35% | 3.11x | 4.4 | 2026-12-29T02:42:55.364693+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ADA/USD | 0.124154 | 60.705 | 41.737 | +0.55% | +0.79% | 4.72x | 6.6 | 2026-12-29T02:42:55.364693+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 7 | JTO/USD | 0.17483 | 57.207 | 43.157 | +3.57% | +0.87% | 1.97x | 25.8 | 2026-12-29T02:42:55.364693+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | QNT/USD | 118.95 | 57.165 | 37.215 | +0.40% | +1.05% | 2.47x | 7.6 | 2026-12-29T02:42:55.364693+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ZAMA/USD | 0.02923 | 55.852 | 36.190 | +1.00% | +0.93% | 279.82x | 3.4 | 2026-12-29T02:42:55.364693+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.11043 | 55.438 | 60.709 | +3.58% | +0.46% | 0.24x | 14.5 | 2026-12-29T02:42:55.364693+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.00353 | 55.182 | 54.034 | +1.03% | -0.03% | 1.13x | 8.5 | 2026-12-29T02:42:55.364693+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 12 | STRK/USD | 0.05515 | 49.084 | 44.160 | +1.19% | +0.55% | 1.22x | 10.9 | 2026-12-29T02:42:55.364693+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 60.709 | 0.11043 | +0.46% | 0.24x |
| 2 | VVV/USD | 56.281 | 37.01 | +0.49% | 1.31x |
| 3 | NEAR/USD | 54.559 | 2.2165 | +0.59% | 1.54x |
| 4 | PUMP/USD | 54.034 | 0.00353 | -0.03% | 1.13x |
| 5 | NIGHT/USD | 49.341 | 0.04141 | +0.56% | 2.06x |
| 6 | STRK/USD | 44.160 | 0.05515 | +0.55% | 1.22x |
| 7 | HBAR/USD | 43.974 | 0.04576 | +0.35% | 3.11x |
| 8 | JTO/USD | 43.157 | 0.17483 | +0.87% | 1.97x |
| 9 | UNI/USD | 42.602 | 4.6674 | +1.21% | 3.90x |
| 10 | ADA/USD | 41.737 | 0.124154 | +0.79% | 4.72x |
| 11 | QNT/USD | 37.215 | 118.95 | +1.05% | 2.47x |
| 12 | ZAMA/USD | 36.190 | 0.02923 | +0.93% | 279.82x |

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

- Persisted scans: 5743; predictions: 55025; observations: 3468135.
- Matured sampled outcomes across 1/6/24/48h: 167832; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1137 (sampled only; not a success-rate estimate).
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

**Writer:** 52434769321 · **Generation:** 5743 · **Legacy run:** 52434769321
**Main quote time:** 2026-12-29T02:43:02.138510+00:00 · **Legacy report time:** 2026-12-29T02:43:38.177648+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.6674 | 63.65 | +1.21% | 3.90x | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.2165 | 62.91 | +0.59% | 1.54x | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.04141 | 62.77 | +0.56% | 2.06x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | VVV/USD ⭐ | 37.01 | 61.86 | +0.49% | 1.31x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | HBAR/USD ⭐ | 0.04576 | 60.73 | +0.35% | 3.11x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | ADA/USD | 0.124154 | 60.70 | +0.79% | 4.72x | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | JTO/USD ⭐ | 0.17483 | 57.21 | +0.87% | 1.97x | STRONG 74/100 | VERY_HIGH 79/100 | Watch |
| 8 | QNT/USD | 118.95 | 57.16 | +1.05% | 2.47x | STRONG 84/100 | HIGH 55/100 | Watch |
| 9 | ZAMA/USD | 0.02923 | 55.85 | +0.93% | 279.82x | STRONG 83/100 | HIGH 67/100 | Watch |
| 10 | ALGO/USD | 0.11043 | 55.44 | +0.46% | 0.24x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 11 | PUMP/USD | 0.00353 | 55.18 | -0.03% | 1.13x | WEAK 38/100 | HIGH 68/100 | Watch |
| 12 | STRK/USD ⭐ | 0.05515 | 49.08 | +0.55% | 1.22x | MODERATE 65/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | JTO/USD ⭐ | 0.17483 | 67.83 | +0.87% | 1.97x | 2142 | STRONG 84/100 | VERY_HIGH 73/100 | Watch |
| 2 | VVV/USD ⭐ | 36.999 | 57.48 | +0.49% | 1.31x | 14377 | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.04142 | 52.89 | +0.56% | 2.06x | 28746 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | HBAR/USD ⭐ | 0.04577 | 52.76 | +0.35% | 3.11x | 5719 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | NEAR/USD ⭐ | 2.2135 | 50.05 | +0.59% | 1.54x | 12350 | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 6 | ZEC/USD | 818.22 | 49.88 | +0.47% | 2.43x | 22315 | STRONG 80/100 | HIGH 55/100 | Watch |
| 7 | STRK/USD ⭐ | 0.05515 | 45.58 | +0.55% | 1.22x | 7721 | MODERATE 63/100 | HIGH 68/100 | Watch |

**Same-run overlap:** NEAR/USD, NIGHT/USD, VVV/USD, HBAR/USD, JTO/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
