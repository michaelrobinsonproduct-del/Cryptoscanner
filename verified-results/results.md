# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T01:11:35.382065+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49189217053
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fa7a2fb6e8627bc03d978523a4d19924eeffa6d7 (atomic ledger/results publication)
**Ledger generation:** 4057 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.7418 | 50.442 | 32.799 | +1.24% | +0.53% | 7.02x | 14.9 | 2026-12-14T01:11:28.366319+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | CC/USD | 0.07085 | 46.867 | 39.110 | +1.03% | +0.51% | 1.52x | 4.2 | 2026-12-14T01:11:28.366319+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09326 | 41.004 | 39.075 | +0.33% | +0.12% | 1.13x | 8.6 | 2026-12-14T01:11:28.366319+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 4 | LINK/USD | 7.22685 | 40.038 | 35.991 | +0.27% | -0.20% | 1.50x | 4.1 | 2026-12-14T01:11:28.366319+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 5 | MON/USD | 0.00688 | 38.589 | 39.457 | +1.78% | +1.03% | 0.40x | 14.5 | 2026-12-14T01:11:28.366319+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.659e-06 | 37.427 | 42.624 | +1.11% | +0.36% | 0.30x | 2.7 | 2026-12-14T01:11:28.366319+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | HBAR/USD | 0.04743 | 30.727 | 33.634 | +0.47% | +0.21% | 0.60x | 4.2 | 2026-12-14T01:11:28.366319+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | XPL/USD | 0.02644 | 30.060 | 32.794 | +0.57% | +0.92% | 0.27x | 7.6 | 2026-12-14T01:11:28.366319+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.85101 | 28.629 | 27.890 | +0.30% | +0.22% | 0.96x | 36.5 | 2026-12-14T01:11:28.366319+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 42.624 | 3.659e-06 | +0.36% | 0.30x |
| 2 | MON/USD | 39.457 | 0.00688 | +1.03% | 0.40x |
| 3 | CC/USD | 39.110 | 0.07085 | +0.51% | 1.52x |
| 4 | ALGO/USD | 39.075 | 0.09326 | +0.12% | 1.13x |
| 5 | LINK/USD | 35.991 | 7.22685 | -0.20% | 1.50x |
| 6 | HBAR/USD | 33.634 | 0.04743 | +0.21% | 0.60x |
| 7 | TRUMP/USD | 32.799 | 0.7418 | +0.53% | 7.02x |
| 8 | XPL/USD | 32.794 | 0.02644 | +0.92% | 0.27x |
| 9 | DGAI/USD | 27.890 | 0.85101 | +0.22% | 0.96x |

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

- Persisted scans: 4057; predictions: 38895; observations: 2454670.
- Matured sampled outcomes across 1/6/24/48h: 114898; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 974 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49189217053 · **Generation:** 4057 · **Legacy run:** 49189217053
**Main quote time:** 2026-12-14T01:11:35.382065+00:00 · **Legacy report time:** 2026-12-14T01:12:26.971801+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7418 | 50.44 | +0.53% | 7.02x | STRONG 85/100 | VERY_HIGH 73/100 | Watch |
| 2 | CC/USD ⭐ | 0.07085 | 46.87 | +0.51% | 1.52x | STRONG 78/100 | HIGH 60/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.09326 | 41.00 | +0.12% | 1.13x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 4 | LINK/USD | 7.22685 | 40.04 | -0.20% | 1.50x | WEAK 40/100 | HIGH 66/100 | Watch |
| 5 | MON/USD | 0.00688 | 38.59 | +1.03% | 0.40x | WEAK 44/100 | VERY_HIGH 81/100 | Watch |
| 6 | PEPE/USD | 3.659e-06 | 37.43 | +0.36% | 0.30x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |
| 7 | HBAR/USD | 0.04743 | 30.73 | +0.21% | 0.60x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |
| 8 | XPL/USD | 0.02644 | 30.06 | +0.92% | 0.27x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |
| 9 | DGAI/USD | 0.85101 | 28.63 | +0.22% | 0.96x | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07071 | 44.47 | +0.51% | 1.52x | 3965 | STRONG 77/100 | HIGH 60/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.7419 | 39.46 | +0.53% | 7.02x | 1667 | STRONG 80/100 | VERY_HIGH 73/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.09327 | 33.64 | +0.12% | 1.13x | 4641 | MODERATE 47/100 | HIGH 68/100 | Watch |

**Same-run overlap:** TRUMP/USD, CC/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
