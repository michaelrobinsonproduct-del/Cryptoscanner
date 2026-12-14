# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T17:02:00.580867+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49341911987
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8b3b68944d1a2f4c2ef9c75ddc7c67a7bacef9a4 (atomic ledger/results publication)
**Ledger generation:** 4135 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.39 | 81.432 | 64.906 | +1.53% | +0.31% | 2.62x | 1.6 | 2026-12-14T17:01:51.602395+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 153.4767 | 72.931 | 74.346 | +3.51% | -0.15% | 0.94x | 10.5 | 2026-12-14T17:01:51.602395+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.7788 | 70.079 | 68.099 | +6.29% | +0.40% | 1.00x | 20.6 | 2026-12-14T17:01:51.602395+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | MON/USD | 0.00747 | 67.078 | 72.472 | +10.50% | +0.27% | 0.33x | 26.8 | 2026-12-14T17:01:51.602395+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | MORPHO/USD | 1.34141 | 61.358 | 41.961 | +2.35% | +0.88% | 11.88x | 12.0 | 2026-12-14T17:01:51.602395+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | ARB/USD | 0.1013 | 56.056 | 43.667 | +2.63% | -0.10% | 2.29x | 19.8 | 2026-12-14T17:01:51.602395+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | BASED/USD | 0.0427 | 52.661 | 54.511 | +5.07% | -1.72% | 1.68x | 23.4 | 2026-12-14T17:01:51.602395+00:00 | Not calibrated | WEAK 36/100 | EXTREME 89/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.07065 | 49.505 | 36.816 | +0.74% | -0.32% | 2.43x | 5.7 | 2026-12-14T17:01:51.602395+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 9 | TRX/USD | 0.277755 | 48.824 | 40.669 | +0.56% | -0.09% | 1.86x | 0.0 | 2026-12-14T17:01:51.602395+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 10 | STRK/USD | 0.03893 | 36.556 | 41.227 | +1.35% | +0.52% | 0.27x | 12.8 | 2026-12-14T17:01:51.602395+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XPL/USD | 0.0266 | 32.088 | 40.271 | +1.18% | +0.00% | 0.18x | 3.8 | 2026-12-14T17:01:51.602395+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | ATOM/USD | 0.9852 | 28.356 | 29.357 | +0.92% | -0.36% | 1.08x | 16.2 | 2026-12-14T17:01:51.602395+00:00 | Not calibrated | WEAK 19/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 74.346 | 153.4767 | -0.15% | 0.94x |
| 2 | MON/USD | 72.472 | 0.00747 | +0.27% | 0.33x |
| 3 | TRUMP/USD | 68.099 | 0.7788 | +0.40% | 1.00x |
| 4 | HYPE/USD | 64.906 | 62.39 | +0.31% | 2.62x |
| 5 | BASED/USD | 54.511 | 0.0427 | -1.72% | 1.68x |
| 6 | ARB/USD | 43.667 | 0.1013 | -0.10% | 2.29x |
| 7 | MORPHO/USD | 41.961 | 1.34141 | +0.88% | 11.88x |
| 8 | STRK/USD | 41.227 | 0.03893 | +0.52% | 0.27x |
| 9 | TRX/USD | 40.669 | 0.277755 | -0.09% | 1.86x |
| 10 | XPL/USD | 40.271 | 0.0266 | +0.00% | 0.18x |
| 11 | CC/USD | 36.816 | 0.07065 | -0.32% | 2.43x |
| 12 | ATOM/USD | 29.357 | 0.9852 | -0.36% | 1.08x |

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

- Persisted scans: 4135; predictions: 39792; observations: 2501625.
- Matured sampled outcomes across 1/6/24/48h: 118128; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49341911987 · **Generation:** 4135 · **Legacy run:** 49341911987
**Main quote time:** 2026-12-14T17:02:00.580867+00:00 · **Legacy report time:** 2026-12-14T17:02:21.775926+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.39 | 81.43 | +0.31% | 2.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 153.4767 | 72.93 | -0.15% | 0.94x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 3 | TRUMP/USD | 0.7788 | 70.08 | +0.40% | 1.00x | MODERATE 55/100 | VERY_HIGH 79/100 | Watch |
| 4 | MON/USD | 0.00747 | 67.08 | +0.27% | 0.33x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 5 | MORPHO/USD ⭐ | 1.34141 | 61.36 | +0.88% | 11.88x | STRONG 91/100 | VERY_HIGH 73/100 | Watch |
| 6 | ARB/USD | 0.1013 | 56.06 | -0.10% | 2.29x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 7 | BASED/USD | 0.0427 | 52.66 | -1.72% | 1.68x | WEAK 36/100 | EXTREME 89/100 | Do nothing |
| 8 | CC/USD | 0.07065 | 49.51 | -0.32% | 2.43x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 9 | TRX/USD | 0.277755 | 48.82 | -0.09% | 1.86x | WEAK 44/100 | HIGH 61/100 | Watch |
| 10 | STRK/USD | 0.03893 | 36.56 | +0.52% | 0.27x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 11 | XPL/USD | 0.0266 | 32.09 | +0.00% | 0.18x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 12 | ATOM/USD | 0.9852 | 28.36 | -0.36% | 1.08x | WEAK 19/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.35 | 70.54 | +0.31% | 2.62x | 12648 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MORPHO/USD ⭐ | 1.34141 | 57.36 | +0.88% | 11.88x | 2109 | STRONG 89/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** HYPE/USD, MORPHO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
