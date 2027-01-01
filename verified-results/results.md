# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T15:02:37.598275+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53154838858
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 34a18a86961487a592d6769e7962b4688f96d058 (atomic ledger/results publication)
**Ledger generation:** 6160 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6756 | 109.486 | 96.451 | +7.14% | -0.39% | 4.66x | 7.1 | 2027-01-01T15:02:28.470721+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 71.99 | 86.225 | 74.410 | +2.87% | -0.64% | 3.43x | 1.4 | 2027-01-01T15:02:28.470721+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003698 | 83.292 | 62.841 | +4.67% | +1.09% | 2.55x | 8.1 | 2027-01-01T15:02:28.470721+00:00 | Not calibrated | STRONG 97/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | SUI/USD | 0.5578 | 79.297 | 64.297 | +1.58% | +0.00% | 3.44x | 3.6 | 2027-01-01T15:02:28.470721+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 60.45 | 77.280 | 62.611 | +1.21% | -0.07% | 3.79x | 1.7 | 2027-01-01T15:02:28.470721+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1609.44 | 74.527 | 60.205 | +0.75% | -0.14% | 2.65x | 0.1 | 2027-01-01T15:02:28.470721+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.76327 | 74.064 | 73.643 | +4.64% | +0.12% | 0.98x | 7.5 | 2027-01-01T15:02:28.470721+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XRP/USD | 0.74335 | 73.405 | 58.869 | +0.62% | -0.09% | 4.82x | 0.9 | 2027-01-01T15:02:28.470721+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | USELESS/USD | 0.10477 | 72.272 | 74.770 | +7.89% | -0.78% | 1.14x | 24.9 | 2027-01-01T15:02:28.470721+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 10 | VVV/USD | 37.011 | 71.679 | 86.971 | +6.54% | -2.07% | 0.51x | 12.2 | 2027-01-01T15:02:28.470721+00:00 | Not calibrated | WEAK 36/100 | EXTREME 86/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.128956 | 70.788 | 75.332 | +3.50% | -0.12% | 0.61x | 8.3 | 2027-01-01T15:02:28.470721+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.04302 | 70.726 | 73.940 | +6.04% | -0.12% | 0.74x | 9.3 | 2027-01-01T15:02:28.470721+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 96.451 | 2.6756 | -0.39% | 4.66x |
| 2 | VVV/USD | 86.971 | 37.011 | -2.07% | 0.51x |
| 3 | ADA/USD | 75.332 | 0.128956 | -0.12% | 0.61x |
| 4 | USELESS/USD | 74.770 | 0.10477 | -0.78% | 1.14x |
| 5 | HYPE/USD | 74.410 | 71.99 | -0.64% | 3.43x |
| 6 | NIGHT/USD | 73.940 | 0.04302 | -0.12% | 0.74x |
| 7 | DGAI/USD | 73.643 | 0.76327 | +0.12% | 0.98x |
| 8 | SUI/USD | 64.297 | 0.5578 | +0.00% | 3.44x |
| 9 | PENGU/USD | 62.841 | 0.003698 | +1.09% | 2.55x |
| 10 | SOL/USD | 62.611 | 60.45 | -0.07% | 3.79x |
| 11 | ETH/USD | 60.205 | 1609.44 | -0.14% | 2.65x |
| 12 | XRP/USD | 58.869 | 0.74335 | -0.09% | 4.82x |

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

- Persisted scans: 6160; predictions: 59811; observations: 3720401.
- Matured sampled outcomes across 1/6/24/48h: 185938; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 53154838858 · **Generation:** 6160 · **Legacy run:** 53154838858
**Main quote time:** 2027-01-01T15:02:37.598275+00:00 · **Legacy report time:** 2027-01-01T15:03:26.911618+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.6756 | 109.49 | -0.39% | 4.66x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 71.99 | 86.22 | -0.64% | 3.43x | STRONG 73/100 | HIGH 61/100 | Watch |
| 3 | PENGU/USD ⭐ | 0.003698 | 83.29 | +1.09% | 2.55x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | SUI/USD | 0.5578 | 79.30 | +0.00% | 3.44x | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD | 60.45 | 77.28 | -0.07% | 3.79x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1609.44 | 74.53 | -0.14% | 2.65x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | DGAI/USD | 0.76327 | 74.06 | +0.12% | 0.98x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 8 | XRP/USD | 0.74335 | 73.41 | -0.09% | 4.82x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | USELESS/USD | 0.10477 | 72.27 | -0.78% | 1.14x | WEAK 36/100 | VERY_HIGH 80/100 | Watch |
| 10 | VVV/USD | 37.011 | 71.68 | -2.07% | 0.51x | WEAK 36/100 | EXTREME 86/100 | Do nothing |
| 11 | ADA/USD | 0.128956 | 70.79 | -0.12% | 0.61x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | NIGHT/USD | 0.04302 | 70.73 | -0.12% | 0.74x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003695 | 82.00 | +1.09% | 2.55x | 3184 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
