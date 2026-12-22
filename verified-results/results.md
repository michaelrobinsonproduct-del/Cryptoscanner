# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T19:50:21.944594+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51152645531
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8827ef1e756402bbcf3aea1ae7c36b328b282c0d (atomic ledger/results publication)
**Ledger generation:** 5060 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10489 | 97.615 | 99.523 | +8.82% | +0.63% | 0.49x | 1.0 | 2026-12-22T19:50:13.627875+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15189 | 64.107 | 68.955 | +2.85% | +0.31% | 0.36x | 10.6 | 2026-12-22T19:50:13.627875+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | MON/USD | 0.00784 | 60.874 | 60.035 | +5.52% | -0.38% | 1.27x | 25.5 | 2026-12-22T19:50:13.627875+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 4 | XBT/USD | 45271.1 | 55.670 | 59.240 | +0.61% | +0.06% | 0.62x | 0.0 | 2026-12-22T19:50:13.627875+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CAP/USD | 0.096665 | 54.000 | 38.892 | +1.21% | +0.02% | 3.85x | 6.1 | 2026-12-22T19:50:13.627875+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 6 | TRX/USD | 0.278789 | 48.077 | 50.223 | +0.48% | -0.01% | 0.79x | 1.0 | 2026-12-22T19:50:13.627875+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.08151 | 46.708 | 48.577 | +1.56% | -0.72% | 1.17x | 9.8 | 2026-12-22T19:50:13.627875+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.4337 | 45.847 | 41.014 | +1.03% | +1.54% | 0.71x | 6.3 | 2026-12-22T19:50:13.627875+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | OP/USD | 0.05997 | 41.234 | 47.266 | +2.69% | +0.47% | 0.16x | 5.0 | 2026-12-22T19:50:13.627875+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0479037 | 40.302 | 45.814 | +0.44% | +0.10% | 0.40x | 1.0 | 2026-12-22T19:50:13.627875+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 443.14 | 39.795 | 39.944 | +0.49% | +0.11% | 0.93x | 2.0 | 2026-12-22T19:50:13.627875+00:00 | Not calibrated | WEAK 40/100 | HIGH 62/100 | Watch | WATCH |
| 12 | DCR/USD | 7.417 | 33.605 | 39.497 | +1.60% | +0.16% | 0.33x | 5.4 | 2026-12-22T19:50:13.627875+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 99.523 | 0.10489 | +0.63% | 0.49x |
| 2 | ONDO/USD | 68.955 | 0.15189 | +0.31% | 0.36x |
| 3 | MON/USD | 60.035 | 0.00784 | -0.38% | 1.27x |
| 4 | XBT/USD | 59.240 | 45271.1 | +0.06% | 0.62x |
| 5 | TRX/USD | 50.223 | 0.278789 | -0.01% | 0.79x |
| 6 | CC/USD | 48.577 | 0.08151 | -0.72% | 1.17x |
| 7 | OP/USD | 47.266 | 0.05997 | +0.47% | 0.16x |
| 8 | XDG/USD | 45.814 | 0.0479037 | +0.10% | 0.40x |
| 9 | PEARL/USD | 41.014 | 1.4337 | +1.54% | 0.71x |
| 10 | BNB/USD | 39.944 | 443.14 | +0.11% | 0.93x |
| 11 | DCR/USD | 39.497 | 7.417 | +0.16% | 0.33x |
| 12 | CAP/USD | 38.892 | 0.096665 | +0.02% | 3.85x |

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

- Persisted scans: 5060; predictions: 49345; observations: 3056450.
- Matured sampled outcomes across 1/6/24/48h: 144221; gap abstentions: 49190. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1010 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51152645531 · **Generation:** 5060 · **Legacy run:** 51152645531
**Main quote time:** 2026-12-22T19:50:21.944594+00:00 · **Legacy report time:** 2026-12-22T19:51:03.139967+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10489 | 97.61 | +0.63% | 0.49x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 2 | ONDO/USD | 0.15189 | 64.11 | +0.31% | 0.36x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 3 | MON/USD | 0.00784 | 60.87 | -0.38% | 1.27x | WEAK 30/100 | VERY_HIGH 78/100 | Do nothing |
| 4 | XBT/USD | 45271.1 | 55.67 | +0.06% | 0.62x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 5 | CAP/USD | 0.096665 | 54.00 | +0.02% | 3.85x | STRONG 72/100 | HIGH 60/100 | Watch |
| 6 | TRX/USD | 0.278789 | 48.08 | -0.01% | 0.79x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 7 | CC/USD | 0.08151 | 46.71 | -0.72% | 1.17x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 8 | PEARL/USD | 1.4337 | 45.85 | +1.54% | 0.71x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 9 | OP/USD | 0.05997 | 41.23 | +0.47% | 0.16x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 10 | XDG/USD | 0.0479037 | 40.30 | +0.10% | 0.40x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 443.14 | 39.79 | +0.11% | 0.93x | WEAK 40/100 | HIGH 62/100 | Watch |
| 12 | DCR/USD | 7.417 | 33.61 | +0.16% | 0.33x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
