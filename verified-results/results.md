# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T11:34:23.833751+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48291902712
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1e1c8aa94795311708659c221e0b432c15163c03 (atomic ledger/results publication)
**Ledger generation:** 3538 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.52 | 92.466 | 78.521 | +3.71% | -0.21% | 6.40x | 4.9 | 2026-12-09T11:34:17.287192+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.3285 | 86.554 | 75.198 | +8.99% | -0.33% | 2.30x | 9.1 | 2026-12-09T11:34:17.287192+00:00 | Not calibrated | STRONG 73/100 | HIGH 66/100 | Watch | WATCH |
| 3 | SOL/USD | 60.9 | 80.416 | 67.667 | +2.04% | +0.63% | 1.96x | 3.3 | 2026-12-09T11:34:17.287192+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 48698.9 | 76.560 | 74.934 | +2.97% | +0.29% | 1.02x | 1.7 | 2026-12-09T11:34:17.287192+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.08665 | 75.447 | 71.590 | +9.38% | -0.26% | 1.52x | 19.8 | 2026-12-09T11:34:17.287192+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | XMR/USD | 352.57 | 75.101 | 64.174 | +1.66% | +0.40% | 1.89x | 4.8 | 2026-12-09T11:34:17.287192+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XDG/USD | 0.0488665 | 69.171 | 54.418 | +0.70% | -0.05% | 5.06x | 2.5 | 2026-12-09T11:34:17.287192+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04478 | 65.978 | 49.066 | +0.86% | +0.38% | 4.38x | 2.2 | 2026-12-09T11:34:17.287192+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LTC/USD | 35.55 | 64.665 | 64.408 | +1.75% | +0.31% | 0.87x | 5.6 | 2026-12-09T11:34:17.287192+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ETH/USD | 1447.6 | 59.627 | 64.385 | +1.35% | +0.15% | 0.45x | 0.1 | 2026-12-09T11:34:17.287192+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.79762 | 58.657 | 62.774 | +1.16% | -0.16% | 0.67x | 0.6 | 2026-12-09T11:34:17.287192+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BNB/USD | 449 | 54.925 | 39.334 | +0.68% | +0.12% | 8.34x | 4.2 | 2026-12-09T11:34:17.287192+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 78.521 | 61.52 | -0.21% | 6.40x |
| 2 | ANTS/USD | 75.198 | 0.3285 | -0.33% | 2.30x |
| 3 | XBT/USD | 74.934 | 48698.9 | +0.29% | 1.02x |
| 4 | USELESS/USD | 71.590 | 0.08665 | -0.26% | 1.52x |
| 5 | SOL/USD | 67.667 | 60.9 | +0.63% | 1.96x |
| 6 | LTC/USD | 64.408 | 35.55 | +0.31% | 0.87x |
| 7 | ETH/USD | 64.385 | 1447.6 | +0.15% | 0.45x |
| 8 | XMR/USD | 64.174 | 352.57 | +0.40% | 1.89x |
| 9 | XRP/USD | 62.774 | 0.79762 | -0.16% | 0.67x |
| 10 | XDG/USD | 54.418 | 0.0488665 | -0.05% | 5.06x |
| 11 | NIGHT/USD | 49.066 | 0.04478 | +0.38% | 4.38x |
| 12 | BNB/USD | 39.334 | 449 | +0.12% | 8.34x |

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

- Persisted scans: 3538; predictions: 33184; observations: 2144327.
- Matured sampled outcomes across 1/6/24/48h: 93447; gap abstentions: 35929. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48291902712 · **Generation:** 3538 · **Legacy run:** 48291902712
**Main quote time:** 2026-12-09T11:34:23.833751+00:00 · **Legacy report time:** 2026-12-09T11:34:57.253354+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.52 | 92.47 | -0.21% | 6.40x | STRONG 76/100 | HIGH 61/100 | Watch |
| 2 | ANTS/USD | 0.3285 | 86.55 | -0.33% | 2.30x | STRONG 73/100 | HIGH 66/100 | Watch |
| 3 | SOL/USD ⭐ | 60.9 | 80.42 | +0.63% | 1.96x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 48698.9 | 76.56 | +0.29% | 1.02x | STRONG 83/100 | HIGH 62/100 | Watch |
| 5 | USELESS/USD | 0.08665 | 75.45 | -0.26% | 1.52x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 6 | XMR/USD ⭐ | 352.57 | 75.10 | +0.40% | 1.89x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 7 | XDG/USD | 0.0488665 | 69.17 | -0.05% | 5.06x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 8 | NIGHT/USD | 0.04478 | 65.98 | +0.38% | 4.38x | STRONG 88/100 | HIGH 55/100 | Watch |
| 9 | LTC/USD | 35.55 | 64.66 | +0.31% | 0.87x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 10 | ETH/USD | 1447.6 | 59.63 | +0.15% | 0.45x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.79762 | 58.66 | -0.16% | 0.67x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BNB/USD | 449 | 54.92 | +0.12% | 8.34x | STRONG 72/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48721.2 | 89.12 | +0.29% | 1.02x | 137850 | STRONG 90/100 | HIGH 62/100 | Watch |
| 2 | SOL/USD ⭐ | 60.9 | 78.97 | +0.63% | 1.96x | 41086 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 3 | ONDO/USD | 0.23189 | 66.56 | +0.71% | 1.38x | 4377 | STRONG 73/100 | HIGH 66/100 | Watch |
| 4 | XMR/USD ⭐ | 352.48 | 61.32 | +0.40% | 1.89x | 8822 | STRONG 81/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** SOL/USD, XBT/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
