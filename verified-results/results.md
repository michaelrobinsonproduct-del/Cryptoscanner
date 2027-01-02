# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T11:39:38.915777+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53291083389
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2dd0b1396443e3857df2776988b842ab393ee9af (atomic ledger/results publication)
**Ledger generation:** 6245 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10885 | 66.599 | 63.334 | +2.11% | -0.11% | 1.38x | 12.9 | 2027-01-02T11:39:34.615049+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.00356 | 65.204 | 53.285 | +0.99% | +0.31% | 2.04x | 8.4 | 2027-01-02T11:39:34.615049+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 3 | STRK/USD | 0.07379 | 53.318 | 58.514 | +1.08% | -0.99% | 0.98x | 8.1 | 2027-01-02T11:39:34.615049+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | GRASS/USD | 0.3589 | 53.267 | 61.826 | +5.37% | -1.43% | 0.86x | 16.8 | 2027-01-02T11:39:34.615049+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.090147 | 50.989 | 45.374 | +1.87% | +0.48% | 1.32x | 6.1 | 2027-01-02T11:39:34.615049+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.75368 | 35.551 | 40.657 | +0.44% | -0.71% | 0.85x | 13.9 | 2027-01-02T11:39:34.615049+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 63.334 | 0.10885 | -0.11% | 1.38x |
| 2 | GRASS/USD | 61.826 | 0.3589 | -1.43% | 0.86x |
| 3 | STRK/USD | 58.514 | 0.07379 | -0.99% | 0.98x |
| 4 | PUMP/USD | 53.285 | 0.00356 | +0.31% | 2.04x |
| 5 | CAP/USD | 45.374 | 0.090147 | +0.48% | 1.32x |
| 6 | DGAI/USD | 40.657 | 0.75368 | -0.71% | 0.85x |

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

- Persisted scans: 6245; predictions: 60462; observations: 3771909.
- Matured sampled outcomes across 1/6/24/48h: 189478; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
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

**Writer:** 53291083389 · **Generation:** 6245 · **Legacy run:** 53291083389
**Main quote time:** 2027-01-02T11:39:38.915777+00:00 · **Legacy report time:** 2027-01-02T11:40:31.476550+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10885 | 66.60 | -0.11% | 1.38x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.00356 | 65.20 | +0.31% | 2.04x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD | 0.07379 | 53.32 | -0.99% | 0.98x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 4 | GRASS/USD | 0.3589 | 53.27 | -1.43% | 0.86x | WEAK 27/100 | VERY_HIGH 83/100 | Do nothing |
| 5 | CAP/USD ⭐ | 0.090147 | 50.99 | +0.48% | 1.32x | STRONG 80/100 | HIGH 60/100 | Watch |
| 6 | DGAI/USD | 0.75368 | 35.55 | -0.71% | 0.85x | WEAK 18/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.00356 | 53.36 | +0.23% | 2.61x | 8606 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.090199 | 52.06 | +0.35% | 1.63x | 11273 | STRONG 81/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** PUMP/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
