# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T09:47:22.631444+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49257409024
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0268ee0ea28faeeafec60610a23d3f0e6ebc5d89 (atomic ledger/results publication)
**Ledger generation:** 4094 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00749 | 71.185 | 70.232 | +10.80% | +0.95% | 0.62x | 26.7 | 2026-12-14T09:47:16.444685+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04009 | 64.857 | 54.296 | +4.37% | +1.75% | 1.18x | 27.6 | 2026-12-14T09:47:16.444685+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | TIA/USD | 0.2423 | 60.768 | 51.027 | +2.97% | +0.58% | 1.68x | 4.1 | 2026-12-14T09:47:16.444685+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 4 | TAO/USD | 149.3617 | 58.169 | 40.706 | +0.73% | +0.49% | 2.56x | 5.4 | 2026-12-14T09:47:16.444685+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | UNI/USD | 4.036 | 56.147 | 50.591 | +2.03% | +0.08% | 1.51x | 4.0 | 2026-12-14T09:47:16.444685+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.5189 | 53.981 | 56.987 | +0.51% | +0.45% | 0.47x | 3.2 | 2026-12-14T09:47:16.444685+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.09559 | 52.603 | 55.948 | +2.84% | +0.65% | 0.34x | 9.4 | 2026-12-14T09:47:16.444685+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TRX/USD | 0.27745 | 44.775 | 37.127 | +0.45% | -0.19% | 1.86x | 1.7 | 2026-12-14T09:47:16.444685+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.653e-06 | 39.907 | 39.618 | +0.94% | +0.39% | 0.84x | 5.5 | 2026-12-14T09:47:16.444685+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5613 | 33.563 | 37.923 | +0.90% | +0.65% | 0.24x | 1.8 | 2026-12-14T09:47:16.444685+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 70.232 | 0.00749 | +0.95% | 0.62x |
| 2 | NEAR/USD | 56.987 | 2.5189 | +0.45% | 0.47x |
| 3 | ALGO/USD | 55.948 | 0.09559 | +0.65% | 0.34x |
| 4 | STRK/USD | 54.296 | 0.04009 | +1.75% | 1.18x |
| 5 | TIA/USD | 51.027 | 0.2423 | +0.58% | 1.68x |
| 6 | UNI/USD | 50.591 | 4.036 | +0.08% | 1.51x |
| 7 | TAO/USD | 40.706 | 149.3617 | +0.49% | 2.56x |
| 8 | PEPE/USD | 39.618 | 3.653e-06 | +0.39% | 0.84x |
| 9 | DOT/USD | 37.923 | 0.5613 | +0.65% | 0.24x |
| 10 | TRX/USD | 37.127 | 0.27745 | -0.19% | 1.86x |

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

- Persisted scans: 4094; predictions: 39309; observations: 2476944.
- Matured sampled outcomes across 1/6/24/48h: 116552; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49257409024 · **Generation:** 4094 · **Legacy run:** 49257409024
**Main quote time:** 2026-12-14T09:47:22.631444+00:00 · **Legacy report time:** 2026-12-14T09:48:18.307024+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00749 | 71.18 | +0.95% | 0.62x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04009 | 64.86 | +1.75% | 1.18x | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |
| 3 | TIA/USD ⭐ | 0.2423 | 60.77 | +0.58% | 1.68x | STRONG 85/100 | HIGH 60/100 | Consider small entry |
| 4 | TAO/USD | 149.3617 | 58.17 | +0.49% | 2.56x | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | UNI/USD ⭐ | 4.036 | 56.15 | +0.08% | 1.51x | STRONG 73/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD | 2.5189 | 53.98 | +0.45% | 0.47x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 7 | ALGO/USD | 0.09559 | 52.60 | +0.65% | 0.34x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | TRX/USD | 0.27745 | 44.77 | -0.19% | 1.86x | WEAK 42/100 | HIGH 66/100 | Watch |
| 9 | PEPE/USD | 3.653e-06 | 39.91 | +0.39% | 0.84x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 10 | DOT/USD | 0.5613 | 33.56 | +0.65% | 0.24x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04009 | 80.46 | +1.75% | 1.18x | 4251 | STRONG 80/100 | HIGH 68/100 | Watch |
| 2 | TIA/USD ⭐ | 0.2425 | 58.28 | +0.58% | 1.68x | 1886 | STRONG 74/100 | VERY_HIGH 72/100 | Watch |
| 3 | UNI/USD ⭐ | 4.036 | 57.25 | +0.08% | 1.51x | 4911 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** STRK/USD, TIA/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
