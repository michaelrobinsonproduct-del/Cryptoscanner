# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T13:02:17.920131+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53141341968
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d7f6f784445f795bd3e6a7a58fe3105b3b8e1797 (atomic ledger/results publication)
**Ledger generation:** 6152 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6959 | 97.575 | 97.029 | +7.95% | -0.43% | 1.27x | 5.9 | 2027-01-01T13:02:11.426132+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 2 | USELESS/USD | 0.1034 | 97.107 | 79.612 | +6.48% | +0.50% | 3.69x | 13.6 | 2027-01-01T13:02:11.426132+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.08179 | 92.917 | 91.699 | +6.03% | -0.01% | 1.13x | 11.0 | 2027-01-01T13:02:11.426132+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04321 | 81.905 | 80.373 | +6.51% | -0.09% | 1.20x | 2.3 | 2027-01-01T13:02:11.426132+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1282 | 81.383 | 72.823 | +4.91% | +0.08% | 1.82x | 7.8 | 2027-01-01T13:02:11.426132+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TIA/USD | 0.267 | 78.257 | 75.421 | +10.10% | -0.26% | 1.41x | 3.8 | 2027-01-01T13:02:11.426132+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 7 | XRP/USD | 0.74746 | 77.465 | 62.766 | +1.18% | -0.06% | 3.83x | 0.9 | 2027-01-01T13:02:11.426132+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SUI/USD | 0.559 | 74.206 | 66.726 | +1.80% | -0.36% | 1.93x | 1.8 | 2027-01-01T13:02:11.426132+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.76367 | 72.476 | 69.642 | +4.70% | +0.33% | 1.12x | 16.0 | 2027-01-01T13:02:11.426132+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ETH/USD | 1615.52 | 70.532 | 62.870 | +1.13% | -0.13% | 1.83x | 0.1 | 2027-01-01T13:02:11.426132+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 11 | DRIFT/USD | 0.006573 | 67.452 | 75.685 | +9.90% | -0.20% | 0.28x | 1.5 | 2027-01-01T13:02:11.426132+00:00 | Not calibrated | WEAK 39/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | HYPE/USD | 71.81 | 67.026 | 72.609 | +2.62% | -0.14% | 0.51x | 1.4 | 2027-01-01T13:02:11.426132+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.029 | 2.6959 | -0.43% | 1.27x |
| 2 | STRK/USD | 91.699 | 0.08179 | -0.01% | 1.13x |
| 3 | NIGHT/USD | 80.373 | 0.04321 | -0.09% | 1.20x |
| 4 | USELESS/USD | 79.612 | 0.1034 | +0.50% | 3.69x |
| 5 | DRIFT/USD | 75.685 | 0.006573 | -0.20% | 0.28x |
| 6 | TIA/USD | 75.421 | 0.267 | -0.26% | 1.41x |
| 7 | ENA/USD | 72.823 | 0.1282 | +0.08% | 1.82x |
| 8 | HYPE/USD | 72.609 | 71.81 | -0.14% | 0.51x |
| 9 | DGAI/USD | 69.642 | 0.76367 | +0.33% | 1.12x |
| 10 | SUI/USD | 66.726 | 0.559 | -0.36% | 1.93x |
| 11 | ETH/USD | 62.870 | 1615.52 | -0.13% | 1.83x |
| 12 | XRP/USD | 62.766 | 0.74746 | -0.06% | 3.83x |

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

- Persisted scans: 6152; predictions: 59715; observations: 3715553.
- Matured sampled outcomes across 1/6/24/48h: 185506; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53141341968 · **Generation:** 6152 · **Legacy run:** 53141341968
**Main quote time:** 2027-01-01T13:02:17.920131+00:00 · **Legacy report time:** 2027-01-01T13:03:07.565635+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.6959 | 97.57 | -0.43% | 1.27x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 2 | USELESS/USD ⭐ | 0.1034 | 97.11 | +0.50% | 3.69x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | STRK/USD | 0.08179 | 92.92 | -0.01% | 1.13x | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |
| 4 | NIGHT/USD | 0.04321 | 81.90 | -0.09% | 1.20x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1282 | 81.38 | +0.08% | 1.82x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | TIA/USD | 0.267 | 78.26 | -0.26% | 1.41x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 7 | XRP/USD | 0.74746 | 77.46 | -0.06% | 3.83x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 8 | SUI/USD | 0.559 | 74.21 | -0.36% | 1.93x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 9 | DGAI/USD ⭐ | 0.76367 | 72.48 | +0.33% | 1.12x | STRONG 76/100 | HIGH 68/100 | Watch |
| 10 | ETH/USD | 1615.52 | 70.53 | -0.13% | 1.83x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 11 | DRIFT/USD | 0.006573 | 67.45 | -0.20% | 0.28x | WEAK 39/100 | EXTREME 88/100 | Do nothing |
| 12 | HYPE/USD | 71.81 | 67.03 | -0.14% | 0.51x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.10307 | 86.31 | +0.50% | 3.69x | 4423 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZAMA/USD | 0.04022 | 84.37 | +1.27% | 4.41x | 3939 | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.1283 | 80.73 | +0.08% | 1.82x | 4647 | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.76409 | 80.31 | +0.33% | 1.12x | 37367 | STRONG 80/100 | HIGH 68/100 | Watch |

**Same-run overlap:** USELESS/USD, ENA/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
