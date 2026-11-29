# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T09:28:25.484677+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46247258526
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** a546d65c367cc713a0782d9069842d80bd5912ef (atomic ledger/results publication)
**Ledger generation:** 2282 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 6.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05603 | 86.644 | 95.329 | +6.40% | -1.22% | 0.74x | 8.9 | 2026-11-29T09:28:23.359961+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 2 | LINK/USD | 9.15396 | 49.232 | 51.371 | +1.26% | +0.21% | 0.68x | 2.8 | 2026-11-29T09:28:23.359961+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | MON/USD | 0.00952 | 29.817 | 32.309 | +0.95% | +0.53% | 0.49x | 10.5 | 2026-11-29T09:28:23.359961+00:00 | Not calibrated | WEAK 40/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | SENT/USD | 0.025282 | 25.371 | 29.188 | +0.28% | -1.23% | 1.23x | 7.9 | 2026-11-29T09:28:23.359961+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 84/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 95.329 | 0.05603 | -1.22% | 0.74x |
| 2 | LINK/USD | 51.371 | 9.15396 | +0.21% | 0.68x |
| 3 | MON/USD | 32.309 | 0.00952 | +0.53% | 0.49x |
| 4 | SENT/USD | 29.188 | 0.025282 | -1.23% | 1.23x |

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

- Persisted scans: 2282; predictions: 19975; observations: 1382152.
- Matured sampled outcomes across 1/6/24/48h: 50212; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46247258526 · **Generation:** 2282 · **Legacy run:** 46247258526
**Main quote time:** 2026-11-29T09:28:25.484677+00:00 · **Legacy report time:** 2026-11-29T09:29:13.971675+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05603 | 86.64 | -1.22% | 0.74x | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing |
| 2 | LINK/USD | 9.15396 | 49.23 | +0.21% | 0.68x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 3 | MON/USD | 0.00952 | 29.82 | +0.53% | 0.49x | WEAK 40/100 | EXTREME 88/100 | Do nothing |
| 4 | SENT/USD | 0.025282 | 25.37 | -1.23% | 1.23x | WEAK 23/100 | VERY_HIGH 84/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD | 0.49141 | 28.33 | +0.13% | 1.25x | 2031 | WEAK 39/100 | HIGH 60/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
