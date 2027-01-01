# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T18:26:21.725053+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53179138779
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1fc2bb2d85e500f181ba00c1f4a4c6d53d1d2da6 (atomic ledger/results publication)
**Ledger generation:** 6174 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.852 | 118.684 | 97.941 | +11.84% | +1.15% | 2.52x | 4.1 | 2027-01-01T18:26:14.894626+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.6908 | 92.582 | 97.211 | +7.75% | -0.32% | 0.69x | 5.6 | 2027-01-01T18:26:14.894626+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1299 | 92.073 | 81.650 | +6.30% | -0.92% | 8.45x | 7.7 | 2027-01-01T18:26:14.894626+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ADA/USD | 0.128253 | 86.364 | 72.299 | +2.93% | -0.19% | 5.36x | 6.5 | 2027-01-01T18:26:14.894626+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DRIFT/USD | 0.006521 | 86.162 | 69.391 | +9.03% | +0.35% | 2.98x | 13.8 | 2027-01-01T18:26:14.894626+00:00 | Not calibrated | STRONG 93/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | HYPE/USD | 72.96 | 84.683 | 82.753 | +4.26% | -0.46% | 1.42x | 4.1 | 2027-01-01T18:26:14.894626+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.77397 | 78.225 | 76.243 | +6.11% | +0.19% | 1.10x | 23.0 | 2027-01-01T18:26:14.894626+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.10781 | 76.902 | 77.245 | +11.02% | -0.71% | 1.32x | 14.9 | 2027-01-01T18:26:14.894626+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 9 | ZEC/USD | 1037.27 | 75.972 | 69.632 | +2.59% | -0.49% | 1.88x | 6.9 | 2027-01-01T18:26:14.894626+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.04233 | 68.187 | 64.884 | +4.34% | -0.38% | 1.52x | 2.4 | 2027-01-01T18:26:14.894626+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XRP/USD | 0.75064 | 64.863 | 66.180 | +1.61% | -0.12% | 0.93x | 0.1 | 2027-01-01T18:26:14.894626+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SOL/USD | 60.69 | 63.115 | 65.427 | +1.61% | -0.18% | 0.86x | 1.6 | 2027-01-01T18:26:14.894626+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 97.941 | 38.852 | +1.15% | 2.52x |
| 2 | NEAR/USD | 97.211 | 2.6908 | -0.32% | 0.69x |
| 3 | HYPE/USD | 82.753 | 72.96 | -0.46% | 1.42x |
| 4 | ENA/USD | 81.650 | 0.1299 | -0.92% | 8.45x |
| 5 | USELESS/USD | 77.245 | 0.10781 | -0.71% | 1.32x |
| 6 | DGAI/USD | 76.243 | 0.77397 | +0.19% | 1.10x |
| 7 | ADA/USD | 72.299 | 0.128253 | -0.19% | 5.36x |
| 8 | ZEC/USD | 69.632 | 1037.27 | -0.49% | 1.88x |
| 9 | DRIFT/USD | 69.391 | 0.006521 | +0.35% | 2.98x |
| 10 | XRP/USD | 66.180 | 0.75064 | -0.12% | 0.93x |
| 11 | SOL/USD | 65.427 | 60.69 | -0.18% | 0.86x |
| 12 | NIGHT/USD | 64.884 | 0.04233 | -0.38% | 1.52x |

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

- Persisted scans: 6174; predictions: 59979; observations: 3728884.
- Matured sampled outcomes across 1/6/24/48h: 186657; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1406 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53179138779 · **Generation:** 6174 · **Legacy run:** 53179138779
**Main quote time:** 2027-01-01T18:26:21.725053+00:00 · **Legacy report time:** 2027-01-01T18:27:06.073847+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.852 | 118.68 | +1.15% | 2.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 2.6908 | 92.58 | -0.32% | 0.69x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | ENA/USD | 0.1299 | 92.07 | -0.92% | 8.45x | STRONG 76/100 | HIGH 61/100 | Watch |
| 4 | ADA/USD | 0.128253 | 86.36 | -0.19% | 5.36x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | DRIFT/USD | 0.006521 | 86.16 | +0.35% | 2.98x | STRONG 93/100 | VERY_HIGH 73/100 | Watch |
| 6 | HYPE/USD | 72.96 | 84.68 | -0.46% | 1.42x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 7 | DGAI/USD ⭐ | 0.77397 | 78.22 | +0.19% | 1.10x | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 8 | USELESS/USD | 0.10781 | 76.90 | -0.71% | 1.32x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 9 | ZEC/USD | 1037.27 | 75.97 | -0.49% | 1.88x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 10 | NIGHT/USD | 0.04233 | 68.19 | -0.38% | 1.52x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 11 | XRP/USD | 0.75064 | 64.86 | -0.12% | 0.93x | WEAK 37/100 | HIGH 68/100 | Watch |
| 12 | SOL/USD | 60.69 | 63.12 | -0.18% | 0.86x | WEAK 37/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.906 | 95.13 | +1.15% | 2.52x | 10994 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.77478 | 79.98 | +0.19% | 1.10x | 37119 | MODERATE 65/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** VVV/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
