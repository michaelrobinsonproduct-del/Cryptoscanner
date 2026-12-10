# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T04:24:42.512480+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48471096419
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 74678cf6a655029ce1f3f99771b380c9feabf0c9 (atomic ledger/results publication)
**Ledger generation:** 3630 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRN/USD | 0.122144 | 82.219 | 77.642 | +7.24% | +1.62% | 0.65x | 28.2 | 2026-12-10T04:24:33.731181+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | TAO/USD | 152.0101 | 66.664 | 60.670 | +1.26% | +0.34% | 1.43x | 6.2 | 2026-12-10T04:24:33.731181+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | FET/USD | 0.0884 | 66.397 | 53.090 | +1.73% | -0.34% | 2.95x | 11.3 | 2026-12-10T04:24:33.731181+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.08014 | 64.849 | 59.624 | +4.21% | +0.47% | 1.29x | 24.9 | 2026-12-10T04:24:33.731181+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 5 | VVV/USD | 25.691 | 62.190 | 69.296 | +3.36% | +0.23% | 0.17x | 10.5 | 2026-12-10T04:24:33.731181+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XMR/USD | 362.89 | 58.869 | 61.520 | +1.58% | -0.43% | 0.95x | 9.1 | 2026-12-10T04:24:33.731181+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | ZEC/USD | 805.89 | 54.950 | 60.749 | +1.41% | +0.33% | 0.26x | 8.2 | 2026-12-10T04:24:33.731181+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ZAMA/USD | 0.04221 | 52.451 | 54.064 | +3.84% | +1.41% | 0.14x | 7.1 | 2026-12-10T04:24:33.731181+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | FARTCOIN/USD | 0.05833 | 52.023 | 31.131 | +0.50% | +1.18% | 3.92x | 12.0 | 2026-12-10T04:24:33.731181+00:00 | Not calibrated | STRONG 76/100 | HIGH 66/100 | Watch | WATCH |
| 10 | XPL/USD | 0.02465 | 50.751 | 32.071 | +0.33% | +0.74% | 3.39x | 12.2 | 2026-12-10T04:24:33.731181+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5441 | 45.767 | 50.276 | +1.04% | +0.91% | 0.09x | 3.7 | 2026-12-10T04:24:33.731181+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TIA/USD | 0.25 | 40.689 | 33.056 | +0.81% | +0.65% | 1.44x | 8.0 | 2026-12-10T04:24:33.731181+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRN/USD | 77.642 | 0.122144 | +1.62% | 0.65x |
| 2 | VVV/USD | 69.296 | 25.691 | +0.23% | 0.17x |
| 3 | XMR/USD | 61.520 | 362.89 | -0.43% | 0.95x |
| 4 | ZEC/USD | 60.749 | 805.89 | +0.33% | 0.26x |
| 5 | TAO/USD | 60.670 | 152.0101 | +0.34% | 1.43x |
| 6 | TRUST/USD | 59.624 | 0.08014 | +0.47% | 1.29x |
| 7 | ZAMA/USD | 54.064 | 0.04221 | +1.41% | 0.14x |
| 8 | FET/USD | 53.090 | 0.0884 | -0.34% | 2.95x |
| 9 | DOT/USD | 50.276 | 0.5441 | +0.91% | 0.09x |
| 10 | TIA/USD | 33.056 | 0.25 | +0.65% | 1.44x |
| 11 | XPL/USD | 32.071 | 0.02465 | +0.74% | 3.39x |
| 12 | FARTCOIN/USD | 31.131 | 0.05833 | +1.18% | 3.92x |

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

- Persisted scans: 3630; predictions: 34127; observations: 2199306.
- Matured sampled outcomes across 1/6/24/48h: 96117; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 639 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48471096419 · **Generation:** 3630 · **Legacy run:** 48471096419
**Main quote time:** 2026-12-10T04:24:42.512480+00:00 · **Legacy report time:** 2026-12-10T04:25:18.307338+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRN/USD | 0.122144 | 82.22 | +1.62% | 0.65x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 2 | TAO/USD ⭐ | 152.0101 | 66.66 | +0.34% | 1.43x | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | FET/USD | 0.0884 | 66.40 | -0.34% | 2.95x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 4 | TRUST/USD ⭐ | 0.08014 | 64.85 | +0.47% | 1.29x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 5 | VVV/USD | 25.691 | 62.19 | +0.23% | 0.17x | MODERATE 56/100 | VERY_HIGH 76/100 | Watch |
| 6 | XMR/USD ⭐ | 362.89 | 58.87 | -0.43% | 0.95x | WEAK 44/100 | HIGH 68/100 | Watch |
| 7 | ZEC/USD | 805.89 | 54.95 | +0.33% | 0.26x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | ZAMA/USD | 0.04221 | 52.45 | +1.41% | 0.14x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 9 | FARTCOIN/USD | 0.05833 | 52.02 | +1.18% | 3.92x | STRONG 76/100 | HIGH 66/100 | Watch |
| 10 | XPL/USD | 0.02465 | 50.75 | +0.74% | 3.39x | STRONG 75/100 | HIGH 66/100 | Watch |
| 11 | DOT/USD | 0.5441 | 45.77 | +0.91% | 0.09x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 12 | TIA/USD ⭐ | 0.25 | 40.69 | +0.65% | 1.44x | STRONG 75/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08014 | 78.92 | +0.06% | 1.29x | 12082 | MODERATE 64/100 | HIGH 67/100 | Watch |
| 2 | XMR/USD ⭐ | 362.89 | 60.43 | +0.16% | 1.14x | 8184 | MODERATE 65/100 | HIGH 62/100 | Watch |
| 3 | TAO/USD ⭐ | 152.0101 | 56.64 | +0.70% | 1.62x | 9840 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 4 | TIA/USD ⭐ | 0.25 | 43.14 | +0.73% | 1.56x | 2546 | STRONG 77/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** TAO/USD, TRUST/USD, XMR/USD, TIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
