# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T05:34:28.329493+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48236407744
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7d990c1b99e5874cde53f4c722aed874a4a3163a (atomic ledger/results publication)
**Ledger generation:** 3503 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.07453 | 101.137 | 75.325 | +5.94% | +2.16% | 3.90x | 20.2 | 2026-12-09T05:34:21.772015+00:00 | Not calibrated | STRONG 95/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 47587.9 | 68.778 | 59.343 | +0.62% | +0.11% | 1.89x | 0.0 | 2026-12-09T05:34:21.772015+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 3 | APE/USD | 0.04352 | 66.774 | 61.928 | +8.07% | +0.37% | 1.30x | 32.2 | 2026-12-09T05:34:21.772015+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | XLM/USD | 0.122196 | 63.298 | 50.303 | +0.76% | +0.30% | 2.15x | 1.9 | 2026-12-09T05:34:21.772015+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XAUT/USD | 3751.1 | 49.565 | 35.471 | +0.54% | -0.18% | 3.98x | 0.3 | 2026-12-09T05:34:21.772015+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.368 | 42.148 | 30.885 | +0.65% | -0.75% | 4.27x | 11.0 | 2026-12-09T05:34:21.772015+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | PAXG/USD | 3748.13 | 36.120 | 39.977 | +0.51% | -0.14% | 0.69x | 1.3 | 2026-12-09T05:34:21.772015+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 75.325 | 0.07453 | +2.16% | 3.90x |
| 2 | APE/USD | 61.928 | 0.04352 | +0.37% | 1.30x |
| 3 | XBT/USD | 59.343 | 47587.9 | +0.11% | 1.89x |
| 4 | XLM/USD | 50.303 | 0.122196 | +0.30% | 2.15x |
| 5 | PAXG/USD | 39.977 | 3748.13 | -0.14% | 0.69x |
| 6 | XAUT/USD | 35.471 | 3751.1 | -0.18% | 3.98x |
| 7 | PEARL/USD | 30.885 | 1.368 | -0.75% | 4.27x |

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

- Persisted scans: 3503; predictions: 32820; observations: 2123475.
- Matured sampled outcomes across 1/6/24/48h: 92803; gap abstentions: 35497. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48236407744 · **Generation:** 3503 · **Legacy run:** 48236407744
**Main quote time:** 2026-12-09T05:34:28.329493+00:00 · **Legacy report time:** 2026-12-09T05:35:06.710127+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.07453 | 101.14 | +2.16% | 3.90x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | XBT/USD | 47587.9 | 68.78 | +0.11% | 1.89x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 3 | APE/USD | 0.04352 | 66.77 | +0.37% | 1.30x | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |
| 4 | XLM/USD ⭐ | 0.122196 | 63.30 | +0.30% | 2.15x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | XAUT/USD | 3751.1 | 49.56 | -0.18% | 3.98x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 6 | PEARL/USD | 1.368 | 42.15 | -0.75% | 4.27x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 7 | PAXG/USD ⭐ | 3748.13 | 36.12 | -0.14% | 0.69x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.07422 | 90.74 | +1.49% | 5.73x | 15457 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.122224 | 56.39 | +0.48% | 2.14x | 7021 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | PAXG/USD ⭐ | 3748.13 | 51.81 | +0.10% | 2.58x | 3974 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TRUST/USD, XLM/USD, PAXG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
