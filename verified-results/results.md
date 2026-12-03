# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T08:14:01.548473+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47064029441
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 9858bd4aa15ad69105d15a358582203e180329e5 (atomic ledger/results publication)
**Ledger generation:** 2834 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 8.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.08734 | 84.825 | 83.621 | +9.97% | -0.30% | 1.27x | 11.5 | 2026-12-03T08:13:58.608390+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 2 | USELESS/USD | 0.09881 | 56.621 | 38.132 | +2.00% | +0.70% | 2.51x | 29.6 | 2026-12-03T08:13:58.608390+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 3 | XAUT/USD | 3645.6 | 50.109 | 34.903 | +0.37% | +0.04% | 2.68x | 0.3 | 2026-12-03T08:13:58.608390+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4778 | 49.573 | 38.671 | +0.98% | +3.17% | 0.50x | 10.8 | 2026-12-03T08:13:58.608390+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.786 | 44.992 | 44.507 | +1.34% | +1.27% | 0.41x | 7.7 | 2026-12-03T08:13:58.608390+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 83.621 | 0.08734 | -0.30% | 1.27x |
| 2 | TRUMP/USD | 44.507 | 0.786 | +1.27% | 0.41x |
| 3 | PEARL/USD | 38.671 | 1.4778 | +3.17% | 0.50x |
| 4 | USELESS/USD | 38.132 | 0.09881 | +0.70% | 2.51x |
| 5 | XAUT/USD | 34.903 | 3645.6 | +0.04% | 2.68x |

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

- Persisted scans: 2834; predictions: 25975; observations: 1718829.
- Matured sampled outcomes across 1/6/24/48h: 72613; gap abstentions: 26300. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47064029441 · **Generation:** 2834 · **Legacy run:** 47064029441
**Main quote time:** 2026-12-03T08:14:01.548473+00:00 · **Legacy report time:** 2026-12-03T08:14:59.911823+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.08734 | 84.82 | -0.30% | 1.27x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 2 | USELESS/USD ⭐ | 0.09881 | 56.62 | +0.70% | 2.51x | STRONG 83/100 | HIGH 67/100 | Consider small entry |
| 3 | XAUT/USD | 3645.6 | 50.11 | +0.04% | 2.68x | STRONG 70/100 | HIGH 60/100 | Watch |
| 4 | PEARL/USD | 1.4778 | 49.57 | +3.17% | 0.50x | MODERATE 50/100 | EXTREME 86/100 | Do nothing |
| 5 | TRUMP/USD | 0.786 | 44.99 | +1.27% | 0.41x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.09881 | 59.49 | +0.70% | 2.51x | 5283 | STRONG 85/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
