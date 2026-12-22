# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T09:58:02.624057+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51027468354
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 654a9e32cd648a429123456c41bbe99b6adca742 (atomic ledger/results publication)
**Ledger generation:** 5002 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15596 | 90.549 | 89.113 | +5.61% | -0.19% | 1.24x | 10.3 | 2026-12-22T09:57:55.921754+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | WLD/USD | 0.2554 | 85.726 | 76.269 | +6.82% | +0.82% | 1.54x | 11.7 | 2026-12-22T09:57:55.921754+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.0852 | 76.652 | 77.633 | +6.16% | -0.30% | 1.05x | 5.9 | 2026-12-22T09:57:55.921754+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.1004 | 71.686 | 78.145 | +4.16% | +0.48% | 0.11x | 12.0 | 2026-12-22T09:57:55.921754+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | INJ/USD | 4.999 | 63.840 | 47.537 | +1.92% | +0.26% | 17.29x | 4.0 | 2026-12-22T09:57:55.921754+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 6 | ZEC/USD | 612.43 | 59.090 | 56.624 | +0.52% | +0.26% | 1.12x | 4.1 | 2026-12-22T09:57:55.921754+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 7 | HYPE/USD | 65.56 | 57.797 | 58.427 | +0.60% | +0.64% | 0.62x | 1.5 | 2026-12-22T09:57:55.921754+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | DCR/USD | 7.418 | 56.920 | 41.584 | +1.62% | +0.07% | 4.75x | 1.3 | 2026-12-22T09:57:55.921754+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.7259 | 56.183 | 57.342 | +3.04% | -0.20% | 0.98x | 14.9 | 2026-12-22T09:57:55.921754+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | XBT/USD | 45326.9 | 55.687 | 60.109 | +0.73% | +0.10% | 0.51x | 0.0 | 2026-12-22T09:57:55.921754+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 442.89 | 54.226 | 38.300 | +0.43% | +0.19% | 2.53x | 0.5 | 2026-12-22T09:57:55.921754+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 12 | ENSO/USD | 0.3426 | 53.472 | 54.669 | +6.46% | +0.82% | 0.47x | 43.8 | 2026-12-22T09:57:55.921754+00:00 | Not calibrated | WEAK 42/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 89.113 | 0.15596 | -0.19% | 1.24x |
| 2 | ALGO/USD | 78.145 | 0.1004 | +0.48% | 0.11x |
| 3 | CC/USD | 77.633 | 0.0852 | -0.30% | 1.05x |
| 4 | WLD/USD | 76.269 | 0.2554 | +0.82% | 1.54x |
| 5 | XBT/USD | 60.109 | 45326.9 | +0.10% | 0.51x |
| 6 | HYPE/USD | 58.427 | 65.56 | +0.64% | 0.62x |
| 7 | DGAI/USD | 57.342 | 0.7259 | -0.20% | 0.98x |
| 8 | ZEC/USD | 56.624 | 612.43 | +0.26% | 1.12x |
| 9 | ENSO/USD | 54.669 | 0.3426 | +0.82% | 0.47x |
| 10 | INJ/USD | 47.537 | 4.999 | +0.26% | 17.29x |
| 11 | DCR/USD | 41.584 | 7.418 | +0.07% | 4.75x |
| 12 | BNB/USD | 38.300 | 442.89 | +0.19% | 2.53x |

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

- Persisted scans: 5002; predictions: 48679; observations: 3022315.
- Matured sampled outcomes across 1/6/24/48h: 142612; gap abstentions: 48769. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51027468354 · **Generation:** 5002 · **Legacy run:** 51027468354
**Main quote time:** 2026-12-22T09:58:02.624057+00:00 · **Legacy report time:** 2026-12-22T09:58:43.665741+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15596 | 90.55 | -0.19% | 1.24x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |
| 2 | WLD/USD ⭐ | 0.2554 | 85.73 | +0.82% | 1.54x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | CC/USD | 0.0852 | 76.65 | -0.30% | 1.05x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 4 | ALGO/USD | 0.1004 | 71.69 | +0.48% | 0.11x | MODERATE 61/100 | VERY_HIGH 76/100 | Watch |
| 5 | INJ/USD ⭐ | 4.999 | 63.84 | +0.26% | 17.29x | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 6 | ZEC/USD ⭐ | 612.43 | 59.09 | +0.26% | 1.12x | STRONG 75/100 | HIGH 62/100 | Watch |
| 7 | HYPE/USD | 65.56 | 57.80 | +0.64% | 0.62x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | DCR/USD | 7.418 | 56.92 | +0.07% | 4.75x | STRONG 73/100 | HIGH 67/100 | Watch |
| 9 | DGAI/USD | 0.7259 | 56.18 | -0.20% | 0.98x | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | XBT/USD | 45326.9 | 55.69 | +0.10% | 0.51x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 442.89 | 54.23 | +0.19% | 2.53x | STRONG 72/100 | HIGH 60/100 | Watch |
| 12 | ENSO/USD | 0.3426 | 53.47 | +0.82% | 0.47x | WEAK 42/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2552 | 86.05 | +0.82% | 1.54x | 4860 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | INJ/USD ⭐ | 4.999 | 60.46 | +0.26% | 17.29x | 3071 | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 613.92 | 55.94 | +0.26% | 1.12x | 25025 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** WLD/USD, INJ/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
