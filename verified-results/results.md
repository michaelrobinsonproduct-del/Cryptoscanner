# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T00:57:04.385067+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53064772162
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4dc243756eccbc0165c66d32380ccc86591877a3 (atomic ledger/results publication)
**Ledger generation:** 6102 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.726e-06 | 56.319 | 41.184 | +0.30% | +0.03% | 2.53x | 5.4 | 2027-01-01T00:56:55.864441+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TIA/USD | 0.2442 | 47.546 | 32.136 | +0.70% | +0.08% | 2.82x | 8.2 | 2027-01-01T00:56:55.864441+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 3 | FARTCOIN/USD | 0.05991 | 39.998 | 37.064 | +0.45% | -0.22% | 1.40x | 10.0 | 2027-01-01T00:56:55.864441+00:00 | Not calibrated | WEAK 35/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 4.1899 | 39.109 | 37.576 | +1.10% | +0.55% | 0.88x | 7.6 | 2027-01-01T00:56:55.864441+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 5 | WLD/USD | 0.2276 | 33.079 | 39.232 | +0.89% | +0.26% | 0.25x | 8.8 | 2027-01-01T00:56:55.864441+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SHIB/USD | 2.97e-06 | 29.813 | 34.260 | +0.41% | +0.03% | 0.54x | 6.7 | 2027-01-01T00:56:55.864441+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | SEI/USD | 0.02979 | 27.929 | 32.344 | +0.81% | -0.07% | 0.59x | 10.1 | 2027-01-01T00:56:55.864441+00:00 | Not calibrated | WEAK 14/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 41.184 | 3.726e-06 | +0.03% | 2.53x |
| 2 | WLD/USD | 39.232 | 0.2276 | +0.26% | 0.25x |
| 3 | PIEVERSE/USD | 37.576 | 4.1899 | +0.55% | 0.88x |
| 4 | FARTCOIN/USD | 37.064 | 0.05991 | -0.22% | 1.40x |
| 5 | SHIB/USD | 34.260 | 2.97e-06 | +0.03% | 0.54x |
| 6 | SEI/USD | 32.344 | 0.02979 | -0.07% | 0.59x |
| 7 | TIA/USD | 32.136 | 0.2442 | +0.08% | 2.82x |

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

- Persisted scans: 6102; predictions: 59158; observations: 3685259.
- Matured sampled outcomes across 1/6/24/48h: 183039; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1343 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53064772162 · **Generation:** 6102 · **Legacy run:** 53064772162
**Main quote time:** 2027-01-01T00:57:04.385067+00:00 · **Legacy report time:** 2027-01-01T00:57:42.295092+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.726e-06 | 56.32 | +0.03% | 2.53x | STRONG 73/100 | HIGH 55/100 | Watch |
| 2 | TIA/USD ⭐ | 0.2442 | 47.55 | +0.08% | 2.82x | STRONG 79/100 | HIGH 67/100 | Watch |
| 3 | FARTCOIN/USD | 0.05991 | 40.00 | -0.22% | 1.40x | WEAK 35/100 | HIGH 67/100 | Watch |
| 4 | PIEVERSE/USD | 4.1899 | 39.11 | +0.55% | 0.88x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 5 | WLD/USD | 0.2276 | 33.08 | +0.26% | 0.25x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | SHIB/USD | 2.97e-06 | 29.81 | +0.03% | 0.54x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 7 | SEI/USD | 0.02979 | 27.93 | -0.07% | 0.59x | WEAK 14/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 59.85 | 59.22 | +0.05% | 3.68x | 36524 | STRONG 75/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD | 396.33 | 51.96 | +0.29% | 2.67x | 6307 | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | TIA/USD ⭐ | 0.2442 | 38.73 | +0.08% | 2.82x | 2790 | STRONG 74/100 | HIGH 67/100 | Watch |

**Same-run overlap:** TIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
