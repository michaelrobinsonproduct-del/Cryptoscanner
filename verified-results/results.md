# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T21:10:53.799973+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51847787427
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 06d85e5a091e858805858813bc8cf210f6e2b168 (atomic ledger/results publication)
**Ledger generation:** 5411 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.106455 | 90.728 | 76.149 | +11.07% | -0.08% | 2.77x | 13.5 | 2026-12-25T21:10:46.952316+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 2 | XMR/USD | 402.15 | 85.004 | 84.048 | +4.68% | +0.53% | 0.83x | 7.5 | 2026-12-25T21:10:46.952316+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.7026 | 69.644 | 72.183 | +6.74% | -0.72% | 1.11x | 32.2 | 2026-12-25T21:10:46.952316+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | CC/USD | 0.08608 | 69.526 | 68.600 | +4.34% | +0.26% | 0.96x | 1.2 | 2026-12-25T21:10:46.952316+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1574.74 | 68.795 | 61.397 | +0.92% | +0.11% | 1.68x | 0.1 | 2026-12-25T21:10:46.952316+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03793 | 68.383 | 68.171 | +4.46% | +0.58% | 0.73x | 2.6 | 2026-12-25T21:10:46.952316+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.488 | 67.082 | 53.761 | +2.94% | -0.34% | 6.06x | 5.4 | 2026-12-25T21:10:46.952316+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.12776 | 57.738 | 62.151 | +7.74% | -0.74% | 0.93x | 35.3 | 2026-12-25T21:10:46.952316+00:00 | Not calibrated | WEAK 19/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | XBT/USD | 49467.7 | 54.354 | 59.042 | +0.58% | +0.16% | 0.45x | 0.0 | 2026-12-25T21:10:46.952316+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | BNB/USD | 464.98 | 52.951 | 37.294 | +0.34% | +0.13% | 6.78x | 1.1 | 2026-12-25T21:10:46.952316+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 11 | TAO/USD | 169.4771 | 40.914 | 42.478 | +0.51% | +0.20% | 0.74x | 5.4 | 2026-12-25T21:10:46.952316+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 84.048 | 402.15 | +0.53% | 0.83x |
| 2 | CAP/USD | 76.149 | 0.106455 | -0.08% | 2.77x |
| 3 | DGAI/USD | 72.183 | 0.7026 | -0.72% | 1.11x |
| 4 | CC/USD | 68.600 | 0.08608 | +0.26% | 0.96x |
| 5 | NIGHT/USD | 68.171 | 0.03793 | +0.58% | 0.73x |
| 6 | USELESS/USD | 62.151 | 0.12776 | -0.74% | 0.93x |
| 7 | ETH/USD | 61.397 | 1574.74 | +0.11% | 1.68x |
| 8 | XBT/USD | 59.042 | 49467.7 | +0.16% | 0.45x |
| 9 | PEARL/USD | 53.761 | 1.488 | -0.34% | 6.06x |
| 10 | TAO/USD | 42.478 | 169.4771 | +0.20% | 0.74x |
| 11 | BNB/USD | 37.294 | 464.98 | +0.13% | 6.78x |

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

- Persisted scans: 5411; predictions: 52603; observations: 3267643.
- Matured sampled outcomes across 1/6/24/48h: 157021; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51847787427 · **Generation:** 5411 · **Legacy run:** 51847787427
**Main quote time:** 2026-12-25T21:10:53.799973+00:00 · **Legacy report time:** 2026-12-25T21:11:18.329683+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.106455 | 90.73 | -0.08% | 2.77x | STRONG 70/100 | HIGH 67/100 | Watch |
| 2 | XMR/USD | 402.15 | 85.00 | +0.53% | 0.83x | STRONG 73/100 | HIGH 62/100 | Watch |
| 3 | DGAI/USD | 0.7026 | 69.64 | -0.72% | 1.11x | WEAK 35/100 | VERY_HIGH 80/100 | Watch |
| 4 | CC/USD | 0.08608 | 69.53 | +0.26% | 0.96x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD ⭐ | 1574.74 | 68.79 | +0.11% | 1.68x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | NIGHT/USD | 0.03793 | 68.38 | +0.58% | 0.73x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEARL/USD | 1.488 | 67.08 | -0.34% | 6.06x | MODERATE 64/100 | HIGH 66/100 | Watch |
| 8 | USELESS/USD | 0.12776 | 57.74 | -0.74% | 0.93x | WEAK 19/100 | EXTREME 85/100 | Do nothing |
| 9 | XBT/USD | 49467.7 | 54.35 | +0.16% | 0.45x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | BNB/USD | 464.98 | 52.95 | +0.13% | 6.78x | STRONG 71/100 | HIGH 60/100 | Watch |
| 11 | TAO/USD | 169.4771 | 40.91 | +0.20% | 0.74x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1574.62 | 65.87 | +0.11% | 1.68x | 42429 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
