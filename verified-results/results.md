# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T21:54:21.519416+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49912472350
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e4a6aadb41f893f6edbc860f3daf106b91206458 (atomic ledger/results publication)
**Ledger generation:** 4426 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.453 | 87.740 | 88.203 | +6.23% | +0.19% | 0.86x | 9.0 | 2026-12-16T21:54:13.157560+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 2 | FARTCOIN/USD | 0.0632 | 72.191 | 76.675 | +8.67% | -0.03% | 0.57x | 12.7 | 2026-12-16T21:54:13.157560+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ENA/USD | 0.0999 | 66.609 | 65.289 | +3.63% | -0.50% | 1.38x | 10.0 | 2026-12-16T21:54:13.157560+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.601e-06 | 64.842 | 72.315 | +4.17% | +0.25% | 0.13x | 2.8 | 2026-12-16T21:54:13.157560+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TAO/USD | 148.2443 | 63.798 | 69.472 | +2.65% | +0.16% | 0.35x | 8.2 | 2026-12-16T21:54:13.157560+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ZEC/USD | 626.57 | 60.605 | 63.222 | +1.55% | +0.04% | 0.72x | 5.3 | 2026-12-16T21:54:13.157560+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003131 | 51.378 | 51.812 | +3.20% | -0.06% | 0.99x | 6.4 | 2026-12-16T21:54:13.157560+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | AVAX/USD | 5.618 | 49.087 | 55.745 | +2.33% | +0.23% | 0.22x | 1.8 | 2026-12-16T21:54:13.157560+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | HYPE/USD | 62.27 | 47.365 | 55.301 | +0.39% | -0.24% | 0.33x | 4.8 | 2026-12-16T21:54:13.157560+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.280427 | 46.229 | 45.142 | +0.60% | +0.29% | 0.96x | 1.0 | 2026-12-16T21:54:13.157560+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TRUMP/USD | 0.7786 | 44.534 | 51.495 | +2.72% | -0.38% | 0.50x | 6.4 | 2026-12-16T21:54:13.157560+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | POL/USD | 0.05725 | 33.122 | 36.793 | +1.04% | +0.33% | 0.47x | 7.0 | 2026-12-16T21:54:13.157560+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 88.203 | 24.453 | +0.19% | 0.86x |
| 2 | FARTCOIN/USD | 76.675 | 0.0632 | -0.03% | 0.57x |
| 3 | PEPE/USD | 72.315 | 3.601e-06 | +0.25% | 0.13x |
| 4 | TAO/USD | 69.472 | 148.2443 | +0.16% | 0.35x |
| 5 | ENA/USD | 65.289 | 0.0999 | -0.50% | 1.38x |
| 6 | ZEC/USD | 63.222 | 626.57 | +0.04% | 0.72x |
| 7 | AVAX/USD | 55.745 | 5.618 | +0.23% | 0.22x |
| 8 | HYPE/USD | 55.301 | 62.27 | -0.24% | 0.33x |
| 9 | PENGU/USD | 51.812 | 0.003131 | -0.06% | 0.99x |
| 10 | TRUMP/USD | 51.495 | 0.7786 | -0.38% | 0.50x |
| 11 | TRX/USD | 45.142 | 0.280427 | +0.29% | 0.96x |
| 12 | POL/USD | 36.793 | 0.05725 | +0.33% | 0.47x |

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

- Persisted scans: 4426; predictions: 42997; observations: 2675679.
- Matured sampled outcomes across 1/6/24/48h: 126571; gap abstentions: 40391. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49912472350 · **Generation:** 4426 · **Legacy run:** 49912472350
**Main quote time:** 2026-12-16T21:54:21.519416+00:00 · **Legacy report time:** 2026-12-16T21:55:00.351405+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.453 | 87.74 | +0.19% | 0.86x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 2 | FARTCOIN/USD | 0.0632 | 72.19 | -0.03% | 0.57x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 3 | ENA/USD | 0.0999 | 66.61 | -0.50% | 1.38x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 4 | PEPE/USD | 3.601e-06 | 64.84 | +0.25% | 0.13x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 5 | TAO/USD | 148.2443 | 63.80 | +0.16% | 0.35x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 6 | ZEC/USD | 626.57 | 60.60 | +0.04% | 0.72x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | PENGU/USD | 0.003131 | 51.38 | -0.06% | 0.99x | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | AVAX/USD | 5.618 | 49.09 | +0.23% | 0.22x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 9 | HYPE/USD | 62.27 | 47.37 | -0.24% | 0.33x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.280427 | 46.23 | +0.29% | 0.96x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 11 | TRUMP/USD | 0.7786 | 44.53 | -0.38% | 0.50x | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | POL/USD | 0.05725 | 33.12 | +0.33% | 0.47x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD | 0.025806 | 77.46 | +0.07% | 4.35x | 2475 | STRONG 79/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
