# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T10:01:48.282809+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50775178975
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a656274d5809136fdfce0887dd6e806f9aa9d035 (atomic ledger/results publication)
**Ledger generation:** 4870 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.08477 | 68.399 | 67.051 | +6.08% | +0.34% | 0.96x | 20.0 | 2026-12-21T10:01:44.210082+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | DRIFT/USD | 0.0063 | 48.656 | 63.314 | +6.76% | -1.42% | 0.25x | 25.4 | 2026-12-21T10:01:44.210082+00:00 | Not calibrated | WEAK 19/100 | EXTREME 100/100 | Do nothing | WATCH |
| 3 | CC/USD | 0.07656 | 48.529 | 34.965 | +0.59% | +0.22% | 2.24x | 2.6 | 2026-12-21T10:01:44.210082+00:00 | Not calibrated | STRONG 79/100 | HIGH 60/100 | Watch | WATCH |
| 4 | SKY/USD | 0.0457 | 42.977 | 45.745 | +2.51% | +0.00% | 0.72x | 6.6 | 2026-12-21T10:01:44.210082+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | UNI/USD | 4.4408 | 42.505 | 41.102 | +0.75% | -0.07% | 1.17x | 8.8 | 2026-12-21T10:01:44.210082+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | PIEVERSE/USD | 3.8754 | 41.792 | 39.409 | +2.86% | +0.39% | 1.04x | 28.1 | 2026-12-21T10:01:44.210082+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | AUD/USD | 0.64811 | 30.208 | 38.092 | +0.27% | +0.01% | 0.21x | 1.5 | 2026-12-21T10:01:44.210082+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | INJ/USD | 4.95 | 30.166 | 39.947 | +1.02% | -0.70% | 0.37x | 6.1 | 2026-12-21T10:01:44.210082+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 67.051 | 0.08477 | +0.34% | 0.96x |
| 2 | DRIFT/USD | 63.314 | 0.0063 | -1.42% | 0.25x |
| 3 | SKY/USD | 45.745 | 0.0457 | +0.00% | 0.72x |
| 4 | UNI/USD | 41.102 | 4.4408 | -0.07% | 1.17x |
| 5 | INJ/USD | 39.947 | 4.95 | -0.70% | 0.37x |
| 6 | PIEVERSE/USD | 39.409 | 3.8754 | +0.39% | 1.04x |
| 7 | AUD/USD | 38.092 | 0.64811 | +0.01% | 0.21x |
| 8 | CC/USD | 34.965 | 0.07656 | +0.22% | 2.24x |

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

- Persisted scans: 4870; predictions: 47730; observations: 2942600.
- Matured sampled outcomes across 1/6/24/48h: 140810; gap abstentions: 47138. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50775178975 · **Generation:** 4870 · **Legacy run:** 50775178975
**Main quote time:** 2026-12-21T10:01:48.282809+00:00 · **Legacy report time:** 2026-12-21T10:02:31.258919+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.08477 | 68.40 | +0.34% | 0.96x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 2 | DRIFT/USD | 0.0063 | 48.66 | -1.42% | 0.25x | WEAK 19/100 | EXTREME 100/100 | Do nothing |
| 3 | CC/USD ⭐ | 0.07656 | 48.53 | +0.22% | 2.24x | STRONG 89/100 | HIGH 60/100 | Consider small entry |
| 4 | SKY/USD | 0.0457 | 42.98 | +0.00% | 0.72x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 5 | UNI/USD | 4.4408 | 42.50 | -0.07% | 1.17x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 6 | PIEVERSE/USD ⭐ | 3.8754 | 41.79 | +0.39% | 1.04x | MODERATE 56/100 | VERY_HIGH 79/100 | Watch |
| 7 | AUD/USD | 0.64811 | 30.21 | +0.01% | 0.21x | WEAK 35/100 | VERY_HIGH 70/100 | Watch |
| 8 | INJ/USD | 4.95 | 30.17 | -0.70% | 0.37x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 3.8806 | 61.38 | +0.39% | 1.04x | 2976 | STRONG 71/100 | VERY_HIGH 73/100 | Watch |
| 2 | CC/USD ⭐ | 0.07658 | 40.28 | +0.22% | 2.24x | 2254 | STRONG 85/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CC/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
