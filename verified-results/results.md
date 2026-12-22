# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T06:32:56.162418+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50990732963
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c288c050909cee6842db2083e0318cb03ca66705 (atomic ledger/results publication)
**Ledger generation:** 4981 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3058 | 74.072 | 53.157 | +4.19% | +1.18% | 17.47x | 16.4 | 2026-12-22T06:32:50.865272+00:00 | Not calibrated | STRONG 87/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | DCR/USD | 7.424 | 55.754 | 39.608 | +1.70% | +0.23% | 3.53x | 8.1 | 2026-12-22T06:32:50.865272+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.14927 | 52.905 | 57.846 | +1.08% | -0.88% | 0.95x | 9.4 | 2026-12-22T06:32:50.865272+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | PROS/USD | 0.6796 | 51.094 | 38.340 | +2.06% | +1.04% | 1.75x | 14.7 | 2026-12-22T06:32:50.865272+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | CC/USD | 0.08218 | 46.370 | 49.864 | +2.39% | -0.06% | 0.68x | 6.1 | 2026-12-22T06:32:50.865272+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 6 | BCH/USD | 179.14 | 37.685 | 45.752 | +1.52% | +0.34% | 0.03x | 5.0 | 2026-12-22T06:32:50.865272+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CAP/USD | 0.096649 | 37.400 | 36.963 | +1.19% | -0.26% | 1.18x | 6.1 | 2026-12-22T06:32:50.865272+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | WLD/USD | 0.2405 | 26.779 | 33.525 | +0.59% | -0.04% | 0.35x | 12.5 | 2026-12-22T06:32:50.865272+00:00 | Not calibrated | WEAK 13/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | FET/USD | 0.0801 | 26.213 | 32.445 | +1.39% | +0.50% | 0.13x | 24.9 | 2026-12-22T06:32:50.865272+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 57.846 | 0.14927 | -0.88% | 0.95x |
| 2 | GRASS/USD | 53.157 | 0.3058 | +1.18% | 17.47x |
| 3 | CC/USD | 49.864 | 0.08218 | -0.06% | 0.68x |
| 4 | BCH/USD | 45.752 | 179.14 | +0.34% | 0.03x |
| 5 | DCR/USD | 39.608 | 7.424 | +0.23% | 3.53x |
| 6 | PROS/USD | 38.340 | 0.6796 | +1.04% | 1.75x |
| 7 | CAP/USD | 36.963 | 0.096649 | -0.26% | 1.18x |
| 8 | WLD/USD | 33.525 | 0.2405 | -0.04% | 0.35x |
| 9 | FET/USD | 32.445 | 0.0801 | +0.50% | 0.13x |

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

- Persisted scans: 4981; predictions: 48465; observations: 3009638.
- Matured sampled outcomes across 1/6/24/48h: 142200; gap abstentions: 48656. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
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

**Writer:** 50990732963 · **Generation:** 4981 · **Legacy run:** 50990732963
**Main quote time:** 2026-12-22T06:32:56.162418+00:00 · **Legacy report time:** 2026-12-22T06:33:49.646991+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3058 | 74.07 | +1.18% | 17.47x | STRONG 97/100 | HIGH 66/100 | Consider small entry |
| 2 | DCR/USD ⭐ | 7.424 | 55.75 | +0.23% | 3.53x | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 3 | ONDO/USD | 0.14927 | 52.90 | -0.88% | 0.95x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 4 | PROS/USD ⭐ | 0.6796 | 51.09 | +1.04% | 1.75x | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 5 | CC/USD | 0.08218 | 46.37 | -0.06% | 0.68x | WEAK 28/100 | VERY_HIGH 81/100 | Do nothing |
| 6 | BCH/USD | 179.14 | 37.68 | +0.34% | 0.03x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | CAP/USD | 0.096649 | 37.40 | -0.26% | 1.18x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | WLD/USD | 0.2405 | 26.78 | -0.04% | 0.35x | WEAK 13/100 | EXTREME 87/100 | Do nothing |
| 9 | FET/USD | 0.0801 | 26.21 | +0.50% | 0.13x | WEAK 33/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3058 | 69.82 | +1.18% | 17.47x | 1088 | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 2 | PROS/USD ⭐ | 0.6796 | 53.61 | +1.04% | 1.75x | 4542 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 3 | DCR/USD ⭐ | 7.426 | 52.45 | +0.23% | 3.53x | 3667 | STRONG 86/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** GRASS/USD, DCR/USD, PROS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
