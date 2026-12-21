# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T09:57:20.402560+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50772930070
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0acc17891e3a8db5744c9fba1ee0c3e7726f97cd (atomic ledger/results publication)
**Ledger generation:** 4869 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.0858 | 72.462 | 73.725 | +7.37% | +0.01% | 0.87x | 11.7 | 2026-12-21T09:57:16.402986+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | DRIFT/USD | 0.006354 | 62.416 | 62.577 | +7.68% | +1.19% | 0.39x | 26.8 | 2026-12-21T09:57:16.402986+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | UNI/USD | 4.4333 | 42.939 | 42.024 | +0.58% | +0.04% | 1.07x | 4.5 | 2026-12-21T09:57:16.402986+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 3.8703 | 42.673 | 43.259 | +2.72% | +0.90% | 0.49x | 18.4 | 2026-12-21T09:57:16.402986+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | CC/USD | 0.07649 | 38.222 | 32.334 | +0.50% | +0.26% | 1.46x | 6.5 | 2026-12-21T09:57:16.402986+00:00 | Not calibrated | MODERATE 64/100 | HIGH 60/100 | Watch | WATCH |
| 6 | SKY/USD | 0.04562 | 37.172 | 45.580 | +2.33% | +0.11% | 0.10x | 4.4 | 2026-12-21T09:57:16.402986+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | INJ/USD | 4.97 | 32.704 | 42.806 | +1.43% | -0.38% | 0.18x | 6.0 | 2026-12-21T09:57:16.402986+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 73.725 | 0.0858 | +0.01% | 0.87x |
| 2 | DRIFT/USD | 62.577 | 0.006354 | +1.19% | 0.39x |
| 3 | SKY/USD | 45.580 | 0.04562 | +0.11% | 0.10x |
| 4 | PIEVERSE/USD | 43.259 | 3.8703 | +0.90% | 0.49x |
| 5 | INJ/USD | 42.806 | 4.97 | -0.38% | 0.18x |
| 6 | UNI/USD | 42.024 | 4.4333 | +0.04% | 1.07x |
| 7 | CC/USD | 32.334 | 0.07649 | +0.26% | 1.46x |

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

- Persisted scans: 4869; predictions: 47722; observations: 2941996.
- Matured sampled outcomes across 1/6/24/48h: 140804; gap abstentions: 47138. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50772930070 · **Generation:** 4869 · **Legacy run:** 50772930070
**Main quote time:** 2026-12-21T09:57:20.402560+00:00 · **Legacy report time:** 2026-12-21T09:57:53.367905+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.0858 | 72.46 | +0.01% | 0.87x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 2 | DRIFT/USD | 0.006354 | 62.42 | +1.19% | 0.39x | MODERATE 51/100 | EXTREME 94/100 | Do nothing |
| 3 | UNI/USD | 4.4333 | 42.94 | +0.04% | 1.07x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 4 | PIEVERSE/USD | 3.8703 | 42.67 | +0.90% | 0.49x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |
| 5 | CC/USD ⭐ | 0.07649 | 38.22 | +0.26% | 1.46x | STRONG 74/100 | HIGH 60/100 | Watch |
| 6 | SKY/USD | 0.04562 | 37.17 | +0.11% | 0.10x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 7 | INJ/USD | 4.97 | 32.70 | -0.38% | 0.18x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07649 | 40.84 | +0.26% | 1.46x | 2230 | STRONG 75/100 | HIGH 60/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
