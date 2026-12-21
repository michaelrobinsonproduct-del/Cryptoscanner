# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T19:15:40.985556+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50877197304
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7d520b0098750cc556f7dd675ee17e95ebc64f4f (atomic ledger/results publication)
**Ledger generation:** 4914 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00876 | 73.892 | 64.488 | +9.23% | +1.62% | 1.13x | 22.8 | 2026-12-21T19:15:36.505095+00:00 | Not calibrated | MODERATE 62/100 | EXTREME 86/100 | Do nothing | WATCH |
| 2 | SKY/USD | 0.04615 | 50.913 | 54.099 | +3.52% | +0.37% | 0.50x | 6.5 | 2026-12-21T19:15:36.505095+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 3 | CC/USD | 0.07722 | 41.955 | 40.047 | +1.46% | +0.48% | 0.95x | 5.2 | 2026-12-21T19:15:36.505095+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |
| 4 | AUD/USD | 0.64887 | 32.889 | 41.794 | +0.39% | +0.04% | 0.09x | 2.5 | 2026-12-21T19:15:36.505095+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CAP/USD | 0.092671 | 24.323 | 29.703 | +1.01% | -0.17% | 0.55x | 16.6 | 2026-12-21T19:15:36.505095+00:00 | Not calibrated | WEAK 12/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 64.488 | 0.00876 | +1.62% | 1.13x |
| 2 | SKY/USD | 54.099 | 0.04615 | +0.37% | 0.50x |
| 3 | AUD/USD | 41.794 | 0.64887 | +0.04% | 0.09x |
| 4 | CC/USD | 40.047 | 0.07722 | +0.48% | 0.95x |
| 5 | CAP/USD | 29.703 | 0.092671 | -0.17% | 0.55x |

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

- Persisted scans: 4914; predictions: 48003; observations: 2969176.
- Matured sampled outcomes across 1/6/24/48h: 141327; gap abstentions: 48006. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50877197304 · **Generation:** 4914 · **Legacy run:** 50877197304
**Main quote time:** 2026-12-21T19:15:40.985556+00:00 · **Legacy report time:** 2026-12-21T19:16:29.173560+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00876 | 73.89 | +1.62% | 1.13x | STRONG 72/100 | EXTREME 86/100 | Do nothing |
| 2 | SKY/USD | 0.04615 | 50.91 | +0.37% | 0.50x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |
| 3 | CC/USD | 0.07722 | 41.96 | +0.48% | 0.95x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 4 | AUD/USD | 0.64887 | 32.89 | +0.04% | 0.09x | WEAK 36/100 | VERY_HIGH 70/100 | Watch |
| 5 | CAP/USD | 0.092671 | 24.32 | -0.17% | 0.55x | WEAK 12/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00875 | 75.92 | +1.62% | 1.13x | 3062 | STRONG 73/100 | EXTREME 86/100 | Do nothing |
| 2 | DCR/USD | 7.454 | 33.36 | +0.22% | 5.07x | 3241 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
