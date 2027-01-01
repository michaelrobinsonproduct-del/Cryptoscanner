# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T14:47:23.070848+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53153145953
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 904ccc3e13cf1119b5c9bf62b9661bee4f0385b8 (atomic ledger/results publication)
**Ledger generation:** 6159 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6691 | 103.762 | 94.184 | +6.88% | -1.08% | 4.82x | 11.6 | 2027-01-01T14:47:15.040740+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | VVV/USD | 37.622 | 90.667 | 89.484 | +8.30% | -0.14% | 1.19x | 9.8 | 2027-01-01T14:47:15.040740+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 3 | TIA/USD | 0.2609 | 88.434 | 73.817 | +7.59% | -0.08% | 5.09x | 7.7 | 2027-01-01T14:47:15.040740+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04296 | 85.947 | 76.737 | +5.89% | -0.05% | 1.94x | 2.3 | 2027-01-01T14:47:15.040740+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.10463 | 78.355 | 81.589 | +7.74% | +0.03% | 0.66x | 11.4 | 2027-01-01T14:47:15.040740+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5568 | 77.667 | 63.919 | +1.40% | -0.25% | 3.35x | 1.8 | 2027-01-01T14:47:15.040740+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ADA/USD | 0.129074 | 77.127 | 78.017 | +3.59% | -0.14% | 0.98x | 4.3 | 2027-01-01T14:47:15.040740+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 8 | HYPE/USD | 72.27 | 76.246 | 77.214 | +3.27% | -0.01% | 0.91x | 1.4 | 2027-01-01T14:47:15.040740+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 9 | SOL/USD | 60.44 | 75.679 | 62.493 | +1.19% | -0.36% | 5.15x | 1.7 | 2027-01-01T14:47:15.040740+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5394 | 75.430 | 62.276 | +3.43% | -0.37% | 5.85x | 1.9 | 2027-01-01T14:47:15.040740+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XRP/USD | 0.74389 | 73.610 | 59.650 | +0.69% | -0.21% | 7.70x | 0.4 | 2027-01-01T14:47:15.040740+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ETH/USD | 1607.36 | 72.858 | 59.294 | +0.62% | -0.29% | 10.47x | 0.1 | 2027-01-01T14:47:15.040740+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 94.184 | 2.6691 | -1.08% | 4.82x |
| 2 | VVV/USD | 89.484 | 37.622 | -0.14% | 1.19x |
| 3 | USELESS/USD | 81.589 | 0.10463 | +0.03% | 0.66x |
| 4 | ADA/USD | 78.017 | 0.129074 | -0.14% | 0.98x |
| 5 | HYPE/USD | 77.214 | 72.27 | -0.01% | 0.91x |
| 6 | NIGHT/USD | 76.737 | 0.04296 | -0.05% | 1.94x |
| 7 | TIA/USD | 73.817 | 0.2609 | -0.08% | 5.09x |
| 8 | SUI/USD | 63.919 | 0.5568 | -0.25% | 3.35x |
| 9 | SOL/USD | 62.493 | 60.44 | -0.36% | 5.15x |
| 10 | DOT/USD | 62.276 | 0.5394 | -0.37% | 5.85x |
| 11 | XRP/USD | 59.650 | 0.74389 | -0.21% | 7.70x |
| 12 | ETH/USD | 59.294 | 1607.36 | -0.29% | 10.47x |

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

- Persisted scans: 6159; predictions: 59799; observations: 3719795.
- Matured sampled outcomes across 1/6/24/48h: 185878; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 53153145953 · **Generation:** 6159 · **Legacy run:** 53153145953
**Main quote time:** 2027-01-01T14:47:23.070848+00:00 · **Legacy report time:** 2027-01-01T14:48:10.125153+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.6691 | 103.76 | -1.08% | 4.82x | STRONG 75/100 | VERY_HIGH 71/100 | Watch |
| 2 | VVV/USD | 37.622 | 90.67 | -0.14% | 1.19x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 3 | TIA/USD | 0.2609 | 88.43 | -0.08% | 5.09x | STRONG 74/100 | HIGH 66/100 | Watch |
| 4 | NIGHT/USD | 0.04296 | 85.95 | -0.05% | 1.94x | MODERATE 63/100 | HIGH 66/100 | Watch |
| 5 | USELESS/USD | 0.10463 | 78.35 | +0.03% | 0.66x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 6 | SUI/USD | 0.5568 | 77.67 | -0.25% | 3.35x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 7 | ADA/USD | 0.129074 | 77.13 | -0.14% | 0.98x | WEAK 44/100 | HIGH 68/100 | Watch |
| 8 | HYPE/USD | 72.27 | 76.25 | -0.01% | 0.91x | WEAK 43/100 | HIGH 68/100 | Watch |
| 9 | SOL/USD | 60.44 | 75.68 | -0.36% | 5.15x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 10 | DOT/USD | 0.5394 | 75.43 | -0.37% | 5.85x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 11 | XRP/USD | 0.74389 | 73.61 | -0.21% | 7.70x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 12 | ETH/USD | 1607.36 | 72.86 | -0.29% | 10.47x | MODERATE 66/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD | 0.00367 | 83.13 | +1.49% | 2.91x | 3134 | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 2 | DGAI/USD | 0.76301 | 80.55 | +0.36% | 1.14x | 37515 | STRONG 70/100 | HIGH 68/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
