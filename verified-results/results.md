# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T16:02:07.291982+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50507646524
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d97bea5f6fd490ff157564a622b3adf4507ad366 (atomic ledger/results publication)
**Ledger generation:** 4695 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 181.4978 | 115.098 | 95.554 | +10.52% | +0.91% | 7.22x | 8.9 | 2026-12-19T16:02:01.862707+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0502331 | 97.771 | 82.189 | +4.89% | +0.12% | 3.11x | 0.6 | 2026-12-19T16:02:01.862707+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 3 | WLD/USD | 0.2591 | 94.956 | 82.453 | +10.44% | -0.50% | 3.74x | 7.7 | 2026-12-19T16:02:01.862707+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.79677 | 94.245 | 79.227 | +3.47% | +0.00% | 2.78x | 0.1 | 2026-12-19T16:02:01.862707+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03816 | 91.949 | 87.720 | +6.35% | -0.21% | 1.53x | 7.9 | 2026-12-19T16:02:01.862707+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 47173.6 | 88.423 | 77.559 | +3.22% | -0.31% | 2.24x | 0.0 | 2026-12-19T16:02:01.862707+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002885 | 87.931 | 78.822 | +5.18% | +0.56% | 1.63x | 6.9 | 2026-12-19T16:02:01.862707+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | PEPE/USD | 4.132e-06 | 87.477 | 82.272 | +4.37% | -0.12% | 1.58x | 4.8 | 2026-12-19T16:02:01.862707+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LTC/USD | 43.22 | 85.309 | 77.969 | +3.45% | +0.51% | 1.48x | 2.3 | 2026-12-19T16:02:01.862707+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SOL/USD | 60.22 | 83.434 | 84.868 | +4.39% | -0.12% | 0.91x | 1.7 | 2026-12-19T16:02:01.862707+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ETH/USD | 1561.73 | 78.772 | 76.750 | +3.11% | -0.08% | 1.24x | 0.1 | 2026-12-19T16:02:01.862707+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XMR/USD | 375.07 | 74.895 | 84.708 | +4.78% | -0.67% | 0.36x | 7.5 | 2026-12-19T16:02:01.862707+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 95.554 | 181.4978 | +0.91% | 7.22x |
| 2 | NIGHT/USD | 87.720 | 0.03816 | -0.21% | 1.53x |
| 3 | SOL/USD | 84.868 | 60.22 | -0.12% | 0.91x |
| 4 | XMR/USD | 84.708 | 375.07 | -0.67% | 0.36x |
| 5 | WLD/USD | 82.453 | 0.2591 | -0.50% | 3.74x |
| 6 | PEPE/USD | 82.272 | 4.132e-06 | -0.12% | 1.58x |
| 7 | XDG/USD | 82.189 | 0.0502331 | +0.12% | 3.11x |
| 8 | XRP/USD | 79.227 | 0.79677 | +0.00% | 2.78x |
| 9 | PUMP/USD | 78.822 | 0.002885 | +0.56% | 1.63x |
| 10 | LTC/USD | 77.969 | 43.22 | +0.51% | 1.48x |
| 11 | XBT/USD | 77.559 | 47173.6 | -0.31% | 2.24x |
| 12 | ETH/USD | 76.750 | 1561.73 | -0.08% | 1.24x |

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

- Persisted scans: 4695; predictions: 46204; observations: 2837108.
- Matured sampled outcomes across 1/6/24/48h: 136366; gap abstentions: 44498. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50507646524 · **Generation:** 4695 · **Legacy run:** 50507646524
**Main quote time:** 2026-12-19T16:02:07.291982+00:00 · **Legacy report time:** 2026-12-19T16:02:34.661142+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 181.4978 | 115.10 | +0.91% | 7.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0502331 | 97.77 | +0.12% | 3.11x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | WLD/USD | 0.2591 | 94.96 | -0.50% | 3.74x | STRONG 77/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.79677 | 94.25 | +0.00% | 2.78x | STRONG 92/100 | HIGH 55/100 | Watch |
| 5 | NIGHT/USD | 0.03816 | 91.95 | -0.21% | 1.53x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 47173.6 | 88.42 | -0.31% | 2.24x | STRONG 74/100 | HIGH 61/100 | Watch |
| 7 | PUMP/USD ⭐ | 0.002885 | 87.93 | +0.56% | 1.63x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 8 | PEPE/USD | 4.132e-06 | 87.48 | -0.12% | 1.58x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 9 | LTC/USD ⭐ | 43.22 | 85.31 | +0.51% | 1.48x | STRONG 98/100 | HIGH 55/100 | Watch |
| 10 | SOL/USD | 60.22 | 83.43 | -0.12% | 0.91x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 11 | ETH/USD | 1561.73 | 78.77 | -0.08% | 1.24x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 12 | XMR/USD | 375.07 | 74.89 | -0.67% | 0.36x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0502331 | 100.00 | +0.12% | 3.11x | 8452 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD ⭐ | 182.1748 | 95.73 | +0.91% | 7.22x | 14389 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 43.23 | 92.47 | +0.51% | 1.48x | 17423 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | UNI/USD | 4.5016 | 88.47 | +0.41% | 22.38x | 7590 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | PUMP/USD ⭐ | 0.002886 | 83.84 | +0.56% | 1.63x | 6405 | STRONG 92/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** TAO/USD, XDG/USD, PUMP/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
