# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T19:16:49.298403+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53185647899
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b2664a89ecbc03f4aaf977fa44d66328a7b33c94 (atomic ledger/results publication)
**Ledger generation:** 6178 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6682 | 111.363 | 97.187 | +6.84% | -0.16% | 4.76x | 5.6 | 2027-01-01T19:16:40.707657+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DRIFT/USD | 0.006522 | 95.514 | 74.778 | +9.05% | +1.15% | 4.36x | 3.1 | 2027-01-01T19:16:40.707657+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 37.976 | 89.327 | 96.705 | +9.32% | -1.28% | 0.90x | 6.6 | 2027-01-01T19:16:40.707657+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 4 | HYPE/USD | 72.64 | 85.341 | 80.919 | +3.80% | -0.29% | 1.59x | 1.4 | 2027-01-01T19:16:40.707657+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1311 | 80.734 | 82.986 | +7.28% | +0.08% | 0.74x | 7.7 | 2027-01-01T19:16:40.707657+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ADA/USD | 0.127288 | 80.052 | 67.206 | +2.16% | -0.43% | 3.07x | 5.8 | 2027-01-01T19:16:40.707657+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.76571 | 73.395 | 75.823 | +4.98% | -0.44% | 0.98x | 7.6 | 2027-01-01T19:16:40.707657+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.003775 | 71.637 | 64.200 | +2.81% | -0.27% | 1.88x | 2.7 | 2027-01-01T19:16:40.707657+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04225 | 71.471 | 63.522 | +4.14% | +0.00% | 1.79x | 2.4 | 2027-01-01T19:16:40.707657+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 10 | USELESS/USD | 0.10539 | 71.033 | 77.785 | +8.53% | -1.35% | 1.00x | 13.3 | 2027-01-01T19:16:40.707657+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 11 | SOL/USD | 60.56 | 70.865 | 63.901 | +1.39% | -0.13% | 1.76x | 1.7 | 2027-01-01T19:16:40.707657+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5578 | 68.748 | 61.636 | +1.58% | -0.32% | 1.87x | 1.8 | 2027-01-01T19:16:40.707657+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.187 | 2.6682 | -0.16% | 4.76x |
| 2 | VVV/USD | 96.705 | 37.976 | -1.28% | 0.90x |
| 3 | ENA/USD | 82.986 | 0.1311 | +0.08% | 0.74x |
| 4 | HYPE/USD | 80.919 | 72.64 | -0.29% | 1.59x |
| 5 | USELESS/USD | 77.785 | 0.10539 | -1.35% | 1.00x |
| 6 | DGAI/USD | 75.823 | 0.76571 | -0.44% | 0.98x |
| 7 | DRIFT/USD | 74.778 | 0.006522 | +1.15% | 4.36x |
| 8 | ADA/USD | 67.206 | 0.127288 | -0.43% | 3.07x |
| 9 | PUMP/USD | 64.200 | 0.003775 | -0.27% | 1.88x |
| 10 | SOL/USD | 63.901 | 60.56 | -0.13% | 1.76x |
| 11 | NIGHT/USD | 63.522 | 0.04225 | +0.00% | 1.79x |
| 12 | SUI/USD | 61.636 | 0.5578 | -0.32% | 1.87x |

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

- Persisted scans: 6178; predictions: 60027; observations: 3731308.
- Matured sampled outcomes across 1/6/24/48h: 186792; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1406 (sampled only; not a success-rate estimate).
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

**Writer:** 53185647899 · **Generation:** 6178 · **Legacy run:** 53185647899
**Main quote time:** 2027-01-01T19:16:49.298403+00:00 · **Legacy report time:** 2027-01-01T19:17:24.602689+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.6682 | 111.36 | -0.16% | 4.76x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | DRIFT/USD | 0.006522 | 95.51 | +1.15% | 4.36x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | VVV/USD | 37.976 | 89.33 | -1.28% | 0.90x | MODERATE 50/100 | VERY_HIGH 72/100 | Do nothing |
| 4 | HYPE/USD | 72.64 | 85.34 | -0.29% | 1.59x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | ENA/USD | 0.1311 | 80.73 | +0.08% | 0.74x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | ADA/USD | 0.127288 | 80.05 | -0.43% | 3.07x | STRONG 70/100 | HIGH 61/100 | Watch |
| 7 | DGAI/USD | 0.76571 | 73.40 | -0.44% | 0.98x | WEAK 42/100 | HIGH 68/100 | Watch |
| 8 | PUMP/USD | 0.003775 | 71.64 | -0.27% | 1.88x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 9 | NIGHT/USD | 0.04225 | 71.47 | +0.00% | 1.79x | STRONG 71/100 | HIGH 60/100 | Watch |
| 10 | USELESS/USD | 0.10539 | 71.03 | -1.35% | 1.00x | WEAK 41/100 | VERY_HIGH 78/100 | Do nothing |
| 11 | SOL/USD | 60.56 | 70.86 | -0.13% | 1.76x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 12 | SUI/USD | 0.5578 | 68.75 | -0.32% | 1.87x | MODERATE 54/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.14043 | 81.55 | +0.09% | 3.87x | 5155 | STRONG 86/100 | HIGH 60/100 | Watch |
| 2 | PENGU/USD | 0.003675 | 81.52 | +0.27% | 4.43x | 3479 | STRONG 96/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
