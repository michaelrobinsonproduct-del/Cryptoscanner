# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T10:30:37.729637+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47509224787
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 993584e796e2b9ff984ae6636e4da87d1df6d850 (atomic ledger/results publication)
**Ledger generation:** 3115 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.84471 | 73.047 | 72.753 | +5.13% | -0.02% | 1.04x | 14.9 | 2026-12-05T10:30:29.014273+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | XLM/USD | 0.105665 | 64.050 | 60.298 | +1.85% | -1.13% | 1.94x | 15.4 | 2026-12-05T10:30:29.014273+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 3 | XRP/USD | 0.74675 | 58.268 | 50.221 | +1.55% | -1.39% | 2.73x | 31.3 | 2026-12-05T10:30:29.014273+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 4 | UNI/USD | 3.7612 | 56.362 | 47.686 | +1.14% | -1.26% | 3.93x | 30.6 | 2026-12-05T10:30:29.014273+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | TON/USD | 0.711 | 56.021 | 49.974 | +3.49% | -1.79% | 3.32x | 28.2 | 2026-12-05T10:30:29.014273+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 6 | VVV/USD | 22.063 | 52.553 | 59.869 | +2.05% | -2.02% | 1.28x | 19.0 | 2026-12-05T10:30:29.014273+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 7 | FIL/USD | 0.4009 | 49.449 | 42.986 | +0.98% | -1.71% | 2.82x | 15.0 | 2026-12-05T10:30:29.014273+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 8 | PUMP/USD | 0.002215 | 48.623 | 43.522 | +0.59% | -1.98% | 3.08x | 27.1 | 2026-12-05T10:30:29.014273+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 9 | TAO/USD | 143.9298 | 41.959 | 44.818 | +0.45% | -1.78% | 1.60x | 26.7 | 2026-12-05T10:30:29.014273+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 10 | MON/USD | 0.00774 | 41.527 | 34.151 | +1.18% | -1.52% | 3.75x | 25.9 | 2026-12-05T10:30:29.014273+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 11 | SENT/USD | 0.021623 | 32.546 | 46.279 | +2.98% | -1.53% | 0.39x | 11.1 | 2026-12-05T10:30:29.014273+00:00 | Not calibrated | WEAK 16/100 | EXTREME 98/100 | Do nothing | WATCH |
| 12 | BNB/USD | 433.56 | 32.497 | 44.176 | +0.90% | -1.63% | 0.65x | 34.2 | 2026-12-05T10:30:29.014273+00:00 | Not calibrated | WEAK 11/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 72.753 | 0.84471 | -0.02% | 1.04x |
| 2 | XLM/USD | 60.298 | 0.105665 | -1.13% | 1.94x |
| 3 | VVV/USD | 59.869 | 22.063 | -2.02% | 1.28x |
| 4 | XRP/USD | 50.221 | 0.74675 | -1.39% | 2.73x |
| 5 | TON/USD | 49.974 | 0.711 | -1.79% | 3.32x |
| 6 | UNI/USD | 47.686 | 3.7612 | -1.26% | 3.93x |
| 7 | SENT/USD | 46.279 | 0.021623 | -1.53% | 0.39x |
| 8 | TAO/USD | 44.818 | 143.9298 | -1.78% | 1.60x |
| 9 | BNB/USD | 44.176 | 433.56 | -1.63% | 0.65x |
| 10 | PUMP/USD | 43.522 | 0.002215 | -1.98% | 3.08x |
| 11 | FIL/USD | 42.986 | 0.4009 | -1.71% | 2.82x |
| 12 | MON/USD | 34.151 | 0.00774 | -1.52% | 3.75x |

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

- Persisted scans: 3115; predictions: 28379; observations: 1889151.
- Matured sampled outcomes across 1/6/24/48h: 78324; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47509224787 · **Generation:** 3115 · **Legacy run:** 47509224787
**Main quote time:** 2026-12-05T10:30:37.729637+00:00 · **Legacy report time:** 2026-12-05T10:31:10.791637+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.84471 | 73.05 | -0.02% | 1.04x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 2 | XLM/USD | 0.105665 | 64.05 | -1.13% | 1.94x | MODERATE 47/100 | VERY_HIGH 71/100 | Watch |
| 3 | XRP/USD | 0.74675 | 58.27 | -1.39% | 2.73x | MODERATE 49/100 | VERY_HIGH 77/100 | Do nothing |
| 4 | UNI/USD | 3.7612 | 56.36 | -1.26% | 3.93x | MODERATE 48/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | TON/USD | 0.711 | 56.02 | -1.79% | 3.32x | MODERATE 48/100 | VERY_HIGH 77/100 | Do nothing |
| 6 | VVV/USD | 22.063 | 52.55 | -2.02% | 1.28x | WEAK 31/100 | VERY_HIGH 71/100 | Do nothing |
| 7 | FIL/USD | 0.4009 | 49.45 | -1.71% | 2.82x | MODERATE 50/100 | VERY_HIGH 71/100 | Do nothing |
| 8 | PUMP/USD | 0.002215 | 48.62 | -1.98% | 3.08x | WEAK 44/100 | VERY_HIGH 77/100 | Do nothing |
| 9 | TAO/USD | 143.9298 | 41.96 | -1.78% | 1.60x | WEAK 31/100 | VERY_HIGH 77/100 | Do nothing |
| 10 | MON/USD | 0.00774 | 41.53 | -1.52% | 3.75x | WEAK 41/100 | VERY_HIGH 77/100 | Do nothing |
| 11 | SENT/USD | 0.021623 | 32.55 | -1.53% | 0.39x | WEAK 16/100 | EXTREME 98/100 | Do nothing |
| 12 | BNB/USD | 433.56 | 32.50 | -1.63% | 0.65x | WEAK 11/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
