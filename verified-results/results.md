# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T19:25:36.962911+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51996070114
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7ec154bb34a9aea916eea453ec3c9c78ee2e9e66 (atomic ledger/results publication)
**Ledger generation:** 5502 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 187.5336 | 120.520 | 95.608 | +7.95% | +3.60% | 1.69x | 8.8 | 2026-12-26T19:25:30.610791+00:00 | Not calibrated | STRONG 95/100 | HIGH 65/100 | Consider small entry | WATCH |
| 2 | ANTS/USD | 0.5461 | 75.654 | 73.607 | +9.97% | +0.33% | 1.04x | 7.3 | 2026-12-26T19:25:30.610791+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 3 | CC/USD | 0.08975 | 64.854 | 44.562 | +1.17% | +1.06% | 3.88x | 1.1 | 2026-12-26T19:25:30.610791+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | FUN/USD | 0.00898 | 64.260 | 56.510 | +4.42% | +0.11% | 1.72x | 11.1 | 2026-12-26T19:25:30.610791+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | VVV/USD | 33.02 | 42.429 | 45.656 | +1.78% | -0.20% | 0.78x | 8.5 | 2026-12-26T19:25:30.610791+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.03795 | 37.351 | 35.412 | +0.40% | +0.50% | 0.94x | 5.3 | 2026-12-26T19:25:30.610791+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 7 | TON/USD | 0.741 | 36.372 | 31.212 | +0.95% | +0.82% | 1.11x | 13.5 | 2026-12-26T19:25:30.610791+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 95.608 | 187.5336 | +3.60% | 1.69x |
| 2 | ANTS/USD | 73.607 | 0.5461 | +0.33% | 1.04x |
| 3 | FUN/USD | 56.510 | 0.00898 | +0.11% | 1.72x |
| 4 | VVV/USD | 45.656 | 33.02 | -0.20% | 0.78x |
| 5 | CC/USD | 44.562 | 0.08975 | +1.06% | 3.88x |
| 6 | NIGHT/USD | 35.412 | 0.03795 | +0.50% | 0.94x |
| 7 | TON/USD | 31.212 | 0.741 | +0.82% | 1.11x |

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

- Persisted scans: 5502; predictions: 53233; observations: 3322514.
- Matured sampled outcomes across 1/6/24/48h: 160646; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51996070114 · **Generation:** 5502 · **Legacy run:** 51996070114
**Main quote time:** 2026-12-26T19:25:36.962911+00:00 · **Legacy report time:** 2026-12-26T19:26:00.426135+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 187.5336 | 120.52 | +3.60% | 1.69x | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | ANTS/USD ⭐ | 0.5461 | 75.65 | +0.33% | 1.04x | STRONG 83/100 | HIGH 67/100 | Watch |
| 3 | CC/USD ⭐ | 0.08975 | 64.85 | +1.06% | 3.88x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | FUN/USD ⭐ | 0.00898 | 64.26 | +0.11% | 1.72x | STRONG 72/100 | VERY_HIGH 73/100 | Watch |
| 5 | VVV/USD | 33.02 | 42.43 | -0.20% | 0.78x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 6 | NIGHT/USD | 0.03795 | 37.35 | +0.50% | 0.94x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 7 | TON/USD ⭐ | 0.741 | 36.37 | +0.82% | 1.11x | MODERATE 58/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 187.4784 | 95.77 | +3.60% | 1.69x | 13626 | STRONG 98/100 | VERY_HIGH 71/100 | Watch |
| 2 | ANTS/USD ⭐ | 0.5461 | 72.85 | +0.33% | 1.04x | 5461 | STRONG 81/100 | HIGH 67/100 | Watch |
| 3 | FUN/USD ⭐ | 0.00898 | 70.43 | +0.11% | 1.72x | 2224 | STRONG 70/100 | VERY_HIGH 79/100 | Watch |
| 4 | CC/USD ⭐ | 0.08971 | 56.93 | +1.06% | 3.88x | 9050 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 5 | TON/USD ⭐ | 0.741 | 25.19 | +0.82% | 1.11x | 1211 | MODERATE 48/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** TAO/USD, ANTS/USD, CC/USD, FUN/USD, TON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
