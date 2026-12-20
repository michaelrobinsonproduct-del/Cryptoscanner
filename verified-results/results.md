# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T06:31:23.588230+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50590923926
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 60f3c1c42fa886bbaadc318bbd4475ee61b3a080 (atomic ledger/results publication)
**Ledger generation:** 4756 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04957 | 88.816 | 71.751 | +11.44% | +0.41% | 6.52x | 28.3 | 2026-12-20T06:31:17.591636+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | PONS/USD | 0.1601 | 66.897 | 53.764 | +4.10% | -0.37% | 2.79x | 12.5 | 2026-12-20T06:31:17.591636+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | VVV/USD | 29.647 | 64.645 | 69.040 | +3.75% | +0.12% | 0.50x | 10.5 | 2026-12-20T06:31:17.591636+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10595 | 61.719 | 44.771 | +1.41% | +0.39% | 2.68x | 8.5 | 2026-12-20T06:31:17.591636+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 5 | QNT/USD | 125.32 | 36.347 | 38.657 | +0.65% | +0.46% | 0.54x | 6.4 | 2026-12-20T06:31:17.591636+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 71.751 | 0.04957 | +0.41% | 6.52x |
| 2 | VVV/USD | 69.040 | 29.647 | +0.12% | 0.50x |
| 3 | PONS/USD | 53.764 | 0.1601 | -0.37% | 2.79x |
| 4 | ALGO/USD | 44.771 | 0.10595 | +0.39% | 2.68x |
| 5 | QNT/USD | 38.657 | 125.32 | +0.46% | 0.54x |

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

- Persisted scans: 4756; predictions: 46775; observations: 2873823.
- Matured sampled outcomes across 1/6/24/48h: 138185; gap abstentions: 45419. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50590923926 · **Generation:** 4756 · **Legacy run:** 50590923926
**Main quote time:** 2026-12-20T06:31:23.588230+00:00 · **Legacy report time:** 2026-12-20T06:31:52.628554+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04957 | 88.82 | +0.41% | 6.52x | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 2 | PONS/USD | 0.1601 | 66.90 | -0.37% | 2.79x | MODERATE 58/100 | VERY_HIGH 79/100 | Watch |
| 3 | VVV/USD | 29.647 | 64.65 | +0.12% | 0.50x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.10595 | 61.72 | +0.39% | 2.68x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 5 | QNT/USD | 125.32 | 36.35 | +0.46% | 0.54x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04959 | 85.78 | +0.41% | 6.52x | 4501 | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10585 | 56.69 | +0.39% | 2.68x | 5326 | STRONG 93/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** STRK/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
