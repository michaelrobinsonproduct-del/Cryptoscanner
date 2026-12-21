# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T19:42:46.986721+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50882728898
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 635c9874aa2bfde37c28f6074397db7a122220b8 (atomic ledger/results publication)
**Ledger generation:** 4917 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00859 | 54.325 | 64.268 | +7.11% | -0.58% | 0.29x | 23.3 | 2026-12-21T19:42:44.025870+00:00 | Not calibrated | WEAK 22/100 | EXTREME 100/100 | Do nothing | WATCH |
| 2 | SKY/USD | 0.04633 | 53.046 | 56.963 | +3.93% | +0.68% | 0.27x | 6.5 | 2026-12-21T19:42:44.025870+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 3 | DCR/USD | 7.471 | 47.758 | 32.824 | +0.38% | -0.01% | 8.87x | 2.7 | 2026-12-21T19:42:44.025870+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | AUD/USD | 0.64868 | 33.163 | 42.199 | +0.36% | +0.02% | 0.08x | 1.2 | 2026-12-21T19:42:44.025870+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CC/USD | 0.07684 | 30.895 | 36.573 | +0.96% | -0.38% | 0.62x | 5.2 | 2026-12-21T19:42:44.025870+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.092627 | 28.611 | 34.664 | +0.97% | -0.22% | 0.50x | 6.0 | 2026-12-21T19:42:44.025870+00:00 | Not calibrated | WEAK 19/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 64.268 | 0.00859 | -0.58% | 0.29x |
| 2 | SKY/USD | 56.963 | 0.04633 | +0.68% | 0.27x |
| 3 | AUD/USD | 42.199 | 0.64868 | +0.02% | 0.08x |
| 4 | CC/USD | 36.573 | 0.07684 | -0.38% | 0.62x |
| 5 | CAP/USD | 34.664 | 0.092627 | -0.22% | 0.50x |
| 6 | DCR/USD | 32.824 | 7.471 | -0.01% | 8.87x |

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

- Persisted scans: 4917; predictions: 48021; observations: 2970988.
- Matured sampled outcomes across 1/6/24/48h: 141358; gap abstentions: 48051. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50882728898 · **Generation:** 4917 · **Legacy run:** 50882728898
**Main quote time:** 2026-12-21T19:42:46.986721+00:00 · **Legacy report time:** 2026-12-21T19:43:31.247679+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00859 | 54.33 | -0.58% | 0.29x | WEAK 22/100 | EXTREME 100/100 | Do nothing |
| 2 | SKY/USD | 0.04633 | 53.05 | +0.68% | 0.27x | MODERATE 57/100 | VERY_HIGH 75/100 | Watch |
| 3 | DCR/USD | 7.471 | 47.76 | -0.01% | 8.87x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 4 | AUD/USD | 0.64868 | 33.16 | +0.02% | 0.08x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 5 | CC/USD | 0.07684 | 30.89 | -0.38% | 0.62x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 6 | CAP/USD | 0.092627 | 28.61 | -0.22% | 0.50x | WEAK 19/100 | EXTREME 88/100 | Do nothing |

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
