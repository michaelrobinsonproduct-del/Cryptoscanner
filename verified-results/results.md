# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T14:32:19.786712+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53151426146
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 07c2050cd043f3b3563f08f903ce06134fd9fb1f (atomic ledger/results publication)
**Ledger generation:** 6158 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.64 | 100.337 | 91.746 | +8.35% | +1.44% | 1.14x | 4.8 | 2027-01-01T14:32:13.138833+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.6948 | 99.874 | 95.919 | +7.91% | +0.29% | 1.25x | 8.2 | 2027-01-01T14:32:13.138833+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | TIA/USD | 0.2614 | 88.803 | 73.803 | +7.79% | +0.00% | 4.02x | 7.7 | 2027-01-01T14:32:13.138833+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 4 | ADA/USD | 0.129327 | 85.590 | 78.589 | +3.80% | -0.58% | 1.99x | 6.0 | 2027-01-01T14:32:13.138833+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DOT/USD | 0.541 | 78.515 | 63.976 | +3.74% | -0.09% | 2.87x | 1.8 | 2027-01-01T14:32:13.138833+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LINK/USD | 7.53695 | 78.444 | 65.954 | +1.84% | -0.50% | 16.66x | 3.8 | 2027-01-01T14:32:13.138833+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04296 | 77.562 | 74.354 | +5.89% | -1.13% | 1.88x | 7.0 | 2027-01-01T14:32:13.138833+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1611.76 | 74.333 | 60.508 | +0.89% | -0.24% | 2.52x | 1.5 | 2027-01-01T14:32:13.138833+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | USELESS/USD | 0.10474 | 71.301 | 81.091 | +7.86% | -0.87% | 0.46x | 12.4 | 2027-01-01T14:32:13.138833+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | ZEC/USD | 1015.03 | 68.463 | 55.637 | +0.39% | -0.43% | 3.37x | 4.1 | 2027-01-01T14:32:13.138833+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 11 | HYPE/USD | 72.12 | 68.082 | 75.019 | +3.06% | -0.28% | 0.44x | 2.8 | 2027-01-01T14:32:13.138833+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | DGAI/USD | 0.75945 | 66.065 | 66.043 | +4.12% | -0.15% | 1.08x | 15.2 | 2027-01-01T14:32:13.138833+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 95.919 | 2.6948 | +0.29% | 1.25x |
| 2 | VVV/USD | 91.746 | 37.64 | +1.44% | 1.14x |
| 3 | USELESS/USD | 81.091 | 0.10474 | -0.87% | 0.46x |
| 4 | ADA/USD | 78.589 | 0.129327 | -0.58% | 1.99x |
| 5 | HYPE/USD | 75.019 | 72.12 | -0.28% | 0.44x |
| 6 | NIGHT/USD | 74.354 | 0.04296 | -1.13% | 1.88x |
| 7 | TIA/USD | 73.803 | 0.2614 | +0.00% | 4.02x |
| 8 | DGAI/USD | 66.043 | 0.75945 | -0.15% | 1.08x |
| 9 | LINK/USD | 65.954 | 7.53695 | -0.50% | 16.66x |
| 10 | DOT/USD | 63.976 | 0.541 | -0.09% | 2.87x |
| 11 | ETH/USD | 60.508 | 1611.76 | -0.24% | 2.52x |
| 12 | ZEC/USD | 55.637 | 1015.03 | -0.43% | 3.37x |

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

- Persisted scans: 6158; predictions: 59787; observations: 3719189.
- Matured sampled outcomes across 1/6/24/48h: 185818; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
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

**Writer:** 53151426146 · **Generation:** 6158 · **Legacy run:** 53151426146
**Main quote time:** 2027-01-01T14:32:19.786712+00:00 · **Legacy report time:** 2027-01-01T14:33:03.361665+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.64 | 100.34 | +1.44% | 1.14x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.6948 | 99.87 | +0.29% | 1.25x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | TIA/USD | 0.2614 | 88.80 | +0.00% | 4.02x | STRONG 89/100 | HIGH 60/100 | Watch |
| 4 | ADA/USD | 0.129327 | 85.59 | -0.58% | 1.99x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | DOT/USD | 0.541 | 78.51 | -0.09% | 2.87x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | LINK/USD | 7.53695 | 78.44 | -0.50% | 16.66x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD | 0.04296 | 77.56 | -1.13% | 1.88x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1611.76 | 74.33 | -0.24% | 2.52x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | USELESS/USD | 0.10474 | 71.30 | -0.87% | 0.46x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 10 | ZEC/USD | 1015.03 | 68.46 | -0.43% | 3.37x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 11 | HYPE/USD | 72.12 | 68.08 | -0.28% | 0.44x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | DGAI/USD | 0.75945 | 66.06 | -0.15% | 1.08x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6958 | 89.25 | +0.29% | 1.25x | 22079 | STRONG 90/100 | HIGH 62/100 | Watch |
| 2 | VVV/USD ⭐ | 37.594 | 86.34 | +1.44% | 1.14x | 8105 | STRONG 83/100 | HIGH 68/100 | Watch |
| 3 | ACU/USD | 0.1147 | 73.18 | +1.06% | 1.02x | 5580 | STRONG 72/100 | HIGH 67/100 | Watch |

**Same-run overlap:** VVV/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
