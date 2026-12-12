# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T15:31:12.663417+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48991217675
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cc876d4f064928dffc2141f3d6b7632c56527127 (atomic ledger/results publication)
**Ledger generation:** 3913 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 737.82 | 91.291 | 74.301 | +2.91% | +0.40% | 7.26x | 2.2 | 2026-12-12T15:31:04.260989+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | DGAI/USD | 0.85835 | 87.112 | 75.330 | +11.76% | +2.33% | 1.01x | 29.5 | 2026-12-12T15:31:04.260989+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | ETH/USD | 1473.55 | 82.094 | 66.924 | +1.71% | +0.03% | 3.28x | 0.1 | 2026-12-12T15:31:04.260989+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 48176.9 | 79.896 | 73.547 | +2.65% | +0.20% | 1.54x | 0.0 | 2026-12-12T15:31:04.260989+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1 | 78.191 | 66.036 | +3.84% | +0.00% | 2.22x | 10.0 | 2026-12-12T15:31:04.260989+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78541 | 74.987 | 64.855 | +1.46% | +0.22% | 1.91x | 0.8 | 2026-12-12T15:31:04.260989+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | LTC/USD | 39.68 | 72.741 | 72.209 | +2.64% | +0.51% | 0.80x | 2.5 | 2026-12-12T15:31:04.260989+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SUI/USD | 0.587 | 71.778 | 56.437 | +1.70% | +0.07% | 9.87x | 1.7 | 2026-12-12T15:31:04.260989+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.811 | 69.106 | 55.396 | +2.31% | -0.26% | 2.78x | 3.4 | 2026-12-12T15:31:04.260989+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SOL/USD | 57.98 | 69.065 | 62.568 | +1.20% | -0.10% | 1.70x | 1.7 | 2026-12-12T15:31:04.260989+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 11 | FLR/USD | 0.004258 | 67.479 | 68.236 | +6.11% | -0.14% | 0.99x | 11.8 | 2026-12-12T15:31:04.260989+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | ADA/USD | 0.125856 | 58.552 | 45.699 | +0.61% | +0.12% | 2.23x | 4.1 | 2026-12-12T15:31:04.260989+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 75.330 | 0.85835 | +2.33% | 1.01x |
| 2 | ZEC/USD | 74.301 | 737.82 | +0.40% | 7.26x |
| 3 | XBT/USD | 73.547 | 48176.9 | +0.20% | 1.54x |
| 4 | LTC/USD | 72.209 | 39.68 | +0.51% | 0.80x |
| 5 | FLR/USD | 68.236 | 0.004258 | -0.14% | 0.99x |
| 6 | ETH/USD | 66.924 | 1473.55 | +0.03% | 3.28x |
| 7 | ENA/USD | 66.036 | 0.1 | +0.00% | 2.22x |
| 8 | XRP/USD | 64.855 | 0.78541 | +0.22% | 1.91x |
| 9 | SOL/USD | 62.568 | 57.98 | -0.10% | 1.70x |
| 10 | SUI/USD | 56.437 | 0.587 | +0.07% | 9.87x |
| 11 | AVAX/USD | 55.396 | 5.811 | -0.26% | 2.78x |
| 12 | ADA/USD | 45.699 | 0.125856 | +0.12% | 2.23x |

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

- Persisted scans: 3913; predictions: 37193; observations: 2367998.
- Matured sampled outcomes across 1/6/24/48h: 107886; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 836 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48991217675 · **Generation:** 3913 · **Legacy run:** 48991217675
**Main quote time:** 2026-12-12T15:31:12.663417+00:00 · **Legacy report time:** 2026-12-12T15:31:52.593102+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 737.82 | 91.29 | +0.40% | 7.26x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.85835 | 87.11 | +2.33% | 1.01x | STRONG 79/100 | VERY_HIGH 74/100 | Watch |
| 3 | ETH/USD | 1473.55 | 82.09 | +0.03% | 3.28x | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 48176.9 | 79.90 | +0.20% | 1.54x | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | ENA/USD | 0.1 | 78.19 | +0.00% | 2.22x | STRONG 79/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD ⭐ | 0.78541 | 74.99 | +0.22% | 1.91x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | LTC/USD | 39.68 | 72.74 | +0.51% | 0.80x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 8 | SUI/USD ⭐ | 0.587 | 71.78 | +0.07% | 9.87x | STRONG 91/100 | HIGH 55/100 | Watch |
| 9 | AVAX/USD | 5.811 | 69.11 | -0.26% | 2.78x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 10 | SOL/USD | 57.98 | 69.06 | -0.10% | 1.70x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 11 | FLR/USD | 0.004258 | 67.48 | -0.14% | 0.99x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 12 | ADA/USD | 0.125856 | 58.55 | +0.12% | 2.23x | STRONG 74/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.85753 | 86.09 | +2.33% | 1.01x | 37039 | STRONG 73/100 | VERY_HIGH 84/100 | Watch |
| 2 | XBT/USD ⭐ | 48144 | 85.67 | +0.20% | 1.54x | 134813 | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD ⭐ | 737.82 | 81.14 | +0.40% | 7.26x | 17837 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.78542 | 71.54 | +0.22% | 1.91x | 20917 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.587 | 71.41 | +0.07% | 9.87x | 3615 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, DGAI/USD, XBT/USD, XRP/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
