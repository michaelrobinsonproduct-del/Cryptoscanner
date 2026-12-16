# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T12:00:10.768738+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49790549224
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e0af38271aef04fca7f089c81a04758716adf89b (atomic ledger/results publication)
**Ledger generation:** 4378 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.186 | 100.032 | 93.753 | +9.42% | -0.93% | 2.09x | 6.7 | 2026-12-16T12:00:02.107210+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.8098 | 81.304 | 74.106 | +6.83% | +0.37% | 1.53x | 11.1 | 2026-12-16T12:00:02.107210+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 151.4564 | 77.628 | 86.362 | +4.88% | -0.18% | 0.22x | 5.6 | 2026-12-16T12:00:02.107210+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.07814 | 75.804 | 60.548 | +5.20% | +0.05% | 4.76x | 18.0 | 2026-12-16T12:00:02.107210+00:00 | Not calibrated | STRONG 78/100 | HIGH 66/100 | Watch | WATCH |
| 5 | LTC/USD | 41.07 | 65.179 | 60.494 | +1.13% | -0.10% | 1.52x | 4.9 | 2026-12-16T12:00:02.107210+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 63.83 | 64.720 | 73.747 | +2.90% | -0.41% | 0.30x | 3.1 | 2026-12-16T12:00:02.107210+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SOL/USD | 55.29 | 57.627 | 60.097 | +0.86% | -0.16% | 0.83x | 1.8 | 2026-12-16T12:00:02.107210+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | ENA/USD | 0.0989 | 54.612 | 56.589 | +2.59% | +0.00% | 0.80x | 10.1 | 2026-12-16T12:00:02.107210+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XMR/USD | 353.84 | 51.394 | 59.273 | +1.30% | -0.23% | 0.33x | 9.6 | 2026-12-16T12:00:02.107210+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PEARL/USD | 1.6328 | 47.430 | 48.571 | +1.75% | -0.80% | 1.29x | 3.1 | 2026-12-16T12:00:02.107210+00:00 | Not calibrated | WEAK 34/100 | HIGH 61/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.282155 | 45.548 | 48.510 | +1.22% | +0.36% | 0.52x | 1.3 | 2026-12-16T12:00:02.107210+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5382 | 44.726 | 38.291 | +0.86% | -0.43% | 1.86x | 9.3 | 2026-12-16T12:00:02.107210+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.753 | 25.186 | -0.93% | 2.09x |
| 2 | TAO/USD | 86.362 | 151.4564 | -0.18% | 0.22x |
| 3 | TRUMP/USD | 74.106 | 0.8098 | +0.37% | 1.53x |
| 4 | HYPE/USD | 73.747 | 63.83 | -0.41% | 0.30x |
| 5 | TRUST/USD | 60.548 | 0.07814 | +0.05% | 4.76x |
| 6 | LTC/USD | 60.494 | 41.07 | -0.10% | 1.52x |
| 7 | SOL/USD | 60.097 | 55.29 | -0.16% | 0.83x |
| 8 | XMR/USD | 59.273 | 353.84 | -0.23% | 0.33x |
| 9 | ENA/USD | 56.589 | 0.0989 | +0.00% | 0.80x |
| 10 | PEARL/USD | 48.571 | 1.6328 | -0.80% | 1.29x |
| 11 | TRX/USD | 48.510 | 0.282155 | +0.36% | 0.52x |
| 12 | DOT/USD | 38.291 | 0.5382 | -0.43% | 1.86x |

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

- Persisted scans: 4378; predictions: 42430; observations: 2646831.
- Matured sampled outcomes across 1/6/24/48h: 124649; gap abstentions: 39743. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49790549224 · **Generation:** 4378 · **Legacy run:** 49790549224
**Main quote time:** 2026-12-16T12:00:10.768738+00:00 · **Legacy report time:** 2026-12-16T12:00:47.188269+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.186 | 100.03 | -0.93% | 2.09x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8098 | 81.30 | +0.37% | 1.53x | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 3 | TAO/USD | 151.4564 | 77.63 | -0.18% | 0.22x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 4 | TRUST/USD ⭐ | 0.07814 | 75.80 | +0.05% | 4.76x | STRONG 88/100 | HIGH 66/100 | Watch |
| 5 | LTC/USD | 41.07 | 65.18 | -0.10% | 1.52x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 63.83 | 64.72 | -0.41% | 0.30x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 7 | SOL/USD | 55.29 | 57.63 | -0.16% | 0.83x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 8 | ENA/USD | 0.0989 | 54.61 | +0.00% | 0.80x | WEAK 42/100 | HIGH 68/100 | Watch |
| 9 | XMR/USD | 353.84 | 51.39 | -0.23% | 0.33x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PEARL/USD | 1.6328 | 47.43 | -0.80% | 1.29x | WEAK 34/100 | HIGH 61/100 | Do nothing |
| 11 | TRX/USD | 0.282155 | 45.55 | +0.36% | 0.52x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 12 | DOT/USD | 0.5382 | 44.73 | -0.43% | 1.86x | WEAK 42/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.03354 | 100.00 | +13.11% | 2.84x | 20979 | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | TRUST/USD ⭐ | 0.07796 | 80.05 | +0.05% | 4.76x | 3758 | STRONG 90/100 | HIGH 66/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.8088 | 76.05 | +0.37% | 1.53x | 5551 | STRONG 93/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD, TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
