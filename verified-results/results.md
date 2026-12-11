# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T02:49:31.700396+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48700498144
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f02b06eb199513518ff0fcb6829f2679c5ece343 (atomic ledger/results publication)
**Ledger generation:** 3749 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FET/USD | 0.0879 | 61.600 | 47.732 | +1.85% | -0.23% | 4.90x | 11.4 | 2026-12-11T02:49:23.933091+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09714 | 59.401 | 55.091 | +0.60% | -2.14% | 2.88x | 8.2 | 2026-12-11T02:49:23.933091+00:00 | Not calibrated | MODERATE 60/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | XMR/USD | 350.52 | 58.317 | 57.624 | +2.05% | +0.31% | 0.91x | 15.4 | 2026-12-11T02:49:23.933091+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 4 | AVAX/USD | 5.606 | 51.522 | 40.455 | +0.41% | -0.21% | 2.21x | 3.6 | 2026-12-11T02:49:23.933091+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | STRK/USD | 0.04358 | 48.053 | 53.974 | +3.42% | -2.98% | 1.90x | 23.0 | 2026-12-11T02:49:23.933091+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 6 | LTC/USD | 36.31 | 47.615 | 57.684 | +0.78% | -0.36% | 0.17x | 5.5 | 2026-12-11T02:49:23.933091+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XDG/USD | 0.0471222 | 46.028 | 46.239 | +0.48% | -0.36% | 1.16x | 0.0 | 2026-12-11T02:49:23.933091+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.5733 | 40.978 | 50.852 | +0.54% | -0.62% | 0.32x | 3.5 | 2026-12-11T02:49:23.933091+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.101461 | 39.732 | 44.556 | +1.15% | -0.68% | 0.86x | 5.6 | 2026-12-11T02:49:23.933091+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | PONS/USD | 0.1073 | 37.446 | 38.259 | +1.61% | +0.46% | 0.69x | 9.3 | 2026-12-11T02:49:23.933091+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5346 | 34.079 | 38.343 | +0.28% | -0.19% | 0.67x | 1.9 | 2026-12-11T02:49:23.933091+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 57.684 | 36.31 | -0.36% | 0.17x |
| 2 | XMR/USD | 57.624 | 350.52 | +0.31% | 0.91x |
| 3 | ALGO/USD | 55.091 | 0.09714 | -2.14% | 2.88x |
| 4 | STRK/USD | 53.974 | 0.04358 | -2.98% | 1.90x |
| 5 | SUI/USD | 50.852 | 0.5733 | -0.62% | 0.32x |
| 6 | FET/USD | 47.732 | 0.0879 | -0.23% | 4.90x |
| 7 | XDG/USD | 46.239 | 0.0471222 | -0.36% | 1.16x |
| 8 | CAP/USD | 44.556 | 0.101461 | -0.68% | 0.86x |
| 9 | AVAX/USD | 40.455 | 5.606 | -0.21% | 2.21x |
| 10 | DOT/USD | 38.343 | 0.5346 | -0.19% | 0.67x |
| 11 | PONS/USD | 38.259 | 0.1073 | +0.46% | 0.69x |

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

- Persisted scans: 3749; predictions: 35249; observations: 2269764.
- Matured sampled outcomes across 1/6/24/48h: 100215; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 662 (sampled only; not a success-rate estimate).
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

**Writer:** 48700498144 · **Generation:** 3749 · **Legacy run:** 48700498144
**Main quote time:** 2026-12-11T02:49:31.700396+00:00 · **Legacy report time:** 2026-12-11T02:50:06.358723+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD | 0.0879 | 61.60 | -0.23% | 4.90x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 2 | ALGO/USD | 0.09714 | 59.40 | -2.14% | 2.88x | MODERATE 60/100 | HIGH 65/100 | Do nothing |
| 3 | XMR/USD ⭐ | 350.52 | 58.32 | +0.31% | 0.91x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 4 | AVAX/USD | 5.606 | 51.52 | -0.21% | 2.21x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | STRK/USD | 0.04358 | 48.05 | -2.98% | 1.90x | WEAK 34/100 | VERY_HIGH 77/100 | Do nothing |
| 6 | LTC/USD | 36.31 | 47.62 | -0.36% | 0.17x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XDG/USD | 0.0471222 | 46.03 | -0.36% | 1.16x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 8 | SUI/USD | 0.5733 | 40.98 | -0.62% | 0.32x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | CAP/USD | 0.101461 | 39.73 | -0.68% | 0.86x | WEAK 25/100 | HIGH 68/100 | Do nothing |
| 10 | PONS/USD | 0.1073 | 37.45 | +0.46% | 0.69x | MODERATE 49/100 | VERY_HIGH 82/100 | Watch |
| 11 | DOT/USD | 0.5346 | 34.08 | -0.19% | 0.67x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 350.82 | 63.43 | +0.25% | 1.60x | 7657 | STRONG 82/100 | HIGH 61/100 | Consider small entry |
| 2 | DGAI/USD | 0.763 | 39.66 | +0.12% | 1.05x | 39669 | WEAK 40/100 | HIGH 68/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
