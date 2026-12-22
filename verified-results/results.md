# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T10:18:53.041115+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51031426161
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 345a7f077d5f7bf267a37ec550ae0539c912d71a (atomic ledger/results publication)
**Ledger generation:** 5004 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.08537 | 86.709 | 79.735 | +6.37% | +0.85% | 1.27x | 4.7 | 2026-12-22T10:18:45.729849+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15474 | 79.277 | 83.293 | +4.78% | -0.10% | 0.65x | 10.3 | 2026-12-22T10:18:45.729849+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | WLD/USD | 0.2543 | 76.604 | 77.778 | +6.36% | +0.08% | 0.84x | 7.9 | 2026-12-22T10:18:45.729849+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10003 | 67.992 | 76.430 | +3.78% | +0.11% | 0.10x | 10.0 | 2026-12-22T10:18:45.729849+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | GRASS/USD | 0.3116 | 59.812 | 67.489 | +6.17% | -0.77% | 0.62x | 16.1 | 2026-12-22T10:18:45.729849+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | XBT/USD | 45318.9 | 52.688 | 59.984 | +0.71% | +0.03% | 0.25x | 0.0 | 2026-12-22T10:18:45.729849+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HYPE/USD | 65.59 | 52.392 | 57.987 | +0.64% | +0.03% | 0.43x | 3.0 | 2026-12-22T10:18:45.729849+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.7259 | 50.970 | 50.528 | +3.04% | +0.03% | 1.03x | 28.5 | 2026-12-22T10:18:45.729849+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | CAP/USD | 0.09659 | 50.330 | 38.044 | +1.13% | -0.54% | 8.20x | 4.1 | 2026-12-22T10:18:45.729849+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 10 | ZEC/USD | 610.97 | 46.778 | 55.432 | +0.28% | -0.28% | 0.27x | 3.1 | 2026-12-22T10:18:45.729849+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.4397 | 46.253 | 45.655 | +1.45% | +0.06% | 1.03x | 0.7 | 2026-12-22T10:18:45.729849+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 12 | BNB/USD | 442.34 | 32.884 | 36.369 | +0.31% | +0.01% | 0.65x | 2.5 | 2026-12-22T10:18:45.729849+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 83.293 | 0.15474 | -0.10% | 0.65x |
| 2 | CC/USD | 79.735 | 0.08537 | +0.85% | 1.27x |
| 3 | WLD/USD | 77.778 | 0.2543 | +0.08% | 0.84x |
| 4 | ALGO/USD | 76.430 | 0.10003 | +0.11% | 0.10x |
| 5 | GRASS/USD | 67.489 | 0.3116 | -0.77% | 0.62x |
| 6 | XBT/USD | 59.984 | 45318.9 | +0.03% | 0.25x |
| 7 | HYPE/USD | 57.987 | 65.59 | +0.03% | 0.43x |
| 8 | ZEC/USD | 55.432 | 610.97 | -0.28% | 0.27x |
| 9 | DGAI/USD | 50.528 | 0.7259 | +0.03% | 1.03x |
| 10 | PEARL/USD | 45.655 | 1.4397 | +0.06% | 1.03x |
| 11 | CAP/USD | 38.044 | 0.09659 | -0.54% | 8.20x |
| 12 | BNB/USD | 36.369 | 442.34 | +0.01% | 0.65x |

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

- Persisted scans: 5004; predictions: 48703; observations: 3023523.
- Matured sampled outcomes across 1/6/24/48h: 142664; gap abstentions: 48791. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51031426161 · **Generation:** 5004 · **Legacy run:** 51031426161
**Main quote time:** 2026-12-22T10:18:53.041115+00:00 · **Legacy report time:** 2026-12-22T10:19:44.090334+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08537 | 86.71 | +0.85% | 1.27x | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | ONDO/USD | 0.15474 | 79.28 | -0.10% | 0.65x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |
| 3 | WLD/USD | 0.2543 | 76.60 | +0.08% | 0.84x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 4 | ALGO/USD | 0.10003 | 67.99 | +0.11% | 0.10x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 5 | GRASS/USD | 0.3116 | 59.81 | -0.77% | 0.62x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 6 | XBT/USD | 45318.9 | 52.69 | +0.03% | 0.25x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | HYPE/USD | 65.59 | 52.39 | +0.03% | 0.43x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 8 | DGAI/USD | 0.7259 | 50.97 | +0.03% | 1.03x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 9 | CAP/USD | 0.09659 | 50.33 | -0.54% | 8.20x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 10 | ZEC/USD | 610.97 | 46.78 | -0.28% | 0.27x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | PEARL/USD ⭐ | 1.4397 | 46.25 | +0.06% | 1.03x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 12 | BNB/USD | 442.34 | 32.88 | +0.01% | 0.65x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.03516 | 90.09 | +12.05% | 2.94x | 9326 | STRONG 85/100 | EXTREME 87/100 | Do nothing |
| 2 | CC/USD ⭐ | 0.08518 | 79.05 | +0.85% | 1.27x | 5908 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.4393 | 55.10 | +0.06% | 1.03x | 5606 | MODERATE 63/100 | HIGH 67/100 | Watch |

**Same-run overlap:** CC/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
