# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T23:13:06.922410+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53052747401
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ec6c441e9a8b43710d4fffb81021112427230360 (atomic ledger/results publication)
**Ledger generation:** 6095 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.10521 | 98.906 | 99.525 | +8.10% | +0.71% | 0.58x | 1.0 | 2026-12-31T23:12:58.794721+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | STRK/USD | 0.0772 | 86.352 | 86.100 | +4.91% | +0.17% | 0.94x | 6.5 | 2026-12-31T23:12:58.794721+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 69.89 | 83.897 | 92.922 | +5.62% | -0.75% | 0.47x | 2.9 | 2026-12-31T23:12:58.794721+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ZAMA/USD | 0.03856 | 81.741 | 78.870 | +6.61% | +0.08% | 1.25x | 2.6 | 2026-12-31T23:12:58.794721+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003662 | 81.111 | 84.336 | +5.17% | -1.39% | 1.37x | 8.2 | 2026-12-31T23:12:58.794721+00:00 | Not calibrated | MODERATE 61/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 1009.2 | 69.691 | 76.795 | +3.68% | -0.87% | 0.72x | 7.9 | 2026-12-31T23:12:58.794721+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ACU/USD | 0.1102 | 51.739 | 57.286 | +4.85% | +0.36% | 0.26x | 18.1 | 2026-12-31T23:12:58.794721+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | PAXG/USD | 3552.64 | 44.572 | 49.301 | +1.30% | -0.00% | 0.53x | 2.0 | 2026-12-31T23:12:58.794721+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | DGAI/USD | 0.72784 | 43.862 | 45.970 | +1.55% | -1.17% | 1.37x | 18.9 | 2026-12-31T23:12:58.794721+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 71/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.525 | 0.10521 | +0.71% | 0.58x |
| 2 | HYPE/USD | 92.922 | 69.89 | -0.75% | 0.47x |
| 3 | STRK/USD | 86.100 | 0.0772 | +0.17% | 0.94x |
| 4 | PUMP/USD | 84.336 | 0.003662 | -1.39% | 1.37x |
| 5 | ZAMA/USD | 78.870 | 0.03856 | +0.08% | 1.25x |
| 6 | ZEC/USD | 76.795 | 1009.2 | -0.87% | 0.72x |
| 7 | ACU/USD | 57.286 | 0.1102 | +0.36% | 0.26x |
| 8 | PAXG/USD | 49.301 | 3552.64 | -0.00% | 0.53x |
| 9 | DGAI/USD | 45.970 | 0.72784 | -1.17% | 1.37x |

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

- Persisted scans: 6095; predictions: 59102; observations: 3681021.
- Matured sampled outcomes across 1/6/24/48h: 182685; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1333 (sampled only; not a success-rate estimate).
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

**Writer:** 53052747401 · **Generation:** 6095 · **Legacy run:** 53052747401
**Main quote time:** 2026-12-31T23:13:06.922410+00:00 · **Legacy report time:** 2026-12-31T23:13:57.651430+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.10521 | 98.91 | +0.71% | 0.58x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 2 | STRK/USD | 0.0772 | 86.35 | +0.17% | 0.94x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 69.89 | 83.90 | -0.75% | 0.47x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 4 | ZAMA/USD ⭐ | 0.03856 | 81.74 | +0.08% | 1.25x | STRONG 76/100 | HIGH 67/100 | Watch |
| 5 | PUMP/USD | 0.003662 | 81.11 | -1.39% | 1.37x | MODERATE 61/100 | HIGH 65/100 | Do nothing |
| 6 | ZEC/USD | 1009.2 | 69.69 | -0.87% | 0.72x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 7 | ACU/USD | 0.1102 | 51.74 | +0.36% | 0.26x | MODERATE 51/100 | VERY_HIGH 81/100 | Watch |
| 8 | PAXG/USD | 3552.64 | 44.57 | -0.00% | 0.53x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | DGAI/USD | 0.72784 | 43.86 | -1.17% | 1.37x | WEAK 37/100 | VERY_HIGH 71/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZAMA/USD ⭐ | 0.0386 | 84.14 | +0.08% | 1.25x | 5707 | STRONG 77/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ZAMA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
