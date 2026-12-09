# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T00:14:49.460898+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48193442736
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 52e888f3d830714d95a12b1b1c29534407677507 (atomic ledger/results publication)
**Ledger generation:** 3472 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 59.88 | 67.206 | 55.675 | +0.34% | +0.10% | 2.10x | 3.3 | 2026-12-09T00:14:40.777126+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 59.55 | 66.961 | 56.034 | +0.39% | -0.13% | 2.16x | 3.4 | 2026-12-09T00:14:40.777126+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XLM/USD | 0.121744 | 65.601 | 49.553 | +0.39% | +0.21% | 3.11x | 2.7 | 2026-12-09T00:14:40.777126+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LTC/USD | 35.06 | 61.820 | 55.977 | +0.34% | +0.14% | 1.51x | 2.9 | 2026-12-09T00:14:40.777126+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1113 | 60.039 | 56.201 | +1.46% | +0.64% | 1.06x | 18.0 | 2026-12-09T00:14:40.777126+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 6 | STRK/USD | 0.04908 | 59.560 | 44.868 | +0.45% | -0.06% | 3.14x | 26.6 | 2026-12-09T00:14:40.777126+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XCN/USD | 0.002713 | 51.822 | 28.585 | +0.89% | +1.65% | 4.70x | 18.4 | 2026-12-09T00:14:40.777126+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | BNB/USD | 447.44 | 50.169 | 38.498 | +0.33% | +0.12% | 2.11x | 2.5 | 2026-12-09T00:14:40.777126+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XMR/USD | 347.94 | 47.841 | 55.229 | +0.32% | +0.19% | 0.17x | 4.0 | 2026-12-09T00:14:40.777126+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | INJ/USD | 5.092 | 47.723 | 39.094 | +0.51% | -0.45% | 2.09x | 5.9 | 2026-12-09T00:14:40.777126+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 11 | JUP/USD | 0.19877 | 41.057 | 26.183 | +0.37% | -0.03% | 14.17x | 16.6 | 2026-12-09T00:14:40.777126+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 12 | APE/USD | 0.04083 | 38.190 | 32.766 | +1.39% | +1.37% | 0.86x | 19.6 | 2026-12-09T00:14:40.777126+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 56.201 | 0.1113 | +0.64% | 1.06x |
| 2 | HYPE/USD | 56.034 | 59.55 | -0.13% | 2.16x |
| 3 | LTC/USD | 55.977 | 35.06 | +0.14% | 1.51x |
| 4 | SOL/USD | 55.675 | 59.88 | +0.10% | 2.10x |
| 5 | XMR/USD | 55.229 | 347.94 | +0.19% | 0.17x |
| 6 | XLM/USD | 49.553 | 0.121744 | +0.21% | 3.11x |
| 7 | STRK/USD | 44.868 | 0.04908 | -0.06% | 3.14x |
| 8 | INJ/USD | 39.094 | 5.092 | -0.45% | 2.09x |
| 9 | BNB/USD | 38.498 | 447.44 | +0.12% | 2.11x |
| 10 | APE/USD | 32.766 | 0.04083 | +1.37% | 0.86x |
| 11 | XCN/USD | 28.585 | 0.002713 | +1.65% | 4.70x |
| 12 | JUP/USD | 26.183 | 0.19877 | -0.03% | 14.17x |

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

- Persisted scans: 3472; predictions: 32575; observations: 2105033.
- Matured sampled outcomes across 1/6/24/48h: 92150; gap abstentions: 35142. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 48193442736 · **Generation:** 3472 · **Legacy run:** 48193442736
**Main quote time:** 2026-12-09T00:14:49.460898+00:00 · **Legacy report time:** 2026-12-09T00:15:20.884464+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 59.88 | 67.21 | +0.10% | 2.10x | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD ⭐ | 59.55 | 66.96 | -0.13% | 2.16x | STRONG 73/100 | HIGH 61/100 | Watch |
| 3 | XLM/USD ⭐ | 0.121744 | 65.60 | +0.21% | 3.11x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 35.06 | 61.82 | +0.14% | 1.51x | STRONG 76/100 | HIGH 55/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1113 | 60.04 | +0.64% | 1.06x | STRONG 70/100 | HIGH 68/100 | Watch |
| 6 | STRK/USD | 0.04908 | 59.56 | -0.06% | 3.14x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 7 | XCN/USD | 0.002713 | 51.82 | +1.65% | 4.70x | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 8 | BNB/USD | 447.44 | 50.17 | +0.12% | 2.11x | STRONG 70/100 | HIGH 55/100 | Watch |
| 9 | XMR/USD | 347.94 | 47.84 | +0.19% | 0.17x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 10 | INJ/USD | 5.092 | 47.72 | -0.45% | 2.09x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 11 | JUP/USD | 0.19877 | 41.06 | -0.03% | 14.17x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 12 | APE/USD | 0.04083 | 38.19 | +1.37% | 0.86x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1113 | 64.97 | +1.27% | 2.66x | 8594 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 59.58 | 59.71 | +0.39% | 4.13x | 13419 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | ADA/USD | 0.127732 | 56.90 | +0.13% | 11.70x | 8866 | STRONG 73/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD ⭐ | 59.87 | 56.60 | +0.30% | 1.80x | 39837 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD | 1431.61 | 56.30 | +0.22% | 1.27x | 47604 | MODERATE 63/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD | 2.939 | 54.67 | +0.22% | 7.06x | 17261 | STRONG 82/100 | HIGH 55/100 | Watch |
| 7 | LTC/USD ⭐ | 35.05 | 53.74 | +0.29% | 1.70x | 12732 | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 8 | XRP/USD | 0.78953 | 52.25 | +0.08% | 1.31x | 28647 | MODERATE 61/100 | HIGH 55/100 | Watch |
| 9 | XLM/USD ⭐ | 0.121744 | 51.80 | +0.40% | 1.95x | 7397 | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 10 | LINK/USD | 7.28156 | 51.43 | +0.21% | 18.56x | 5585 | STRONG 81/100 | HIGH 55/100 | Watch |
| 11 | SUI/USD | 0.5918 | 48.66 | +0.10% | 1.35x | 4491 | MODERATE 59/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD, HYPE/USD, XLM/USD, LTC/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
