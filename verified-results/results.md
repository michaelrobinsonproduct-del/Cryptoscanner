# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T09:40:02.037362+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49765318688
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 64e059d96674a9bceae2f73f3b65989153bd7649 (atomic ledger/results publication)
**Ledger generation:** 4365 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 150.2311 | 93.879 | 79.253 | +4.03% | -0.07% | 9.16x | 7.9 | 2026-12-16T09:39:52.695334+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LTC/USD | 41.66 | 90.787 | 69.496 | +2.59% | +1.26% | 3.94x | 7.2 | 2026-12-16T09:39:52.695334+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TRUMP/USD | 0.8133 | 90.576 | 74.100 | +7.30% | +0.30% | 2.97x | 9.8 | 2026-12-16T09:39:52.695334+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | VVV/USD | 23.968 | 83.183 | 73.762 | +4.13% | -0.13% | 2.00x | 8.8 | 2026-12-16T09:39:52.695334+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 63.72 | 79.627 | 71.716 | +2.72% | +0.22% | 1.68x | 4.7 | 2026-12-16T09:39:52.695334+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 55.26 | 76.906 | 58.808 | +0.80% | +0.62% | 2.80x | 3.6 | 2026-12-16T09:39:52.695334+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | PEPE/USD | 3.519e-06 | 66.901 | 53.340 | +1.79% | +0.80% | 1.96x | 5.7 | 2026-12-16T09:39:52.695334+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TRX/USD | 0.281456 | 62.079 | 47.583 | +0.97% | -0.10% | 4.53x | 0.0 | 2026-12-16T09:39:52.695334+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XMR/USD | 354.23 | 61.757 | 58.646 | +1.41% | +0.39% | 1.11x | 12.4 | 2026-12-16T09:39:52.695334+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.597 | 60.423 | 50.135 | +1.95% | +0.54% | 1.76x | 3.6 | 2026-12-16T09:39:52.695334+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5415 | 58.645 | 44.476 | +1.48% | -0.17% | 5.10x | 5.5 | 2026-12-16T09:39:52.695334+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ENA/USD | 0.0969 | 57.599 | 40.291 | +0.52% | +0.94% | 2.26x | 10.3 | 2026-12-16T09:39:52.695334+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 79.253 | 150.2311 | -0.07% | 9.16x |
| 2 | TRUMP/USD | 74.100 | 0.8133 | +0.30% | 2.97x |
| 3 | VVV/USD | 73.762 | 23.968 | -0.13% | 2.00x |
| 4 | HYPE/USD | 71.716 | 63.72 | +0.22% | 1.68x |
| 5 | LTC/USD | 69.496 | 41.66 | +1.26% | 3.94x |
| 6 | SOL/USD | 58.808 | 55.26 | +0.62% | 2.80x |
| 7 | XMR/USD | 58.646 | 354.23 | +0.39% | 1.11x |
| 8 | PEPE/USD | 53.340 | 3.519e-06 | +0.80% | 1.96x |
| 9 | AVAX/USD | 50.135 | 5.597 | +0.54% | 1.76x |
| 10 | TRX/USD | 47.583 | 0.281456 | -0.10% | 4.53x |
| 11 | DOT/USD | 44.476 | 0.5415 | -0.17% | 5.10x |
| 12 | ENA/USD | 40.291 | 0.0969 | +0.94% | 2.26x |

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

- Persisted scans: 4365; predictions: 42274; observations: 2639029.
- Matured sampled outcomes across 1/6/24/48h: 124241; gap abstentions: 39616. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49765318688 · **Generation:** 4365 · **Legacy run:** 49765318688
**Main quote time:** 2026-12-16T09:40:02.037362+00:00 · **Legacy report time:** 2026-12-16T09:40:42.405596+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 150.2311 | 93.88 | -0.07% | 9.16x | STRONG 87/100 | HIGH 61/100 | Watch |
| 2 | LTC/USD | 41.66 | 90.79 | +1.26% | 3.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TRUMP/USD | 0.8133 | 90.58 | +0.30% | 2.97x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | VVV/USD | 23.968 | 83.18 | -0.13% | 2.00x | STRONG 72/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 63.72 | 79.63 | +0.22% | 1.68x | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 55.26 | 76.91 | +0.62% | 2.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | PEPE/USD | 3.519e-06 | 66.90 | +0.80% | 1.96x | STRONG 78/100 | HIGH 55/100 | Watch |
| 8 | TRX/USD | 0.281456 | 62.08 | -0.10% | 4.53x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 9 | XMR/USD | 354.23 | 61.76 | +0.39% | 1.11x | MODERATE 61/100 | HIGH 68/100 | Watch |
| 10 | AVAX/USD ⭐ | 5.597 | 60.42 | +0.54% | 1.76x | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 11 | DOT/USD | 0.5415 | 58.65 | -0.17% | 5.10x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 12 | ENA/USD | 0.0969 | 57.60 | +0.94% | 2.26x | STRONG 79/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 150.1557 | 93.06 | +0.11% | 6.88x | 8319 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | AVAX/USD ⭐ | 5.596 | 66.22 | +0.54% | 1.76x | 3912 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 55.25 | 61.14 | +0.25% | 1.65x | 29380 | STRONG 86/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, SOL/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
