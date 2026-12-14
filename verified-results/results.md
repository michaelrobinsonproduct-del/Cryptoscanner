# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T19:27:06.797277+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49372160069
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e26646352ab9d5baf79dd9b8d84080d8f20b7ce3 (atomic ledger/results publication)
**Ledger generation:** 4149 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 150.325 | 74.413 | 60.785 | +1.38% | +0.62% | 2.05x | 7.8 | 2026-12-14T19:26:59.273482+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.04241 | 73.729 | 72.394 | +10.41% | +1.23% | 0.52x | 28.3 | 2026-12-14T19:26:59.273482+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | LTC/USD | 40.73 | 70.017 | 63.761 | +1.77% | +0.54% | 1.35x | 4.9 | 2026-12-14T19:26:59.273482+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 62.33 | 67.123 | 64.222 | +1.43% | +0.58% | 1.00x | 1.6 | 2026-12-14T19:26:59.273482+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.7624 | 57.331 | 56.687 | +4.05% | -0.59% | 1.36x | 10.5 | 2026-12-14T19:26:59.273482+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | CRO/USD | 0.03659 | 54.596 | 63.194 | +10.98% | -0.51% | 0.40x | 30.0 | 2026-12-14T19:26:59.273482+00:00 | Not calibrated | WEAK 22/100 | EXTREME 93/100 | Do nothing | WATCH |
| 7 | ZRO/USD | 0.647 | 41.234 | 36.889 | +1.89% | +1.41% | 0.73x | 15.5 | 2026-12-14T19:26:59.273482+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.278036 | 38.113 | 42.192 | +0.66% | +0.08% | 0.55x | 0.1 | 2026-12-14T19:26:59.273482+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.09345 | 34.574 | 40.602 | +0.54% | +0.49% | 0.15x | 9.6 | 2026-12-14T19:26:59.273482+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 72.394 | 0.04241 | +1.23% | 0.52x |
| 2 | HYPE/USD | 64.222 | 62.33 | +0.58% | 1.00x |
| 3 | LTC/USD | 63.761 | 40.73 | +0.54% | 1.35x |
| 4 | CRO/USD | 63.194 | 0.03659 | -0.51% | 0.40x |
| 5 | TAO/USD | 60.785 | 150.325 | +0.62% | 2.05x |
| 6 | TRUMP/USD | 56.687 | 0.7624 | -0.59% | 1.36x |
| 7 | TRX/USD | 42.192 | 0.278036 | +0.08% | 0.55x |
| 8 | ALGO/USD | 40.602 | 0.09345 | +0.49% | 0.15x |
| 9 | ZRO/USD | 36.889 | 0.647 | +1.41% | 0.73x |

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

- Persisted scans: 4149; predictions: 39950; observations: 2510047.
- Matured sampled outcomes across 1/6/24/48h: 118709; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49372160069 · **Generation:** 4149 · **Legacy run:** 49372160069
**Main quote time:** 2026-12-14T19:27:06.797277+00:00 · **Legacy report time:** 2026-12-14T19:27:26.586004+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 150.325 | 74.41 | +0.62% | 2.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD | 0.04241 | 73.73 | +1.23% | 0.52x | MODERATE 57/100 | VERY_HIGH 82/100 | Watch |
| 3 | LTC/USD ⭐ | 40.73 | 70.02 | +0.54% | 1.35x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 62.33 | 67.12 | +0.58% | 1.00x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 5 | TRUMP/USD | 0.7624 | 57.33 | -0.59% | 1.36x | WEAK 44/100 | VERY_HIGH 72/100 | Watch |
| 6 | CRO/USD | 0.03659 | 54.60 | -0.51% | 0.40x | WEAK 22/100 | EXTREME 93/100 | Do nothing |
| 7 | ZRO/USD | 0.647 | 41.23 | +1.41% | 0.73x | MODERATE 46/100 | EXTREME 88/100 | Do nothing |
| 8 | TRX/USD | 0.278036 | 38.11 | +0.08% | 0.55x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 9 | ALGO/USD | 0.09345 | 34.57 | +0.49% | 0.15x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 40.75 | 66.39 | +0.54% | 1.35x | 13778 | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD ⭐ | 150.2353 | 59.64 | +0.62% | 2.05x | 10156 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
