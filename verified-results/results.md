# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T23:58:08.699163+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53218208333
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8140f63ade5e2ead07b2d601a7644f6fb2c9e5ee (atomic ledger/results publication)
**Ledger generation:** 6197 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 36.438 | 82.079 | 84.729 | +4.89% | +0.13% | 0.67x | 9.1 | 2027-01-01T23:58:03.108174+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | QNT/USD | 119.73 | 77.232 | 83.004 | +4.78% | -0.73% | 0.79x | 10.9 | 2027-01-01T23:58:03.108174+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5875 | 69.721 | 77.963 | +3.61% | -0.14% | 0.24x | 4.6 | 2027-01-01T23:58:03.108174+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1237 | 61.626 | 46.626 | +1.23% | +0.00% | 3.15x | 16.2 | 2027-01-01T23:58:03.108174+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.4263 | 57.293 | 44.525 | +1.88% | -0.45% | 3.42x | 8.4 | 2027-01-01T23:58:03.108174+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.7504 | 53.417 | 56.827 | +2.88% | -0.29% | 0.80x | 16.0 | 2027-01-01T23:58:03.108174+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 7 | MON/USD | 0.00884 | 47.917 | 43.922 | +2.08% | +0.46% | 1.17x | 11.3 | 2027-01-01T23:58:03.108174+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | SKY/USD | 0.04284 | 45.246 | 38.221 | +1.40% | +0.37% | 1.51x | 7.0 | 2027-01-01T23:58:03.108174+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04083 | 32.769 | 39.280 | +0.64% | -0.24% | 0.47x | 2.5 | 2027-01-01T23:58:03.108174+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | GRASS/USD | 0.3416 | 31.560 | 35.390 | +1.76% | +0.44% | 0.40x | 17.6 | 2027-01-01T23:58:03.108174+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | ONDO/USD | 0.13548 | 29.486 | 36.075 | +0.85% | +0.44% | 0.12x | 8.1 | 2027-01-01T23:58:03.108174+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 84.729 | 36.438 | +0.13% | 0.67x |
| 2 | QNT/USD | 83.004 | 119.73 | -0.73% | 0.79x |
| 3 | NEAR/USD | 77.963 | 2.5875 | -0.14% | 0.24x |
| 4 | DGAI/USD | 56.827 | 0.7504 | -0.29% | 0.80x |
| 5 | ENA/USD | 46.626 | 0.1237 | +0.00% | 3.15x |
| 6 | PEARL/USD | 44.525 | 1.4263 | -0.45% | 3.42x |
| 7 | MON/USD | 43.922 | 0.00884 | +0.46% | 1.17x |
| 8 | NIGHT/USD | 39.280 | 0.04083 | -0.24% | 0.47x |
| 9 | SKY/USD | 38.221 | 0.04284 | +0.37% | 1.51x |
| 10 | ONDO/USD | 36.075 | 0.13548 | +0.44% | 0.12x |
| 11 | GRASS/USD | 35.390 | 0.3416 | +0.44% | 0.40x |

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

- Persisted scans: 6197; predictions: 60246; observations: 3742821.
- Matured sampled outcomes across 1/6/24/48h: 187712; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 53218208333 · **Generation:** 6197 · **Legacy run:** 53218208333
**Main quote time:** 2027-01-01T23:58:08.699163+00:00 · **Legacy report time:** 2027-01-01T23:59:00.420467+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 36.438 | 82.08 | +0.13% | 0.67x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 2 | QNT/USD | 119.73 | 77.23 | -0.73% | 0.79x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 3 | NEAR/USD | 2.5875 | 69.72 | -0.14% | 0.24x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 4 | ENA/USD | 0.1237 | 61.63 | +0.00% | 3.15x | STRONG 71/100 | HIGH 61/100 | Watch |
| 5 | PEARL/USD | 1.4263 | 57.29 | -0.45% | 3.42x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 6 | DGAI/USD | 0.7504 | 53.42 | -0.29% | 0.80x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |
| 7 | MON/USD ⭐ | 0.00884 | 47.92 | +0.46% | 1.17x | MODERATE 64/100 | VERY_HIGH 73/100 | Watch |
| 8 | SKY/USD ⭐ | 0.04284 | 45.25 | +0.37% | 1.51x | STRONG 78/100 | HIGH 60/100 | Consider small entry |
| 9 | NIGHT/USD | 0.04083 | 32.77 | -0.24% | 0.47x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | GRASS/USD | 0.3416 | 31.56 | +0.44% | 0.40x | WEAK 41/100 | VERY_HIGH 81/100 | Watch |
| 11 | ONDO/USD | 0.13548 | 29.49 | +0.44% | 0.12x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FARTCOIN/USD | 0.06784 | 86.26 | +0.40% | 1.01x | 7547 | STRONG 73/100 | HIGH 68/100 | Watch |
| 2 | MON/USD ⭐ | 0.00882 | 49.23 | +0.46% | 1.17x | 3507 | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 3 | SKY/USD ⭐ | 0.04284 | 46.58 | +0.37% | 1.51x | 2377 | STRONG 78/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** MON/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
