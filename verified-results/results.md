# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T11:48:10.719901+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47813078483
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ac1a08b2703f28e70332bc07ccd3e53f4b57401b (atomic ledger/results publication)
**Ledger generation:** 3383 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 315 | 101.693 | 85.930 | +5.62% | +0.15% | 3.32x | 16.9 | 2026-12-07T11:48:04.407977+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.632e-06 | 86.688 | 72.644 | +3.51% | -0.19% | 2.75x | 13.8 | 2026-12-07T11:48:04.407977+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 3 | XDG/USD | 0.049719 | 80.496 | 63.336 | +1.47% | +0.43% | 3.16x | 3.9 | 2026-12-07T11:48:04.407977+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1472.86 | 72.689 | 75.594 | +2.95% | +0.18% | 0.62x | 0.1 | 2026-12-07T11:48:04.407977+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 47407.9 | 71.765 | 68.546 | +2.20% | +0.23% | 1.21x | 3.8 | 2026-12-07T11:48:04.407977+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04604 | 71.372 | 51.579 | +1.45% | +0.96% | 4.54x | 4.3 | 2026-12-07T11:48:04.407977+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XRP/USD | 0.79738 | 71.079 | 77.259 | +3.66% | +0.24% | 0.26x | 6.8 | 2026-12-07T11:48:04.407977+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 61.95 | 65.788 | 62.543 | +1.31% | +0.71% | 0.97x | 3.2 | 2026-12-07T11:48:04.407977+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XLM/USD | 0.122304 | 64.165 | 65.630 | +2.21% | -0.40% | 1.05x | 7.6 | 2026-12-07T11:48:04.407977+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 10 | LTC/USD | 35.02 | 56.172 | 60.435 | +0.98% | +0.54% | 0.30x | 2.9 | 2026-12-07T11:48:04.407977+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.265828 | 55.183 | 59.020 | +0.76% | -0.02% | 0.63x | 2.7 | 2026-12-07T11:48:04.407977+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5897 | 53.616 | 57.851 | +0.53% | -0.05% | 0.60x | 1.7 | 2026-12-07T11:48:04.407977+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 85.930 | 315 | +0.15% | 3.32x |
| 2 | XRP/USD | 77.259 | 0.79738 | +0.24% | 0.26x |
| 3 | ETH/USD | 75.594 | 1472.86 | +0.18% | 0.62x |
| 4 | PEPE/USD | 72.644 | 3.632e-06 | -0.19% | 2.75x |
| 5 | XBT/USD | 68.546 | 47407.9 | +0.23% | 1.21x |
| 6 | XLM/USD | 65.630 | 0.122304 | -0.40% | 1.05x |
| 7 | XDG/USD | 63.336 | 0.049719 | +0.43% | 3.16x |
| 8 | SOL/USD | 62.543 | 61.95 | +0.71% | 0.97x |
| 9 | LTC/USD | 60.435 | 35.02 | +0.54% | 0.30x |
| 10 | TRX/USD | 59.020 | 0.265828 | -0.02% | 0.63x |
| 11 | SUI/USD | 57.851 | 0.5897 | -0.05% | 0.60x |
| 12 | NIGHT/USD | 51.579 | 0.04604 | +0.96% | 4.54x |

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

- Persisted scans: 3383; predictions: 31520; observations: 2051928.
- Matured sampled outcomes across 1/6/24/48h: 89561; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 613 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47813078483 · **Generation:** 3383 · **Legacy run:** 47813078483
**Main quote time:** 2026-12-07T11:48:10.719901+00:00 · **Legacy report time:** 2026-12-07T11:48:41.241084+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 315 | 101.69 | +0.15% | 3.32x | STRONG 100/100 | HIGH 61/100 | Watch |
| 2 | PEPE/USD | 3.632e-06 | 86.69 | -0.19% | 2.75x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 3 | XDG/USD ⭐ | 0.049719 | 80.50 | +0.43% | 3.16x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD | 1472.86 | 72.69 | +0.18% | 0.62x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD ⭐ | 47407.9 | 71.76 | +0.23% | 1.21x | STRONG 81/100 | HIGH 62/100 | Watch |
| 6 | NIGHT/USD | 0.04604 | 71.37 | +0.96% | 4.54x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | XRP/USD | 0.79738 | 71.08 | +0.24% | 0.26x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 61.95 | 65.79 | +0.71% | 0.97x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 9 | XLM/USD | 0.122304 | 64.17 | -0.40% | 1.05x | WEAK 42/100 | HIGH 68/100 | Watch |
| 10 | LTC/USD | 35.02 | 56.17 | +0.54% | 0.30x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.265828 | 55.18 | -0.02% | 0.63x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SUI/USD | 0.5897 | 53.62 | -0.05% | 0.60x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 315 | 98.29 | +0.15% | 3.32x | 12386 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0497767 | 76.60 | +0.43% | 3.16x | 14759 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AKE/USD | 0.00051259 | 76.44 | +0.98% | 1.50x | 5923 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 4 | XBT/USD ⭐ | 47478.2 | 76.26 | +0.23% | 1.21x | 187556 | STRONG 83/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, XDG/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
