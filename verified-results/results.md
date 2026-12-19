# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T07:46:25.267534+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50460929488
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ea308d3f206fb7871e10fa98ac4a96b7bcefa299 (atomic ledger/results publication)
**Ledger generation:** 4661 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 176.5109 | 96.098 | 96.751 | +7.48% | +0.22% | 0.83x | 6.5 | 2026-12-19T07:46:18.652247+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XRP/USD | 0.79525 | 94.379 | 77.719 | +3.27% | +0.33% | 3.13x | 0.4 | 2026-12-19T07:46:18.652247+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XDG/USD | 0.0498784 | 91.700 | 75.916 | +4.15% | +0.16% | 5.99x | 1.3 | 2026-12-19T07:46:18.652247+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 47058.8 | 90.211 | 75.801 | +2.97% | -0.12% | 4.11x | 0.0 | 2026-12-19T07:46:18.652247+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 43.1 | 90.027 | 74.795 | +3.16% | +0.05% | 3.53x | 4.6 | 2026-12-19T07:46:18.652247+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03954 | 89.984 | 95.818 | +10.20% | +0.18% | 0.33x | 2.5 | 2026-12-19T07:46:18.652247+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEPE/USD | 4.201e-06 | 85.828 | 92.701 | +6.11% | +0.19% | 0.22x | 4.8 | 2026-12-19T07:46:18.652247+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.4412 | 84.019 | 80.521 | +3.70% | +0.17% | 1.26x | 0.8 | 2026-12-19T07:46:18.652247+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6157 | 83.403 | 83.938 | +4.25% | +0.26% | 0.82x | 1.6 | 2026-12-19T07:46:18.652247+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SOL/USD | 60.26 | 81.160 | 85.354 | +4.45% | +0.08% | 0.54x | 1.7 | 2026-12-19T07:46:18.652247+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 455.29 | 78.736 | 62.691 | +2.93% | +0.21% | 61.96x | 0.2 | 2026-12-19T07:46:18.652247+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | ETH/USD | 1569.22 | 77.690 | 80.212 | +3.61% | +0.24% | 0.63x | 0.1 | 2026-12-19T07:46:18.652247+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.751 | 176.5109 | +0.22% | 0.83x |
| 2 | NIGHT/USD | 95.818 | 0.03954 | +0.18% | 0.33x |
| 3 | PEPE/USD | 92.701 | 4.201e-06 | +0.19% | 0.22x |
| 4 | SOL/USD | 85.354 | 60.26 | +0.08% | 0.54x |
| 5 | SUI/USD | 83.938 | 0.6157 | +0.26% | 0.82x |
| 6 | NEAR/USD | 80.521 | 2.4412 | +0.17% | 1.26x |
| 7 | ETH/USD | 80.212 | 1569.22 | +0.24% | 0.63x |
| 8 | XRP/USD | 77.719 | 0.79525 | +0.33% | 3.13x |
| 9 | XDG/USD | 75.916 | 0.0498784 | +0.16% | 5.99x |
| 10 | XBT/USD | 75.801 | 47058.8 | -0.12% | 4.11x |
| 11 | LTC/USD | 74.795 | 43.1 | +0.05% | 3.53x |
| 12 | BNB/USD | 62.691 | 455.29 | +0.21% | 61.96x |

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

- Persisted scans: 4661; predictions: 45796; observations: 2816661.
- Matured sampled outcomes across 1/6/24/48h: 135562; gap abstentions: 43723. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50460929488 · **Generation:** 4661 · **Legacy run:** 50460929488
**Main quote time:** 2026-12-19T07:46:25.267534+00:00 · **Legacy report time:** 2026-12-19T07:46:48.385540+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 176.5109 | 96.10 | +0.22% | 0.83x | STRONG 78/100 | HIGH 62/100 | Watch |
| 2 | XRP/USD ⭐ | 0.79525 | 94.38 | +0.33% | 3.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0498784 | 91.70 | +0.16% | 5.99x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 47058.8 | 90.21 | -0.12% | 4.11x | STRONG 75/100 | HIGH 61/100 | Watch |
| 5 | LTC/USD | 43.1 | 90.03 | +0.05% | 3.53x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | NIGHT/USD | 0.03954 | 89.98 | +0.18% | 0.33x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEPE/USD | 4.201e-06 | 85.83 | +0.19% | 0.22x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 8 | NEAR/USD ⭐ | 2.4412 | 84.02 | +0.17% | 1.26x | STRONG 77/100 | HIGH 55/100 | Watch |
| 9 | SUI/USD | 0.6157 | 83.40 | +0.26% | 0.82x | STRONG 72/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD | 60.26 | 81.16 | +0.08% | 0.54x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD ⭐ | 455.29 | 78.74 | +0.21% | 61.96x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | ETH/USD | 1569.22 | 77.69 | +0.24% | 0.63x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0498852 | 100.00 | +0.16% | 5.99x | 8275 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.79512 | 99.31 | +0.33% | 3.13x | 45020 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.44 | 96.59 | +0.17% | 1.26x | 15369 | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | BNB/USD ⭐ | 455.29 | 87.74 | +0.21% | 61.96x | 4372 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XRP/USD, XDG/USD, NEAR/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
