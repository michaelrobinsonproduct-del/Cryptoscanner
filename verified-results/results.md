# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T11:20:42.642916+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48771225446
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c5ff5784d8d7762977e0956f03c4f2d319c735f8 (atomic ledger/results publication)
**Ledger generation:** 3787 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 36.93 | 70.489 | 71.131 | +2.50% | +0.63% | 0.62x | 2.7 | 2026-12-11T11:20:36.048676+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | CAP/USD | 0.105205 | 66.761 | 71.221 | +4.88% | +0.22% | 0.44x | 5.6 | 2026-12-11T11:20:36.048676+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | AKE/USD | 0.0005961 | 65.431 | 61.582 | +11.94% | +2.03% | 0.37x | 30.5 | 2026-12-11T11:20:36.048676+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | XLM/USD | 0.12084 | 65.066 | 72.174 | +3.02% | -0.41% | 0.49x | 5.9 | 2026-12-11T11:20:36.048676+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09835 | 64.401 | 63.387 | +1.85% | -0.91% | 1.56x | 9.2 | 2026-12-11T11:20:36.048676+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | FIGHT/USD | 0.03441 | 64.042 | 63.459 | +9.80% | +0.92% | 0.60x | 32.2 | 2026-12-11T11:20:36.048676+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | SUI/USD | 0.5788 | 63.838 | 63.828 | +1.51% | +0.29% | 0.85x | 3.5 | 2026-12-11T11:20:36.048676+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ETH/USD | 1464.11 | 62.381 | 62.636 | +1.10% | +0.40% | 0.77x | 0.1 | 2026-12-11T11:20:36.048676+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 9 | GBP/USD | 1.29562 | 58.647 | 57.551 | +0.40% | -0.00% | 1.11x | 0.5 | 2026-12-11T11:20:36.048676+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.04707 | 55.549 | 39.057 | +0.99% | +0.30% | 4.11x | 4.3 | 2026-12-11T11:20:36.048676+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0474495 | 52.563 | 58.384 | +1.18% | -0.01% | 0.42x | 0.0 | 2026-12-11T11:20:36.048676+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BNB/USD | 445.01 | 43.361 | 45.148 | +1.06% | +0.32% | 0.66x | 1.8 | 2026-12-11T11:20:36.048676+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 72.174 | 0.12084 | -0.41% | 0.49x |
| 2 | CAP/USD | 71.221 | 0.105205 | +0.22% | 0.44x |
| 3 | LTC/USD | 71.131 | 36.93 | +0.63% | 0.62x |
| 4 | SUI/USD | 63.828 | 0.5788 | +0.29% | 0.85x |
| 5 | FIGHT/USD | 63.459 | 0.03441 | +0.92% | 0.60x |
| 6 | ALGO/USD | 63.387 | 0.09835 | -0.91% | 1.56x |
| 7 | ETH/USD | 62.636 | 1464.11 | +0.40% | 0.77x |
| 8 | AKE/USD | 61.582 | 0.0005961 | +2.03% | 0.37x |
| 9 | XDG/USD | 58.384 | 0.0474495 | -0.01% | 0.42x |
| 10 | GBP/USD | 57.551 | 1.29562 | -0.00% | 1.11x |
| 11 | BNB/USD | 45.148 | 445.01 | +0.32% | 0.66x |
| 12 | HBAR/USD | 39.057 | 0.04707 | +0.30% | 4.11x |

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

- Persisted scans: 3787; predictions: 35695; observations: 2292395.
- Matured sampled outcomes across 1/6/24/48h: 101909; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 700 (sampled only; not a success-rate estimate).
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

**Writer:** 48771225446 · **Generation:** 3787 · **Legacy run:** 48771225446
**Main quote time:** 2026-12-11T11:20:42.642916+00:00 · **Legacy report time:** 2026-12-11T11:21:32.761946+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 36.93 | 70.49 | +0.63% | 0.62x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 2 | CAP/USD | 0.105205 | 66.76 | +0.22% | 0.44x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 3 | AKE/USD | 0.0005961 | 65.43 | +2.03% | 0.37x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 4 | XLM/USD | 0.12084 | 65.07 | -0.41% | 0.49x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 5 | ALGO/USD | 0.09835 | 64.40 | -0.91% | 1.56x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | FIGHT/USD | 0.03441 | 64.04 | +0.92% | 0.60x | MODERATE 52/100 | EXTREME 87/100 | Do nothing |
| 7 | SUI/USD | 0.5788 | 63.84 | +0.29% | 0.85x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 8 | ETH/USD | 1464.11 | 62.38 | +0.40% | 0.77x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 9 | GBP/USD | 1.29562 | 58.65 | -0.00% | 1.11x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | HBAR/USD | 0.04707 | 55.55 | +0.30% | 4.11x | STRONG 83/100 | HIGH 60/100 | Watch |
| 11 | XDG/USD | 0.0474495 | 52.56 | -0.01% | 0.42x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BNB/USD | 445.01 | 43.36 | +0.32% | 0.66x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.08548 | 81.32 | +2.20% | 1.09x | 4336 | MODERATE 66/100 | VERY_HIGH 74/100 | Watch |
| 2 | DOT/USD | 0.548 | 73.47 | +1.12% | 1.27x | 10788 | STRONG 72/100 | HIGH 60/100 | Watch |
| 3 | AZTEC/USD | 0.009244 | 73.15 | +0.62% | 1.19x | 2816 | MODERATE 62/100 | EXTREME 86/100 | Do nothing |
| 4 | UNI/USD | 3.7988 | 62.01 | +0.13% | 1.09x | 8655 | MODERATE 56/100 | HIGH 62/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
