# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T17:34:23.674046+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50857406088
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 908809c8ea7f872bd5a6ddb7614a27b72bf12604 (atomic ledger/results publication)
**Ledger generation:** 4904 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CFG/USD | 0.05501 | 86.666 | 68.649 | +7.86% | +0.60% | 4.90x | 14.6 | 2026-12-21T17:34:20.216210+00:00 | Not calibrated | STRONG 93/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | FUN/USD | 0.00838 | 54.630 | 56.250 | +4.49% | +0.48% | 0.60x | 11.9 | 2026-12-21T17:34:20.216210+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 88/100 | Do nothing | WATCH |
| 3 | ENSO/USD | 0.3226 | 47.196 | 48.936 | +3.43% | +0.65% | 0.50x | 12.4 | 2026-12-21T17:34:20.216210+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | CAP/USD | 0.092964 | 37.494 | 39.044 | +1.33% | +0.22% | 0.73x | 2.5 | 2026-12-21T17:34:20.216210+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | AUD/USD | 0.64833 | 32.128 | 39.505 | +0.30% | +0.02% | 0.25x | 1.5 | 2026-12-21T17:34:20.216210+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XCN/USD | 0.002565 | 27.863 | 28.246 | +0.51% | +0.43% | 0.75x | 15.6 | 2026-12-21T17:34:20.216210+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CFG/USD | 68.649 | 0.05501 | +0.60% | 4.90x |
| 2 | FUN/USD | 56.250 | 0.00838 | +0.48% | 0.60x |
| 3 | ENSO/USD | 48.936 | 0.3226 | +0.65% | 0.50x |
| 4 | AUD/USD | 39.505 | 0.64833 | +0.02% | 0.25x |
| 5 | CAP/USD | 39.044 | 0.092964 | +0.22% | 0.73x |
| 6 | XCN/USD | 28.246 | 0.002565 | +0.43% | 0.75x |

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

- Persisted scans: 4904; predictions: 47936; observations: 2963136.
- Matured sampled outcomes across 1/6/24/48h: 141241; gap abstentions: 47842. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50857406088 · **Generation:** 4904 · **Legacy run:** 50857406088
**Main quote time:** 2026-12-21T17:34:23.674046+00:00 · **Legacy report time:** 2026-12-21T17:34:57.742724+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CFG/USD ⭐ | 0.05501 | 86.67 | +0.60% | 4.90x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | FUN/USD | 0.00838 | 54.63 | +0.48% | 0.60x | MODERATE 52/100 | EXTREME 88/100 | Do nothing |
| 3 | ENSO/USD | 0.3226 | 47.20 | +0.65% | 0.50x | MODERATE 49/100 | EXTREME 88/100 | Do nothing |
| 4 | CAP/USD | 0.092964 | 37.49 | +0.22% | 0.73x | MODERATE 49/100 | VERY_HIGH 82/100 | Watch |
| 5 | AUD/USD | 0.64833 | 32.13 | +0.02% | 0.25x | WEAK 36/100 | VERY_HIGH 70/100 | Watch |
| 6 | XCN/USD | 0.002565 | 27.86 | +0.43% | 0.75x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CFG/USD ⭐ | 0.05492 | 69.57 | +0.60% | 4.90x | 1344 | STRONG 95/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** CFG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
