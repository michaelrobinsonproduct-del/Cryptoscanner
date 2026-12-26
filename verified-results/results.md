# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T10:56:39.579205+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51936989655
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ba63e107eba650674a4d876596eaa91994e52f05 (atomic ledger/results publication)
**Ledger generation:** 5467 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00941 | 78.032 | 59.889 | +9.42% | +1.73% | 1.95x | 32.0 | 2026-12-26T10:56:36.726104+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | CAP/USD | 0.107691 | 73.246 | 58.130 | +2.78% | +0.02% | 16.93x | 1.4 | 2026-12-26T10:56:36.726104+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CC/USD | 0.09221 | 72.533 | 62.831 | +3.95% | +0.04% | 1.95x | 8.7 | 2026-12-26T10:56:36.726104+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.71995 | 46.461 | 50.259 | +2.08% | -0.12% | 0.68x | 16.1 | 2026-12-26T10:56:36.726104+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | W/USD | 0.006431 | 32.877 | 30.499 | +1.20% | +0.11% | 1.18x | 17.1 | 2026-12-26T10:56:36.726104+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 62.831 | 0.09221 | +0.04% | 1.95x |
| 2 | FUN/USD | 59.889 | 0.00941 | +1.73% | 1.95x |
| 3 | CAP/USD | 58.130 | 0.107691 | +0.02% | 16.93x |
| 4 | DGAI/USD | 50.259 | 0.71995 | -0.12% | 0.68x |
| 5 | W/USD | 30.499 | 0.006431 | +0.11% | 1.18x |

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

- Persisted scans: 5467; predictions: 52992; observations: 3301410.
- Matured sampled outcomes across 1/6/24/48h: 159402; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51936989655 · **Generation:** 5467 · **Legacy run:** 51936989655
**Main quote time:** 2026-12-26T10:56:39.579205+00:00 · **Legacy report time:** 2026-12-26T10:57:09.948879+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00941 | 78.03 | +1.73% | 1.95x | STRONG 84/100 | VERY_HIGH 79/100 | Watch |
| 2 | CAP/USD | 0.107691 | 73.25 | +0.02% | 16.93x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | CC/USD | 0.09221 | 72.53 | +0.04% | 1.95x | STRONG 71/100 | HIGH 55/100 | Watch |
| 4 | DGAI/USD | 0.71995 | 46.46 | -0.12% | 0.68x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | W/USD ⭐ | 0.006431 | 32.88 | +0.11% | 1.18x | MODERATE 46/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00938 | 72.38 | +1.73% | 1.95x | 1784 | STRONG 81/100 | VERY_HIGH 79/100 | Watch |
| 2 | W/USD ⭐ | 0.006431 | 24.01 | +0.11% | 1.18x | 983 | WEAK 42/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** FUN/USD, W/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
