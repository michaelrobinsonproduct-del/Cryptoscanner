# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T10:27:02.107280+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49264590002
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 48760aea3b1d16fd7d617ada0dd135f72b825b17 (atomic ledger/results publication)
**Ledger generation:** 4098 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 152.2225 | 81.372 | 55.536 | +2.66% | +2.17% | 8.86x | 11.5 | 2026-12-14T10:26:54.203246+00:00 | Not calibrated | STRONG 91/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | TRUMP/USD | 0.8155 | 73.151 | 63.510 | +11.30% | -1.07% | 4.01x | 27.0 | 2026-12-14T10:26:54.203246+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | MON/USD | 0.00744 | 67.934 | 70.127 | +10.06% | +0.13% | 0.71x | 27.1 | 2026-12-14T10:26:54.203246+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09545 | 49.099 | 52.491 | +2.69% | -0.72% | 1.02x | 13.6 | 2026-12-14T10:26:54.203246+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | DOT/USD | 0.561 | 45.901 | 33.958 | +0.84% | +0.02% | 2.19x | 8.9 | 2026-12-14T10:26:54.203246+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04808 | 38.964 | 44.337 | +1.84% | +0.21% | 0.36x | 2.1 | 2026-12-14T10:26:54.203246+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | TIA/USD | 0.2415 | 38.467 | 46.622 | +2.63% | -0.25% | 0.31x | 8.3 | 2026-12-14T10:26:54.203246+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | UNI/USD | 3.9955 | 36.536 | 42.191 | +1.00% | -0.60% | 0.73x | 6.5 | 2026-12-14T10:26:54.203246+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.277412 | 33.653 | 36.853 | +0.44% | -0.03% | 0.70x | 2.5 | 2026-12-14T10:26:54.203246+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 70.127 | 0.00744 | +0.13% | 0.71x |
| 2 | TRUMP/USD | 63.510 | 0.8155 | -1.07% | 4.01x |
| 3 | TAO/USD | 55.536 | 152.2225 | +2.17% | 8.86x |
| 4 | ALGO/USD | 52.491 | 0.09545 | -0.72% | 1.02x |
| 5 | TIA/USD | 46.622 | 0.2415 | -0.25% | 0.31x |
| 6 | HBAR/USD | 44.337 | 0.04808 | +0.21% | 0.36x |
| 7 | UNI/USD | 42.191 | 3.9955 | -0.60% | 0.73x |
| 8 | TRX/USD | 36.853 | 0.277412 | -0.03% | 0.70x |
| 9 | DOT/USD | 33.958 | 0.561 | +0.02% | 2.19x |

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

- Persisted scans: 4098; predictions: 39352; observations: 2479352.
- Matured sampled outcomes across 1/6/24/48h: 116680; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49264590002 · **Generation:** 4098 · **Legacy run:** 49264590002
**Main quote time:** 2026-12-14T10:27:02.107280+00:00 · **Legacy report time:** 2026-12-14T10:27:48.079472+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 152.2225 | 81.37 | +2.17% | 8.86x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | TRUMP/USD | 0.8155 | 73.15 | -1.07% | 4.01x | MODERATE 57/100 | VERY_HIGH 82/100 | Watch |
| 3 | MON/USD | 0.00744 | 67.93 | +0.13% | 0.71x | WEAK 44/100 | VERY_HIGH 82/100 | Watch |
| 4 | ALGO/USD | 0.09545 | 49.10 | -0.72% | 1.02x | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing |
| 5 | DOT/USD | 0.561 | 45.90 | +0.02% | 2.19x | MODERATE 68/100 | HIGH 60/100 | Watch |
| 6 | HBAR/USD | 0.04808 | 38.96 | +0.21% | 0.36x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |
| 7 | TIA/USD | 0.2415 | 38.47 | -0.25% | 0.31x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | UNI/USD | 3.9955 | 36.54 | -0.60% | 0.73x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TRX/USD | 0.277412 | 33.65 | -0.03% | 0.70x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 152.2067 | 76.37 | +2.17% | 8.86x | 4800 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
