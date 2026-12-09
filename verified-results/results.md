# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T01:24:03.517555+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48203851896
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c80d5f86cdbe572b1dc4b56cd851aefb4982d643 (atomic ledger/results publication)
**Ledger generation:** 3479 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.0416 | 70.313 | 53.742 | +3.30% | +0.31% | 2.86x | 4.8 | 2026-12-09T01:23:57.969572+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1108 | 59.319 | 52.986 | +1.00% | +0.54% | 1.36x | 18.1 | 2026-12-09T01:23:57.969572+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | INJ/USD | 5.105 | 43.632 | 40.849 | +0.77% | -0.29% | 1.43x | 5.9 | 2026-12-09T01:23:57.969572+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 4 | MON/USD | 0.00761 | 31.849 | 32.583 | +0.66% | -0.13% | 0.99x | 13.2 | 2026-12-09T01:23:57.969572+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 5 | XCN/USD | 0.002708 | 21.273 | 29.096 | +0.71% | -0.30% | 0.37x | 14.8 | 2026-12-09T01:23:57.969572+00:00 | Not calibrated | WEAK 11/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | FUN/USD | 0.01042 | 17.491 | 21.031 | +0.68% | +0.10% | 0.60x | 28.8 | 2026-12-09T01:23:57.969572+00:00 | Not calibrated | WEAK 19/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 53.742 | 0.0416 | +0.31% | 2.86x |
| 2 | ENA/USD | 52.986 | 0.1108 | +0.54% | 1.36x |
| 3 | INJ/USD | 40.849 | 5.105 | -0.29% | 1.43x |
| 4 | MON/USD | 32.583 | 0.00761 | -0.13% | 0.99x |
| 5 | XCN/USD | 29.096 | 0.002708 | -0.30% | 0.37x |
| 6 | FUN/USD | 21.031 | 0.01042 | +0.10% | 0.60x |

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

- Persisted scans: 3479; predictions: 32646; observations: 2109184.
- Matured sampled outcomes across 1/6/24/48h: 92294; gap abstentions: 35221. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48203851896 · **Generation:** 3479 · **Legacy run:** 48203851896
**Main quote time:** 2026-12-09T01:24:03.517555+00:00 · **Legacy report time:** 2026-12-09T01:24:29.311171+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.0416 | 70.31 | +0.31% | 2.86x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1108 | 59.32 | +0.54% | 1.36x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | INJ/USD | 5.105 | 43.63 | -0.29% | 1.43x | WEAK 42/100 | HIGH 61/100 | Watch |
| 4 | MON/USD | 0.00761 | 31.85 | -0.13% | 0.99x | WEAK 16/100 | VERY_HIGH 79/100 | Do nothing |
| 5 | XCN/USD | 0.002708 | 21.27 | -0.30% | 0.37x | WEAK 11/100 | EXTREME 94/100 | Do nothing |
| 6 | FUN/USD | 0.01042 | 17.49 | +0.10% | 0.60x | WEAK 19/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.0416 | 71.84 | +0.31% | 2.86x | 8596 | STRONG 91/100 | VERY_HIGH 72/100 | Watch |
| 2 | XBT/USD | 47344.9 | 54.95 | +0.05% | 1.38x | 133490 | MODERATE 62/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1109 | 53.20 | +0.54% | 1.36x | 9129 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** APE/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
