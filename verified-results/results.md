# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T11:12:16.565014+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52098973693
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8785aa66b8b12cd234653bd6b938819b01cd2151 (atomic ledger/results publication)
**Ledger generation:** 5566 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06448 | 86.807 | 70.433 | +5.69% | +1.59% | 1.84x | 15.5 | 2026-12-27T11:12:09.764705+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1591.6 | 72.268 | 60.948 | +0.85% | +0.17% | 2.05x | 0.1 | 2026-12-27T11:12:09.764705+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10887 | 71.343 | 55.101 | +2.55% | +0.25% | 5.65x | 6.4 | 2026-12-27T11:12:09.764705+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NIGHT/USD | 0.03904 | 63.981 | 50.898 | +1.83% | -0.38% | 5.13x | 2.6 | 2026-12-27T11:12:09.764705+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | UNI/USD | 4.6279 | 60.911 | 50.115 | +1.85% | -0.25% | 2.21x | 8.0 | 2026-12-27T11:12:09.764705+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 49737 | 59.229 | 61.222 | +0.89% | +0.11% | 0.75x | 0.0 | 2026-12-27T11:12:09.764705+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 60.29 | 54.901 | 58.493 | +0.62% | +0.10% | 0.59x | 1.7 | 2026-12-27T11:12:09.764705+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | CC/USD | 0.09106 | 54.154 | 37.724 | +0.86% | +0.29% | 4.49x | 4.4 | 2026-12-27T11:12:09.764705+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 9 | SUI/USD | 0.575 | 52.600 | 46.952 | +0.84% | +0.17% | 1.48x | 1.7 | 2026-12-27T11:12:09.764705+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TRX/USD | 0.28722 | 48.106 | 36.123 | +0.53% | +0.05% | 2.17x | 1.6 | 2026-12-27T11:12:09.764705+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 11 | LTC/USD | 42.44 | 46.207 | 47.331 | +0.62% | -0.02% | 0.90x | 2.4 | 2026-12-27T11:12:09.764705+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | LINK/USD | 7.86592 | 43.440 | 39.565 | +0.64% | +0.02% | 1.38x | 2.8 | 2026-12-27T11:12:09.764705+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 70.433 | 0.06448 | +1.59% | 1.84x |
| 2 | XBT/USD | 61.222 | 49737 | +0.11% | 0.75x |
| 3 | ETH/USD | 60.948 | 1591.6 | +0.17% | 2.05x |
| 4 | SOL/USD | 58.493 | 60.29 | +0.10% | 0.59x |
| 5 | ALGO/USD | 55.101 | 0.10887 | +0.25% | 5.65x |
| 6 | NIGHT/USD | 50.898 | 0.03904 | -0.38% | 5.13x |
| 7 | UNI/USD | 50.115 | 4.6279 | -0.25% | 2.21x |
| 8 | LTC/USD | 47.331 | 42.44 | -0.02% | 0.90x |
| 9 | SUI/USD | 46.952 | 0.575 | +0.17% | 1.48x |
| 10 | LINK/USD | 39.565 | 7.86592 | +0.02% | 1.38x |
| 11 | CC/USD | 37.724 | 0.09106 | +0.29% | 4.49x |
| 12 | TRX/USD | 36.123 | 0.28722 | +0.05% | 2.17x |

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

- Persisted scans: 5566; predictions: 53668; observations: 3361159.
- Matured sampled outcomes across 1/6/24/48h: 162663; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52098973693 · **Generation:** 5566 · **Legacy run:** 52098973693
**Main quote time:** 2026-12-27T11:12:16.565014+00:00 · **Legacy report time:** 2026-12-27T11:12:49.028800+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06448 | 86.81 | +1.59% | 1.84x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1591.6 | 72.27 | +0.17% | 2.05x | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.10887 | 71.34 | +0.25% | 5.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD | 0.03904 | 63.98 | -0.38% | 5.13x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | UNI/USD | 4.6279 | 60.91 | -0.25% | 2.21x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 49737 | 59.23 | +0.11% | 0.75x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 60.29 | 54.90 | +0.10% | 0.59x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | CC/USD | 0.09106 | 54.15 | +0.29% | 4.49x | STRONG 82/100 | HIGH 60/100 | Watch |
| 9 | SUI/USD ⭐ | 0.575 | 52.60 | +0.17% | 1.48x | STRONG 71/100 | HIGH 55/100 | Watch |
| 10 | TRX/USD | 0.28722 | 48.11 | +0.05% | 2.17x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 11 | LTC/USD | 42.44 | 46.21 | -0.02% | 0.90x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 12 | LINK/USD | 7.86592 | 43.44 | +0.02% | 1.38x | MODERATE 57/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06438 | 83.17 | +1.59% | 1.84x | 6500 | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10887 | 67.95 | +0.25% | 5.65x | 4358 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1591.96 | 67.10 | +0.17% | 2.05x | 27675 | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5753 | 53.85 | +0.17% | 1.48x | 3462 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** STRK/USD, ETH/USD, ALGO/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
