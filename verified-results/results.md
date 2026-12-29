# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T21:43:08.848172+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52619507654
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c3be3eb6069f42c53e7c34ae4d1c8ef050b8c802 (atomic ledger/results publication)
**Ledger generation:** 5855 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11342 | 100.868 | 97.951 | +6.39% | +0.94% | 0.82x | 3.5 | 2026-12-29T21:43:00.216409+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 859.68 | 95.871 | 91.308 | +5.22% | +0.08% | 1.42x | 0.5 | 2026-12-29T21:43:00.216409+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | STRK/USD | 0.05797 | 82.562 | 82.773 | +6.37% | +0.92% | 0.52x | 15.5 | 2026-12-29T21:43:00.216409+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | CAP/USD | 0.103911 | 76.638 | 60.689 | +4.13% | +0.19% | 3.48x | 2.4 | 2026-12-29T21:43:00.216409+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.4259 | 69.063 | 68.143 | +5.00% | -0.01% | 1.10x | 7.0 | 2026-12-29T21:43:00.216409+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2552 | 63.234 | 68.548 | +2.22% | +0.12% | 0.41x | 4.0 | 2026-12-29T21:43:00.216409+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | FIGHT/USD | 0.02134 | 62.619 | 67.833 | +11.03% | +0.33% | 0.31x | 23.5 | 2026-12-29T21:43:00.216409+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | ZAMA/USD | 0.03023 | 57.445 | 60.908 | +4.46% | +0.53% | 0.39x | 3.3 | 2026-12-29T21:43:00.216409+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | BASED/USD | 0.06204 | 57.113 | 68.246 | +11.32% | -1.47% | 0.62x | 17.7 | 2026-12-29T21:43:00.216409+00:00 | Not calibrated | WEAK 29/100 | EXTREME 91/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.286203 | 56.908 | 41.597 | +0.67% | +0.06% | 4.19x | 1.1 | 2026-12-29T21:43:00.216409+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1201 | 48.576 | 41.638 | +2.13% | +0.51% | 1.44x | 8.3 | 2026-12-29T21:43:00.216409+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 12 | AKT/USD | 0.35 | 25.482 | 28.493 | +0.43% | -0.06% | 0.73x | 11.5 | 2026-12-29T21:43:00.216409+00:00 | Not calibrated | WEAK 13/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 97.951 | 0.11342 | +0.94% | 0.82x |
| 2 | ZEC/USD | 91.308 | 859.68 | +0.08% | 1.42x |
| 3 | STRK/USD | 82.773 | 0.05797 | +0.92% | 0.52x |
| 4 | NEAR/USD | 68.548 | 2.2552 | +0.12% | 0.41x |
| 5 | BASED/USD | 68.246 | 0.06204 | -1.47% | 0.62x |
| 6 | PEARL/USD | 68.143 | 1.4259 | -0.01% | 1.10x |
| 7 | FIGHT/USD | 67.833 | 0.02134 | +0.33% | 0.31x |
| 8 | ZAMA/USD | 60.908 | 0.03023 | +0.53% | 0.39x |
| 9 | CAP/USD | 60.689 | 0.103911 | +0.19% | 3.48x |
| 10 | PONS/USD | 41.638 | 0.1201 | +0.51% | 1.44x |
| 11 | TRX/USD | 41.597 | 0.286203 | +0.06% | 4.19x |
| 12 | AKT/USD | 28.493 | 0.35 | -0.06% | 0.73x |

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

- Persisted scans: 5855; predictions: 56323; observations: 3535876.
- Matured sampled outcomes across 1/6/24/48h: 171499; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52619507654 · **Generation:** 5855 · **Legacy run:** 52619507654
**Main quote time:** 2026-12-29T21:43:08.848172+00:00 · **Legacy report time:** 2026-12-29T21:43:40.694970+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11342 | 100.87 | +0.94% | 0.82x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD ⭐ | 859.68 | 95.87 | +0.08% | 1.42x | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | STRK/USD | 0.05797 | 82.56 | +0.92% | 0.52x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 4 | CAP/USD ⭐ | 0.103911 | 76.64 | +0.19% | 3.48x | STRONG 93/100 | HIGH 60/100 | Watch |
| 5 | PEARL/USD | 1.4259 | 69.06 | -0.01% | 1.10x | MODERATE 45/100 | VERY_HIGH 73/100 | Watch |
| 6 | NEAR/USD | 2.2552 | 63.23 | +0.12% | 0.41x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 7 | FIGHT/USD | 0.02134 | 62.62 | +0.33% | 0.31x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 8 | ZAMA/USD | 0.03023 | 57.45 | +0.53% | 0.39x | MODERATE 59/100 | VERY_HIGH 82/100 | Watch |
| 9 | BASED/USD | 0.06204 | 57.11 | -1.47% | 0.62x | WEAK 29/100 | EXTREME 91/100 | Do nothing |
| 10 | TRX/USD | 0.286203 | 56.91 | +0.06% | 4.19x | STRONG 73/100 | HIGH 55/100 | Watch |
| 11 | PONS/USD | 0.1201 | 48.58 | +0.51% | 1.44x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 12 | AKT/USD | 0.35 | 25.48 | -0.06% | 0.73x | WEAK 13/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 859.3 | 95.15 | +0.08% | 1.42x | 45387 | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | CAP/USD ⭐ | 0.103911 | 91.50 | +0.19% | 3.48x | 4873 | STRONG 100/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ZEC/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
