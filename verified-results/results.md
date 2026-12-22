# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T12:43:20.677499+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51059687516
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b17c39b41a3c92b37da0a705414400acd3538a8a (atomic ledger/results publication)
**Ledger generation:** 5018 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 582; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10331 | 83.760 | 93.708 | +7.18% | -0.48% | 0.24x | 12.6 | 2026-12-22T12:43:12.814476+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ZEC/USD | 616.06 | 74.729 | 61.700 | +1.12% | +0.37% | 2.12x | 2.3 | 2026-12-22T12:43:12.814476+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | DGAI/USD | 0.74275 | 72.069 | 72.420 | +5.43% | +0.27% | 0.83x | 18.9 | 2026-12-22T12:43:12.814476+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.15289 | 70.214 | 75.117 | +3.53% | -0.39% | 0.71x | 9.2 | 2026-12-22T12:43:12.814476+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | HYPE/USD | 65.57 | 60.495 | 57.771 | +0.61% | -0.30% | 1.42x | 3.1 | 2026-12-22T12:43:12.814476+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 45300 | 60.192 | 59.690 | +0.67% | -0.17% | 1.13x | 0.0 | 2026-12-22T12:43:12.814476+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | LTC/USD | 41.87 | 56.116 | 50.927 | +0.50% | +0.00% | 1.52x | 4.8 | 2026-12-22T12:43:12.814476+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2472 | 53.508 | 59.244 | +3.39% | +0.40% | 0.22x | 8.1 | 2026-12-22T12:43:12.814476+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CC/USD | 0.08235 | 51.209 | 54.300 | +2.60% | -2.32% | 1.85x | 4.9 | 2026-12-22T12:43:12.814476+00:00 | Not calibrated | MODERATE 46/100 | HIGH 65/100 | Do nothing | WATCH |
| 10 | VVV/USD | 29.293 | 49.564 | 51.759 | +0.64% | +0.37% | 0.59x | 4.8 | 2026-12-22T12:43:12.814476+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 442.86 | 49.421 | 39.743 | +0.42% | +0.09% | 1.92x | 1.1 | 2026-12-22T12:43:12.814476+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 12 | PEARL/USD | 1.4359 | 47.776 | 43.929 | +1.18% | +0.74% | 1.01x | 0.7 | 2026-12-22T12:43:12.814476+00:00 | Not calibrated | MODERATE 59/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.708 | 0.10331 | -0.48% | 0.24x |
| 2 | ONDO/USD | 75.117 | 0.15289 | -0.39% | 0.71x |
| 3 | DGAI/USD | 72.420 | 0.74275 | +0.27% | 0.83x |
| 4 | ZEC/USD | 61.700 | 616.06 | +0.37% | 2.12x |
| 5 | XBT/USD | 59.690 | 45300 | -0.17% | 1.13x |
| 6 | WLD/USD | 59.244 | 0.2472 | +0.40% | 0.22x |
| 7 | HYPE/USD | 57.771 | 65.57 | -0.30% | 1.42x |
| 8 | CC/USD | 54.300 | 0.08235 | -2.32% | 1.85x |
| 9 | VVV/USD | 51.759 | 29.293 | +0.37% | 0.59x |
| 10 | LTC/USD | 50.927 | 41.87 | +0.00% | 1.52x |
| 11 | PEARL/USD | 43.929 | 1.4359 | +0.74% | 1.01x |
| 12 | BNB/USD | 39.743 | 442.86 | +0.09% | 1.92x |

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

- Persisted scans: 5018; predictions: 48871; observations: 3031629.
- Matured sampled outcomes across 1/6/24/48h: 143063; gap abstentions: 48883. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51059687516 · **Generation:** 5018 · **Legacy run:** 51059687516
**Main quote time:** 2026-12-22T12:43:20.677499+00:00 · **Legacy report time:** 2026-12-22T12:43:55.924758+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10331 | 83.76 | -0.48% | 0.24x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 2 | ZEC/USD ⭐ | 616.06 | 74.73 | +0.37% | 2.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | DGAI/USD | 0.74275 | 72.07 | +0.27% | 0.83x | MODERATE 61/100 | HIGH 68/100 | Watch |
| 4 | ONDO/USD | 0.15289 | 70.21 | -0.39% | 0.71x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | HYPE/USD | 65.57 | 60.50 | -0.30% | 1.42x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 45300 | 60.19 | -0.17% | 1.13x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | LTC/USD | 41.87 | 56.12 | +0.00% | 1.52x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 8 | WLD/USD | 0.2472 | 53.51 | +0.40% | 0.22x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | CC/USD | 0.08235 | 51.21 | -2.32% | 1.85x | MODERATE 46/100 | HIGH 65/100 | Do nothing |
| 10 | VVV/USD | 29.293 | 49.56 | +0.37% | 0.59x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 442.86 | 49.42 | +0.09% | 1.92x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 12 | PEARL/USD ⭐ | 1.4359 | 47.78 | +0.74% | 1.01x | MODERATE 69/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 616.06 | 65.17 | +0.37% | 2.12x | 26392 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | DCR/USD | 7.448 | 50.62 | +0.16% | 1.41x | 3093 | MODERATE 60/100 | HIGH 67/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.4346 | 50.40 | +0.74% | 1.01x | 6084 | STRONG 70/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ZEC/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
