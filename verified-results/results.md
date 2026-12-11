# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T03:30:21.758180+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48705562306
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9b3faecde9e916b038b39087ed0a3f917f4bb245 (atomic ledger/results publication)
**Ledger generation:** 3753 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.0443 | 80.183 | 67.655 | +5.13% | +1.00% | 1.75x | 20.4 | 2026-12-11T03:30:13.393663+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1454.75 | 76.835 | 58.112 | +0.45% | +0.74% | 2.90x | 0.1 | 2026-12-11T03:30:13.393663+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 58.11 | 74.542 | 56.072 | +0.28% | +0.69% | 3.74x | 1.7 | 2026-12-11T03:30:13.393663+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LTC/USD | 36.53 | 65.577 | 63.346 | +1.39% | +1.16% | 0.64x | 2.7 | 2026-12-11T03:30:13.393663+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09806 | 63.046 | 60.775 | +1.55% | +1.33% | 0.56x | 10.2 | 2026-12-11T03:30:13.393663+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XMR/USD | 349.24 | 62.869 | 63.014 | +1.68% | +0.73% | 0.62x | 0.3 | 2026-12-11T03:30:13.393663+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.68e-06 | 57.078 | 41.465 | +0.55% | +0.82% | 2.15x | 2.7 | 2026-12-11T03:30:13.393663+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SUI/USD | 0.573 | 56.845 | 50.269 | +0.49% | +0.60% | 1.36x | 3.5 | 2026-12-11T03:30:13.393663+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 9 | FET/USD | 0.0884 | 53.456 | 52.050 | +2.43% | +0.57% | 0.86x | 11.3 | 2026-12-11T03:30:13.393663+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0472123 | 52.151 | 47.075 | +0.68% | +0.42% | 1.30x | 1.3 | 2026-12-11T03:30:13.393663+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ZRO/USD | 0.664 | 50.979 | 37.714 | +1.53% | +0.76% | 1.95x | 15.0 | 2026-12-11T03:30:13.393663+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 12 | SENT/USD | 0.023372 | 41.159 | 31.488 | +0.70% | +1.19% | 1.37x | 8.6 | 2026-12-11T03:30:13.393663+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 67.655 | 0.0443 | +1.00% | 1.75x |
| 2 | LTC/USD | 63.346 | 36.53 | +1.16% | 0.64x |
| 3 | XMR/USD | 63.014 | 349.24 | +0.73% | 0.62x |
| 4 | ALGO/USD | 60.775 | 0.09806 | +1.33% | 0.56x |
| 5 | ETH/USD | 58.112 | 1454.75 | +0.74% | 2.90x |
| 6 | SOL/USD | 56.072 | 58.11 | +0.69% | 3.74x |
| 7 | FET/USD | 52.050 | 0.0884 | +0.57% | 0.86x |
| 8 | SUI/USD | 50.269 | 0.573 | +0.60% | 1.36x |
| 9 | XDG/USD | 47.075 | 0.0472123 | +0.42% | 1.30x |
| 10 | PEPE/USD | 41.465 | 3.68e-06 | +0.82% | 2.15x |
| 11 | ZRO/USD | 37.714 | 0.664 | +0.76% | 1.95x |
| 12 | SENT/USD | 31.488 | 0.023372 | +1.19% | 1.37x |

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

- Persisted scans: 3753; predictions: 35290; observations: 2272144.
- Matured sampled outcomes across 1/6/24/48h: 100330; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 667 (sampled only; not a success-rate estimate).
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

**Writer:** 48705562306 · **Generation:** 3753 · **Legacy run:** 48705562306
**Main quote time:** 2026-12-11T03:30:21.758180+00:00 · **Legacy report time:** 2026-12-11T03:31:14.012687+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0443 | 80.18 | +1.00% | 1.75x | STRONG 85/100 | HIGH 67/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1454.75 | 76.83 | +0.74% | 2.90x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 58.11 | 74.54 | +0.69% | 3.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD | 36.53 | 65.58 | +1.16% | 0.64x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 5 | ALGO/USD | 0.09806 | 63.05 | +1.33% | 0.56x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 6 | XMR/USD | 349.24 | 62.87 | +0.73% | 0.62x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEPE/USD | 3.68e-06 | 57.08 | +0.82% | 2.15x | STRONG 84/100 | HIGH 55/100 | Watch |
| 8 | SUI/USD ⭐ | 0.573 | 56.85 | +0.60% | 1.36x | STRONG 83/100 | HIGH 55/100 | Watch |
| 9 | FET/USD | 0.0884 | 53.46 | +0.57% | 0.86x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 10 | XDG/USD ⭐ | 0.0472123 | 52.15 | +0.42% | 1.30x | STRONG 71/100 | HIGH 55/100 | Watch |
| 11 | ZRO/USD | 0.664 | 50.98 | +0.76% | 1.95x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 12 | SENT/USD | 0.023372 | 41.16 | +1.19% | 1.37x | MODERATE 66/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04411 | 83.17 | +1.00% | 1.75x | 7447 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1454.39 | 61.42 | +0.74% | 2.90x | 41926 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 58.06 | 60.91 | +0.69% | 3.74x | 35643 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0472499 | 53.96 | +0.42% | 1.30x | 5658 | STRONG 72/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.5738 | 51.99 | +0.60% | 1.36x | 4635 | STRONG 81/100 | HIGH 55/100 | Watch |
| 6 | CAP/USD | 0.101686 | 49.99 | +1.33% | 1.47x | 9974 | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | PONS/USD | 0.107 | 41.94 | +0.85% | 1.12x | 4864 | MODERATE 51/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** STRK/USD, ETH/USD, SOL/USD, SUI/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
