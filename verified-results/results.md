# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T08:30:58.825811+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53112755179
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2f118a5ecd78a7d8dce4634622d3fb4897697ba5 (atomic ledger/results publication)
**Ledger generation:** 6133 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5913 | 99.617 | 80.577 | +3.76% | +0.81% | 3.70x | 1.5 | 2027-01-01T08:30:50.785566+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.04282 | 75.748 | 79.261 | +5.55% | -0.05% | 0.67x | 16.4 | 2027-01-01T08:30:50.785566+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | TAO/USD | 154.1288 | 75.045 | 59.903 | +1.07% | +0.03% | 3.31x | 5.1 | 2027-01-01T08:30:50.785566+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | FARTCOIN/USD | 0.06336 | 75.011 | 75.683 | +6.24% | -1.39% | 1.63x | 15.8 | 2027-01-01T08:30:50.785566+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | DRIFT/USD | 0.006695 | 72.709 | 74.814 | +11.94% | -0.39% | 0.98x | 3.0 | 2027-01-01T08:30:50.785566+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | XMR/USD | 401.08 | 68.627 | 53.528 | +1.38% | +0.02% | 7.67x | 2.7 | 2027-01-01T08:30:50.785566+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 7 | MON/USD | 0.00908 | 67.954 | 66.889 | +4.85% | -0.33% | 1.27x | 11.0 | 2027-01-01T08:30:50.785566+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 8 | VVV/USD | 35.23 | 64.888 | 59.858 | +1.42% | -0.02% | 1.51x | 7.7 | 2027-01-01T08:30:50.785566+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XLM/USD | 0.106642 | 61.434 | 56.133 | +0.40% | +0.13% | 1.46x | 3.3 | 2027-01-01T08:30:50.785566+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 10 | HYPE/USD | 70.35 | 60.592 | 57.280 | +0.53% | +0.20% | 1.23x | 2.8 | 2027-01-01T08:30:50.785566+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ZEC/USD | 1024.22 | 58.198 | 61.480 | +1.30% | +0.15% | 0.60x | 5.2 | 2027-01-01T08:30:50.785566+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.7427 | 57.493 | 58.387 | +0.53% | -0.04% | 0.93x | 0.7 | 2027-01-01T08:30:50.785566+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 80.577 | 2.5913 | +0.81% | 3.70x |
| 2 | NIGHT/USD | 79.261 | 0.04282 | -0.05% | 0.67x |
| 3 | FARTCOIN/USD | 75.683 | 0.06336 | -1.39% | 1.63x |
| 4 | DRIFT/USD | 74.814 | 0.006695 | -0.39% | 0.98x |
| 5 | MON/USD | 66.889 | 0.00908 | -0.33% | 1.27x |
| 6 | ZEC/USD | 61.480 | 1024.22 | +0.15% | 0.60x |
| 7 | TAO/USD | 59.903 | 154.1288 | +0.03% | 3.31x |
| 8 | VVV/USD | 59.858 | 35.23 | -0.02% | 1.51x |
| 9 | XRP/USD | 58.387 | 0.7427 | -0.04% | 0.93x |
| 10 | HYPE/USD | 57.280 | 70.35 | +0.20% | 1.23x |
| 11 | XLM/USD | 56.133 | 0.106642 | +0.13% | 1.46x |
| 12 | XMR/USD | 53.528 | 401.08 | +0.02% | 7.67x |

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

- Persisted scans: 6133; predictions: 59487; observations: 3704040.
- Matured sampled outcomes across 1/6/24/48h: 184536; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1394 (sampled only; not a success-rate estimate).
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

**Writer:** 53112755179 · **Generation:** 6133 · **Legacy run:** 53112755179
**Main quote time:** 2027-01-01T08:30:58.825811+00:00 · **Legacy report time:** 2027-01-01T08:31:33.470749+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5913 | 99.62 | +0.81% | 3.70x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.04282 | 75.75 | -0.05% | 0.67x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 3 | TAO/USD | 154.1288 | 75.05 | +0.03% | 3.31x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | FARTCOIN/USD | 0.06336 | 75.01 | -1.39% | 1.63x | MODERATE 53/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | DRIFT/USD | 0.006695 | 72.71 | -0.39% | 0.98x | WEAK 41/100 | VERY_HIGH 80/100 | Watch |
| 6 | XMR/USD | 401.08 | 68.63 | +0.02% | 7.67x | STRONG 79/100 | HIGH 55/100 | Watch |
| 7 | MON/USD | 0.00908 | 67.95 | -0.33% | 1.27x | WEAK 39/100 | HIGH 67/100 | Watch |
| 8 | VVV/USD | 35.23 | 64.89 | -0.02% | 1.51x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 9 | XLM/USD | 0.106642 | 61.43 | +0.13% | 1.46x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 10 | HYPE/USD | 70.35 | 60.59 | +0.20% | 1.23x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 11 | ZEC/USD | 1024.22 | 58.20 | +0.15% | 0.60x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.7427 | 57.49 | -0.04% | 0.93x | WEAK 34/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5889 | 100.00 | +0.81% | 3.70x | 21232 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
