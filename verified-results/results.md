# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T06:24:00.256139+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50989136425
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 27b2ba674c946e4acdd26d1634d88f95909aa79b (atomic ledger/results publication)
**Ledger generation:** 4980 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3067 | 73.440 | 56.960 | +4.50% | +0.30% | 11.20x | 13.0 | 2026-12-22T06:23:53.529102+00:00 | Not calibrated | STRONG 87/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | ONDO/USD | 0.14958 | 58.734 | 59.333 | +1.29% | +0.48% | 0.70x | 9.3 | 2026-12-22T06:23:53.529102+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | CAP/USD | 0.096171 | 53.845 | 34.316 | +0.69% | +0.91% | 3.24x | 4.4 | 2026-12-22T06:23:53.529102+00:00 | Not calibrated | STRONG 82/100 | HIGH 67/100 | Watch | WATCH |
| 4 | DCR/USD | 7.424 | 51.889 | 38.261 | +1.70% | +0.28% | 2.22x | 10.8 | 2026-12-22T06:23:53.529102+00:00 | Not calibrated | STRONG 76/100 | HIGH 66/100 | Watch | WATCH |
| 5 | BCH/USD | 179.44 | 49.003 | 46.669 | +1.69% | +0.39% | 1.04x | 5.6 | 2026-12-22T06:23:53.529102+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 6 | CC/USD | 0.08235 | 47.658 | 50.739 | +2.60% | +0.53% | 0.43x | 7.3 | 2026-12-22T06:23:53.529102+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | WLD/USD | 0.2401 | 46.291 | 34.397 | +0.42% | -0.62% | 2.76x | 8.3 | 2026-12-22T06:23:53.529102+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 8 | SYRUP/USD | 0.062 | 42.236 | 42.043 | +2.34% | +0.15% | 0.95x | 11.3 | 2026-12-22T06:23:53.529102+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 9 | FET/USD | 0.0802 | 33.985 | 39.588 | +1.52% | +0.63% | 0.13x | 12.5 | 2026-12-22T06:23:53.529102+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | OP/USD | 0.05861 | 26.523 | 29.639 | +0.36% | +0.22% | 0.58x | 8.5 | 2026-12-22T06:23:53.529102+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 59.333 | 0.14958 | +0.48% | 0.70x |
| 2 | GRASS/USD | 56.960 | 0.3067 | +0.30% | 11.20x |
| 3 | CC/USD | 50.739 | 0.08235 | +0.53% | 0.43x |
| 4 | BCH/USD | 46.669 | 179.44 | +0.39% | 1.04x |
| 5 | SYRUP/USD | 42.043 | 0.062 | +0.15% | 0.95x |
| 6 | FET/USD | 39.588 | 0.0802 | +0.63% | 0.13x |
| 7 | DCR/USD | 38.261 | 7.424 | +0.28% | 2.22x |
| 8 | WLD/USD | 34.397 | 0.2401 | -0.62% | 2.76x |
| 9 | CAP/USD | 34.316 | 0.096171 | +0.91% | 3.24x |
| 10 | OP/USD | 29.639 | 0.05861 | +0.22% | 0.58x |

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

- Persisted scans: 4980; predictions: 48456; observations: 3009034.
- Matured sampled outcomes across 1/6/24/48h: 142186; gap abstentions: 48648. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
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

**Writer:** 50989136425 · **Generation:** 4980 · **Legacy run:** 50989136425
**Main quote time:** 2026-12-22T06:24:00.256139+00:00 · **Legacy report time:** 2026-12-22T06:24:52.869838+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3067 | 73.44 | +0.30% | 11.20x | STRONG 97/100 | HIGH 66/100 | Consider small entry |
| 2 | ONDO/USD | 0.14958 | 58.73 | +0.48% | 0.70x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 3 | CAP/USD ⭐ | 0.096171 | 53.84 | +0.91% | 3.24x | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 4 | DCR/USD ⭐ | 7.424 | 51.89 | +0.28% | 2.22x | STRONG 86/100 | HIGH 66/100 | Consider small entry |
| 5 | BCH/USD ⭐ | 179.44 | 49.00 | +0.39% | 1.04x | STRONG 70/100 | HIGH 62/100 | Watch |
| 6 | CC/USD | 0.08235 | 47.66 | +0.53% | 0.43x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 7 | WLD/USD | 0.2401 | 46.29 | -0.62% | 2.76x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 8 | SYRUP/USD | 0.062 | 42.24 | +0.15% | 0.95x | WEAK 36/100 | VERY_HIGH 80/100 | Watch |
| 9 | FET/USD | 0.0802 | 33.99 | +0.63% | 0.13x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |
| 10 | OP/USD | 0.05861 | 26.52 | +0.22% | 0.58x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3067 | 67.12 | +0.30% | 11.20x | 1084 | STRONG 94/100 | HIGH 66/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.096029 | 54.63 | +0.91% | 3.24x | 3429 | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 3 | BCH/USD ⭐ | 179.44 | 52.07 | +0.39% | 1.04x | 2789 | STRONG 71/100 | HIGH 62/100 | Watch |
| 4 | DCR/USD ⭐ | 7.423 | 49.01 | +0.28% | 2.22x | 3664 | STRONG 80/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** GRASS/USD, CAP/USD, DCR/USD, BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
