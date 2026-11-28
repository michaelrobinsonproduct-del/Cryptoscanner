# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T21:32:29.087798+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46191844926
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 236fd93323ef1d5d5bc1b42157cf009912b2b079 (atomic ledger/results publication)
**Ledger generation:** 2209 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 418.95 | 75.101 | 74.717 | +2.87% | +0.15% | 0.96x | 0.7 | 2026-11-28T21:32:25.909435+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05171 | 68.965 | 69.341 | +2.93% | -0.67% | 1.30x | 7.7 | 2026-11-28T21:32:25.909435+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CC/USD | 0.07485 | 55.077 | 38.818 | +0.94% | +0.71% | 2.27x | 5.4 | 2026-11-28T21:32:25.909435+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 4 | SENT/USD | 0.024711 | 53.049 | 57.957 | +4.20% | +0.54% | 0.24x | 5.7 | 2026-11-28T21:32:25.909435+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | VVV/USD | 26.213 | 49.886 | 50.390 | +1.80% | -0.15% | 1.03x | 5.3 | 2026-11-28T21:32:25.909435+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 6 | BCH/USD | 209.15 | 35.573 | 39.823 | +1.04% | +0.11% | 0.52x | 5.7 | 2026-11-28T21:32:25.909435+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 74.717 | 418.95 | +0.15% | 0.96x |
| 2 | NIGHT/USD | 69.341 | 0.05171 | -0.67% | 1.30x |
| 3 | SENT/USD | 57.957 | 0.024711 | +0.54% | 0.24x |
| 4 | VVV/USD | 50.390 | 26.213 | -0.15% | 1.03x |
| 5 | BCH/USD | 39.823 | 209.15 | +0.11% | 0.52x |
| 6 | CC/USD | 38.818 | 0.07485 | +0.71% | 2.27x |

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

- Persisted scans: 2209; predictions: 19494; observations: 1337740.
- Matured sampled outcomes across 1/6/24/48h: 47772; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46191844926 · **Generation:** 2209 · **Legacy run:** 46191844926
**Main quote time:** 2026-11-28T21:32:29.087798+00:00 · **Legacy report time:** 2026-11-28T21:33:05.462209+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 418.95 | 75.10 | +0.15% | 0.96x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD | 0.05171 | 68.97 | -0.67% | 1.30x | WEAK 44/100 | HIGH 61/100 | Watch |
| 3 | CC/USD ⭐ | 0.07485 | 55.08 | +0.71% | 2.27x | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 4 | SENT/USD | 0.024711 | 53.05 | +0.54% | 0.24x | MODERATE 57/100 | VERY_HIGH 82/100 | Watch |
| 5 | VVV/USD | 26.213 | 49.89 | -0.15% | 1.03x | WEAK 35/100 | HIGH 68/100 | Watch |
| 6 | BCH/USD | 209.15 | 35.57 | +0.11% | 0.52x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.00114373 | 80.97 | +3.13% | 1.10x | 5901 | MODERATE 65/100 | EXTREME 89/100 | Do nothing |
| 2 | CC/USD ⭐ | 0.07459 | 43.53 | +0.71% | 2.27x | 5312 | STRONG 87/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
