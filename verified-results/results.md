# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T20:01:25.273421+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53191052985
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 471680a6629c3c89d2476cd492a95a45876d1c26 (atomic ledger/results publication)
**Ledger generation:** 6181 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.684 | 89.892 | 98.139 | +7.48% | -0.42% | 0.39x | 3.7 | 2027-01-01T20:01:17.327158+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | USELESS/USD | 0.10527 | 88.045 | 77.983 | +8.40% | -0.99% | 2.62x | 13.3 | 2027-01-01T20:01:17.327158+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 3 | VVV/USD | 38.362 | 84.769 | 98.310 | +10.43% | -1.23% | 0.26x | 3.4 | 2027-01-01T20:01:17.327158+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | ENA/USD | 0.1319 | 81.046 | 79.453 | +7.94% | -0.45% | 1.39x | 15.2 | 2027-01-01T20:01:17.327158+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 5 | HYPE/USD | 73.21 | 80.413 | 86.626 | +4.62% | +0.01% | 0.37x | 1.4 | 2027-01-01T20:01:17.327158+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.76732 | 78.445 | 77.901 | +5.20% | +0.02% | 1.04x | 6.5 | 2027-01-01T20:01:17.327158+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 7 | STRK/USD | 0.08036 | 77.927 | 74.658 | +4.17% | -0.14% | 1.40x | 11.2 | 2027-01-01T20:01:17.327158+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 8 | XRP/USD | 0.75075 | 73.987 | 66.085 | +1.62% | -0.22% | 1.90x | 0.5 | 2027-01-01T20:01:17.327158+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.003823 | 67.585 | 72.264 | +4.11% | -0.83% | 0.95x | 5.2 | 2027-01-01T20:01:17.327158+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XLM/USD | 0.10792 | 65.505 | 54.652 | +1.60% | -0.24% | 2.21x | 0.1 | 2027-01-01T20:01:17.327158+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ZEC/USD | 1031.6 | 62.535 | 66.268 | +2.03% | -0.34% | 0.80x | 5.8 | 2027-01-01T20:01:17.327158+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ADA/USD | 0.127495 | 60.881 | 68.335 | +2.33% | -0.21% | 0.36x | 5.9 | 2027-01-01T20:01:17.327158+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 98.310 | 38.362 | -1.23% | 0.26x |
| 2 | NEAR/USD | 98.139 | 2.684 | -0.42% | 0.39x |
| 3 | HYPE/USD | 86.626 | 73.21 | +0.01% | 0.37x |
| 4 | ENA/USD | 79.453 | 0.1319 | -0.45% | 1.39x |
| 5 | USELESS/USD | 77.983 | 0.10527 | -0.99% | 2.62x |
| 6 | DGAI/USD | 77.901 | 0.76732 | +0.02% | 1.04x |
| 7 | STRK/USD | 74.658 | 0.08036 | -0.14% | 1.40x |
| 8 | PUMP/USD | 72.264 | 0.003823 | -0.83% | 0.95x |
| 9 | ADA/USD | 68.335 | 0.127495 | -0.21% | 0.36x |
| 10 | ZEC/USD | 66.268 | 1031.6 | -0.34% | 0.80x |
| 11 | XRP/USD | 66.085 | 0.75075 | -0.22% | 1.90x |
| 12 | XLM/USD | 54.652 | 0.10792 | -0.24% | 2.21x |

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

- Persisted scans: 6181; predictions: 60063; observations: 3733126.
- Matured sampled outcomes across 1/6/24/48h: 186930; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1407 (sampled only; not a success-rate estimate).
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

**Writer:** 53191052985 · **Generation:** 6181 · **Legacy run:** 53191052985
**Main quote time:** 2027-01-01T20:01:25.273421+00:00 · **Legacy report time:** 2027-01-01T20:01:57.406184+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.684 | 89.89 | -0.42% | 0.39x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 2 | USELESS/USD | 0.10527 | 88.04 | -0.99% | 2.62x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 3 | VVV/USD | 38.362 | 84.77 | -1.23% | 0.26x | MODERATE 47/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | ENA/USD | 0.1319 | 81.05 | -0.45% | 1.39x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 5 | HYPE/USD | 73.21 | 80.41 | +0.01% | 0.37x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | DGAI/USD | 0.76732 | 78.44 | +0.02% | 1.04x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 7 | STRK/USD | 0.08036 | 77.93 | -0.14% | 1.40x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 8 | XRP/USD | 0.75075 | 73.99 | -0.22% | 1.90x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 9 | PUMP/USD | 0.003823 | 67.59 | -0.83% | 0.95x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | XLM/USD | 0.10792 | 65.50 | -0.24% | 2.21x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 11 | ZEC/USD | 1031.6 | 62.53 | -0.34% | 0.80x | WEAK 36/100 | HIGH 68/100 | Watch |
| 12 | ADA/USD | 0.127495 | 60.88 | -0.21% | 0.36x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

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
