# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T07:01:06.470860+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53103425018
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d68118d383c4d71274478fdad035f6a959ce5ead (atomic ledger/results publication)
**Ledger generation:** 6127 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6009 | 88.185 | 81.539 | +4.15% | -0.26% | 1.80x | 5.0 | 2027-01-01T07:00:58.497118+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04307 | 78.636 | 85.300 | +6.16% | +0.14% | 0.26x | 14.0 | 2027-01-01T07:00:58.497118+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | WLD/USD | 0.2345 | 75.128 | 59.487 | +3.94% | +0.13% | 8.22x | 8.5 | 2027-01-01T07:00:58.497118+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 4 | MON/USD | 0.00923 | 73.079 | 72.474 | +6.58% | +0.33% | 0.90x | 21.7 | 2027-01-01T07:00:58.497118+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | LINK/USD | 7.43593 | 70.872 | 56.566 | +0.47% | -0.14% | 4.41x | 3.5 | 2027-01-01T07:00:58.497118+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 70.27 | 69.713 | 57.189 | +0.41% | -0.50% | 6.49x | 1.4 | 2027-01-01T07:00:58.497118+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DRIFT/USD | 0.006551 | 69.551 | 75.484 | +9.53% | +0.26% | 0.28x | 1.5 | 2027-01-01T07:00:58.497118+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | TIA/USD | 0.2554 | 69.054 | 64.791 | +5.32% | +0.28% | 1.29x | 7.8 | 2027-01-01T07:00:58.497118+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 9 | STRK/USD | 0.07979 | 68.887 | 68.337 | +3.44% | +0.13% | 0.99x | 21.4 | 2027-01-01T07:00:58.497118+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | ADA/USD | 0.125344 | 63.088 | 57.955 | +0.60% | +0.30% | 1.36x | 2.5 | 2027-01-01T07:00:58.497118+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 11 | VVV/USD | 35.321 | 61.318 | 64.790 | +1.68% | -0.04% | 0.67x | 2.8 | 2027-01-01T07:00:58.497118+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SOL/USD | 60.14 | 61.237 | 58.142 | +0.69% | +0.18% | 1.22x | 3.3 | 2027-01-01T07:00:58.497118+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 85.300 | 0.04307 | +0.14% | 0.26x |
| 2 | NEAR/USD | 81.539 | 2.6009 | -0.26% | 1.80x |
| 3 | DRIFT/USD | 75.484 | 0.006551 | +0.26% | 0.28x |
| 4 | MON/USD | 72.474 | 0.00923 | +0.33% | 0.90x |
| 5 | STRK/USD | 68.337 | 0.07979 | +0.13% | 0.99x |
| 6 | TIA/USD | 64.791 | 0.2554 | +0.28% | 1.29x |
| 7 | VVV/USD | 64.790 | 35.321 | -0.04% | 0.67x |
| 8 | WLD/USD | 59.487 | 0.2345 | +0.13% | 8.22x |
| 9 | SOL/USD | 58.142 | 60.14 | +0.18% | 1.22x |
| 10 | ADA/USD | 57.955 | 0.125344 | +0.30% | 1.36x |
| 11 | HYPE/USD | 57.189 | 70.27 | -0.50% | 6.49x |
| 12 | LINK/USD | 56.566 | 7.43593 | -0.14% | 4.41x |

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

- Persisted scans: 6127; predictions: 59415; observations: 3700404.
- Matured sampled outcomes across 1/6/24/48h: 184244; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1386 (sampled only; not a success-rate estimate).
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

**Writer:** 53103425018 · **Generation:** 6127 · **Legacy run:** 53103425018
**Main quote time:** 2027-01-01T07:01:06.470860+00:00 · **Legacy report time:** 2027-01-01T07:01:40.856609+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.6009 | 88.18 | -0.26% | 1.80x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD | 0.04307 | 78.64 | +0.14% | 0.26x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 3 | WLD/USD ⭐ | 0.2345 | 75.13 | +0.13% | 8.22x | STRONG 93/100 | HIGH 60/100 | Watch |
| 4 | MON/USD | 0.00923 | 73.08 | +0.33% | 0.90x | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |
| 5 | LINK/USD | 7.43593 | 70.87 | -0.14% | 4.41x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 70.27 | 69.71 | -0.50% | 6.49x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | DRIFT/USD | 0.006551 | 69.55 | +0.26% | 0.28x | MODERATE 65/100 | VERY_HIGH 82/100 | Watch |
| 8 | TIA/USD ⭐ | 0.2554 | 69.05 | +0.28% | 1.29x | STRONG 80/100 | HIGH 67/100 | Watch |
| 9 | STRK/USD | 0.07979 | 68.89 | +0.13% | 0.99x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 10 | ADA/USD ⭐ | 0.125344 | 63.09 | +0.30% | 1.36x | STRONG 87/100 | HIGH 55/100 | Watch |
| 11 | VVV/USD | 35.321 | 61.32 | -0.04% | 0.67x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | SOL/USD | 60.14 | 61.24 | +0.18% | 1.22x | MODERATE 56/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2345 | 81.40 | +0.13% | 8.22x | 4061 | STRONG 96/100 | HIGH 60/100 | Watch |
| 2 | TIA/USD ⭐ | 0.2554 | 80.03 | +0.28% | 1.29x | 2674 | STRONG 85/100 | HIGH 67/100 | Watch |
| 3 | DOT/USD | 0.5309 | 60.24 | +0.21% | 1.05x | 8137 | MODERATE 65/100 | HIGH 62/100 | Watch |
| 4 | ADA/USD ⭐ | 0.125344 | 60.11 | +0.30% | 1.36x | 13118 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** WLD/USD, TIA/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
