# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T03:38:08.342309+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52050804407
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9f1ba958a2f0c4f2b745db5086bbd57cc560ece8 (atomic ledger/results publication)
**Ledger generation:** 5535 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06176 | 61.325 | 38.794 | +1.23% | +1.51% | 2.73x | 11.4 | 2026-12-27T03:38:04.112161+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03924 | 60.219 | 52.908 | +2.35% | +1.13% | 1.17x | 2.5 | 2026-12-27T03:38:04.112161+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10694 | 59.920 | 43.420 | +0.73% | +0.30% | 2.94x | 4.7 | 2026-12-27T03:38:04.112161+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.69458 | 47.034 | 43.538 | +0.80% | +0.21% | 1.24x | 11.0 | 2026-12-27T03:38:04.112161+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CC/USD | 0.09064 | 36.140 | 34.600 | +0.40% | +0.02% | 1.14x | 5.5 | 2026-12-27T03:38:04.112161+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 52.908 | 0.03924 | +1.13% | 1.17x |
| 2 | DGAI/USD | 43.538 | 0.69458 | +0.21% | 1.24x |
| 3 | ALGO/USD | 43.420 | 0.10694 | +0.30% | 2.94x |
| 4 | STRK/USD | 38.794 | 0.06176 | +1.51% | 2.73x |
| 5 | CC/USD | 34.600 | 0.09064 | +0.02% | 1.14x |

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

- Persisted scans: 5535; predictions: 53370; observations: 3342438.
- Matured sampled outcomes across 1/6/24/48h: 161801; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52050804407 · **Generation:** 5535 · **Legacy run:** 52050804407
**Main quote time:** 2026-12-27T03:38:08.342309+00:00 · **Legacy report time:** 2026-12-27T03:38:43.136589+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06176 | 61.33 | +1.51% | 2.73x | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03924 | 60.22 | +1.13% | 1.17x | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.10694 | 59.92 | +0.30% | 2.94x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | DGAI/USD ⭐ | 0.69458 | 47.03 | +0.21% | 1.24x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 5 | CC/USD | 0.09064 | 36.14 | +0.02% | 1.14x | WEAK 43/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0392 | 62.42 | +1.13% | 1.17x | 19835 | STRONG 76/100 | HIGH 62/100 | Watch |
| 2 | STRK/USD ⭐ | 0.06167 | 49.93 | +1.51% | 2.73x | 5459 | STRONG 85/100 | HIGH 66/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.10694 | 49.61 | +0.30% | 2.94x | 4666 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 4 | DGAI/USD ⭐ | 0.69287 | 38.23 | +0.21% | 1.24x | 36657 | MODERATE 49/100 | VERY_HIGH 84/100 | Watch |

**Same-run overlap:** STRK/USD, NIGHT/USD, ALGO/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
