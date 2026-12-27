# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T13:57:36.773638+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52118136163
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** af12e2597484bf10a7235d7b9e2e64ab58b63498 (atomic ledger/results publication)
**Ledger generation:** 5577 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 187.0179 | 75.194 | 56.279 | +0.71% | +0.78% | 2.63x | 7.4 | 2026-12-27T13:57:28.433925+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 49586.5 | 75.188 | 59.085 | +0.58% | +0.22% | 8.91x | 0.0 | 2026-12-27T13:57:28.433925+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1586.78 | 73.835 | 57.391 | +0.55% | +0.29% | 11.52x | 2.9 | 2026-12-27T13:57:28.433925+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 60.15 | 73.108 | 56.855 | +0.38% | +0.25% | 6.04x | 1.7 | 2026-12-27T13:57:28.433925+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | NIGHT/USD | 0.03902 | 67.616 | 49.387 | +1.77% | +0.65% | 4.20x | 5.1 | 2026-12-27T13:57:28.433925+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | LTC/USD | 42.67 | 67.337 | 51.633 | +1.16% | +0.14% | 2.98x | 4.7 | 2026-12-27T13:57:28.433925+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 7 | UNI/USD | 4.5777 | 62.890 | 45.968 | +0.74% | +0.38% | 6.35x | 5.9 | 2026-12-27T13:57:28.433925+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5717 | 59.459 | 43.406 | +0.26% | +0.21% | 4.17x | 1.7 | 2026-12-27T13:57:28.433925+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CC/USD | 0.09062 | 49.975 | 34.810 | +0.38% | +0.03% | 25.27x | 3.3 | 2026-12-27T13:57:28.433925+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 10 | BNB/USD | 468.13 | 49.259 | 33.059 | +0.33% | +0.24% | 3.08x | 4.1 | 2026-12-27T13:57:28.433925+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 11 | STRK/USD | 0.06134 | 46.821 | 39.459 | +0.54% | +0.49% | 1.49x | 6.5 | 2026-12-27T13:57:28.433925+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 12 | PUMP/USD | 0.003138 | 46.694 | 30.736 | +0.29% | +0.19% | 4.34x | 9.6 | 2026-12-27T13:57:28.433925+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 59.085 | 49586.5 | +0.22% | 8.91x |
| 2 | ETH/USD | 57.391 | 1586.78 | +0.29% | 11.52x |
| 3 | SOL/USD | 56.855 | 60.15 | +0.25% | 6.04x |
| 4 | TAO/USD | 56.279 | 187.0179 | +0.78% | 2.63x |
| 5 | LTC/USD | 51.633 | 42.67 | +0.14% | 2.98x |
| 6 | NIGHT/USD | 49.387 | 0.03902 | +0.65% | 4.20x |
| 7 | UNI/USD | 45.968 | 4.5777 | +0.38% | 6.35x |
| 8 | SUI/USD | 43.406 | 0.5717 | +0.21% | 4.17x |
| 9 | STRK/USD | 39.459 | 0.06134 | +0.49% | 1.49x |
| 10 | CC/USD | 34.810 | 0.09062 | +0.03% | 25.27x |
| 11 | BNB/USD | 33.059 | 468.13 | +0.24% | 3.08x |
| 12 | PUMP/USD | 30.736 | 0.003138 | +0.19% | 4.34x |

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

- Persisted scans: 5577; predictions: 53796; observations: 3367803.
- Matured sampled outcomes across 1/6/24/48h: 163081; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52118136163 · **Generation:** 5577 · **Legacy run:** 52118136163
**Main quote time:** 2026-12-27T13:57:36.773638+00:00 · **Legacy report time:** 2026-12-27T13:58:03.850826+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 187.0179 | 75.19 | +0.78% | 2.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 49586.5 | 75.19 | +0.22% | 8.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1586.78 | 73.83 | +0.29% | 11.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 60.15 | 73.11 | +0.25% | 6.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | NIGHT/USD ⭐ | 0.03902 | 67.62 | +0.65% | 4.20x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 6 | LTC/USD ⭐ | 42.67 | 67.34 | +0.14% | 2.98x | STRONG 89/100 | HIGH 55/100 | Watch |
| 7 | UNI/USD ⭐ | 4.5777 | 62.89 | +0.38% | 6.35x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 8 | SUI/USD ⭐ | 0.5717 | 59.46 | +0.21% | 4.17x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 9 | CC/USD | 0.09062 | 49.98 | +0.03% | 25.27x | STRONG 70/100 | HIGH 60/100 | Watch |
| 10 | BNB/USD | 468.13 | 49.26 | +0.24% | 3.08x | STRONG 80/100 | HIGH 60/100 | Watch |
| 11 | STRK/USD | 0.06134 | 46.82 | +0.49% | 1.49x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 12 | PUMP/USD | 0.003138 | 46.69 | +0.19% | 4.34x | MODERATE 68/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.039 | 68.18 | +0.65% | 4.20x | 23701 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 49576.5 | 67.40 | +0.22% | 8.91x | 113469 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1586.1 | 65.29 | +0.29% | 11.52x | 29417 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 60.14 | 61.83 | +0.25% | 6.04x | 22411 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD ⭐ | 42.66 | 59.12 | +0.14% | 2.98x | 9215 | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | UNI/USD ⭐ | 4.5765 | 53.35 | +0.38% | 6.35x | 5951 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | TAO/USD ⭐ | 186.8305 | 53.17 | +0.78% | 2.63x | 14613 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 8 | SUI/USD ⭐ | 0.5716 | 52.54 | +0.21% | 4.17x | 3612 | STRONG 91/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, XBT/USD, ETH/USD, SOL/USD, NIGHT/USD, LTC/USD, UNI/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
