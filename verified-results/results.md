# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T11:10:30.645897+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53287882623
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cc793b0a885becde23cbf34999cc0703f4027778 (atomic ledger/results publication)
**Ledger generation:** 6243 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.1085 | 76.099 | 58.239 | +1.78% | +2.75% | 1.41x | 18.5 | 2027-01-02T11:10:26.832882+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.3633 | 75.650 | 69.374 | +6.66% | -0.57% | 1.92x | 16.5 | 2027-01-02T11:10:26.832882+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | STRK/USD | 0.0738 | 61.992 | 56.572 | +1.10% | +0.71% | 1.19x | 12.2 | 2027-01-02T11:10:26.832882+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003566 | 55.814 | 54.313 | +1.16% | +0.65% | 0.83x | 8.4 | 2027-01-02T11:10:26.832882+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.75649 | 45.215 | 43.868 | +0.81% | +0.01% | 1.13x | 13.0 | 2027-01-02T11:10:26.832882+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 6 | BNB/USD | 449.87 | 34.653 | 34.809 | +0.26% | +0.21% | 0.88x | 3.8 | 2027-01-02T11:10:26.832882+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 7 | CAP/USD | 0.089698 | 33.249 | 39.627 | +1.36% | +0.42% | 0.15x | 10.7 | 2027-01-02T11:10:26.832882+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04116 | 32.789 | 42.253 | +0.98% | -0.22% | 0.16x | 2.4 | 2027-01-02T11:10:26.832882+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 69.374 | 0.3633 | -0.57% | 1.92x |
| 2 | ALGO/USD | 58.239 | 0.1085 | +2.75% | 1.41x |
| 3 | STRK/USD | 56.572 | 0.0738 | +0.71% | 1.19x |
| 4 | PUMP/USD | 54.313 | 0.003566 | +0.65% | 0.83x |
| 5 | DGAI/USD | 43.868 | 0.75649 | +0.01% | 1.13x |
| 6 | NIGHT/USD | 42.253 | 0.04116 | -0.22% | 0.16x |
| 7 | CAP/USD | 39.627 | 0.089698 | +0.42% | 0.15x |
| 8 | BNB/USD | 34.809 | 449.87 | +0.21% | 0.88x |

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

- Persisted scans: 6243; predictions: 60449; observations: 3770697.
- Matured sampled outcomes across 1/6/24/48h: 189408; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 53287882623 · **Generation:** 6243 · **Legacy run:** 53287882623
**Main quote time:** 2027-01-02T11:10:30.645897+00:00 · **Legacy report time:** 2027-01-02T11:11:18.259893+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.1085 | 76.10 | +2.75% | 1.41x | STRONG 88/100 | HIGH 61/100 | Watch |
| 2 | GRASS/USD | 0.3633 | 75.65 | -0.57% | 1.92x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 3 | STRK/USD ⭐ | 0.0738 | 61.99 | +0.71% | 1.19x | STRONG 71/100 | HIGH 68/100 | Watch |
| 4 | PUMP/USD | 0.003566 | 55.81 | +0.65% | 0.83x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 5 | DGAI/USD | 0.75649 | 45.22 | +0.01% | 1.13x | WEAK 43/100 | HIGH 68/100 | Watch |
| 6 | BNB/USD | 449.87 | 34.65 | +0.21% | 0.88x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 7 | CAP/USD | 0.089698 | 33.25 | +0.42% | 0.15x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |
| 8 | NIGHT/USD | 0.04116 | 32.79 | -0.22% | 0.16x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10831 | 65.90 | +2.75% | 1.41x | 7463 | STRONG 83/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD ⭐ | 0.07446 | 63.88 | +0.71% | 1.19x | 10569 | STRONG 72/100 | HIGH 68/100 | Watch |

**Same-run overlap:** ALGO/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
