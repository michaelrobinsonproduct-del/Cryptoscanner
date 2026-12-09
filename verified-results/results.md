# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T00:05:01.561519+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48191863347
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 70ea7115b40f8f9884ac81ac967dc6e3a5b625d4 (atomic ledger/results publication)
**Ledger generation:** 3471 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04932 | 64.507 | 51.392 | +0.94% | -0.02% | 2.32x | 20.4 | 2026-12-09T00:04:54.445535+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5921 | 62.266 | 49.035 | +0.25% | -0.35% | 4.09x | 1.7 | 2026-12-09T00:04:54.445535+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XCN/USD | 0.002717 | 52.782 | 29.548 | +1.04% | +1.65% | 3.19x | 18.5 | 2026-12-09T00:04:54.445535+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | XLM/USD | 0.12163 | 51.810 | 48.433 | +0.30% | -0.43% | 1.55x | 3.7 | 2026-12-09T00:04:54.445535+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TON/USD | 0.758 | 48.607 | 34.928 | +0.40% | -0.26% | 3.80x | 13.2 | 2026-12-09T00:04:54.445535+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 6 | ZEC/USD | 772.98 | 42.865 | 54.016 | +0.42% | -0.90% | 0.33x | 7.9 | 2026-12-09T00:04:54.445535+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | JUP/USD | 0.19859 | 41.913 | 28.797 | +0.28% | -0.38% | 18.07x | 10.1 | 2026-12-09T00:04:54.445535+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1101 | 41.623 | 48.453 | +0.36% | -0.18% | 0.41x | 18.2 | 2026-12-09T00:04:54.445535+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | APE/USD | 0.0405 | 26.337 | 29.427 | +0.57% | -0.17% | 0.78x | 14.8 | 2026-12-09T00:04:54.445535+00:00 | Not calibrated | WEAK 13/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 54.016 | 772.98 | -0.90% | 0.33x |
| 2 | STRK/USD | 51.392 | 0.04932 | -0.02% | 2.32x |
| 3 | SUI/USD | 49.035 | 0.5921 | -0.35% | 4.09x |
| 4 | ENA/USD | 48.453 | 0.1101 | -0.18% | 0.41x |
| 5 | XLM/USD | 48.433 | 0.12163 | -0.43% | 1.55x |
| 6 | TON/USD | 34.928 | 0.758 | -0.26% | 3.80x |
| 7 | XCN/USD | 29.548 | 0.002717 | +1.65% | 3.19x |
| 8 | APE/USD | 29.427 | 0.0405 | -0.17% | 0.78x |
| 9 | JUP/USD | 28.797 | 0.19859 | -0.38% | 18.07x |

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

- Persisted scans: 3471; predictions: 32563; observations: 2104440.
- Matured sampled outcomes across 1/6/24/48h: 92114; gap abstentions: 35130. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48191863347 · **Generation:** 3471 · **Legacy run:** 48191863347
**Main quote time:** 2026-12-09T00:05:01.561519+00:00 · **Legacy report time:** 2026-12-09T00:05:31.495650+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04932 | 64.51 | -0.02% | 2.32x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5921 | 62.27 | -0.35% | 4.09x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | XCN/USD | 0.002717 | 52.78 | +1.65% | 3.19x | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 4 | XLM/USD ⭐ | 0.12163 | 51.81 | -0.43% | 1.55x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | TON/USD | 0.758 | 48.61 | -0.26% | 3.80x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 6 | ZEC/USD | 772.98 | 42.87 | -0.90% | 0.33x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | JUP/USD | 0.19859 | 41.91 | -0.38% | 18.07x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 8 | ENA/USD | 0.1101 | 41.62 | -0.18% | 0.41x | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | APE/USD | 0.0405 | 26.34 | -0.17% | 0.78x | WEAK 13/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04932 | 60.43 | +1.38% | 3.10x | 19808 | STRONG 85/100 | HIGH 67/100 | Consider small entry |
| 2 | ETH/USD | 1429.91 | 57.42 | +0.14% | 1.96x | 47798 | MODERATE 64/100 | HIGH 55/100 | Watch |
| 3 | XLM/USD ⭐ | 0.121672 | 53.62 | +0.18% | 2.28x | 7413 | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5915 | 49.63 | +0.14% | 2.58x | 4484 | STRONG 80/100 | HIGH 55/100 | Watch |

**Same-run overlap:** STRK/USD, SUI/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
