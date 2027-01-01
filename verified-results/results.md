# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T15:32:03.917226+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53158370347
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 54a1dc53c2bafa5e310c8c5ab6d25adaaeb35082 (atomic ledger/results publication)
**Ledger generation:** 6162 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.706 | 97.759 | 97.041 | +8.36% | +1.12% | 0.51x | 5.9 | 2027-01-01T15:31:57.182656+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.77748 | 92.826 | 87.390 | +6.59% | +0.95% | 1.07x | 5.5 | 2027-01-01T15:31:57.182656+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 3 | DRIFT/USD | 0.006451 | 83.852 | 74.877 | +7.86% | -0.25% | 2.02x | 3.1 | 2027-01-01T15:31:57.182656+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04311 | 80.499 | 79.034 | +6.26% | -0.05% | 1.17x | 2.3 | 2027-01-01T15:31:57.182656+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | VVV/USD | 36.902 | 75.768 | 85.208 | +6.23% | -0.50% | 0.31x | 10.3 | 2027-01-01T15:31:57.182656+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | ADA/USD | 0.129349 | 74.795 | 78.251 | +3.81% | -0.53% | 0.92x | 6.9 | 2027-01-01T15:31:57.182656+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 7 | TIA/USD | 0.2603 | 72.415 | 73.731 | +7.34% | -0.46% | 1.10x | 7.7 | 2027-01-01T15:31:57.182656+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | XLM/USD | 0.107077 | 69.429 | 56.969 | +0.81% | -0.13% | 2.31x | 0.1 | 2027-01-01T15:31:57.182656+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HYPE/USD | 72.09 | 68.287 | 75.412 | +3.02% | -0.21% | 0.39x | 1.4 | 2027-01-01T15:31:57.182656+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.003747 | 67.940 | 74.010 | +6.06% | +0.03% | 0.38x | 5.3 | 2027-01-01T15:31:57.182656+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.003787 | 64.524 | 65.408 | +3.13% | +0.37% | 0.73x | 2.6 | 2027-01-01T15:31:57.182656+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | USELESS/USD | 0.10449 | 63.733 | 76.015 | +7.60% | -0.97% | 0.26x | 21.1 | 2027-01-01T15:31:57.182656+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.041 | 2.706 | +1.12% | 0.51x |
| 2 | DGAI/USD | 87.390 | 0.77748 | +0.95% | 1.07x |
| 3 | VVV/USD | 85.208 | 36.902 | -0.50% | 0.31x |
| 4 | NIGHT/USD | 79.034 | 0.04311 | -0.05% | 1.17x |
| 5 | ADA/USD | 78.251 | 0.129349 | -0.53% | 0.92x |
| 6 | USELESS/USD | 76.015 | 0.10449 | -0.97% | 0.26x |
| 7 | HYPE/USD | 75.412 | 72.09 | -0.21% | 0.39x |
| 8 | DRIFT/USD | 74.877 | 0.006451 | -0.25% | 2.02x |
| 9 | PENGU/USD | 74.010 | 0.003747 | +0.03% | 0.38x |
| 10 | TIA/USD | 73.731 | 0.2603 | -0.46% | 1.10x |
| 11 | PUMP/USD | 65.408 | 0.003787 | +0.37% | 0.73x |
| 12 | XLM/USD | 56.969 | 0.107077 | -0.13% | 2.31x |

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

- Persisted scans: 6162; predictions: 59835; observations: 3721613.
- Matured sampled outcomes across 1/6/24/48h: 186046; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53158370347 · **Generation:** 6162 · **Legacy run:** 53158370347
**Main quote time:** 2027-01-01T15:32:03.917226+00:00 · **Legacy report time:** 2027-01-01T15:32:52.966144+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.706 | 97.76 | +1.12% | 0.51x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 2 | DGAI/USD | 0.77748 | 92.83 | +0.95% | 1.07x | STRONG 81/100 | HIGH 62/100 | Watch |
| 3 | DRIFT/USD | 0.006451 | 83.85 | -0.25% | 2.02x | STRONG 72/100 | VERY_HIGH 73/100 | Watch |
| 4 | NIGHT/USD | 0.04311 | 80.50 | -0.05% | 1.17x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 5 | VVV/USD | 36.902 | 75.77 | -0.50% | 0.31x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 6 | ADA/USD | 0.129349 | 74.79 | -0.53% | 0.92x | WEAK 42/100 | HIGH 68/100 | Watch |
| 7 | TIA/USD | 0.2603 | 72.41 | -0.46% | 1.10x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 8 | XLM/USD | 0.107077 | 69.43 | -0.13% | 2.31x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | HYPE/USD | 72.09 | 68.29 | -0.21% | 0.39x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 10 | PENGU/USD | 0.003747 | 67.94 | +0.03% | 0.38x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 11 | PUMP/USD | 0.003787 | 64.52 | +0.37% | 0.73x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 12 | USELESS/USD | 0.10449 | 63.73 | -0.97% | 0.26x | WEAK 27/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
