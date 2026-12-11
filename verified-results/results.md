# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T07:44:41.789273+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48738133214
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e288e4f16d8b018fb911d6d6f2ce6bcb1e607fa5 (atomic ledger/results publication)
**Ledger generation:** 3772 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10142 | 95.147 | 86.291 | +5.03% | -1.23% | 7.65x | 7.9 | 2026-12-11T07:44:34.321546+00:00 | Not calibrated | STRONG 78/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | RIVER/USD | 0.7041 | 81.088 | 61.141 | +9.01% | +0.99% | 2.86x | 29.8 | 2026-12-11T07:44:34.321546+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | XLM/USD | 0.121816 | 72.832 | 77.754 | +3.86% | -0.18% | 0.60x | 5.8 | 2026-12-11T07:44:34.321546+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | LTC/USD | 36.25 | 67.421 | 56.514 | +0.61% | -0.82% | 3.08x | 5.5 | 2026-12-11T07:44:34.321546+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | GBP/USD | 1.29421 | 57.147 | 57.017 | +0.29% | +0.10% | 0.96x | 0.1 | 2026-12-11T07:44:34.321546+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 6 | PAXG/USD | 3665.74 | 56.405 | 40.708 | +0.47% | +0.30% | 2.42x | 0.7 | 2026-12-11T07:44:34.321546+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XMR/USD | 347.69 | 52.978 | 54.903 | +1.23% | +0.29% | 0.66x | 11.5 | 2026-12-11T07:44:34.321546+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | AUD/USD | 0.65155 | 48.275 | 39.181 | +0.39% | +0.18% | 1.82x | 2.0 | 2026-12-11T07:44:34.321546+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CAP/USD | 0.103056 | 47.950 | 55.203 | +2.74% | -0.67% | 0.61x | 6.1 | 2026-12-11T07:44:34.321546+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.269247 | 47.012 | 42.033 | +0.36% | -0.01% | 1.50x | 1.2 | 2026-12-11T07:44:34.321546+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PIEVERSE/USD | 4.5261 | 43.946 | 42.822 | +3.30% | +0.05% | 1.09x | 27.1 | 2026-12-11T07:44:34.321546+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | SENT/USD | 0.02375 | 41.254 | 42.516 | +2.33% | -0.05% | 0.90x | 9.3 | 2026-12-11T07:44:34.321546+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 86.291 | 0.10142 | -1.23% | 7.65x |
| 2 | XLM/USD | 77.754 | 0.121816 | -0.18% | 0.60x |
| 3 | RIVER/USD | 61.141 | 0.7041 | +0.99% | 2.86x |
| 4 | GBP/USD | 57.017 | 1.29421 | +0.10% | 0.96x |
| 5 | LTC/USD | 56.514 | 36.25 | -0.82% | 3.08x |
| 6 | CAP/USD | 55.203 | 0.103056 | -0.67% | 0.61x |
| 7 | XMR/USD | 54.903 | 347.69 | +0.29% | 0.66x |
| 8 | PIEVERSE/USD | 42.822 | 4.5261 | +0.05% | 1.09x |
| 9 | SENT/USD | 42.516 | 0.02375 | -0.05% | 0.90x |
| 10 | TRX/USD | 42.033 | 0.269247 | -0.01% | 1.50x |
| 11 | PAXG/USD | 40.708 | 3665.74 | +0.30% | 2.42x |
| 12 | AUD/USD | 39.181 | 0.65155 | +0.18% | 1.82x |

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

- Persisted scans: 3772; predictions: 35515; observations: 2283448.
- Matured sampled outcomes across 1/6/24/48h: 101128; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 688 (sampled only; not a success-rate estimate).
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

**Writer:** 48738133214 · **Generation:** 3772 · **Legacy run:** 48738133214
**Main quote time:** 2026-12-11T07:44:41.789273+00:00 · **Legacy report time:** 2026-12-11T07:45:16.702860+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10142 | 95.15 | -1.23% | 7.65x | STRONG 88/100 | HIGH 65/100 | Do nothing |
| 2 | RIVER/USD | 0.7041 | 81.09 | +0.99% | 2.86x | STRONG 86/100 | VERY_HIGH 79/100 | Watch |
| 3 | XLM/USD | 0.121816 | 72.83 | -0.18% | 0.60x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 4 | LTC/USD | 36.25 | 67.42 | -0.82% | 3.08x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | GBP/USD ⭐ | 1.29421 | 57.15 | +0.10% | 0.96x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 6 | PAXG/USD ⭐ | 3665.74 | 56.41 | +0.30% | 2.42x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 7 | XMR/USD | 347.69 | 52.98 | +0.29% | 0.66x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 8 | AUD/USD ⭐ | 0.65155 | 48.27 | +0.18% | 1.82x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 9 | CAP/USD | 0.103056 | 47.95 | -0.67% | 0.61x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.269247 | 47.01 | -0.01% | 1.50x | WEAK 44/100 | HIGH 61/100 | Watch |
| 11 | PIEVERSE/USD | 4.5261 | 43.95 | +0.05% | 1.09x | WEAK 37/100 | VERY_HIGH 79/100 | Watch |
| 12 | SENT/USD | 0.02375 | 41.25 | -0.05% | 0.90x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10142 | 93.77 | +0.26% | 5.89x | 15709 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | GBP/USD ⭐ | 1.29409 | 56.36 | +0.13% | 1.26x | 25733 | MODERATE 63/100 | HIGH 55/100 | Watch |
| 3 | PAXG/USD ⭐ | 3665.74 | 49.01 | +0.16% | 4.83x | 2187 | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | AUD/USD ⭐ | 0.65144 | 44.64 | +0.16% | 1.32x | 3240 | MODERATE 67/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, GBP/USD, PAXG/USD, AUD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
