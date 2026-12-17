# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T17:20:49.089443+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50111183445
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b1fb48932467eb78b39d8a5a019a4522e08693cb (atomic ledger/results publication)
**Ledger generation:** 4511 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1495.04 | 117.895 | 99.967 | +10.03% | +0.59% | 2.58x | 0.1 | 2026-12-17T17:20:43.017163+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.5776 | 117.449 | 99.135 | +9.62% | +0.66% | 5.49x | 1.7 | 2026-12-17T17:20:43.017163+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 58.12 | 117.255 | 99.140 | +7.33% | +0.62% | 5.06x | 1.7 | 2026-12-17T17:20:43.017163+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LINK/USD | 7.63193 | 115.377 | 97.806 | +9.72% | +0.51% | 4.07x | 4.4 | 2026-12-17T17:20:43.017163+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ADA/USD | 0.130445 | 113.907 | 96.359 | +8.30% | +0.51% | 7.68x | 7.3 | 2026-12-17T17:20:43.017163+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | NIGHT/USD | 0.03461 | 110.383 | 94.804 | +6.46% | +0.12% | 3.34x | 2.9 | 2026-12-17T17:20:43.017163+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TAO/USD | 162.5644 | 110.179 | 96.529 | +7.50% | +0.84% | 1.95x | 6.9 | 2026-12-17T17:20:43.017163+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | AAVE/USD | 94.01 | 108.711 | 91.145 | +8.93% | +0.51% | 4.45x | 5.3 | 2026-12-17T17:20:43.017163+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | PEPE/USD | 3.841e-06 | 108.370 | 90.621 | +5.73% | +0.55% | 3.54x | 7.8 | 2026-12-17T17:20:43.017163+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | ALGO/USD | 0.10197 | 107.695 | 89.418 | +5.55% | +0.66% | 25.35x | 8.8 | 2026-12-17T17:20:43.017163+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | XDG/USD | 0.0476293 | 107.465 | 89.395 | +8.19% | +0.61% | 2.69x | 0.9 | 2026-12-17T17:20:43.017163+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | XBT/USD | 46113.3 | 105.756 | 88.928 | +4.85% | +0.37% | 4.64x | 0.0 | 2026-12-17T17:20:43.017163+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.967 | 1495.04 | +0.59% | 2.58x |
| 2 | SOL/USD | 99.140 | 58.12 | +0.62% | 5.06x |
| 3 | SUI/USD | 99.135 | 0.5776 | +0.66% | 5.49x |
| 4 | LINK/USD | 97.806 | 7.63193 | +0.51% | 4.07x |
| 5 | TAO/USD | 96.529 | 162.5644 | +0.84% | 1.95x |
| 6 | ADA/USD | 96.359 | 0.130445 | +0.51% | 7.68x |
| 7 | NIGHT/USD | 94.804 | 0.03461 | +0.12% | 3.34x |
| 8 | AAVE/USD | 91.145 | 94.01 | +0.51% | 4.45x |
| 9 | PEPE/USD | 90.621 | 3.841e-06 | +0.55% | 3.54x |
| 10 | ALGO/USD | 89.418 | 0.10197 | +0.66% | 25.35x |
| 11 | XDG/USD | 89.395 | 0.0476293 | +0.61% | 2.69x |
| 12 | XBT/USD | 88.928 | 46113.3 | +0.37% | 4.64x |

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

- Persisted scans: 4511; predictions: 44004; observations: 2726595.
- Matured sampled outcomes across 1/6/24/48h: 130378; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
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

**Writer:** 50111183445 · **Generation:** 4511 · **Legacy run:** 50111183445
**Main quote time:** 2026-12-17T17:20:49.089443+00:00 · **Legacy report time:** 2026-12-17T17:21:22.188066+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1495.04 | 117.89 | +0.59% | 2.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5776 | 117.45 | +0.66% | 5.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 58.12 | 117.25 | +0.62% | 5.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD ⭐ | 7.63193 | 115.38 | +0.51% | 4.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.130445 | 113.91 | +0.51% | 7.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | NIGHT/USD ⭐ | 0.03461 | 110.38 | +0.12% | 3.34x | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | TAO/USD ⭐ | 162.5644 | 110.18 | +0.84% | 1.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | AAVE/USD ⭐ | 94.01 | 108.71 | +0.51% | 4.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | PEPE/USD ⭐ | 3.841e-06 | 108.37 | +0.55% | 3.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | ALGO/USD | 0.10197 | 107.69 | +0.66% | 25.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | XDG/USD ⭐ | 0.0476293 | 107.47 | +0.61% | 2.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | XBT/USD ⭐ | 46113.3 | 105.76 | +0.37% | 4.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1495.93 | 100.00 | +0.59% | 2.58x | 52349 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03462 | 100.00 | +0.12% | 3.34x | 20599 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 58.12 | 100.00 | +0.62% | 5.06x | 31020 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.5776 | 100.00 | +0.66% | 5.49x | 8193 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 46139.3 | 100.00 | +0.37% | 4.64x | 180910 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XDG/USD ⭐ | 0.0476468 | 100.00 | +0.61% | 2.69x | 9289 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | AAVE/USD ⭐ | 94.14 | 99.48 | +0.51% | 4.45x | 6559 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | ADA/USD ⭐ | 0.130475 | 99.11 | +0.51% | 7.68x | 10939 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | PEPE/USD ⭐ | 3.844e-06 | 98.93 | +0.55% | 3.54x | 7633 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | LINK/USD ⭐ | 7.63907 | 98.84 | +0.51% | 4.07x | 8881 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | NEAR/USD | 2.3518 | 95.83 | +0.25% | 2.11x | 15790 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | TAO/USD ⭐ | 162.7608 | 94.43 | +0.84% | 1.95x | 9623 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ETH/USD, SUI/USD, SOL/USD, LINK/USD, ADA/USD, NIGHT/USD, TAO/USD, AAVE/USD, PEPE/USD, XDG/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
