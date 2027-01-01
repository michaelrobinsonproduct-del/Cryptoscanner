# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T17:47:29.441864+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53174683300
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bc9390b3b9cc731ffb3863117722adc8e0931f91 (atomic ledger/results publication)
**Ledger generation:** 6171 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.7203 | 101.477 | 97.241 | +8.93% | -0.61% | 1.73x | 5.5 | 2027-01-01T17:47:20.793006+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.003807 | 100.345 | 75.655 | +7.76% | +1.94% | 3.17x | 7.9 | 2027-01-01T17:47:20.793006+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | ADA/USD | 0.129348 | 93.476 | 79.481 | +3.81% | -0.20% | 5.91x | 4.4 | 2027-01-01T17:47:20.793006+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003862 | 88.180 | 77.994 | +5.17% | +0.21% | 1.92x | 7.8 | 2027-01-01T17:47:20.793006+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ENA/USD | 0.1305 | 85.806 | 81.300 | +6.79% | -0.08% | 1.49x | 7.7 | 2027-01-01T17:47:20.793006+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | VVV/USD | 38.831 | 85.777 | 95.857 | +11.78% | -1.21% | 0.60x | 7.5 | 2027-01-01T17:47:20.793006+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | HYPE/USD | 73.3 | 83.916 | 87.527 | +4.74% | -0.53% | 0.90x | 1.4 | 2027-01-01T17:47:20.793006+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.77941 | 83.191 | 83.864 | +6.86% | +0.04% | 0.91x | 12.5 | 2027-01-01T17:47:20.793006+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ZEC/USD | 1043.66 | 82.006 | 75.994 | +3.22% | +0.23% | 1.48x | 3.1 | 2027-01-01T17:47:20.793006+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 10 | QNT/USD | 120.97 | 75.756 | 75.668 | +5.86% | -0.36% | 1.19x | 6.6 | 2027-01-01T17:47:20.793006+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 11 | TIA/USD | 0.2588 | 73.801 | 75.547 | +6.72% | -0.04% | 0.84x | 3.9 | 2027-01-01T17:47:20.793006+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75358 | 72.975 | 68.701 | +2.00% | +0.03% | 1.41x | 0.7 | 2027-01-01T17:47:20.793006+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.241 | 2.7203 | -0.61% | 1.73x |
| 2 | VVV/USD | 95.857 | 38.831 | -1.21% | 0.60x |
| 3 | HYPE/USD | 87.527 | 73.3 | -0.53% | 0.90x |
| 4 | DGAI/USD | 83.864 | 0.77941 | +0.04% | 0.91x |
| 5 | ENA/USD | 81.300 | 0.1305 | -0.08% | 1.49x |
| 6 | ADA/USD | 79.481 | 0.129348 | -0.20% | 5.91x |
| 7 | PUMP/USD | 77.994 | 0.003862 | +0.21% | 1.92x |
| 8 | ZEC/USD | 75.994 | 1043.66 | +0.23% | 1.48x |
| 9 | QNT/USD | 75.668 | 120.97 | -0.36% | 1.19x |
| 10 | PENGU/USD | 75.655 | 0.003807 | +1.94% | 3.17x |
| 11 | TIA/USD | 75.547 | 0.2588 | -0.04% | 0.84x |
| 12 | XRP/USD | 68.701 | 0.75358 | +0.03% | 1.41x |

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

- Persisted scans: 6171; predictions: 59943; observations: 3727066.
- Matured sampled outcomes across 1/6/24/48h: 186526; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1403 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53174683300 · **Generation:** 6171 · **Legacy run:** 53174683300
**Main quote time:** 2027-01-01T17:47:29.441864+00:00 · **Legacy report time:** 2027-01-01T17:48:20.891824+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.7203 | 101.48 | -0.61% | 1.73x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | PENGU/USD | 0.003807 | 100.34 | +1.94% | 3.17x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | ADA/USD | 0.129348 | 93.48 | -0.20% | 5.91x | STRONG 77/100 | HIGH 61/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.003862 | 88.18 | +0.21% | 1.92x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | ENA/USD | 0.1305 | 85.81 | -0.08% | 1.49x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | VVV/USD | 38.831 | 85.78 | -1.21% | 0.60x | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | HYPE/USD | 73.3 | 83.92 | -0.53% | 0.90x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 8 | DGAI/USD | 0.77941 | 83.19 | +0.04% | 0.91x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 9 | ZEC/USD ⭐ | 1043.66 | 82.01 | +0.23% | 1.48x | STRONG 96/100 | HIGH 55/100 | Watch |
| 10 | QNT/USD | 120.97 | 75.76 | -0.36% | 1.19x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 11 | TIA/USD | 0.2588 | 73.80 | -0.04% | 0.84x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 12 | XRP/USD | 0.75358 | 72.97 | +0.03% | 1.41x | STRONG 71/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1043 | 86.72 | +0.23% | 1.48x | 33119 | STRONG 98/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.003854 | 83.66 | +0.21% | 1.92x | 5916 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PUMP/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
