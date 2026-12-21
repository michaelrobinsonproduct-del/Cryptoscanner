# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T21:47:59.484581+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50906405280
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b6efe4aeeb6760841e528c80026387513aa479d8 (atomic ledger/results publication)
**Ledger generation:** 4929 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00862 | 65.944 | 70.140 | +7.48% | +0.00% | 0.58x | 11.6 | 2026-12-21T21:47:54.349599+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | DRIFT/USD | 0.006038 | 49.710 | 36.635 | +2.32% | +0.15% | 2.23x | 21.5 | 2026-12-21T21:47:54.349599+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | AUD/USD | 0.64891 | 41.501 | 43.881 | +0.39% | -0.01% | 0.77x | 0.5 | 2026-12-21T21:47:54.349599+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | CAP/USD | 0.092967 | 40.753 | 40.251 | +1.34% | -0.00% | 1.05x | 0.1 | 2026-12-21T21:47:54.349599+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.0779 | 40.430 | 47.338 | +2.35% | +0.14% | 0.24x | 5.1 | 2026-12-21T21:47:54.349599+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | FIL/USD | 0.4471 | 28.652 | 30.301 | +0.40% | -0.04% | 0.86x | 6.7 | 2026-12-21T21:47:54.349599+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.140 | 0.00862 | +0.00% | 0.58x |
| 2 | CC/USD | 47.338 | 0.0779 | +0.14% | 0.24x |
| 3 | AUD/USD | 43.881 | 0.64891 | -0.01% | 0.77x |
| 4 | CAP/USD | 40.251 | 0.092967 | -0.00% | 1.05x |
| 5 | DRIFT/USD | 36.635 | 0.006038 | +0.15% | 2.23x |
| 6 | FIL/USD | 30.301 | 0.4471 | -0.04% | 0.86x |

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

- Persisted scans: 4929; predictions: 48078; observations: 2978233.
- Matured sampled outcomes across 1/6/24/48h: 141493; gap abstentions: 48263. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50906405280 · **Generation:** 4929 · **Legacy run:** 50906405280
**Main quote time:** 2026-12-21T21:47:59.484581+00:00 · **Legacy report time:** 2026-12-21T21:48:47.272101+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00862 | 65.94 | +0.00% | 0.58x | MODERATE 48/100 | EXTREME 88/100 | Do nothing |
| 2 | DRIFT/USD ⭐ | 0.006038 | 49.71 | +0.15% | 2.23x | STRONG 70/100 | VERY_HIGH 79/100 | Watch |
| 3 | AUD/USD | 0.64891 | 41.50 | -0.01% | 0.77x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 4 | CAP/USD | 0.092967 | 40.75 | -0.00% | 1.05x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | CC/USD | 0.0779 | 40.43 | +0.14% | 0.24x | WEAK 40/100 | VERY_HIGH 75/100 | Watch |
| 6 | FIL/USD | 0.4471 | 28.65 | -0.04% | 0.86x | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.006038 | 55.93 | +0.15% | 2.23x | 3637 | STRONG 78/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** DRIFT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
