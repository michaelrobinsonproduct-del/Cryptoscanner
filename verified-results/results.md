# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T06:02:07.605244+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49073949251
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 91300497160f9602227be8546e16238f8f2ef156 (atomic ledger/results publication)
**Ledger generation:** 3976 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.6 | 88.948 | 80.649 | +3.90% | +0.49% | 1.58x | 3.2 | 2026-12-13T06:01:59.165285+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 4.0695 | 80.415 | 82.631 | +7.47% | +0.33% | 0.61x | 7.4 | 2026-12-13T06:01:59.165285+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | VVV/USD | 23.67 | 78.534 | 76.692 | +6.30% | +0.50% | 0.94x | 9.7 | 2026-12-13T06:01:59.165285+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.5293 | 69.933 | 69.296 | +2.27% | +0.05% | 1.04x | 3.2 | 2026-12-13T06:01:59.165285+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ZEC/USD | 731.41 | 62.932 | 69.414 | +2.44% | +0.20% | 0.25x | 5.3 | 2026-12-13T06:01:59.165285+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1488.84 | 61.299 | 70.013 | +2.15% | -0.10% | 0.18x | 0.1 | 2026-12-13T06:01:59.165285+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79047 | 60.383 | 66.907 | +1.71% | -0.06% | 0.38x | 0.1 | 2026-12-13T06:01:59.165285+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 48448.8 | 60.017 | 67.432 | +1.78% | -0.13% | 0.32x | 0.0 | 2026-12-13T06:01:59.165285+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | TNSR/USD | 0.01719 | 59.446 | 70.718 | +7.64% | -1.61% | 0.68x | 11.6 | 2026-12-13T06:01:59.165285+00:00 | Not calibrated | WEAK 30/100 | EXTREME 98/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.274798 | 55.641 | 40.267 | +0.75% | +0.07% | 3.69x | 0.9 | 2026-12-13T06:01:59.165285+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 11 | LTC/USD | 40.24 | 53.546 | 60.785 | +1.00% | +0.22% | 0.16x | 2.5 | 2026-12-13T06:01:59.165285+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 7.2746 | 51.590 | 59.307 | +2.07% | +0.07% | 0.19x | 2.0 | 2026-12-13T06:01:59.165285+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | UNI/USD | 82.631 | 4.0695 | +0.33% | 0.61x |
| 2 | HYPE/USD | 80.649 | 61.6 | +0.49% | 1.58x |
| 3 | VVV/USD | 76.692 | 23.67 | +0.50% | 0.94x |
| 4 | TNSR/USD | 70.718 | 0.01719 | -1.61% | 0.68x |
| 5 | ETH/USD | 70.013 | 1488.84 | -0.10% | 0.18x |
| 6 | ZEC/USD | 69.414 | 731.41 | +0.20% | 0.25x |
| 7 | NEAR/USD | 69.296 | 2.5293 | +0.05% | 1.04x |
| 8 | XBT/USD | 67.432 | 48448.8 | -0.13% | 0.32x |
| 9 | XRP/USD | 66.907 | 0.79047 | -0.06% | 0.38x |
| 10 | LTC/USD | 60.785 | 40.24 | +0.22% | 0.16x |
| 11 | LINK/USD | 59.307 | 7.2746 | +0.07% | 0.19x |
| 12 | TRX/USD | 40.267 | 0.274798 | +0.07% | 3.69x |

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

- Persisted scans: 3976; predictions: 37940; observations: 2405908.
- Matured sampled outcomes across 1/6/24/48h: 110911; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 902 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49073949251 · **Generation:** 3976 · **Legacy run:** 49073949251
**Main quote time:** 2026-12-13T06:02:07.605244+00:00 · **Legacy report time:** 2026-12-13T06:02:47.842755+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.6 | 88.95 | +0.49% | 1.58x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD | 4.0695 | 80.42 | +0.33% | 0.61x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 3 | VVV/USD | 23.67 | 78.53 | +0.50% | 0.94x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.5293 | 69.93 | +0.05% | 1.04x | STRONG 70/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD | 731.41 | 62.93 | +0.20% | 0.25x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1488.84 | 61.30 | -0.10% | 0.18x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 7 | XRP/USD | 0.79047 | 60.38 | -0.06% | 0.38x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD | 48448.8 | 60.02 | -0.13% | 0.32x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | TNSR/USD | 0.01719 | 59.45 | -1.61% | 0.68x | WEAK 30/100 | EXTREME 98/100 | Do nothing |
| 10 | TRX/USD | 0.274798 | 55.64 | +0.07% | 3.69x | STRONG 73/100 | HIGH 60/100 | Watch |
| 11 | LTC/USD | 40.24 | 53.55 | +0.22% | 0.16x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 7.2746 | 51.59 | +0.07% | 0.19x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.61 | 99.52 | +0.49% | 1.58x | 7212 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.5293 | 71.63 | +0.05% | 1.04x | 8690 | STRONG 71/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
