# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T16:52:41.270335+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50104768343
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 72972286dc3cedd25e3a8d8b380fc2cac4563af7 (atomic ledger/results publication)
**Ledger generation:** 4509 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1474.22 | 113.216 | 99.966 | +8.49% | +0.48% | 2.08x | 0.1 | 2026-12-17T16:52:32.259146+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 161.3621 | 110.130 | 96.916 | +6.71% | -0.36% | 3.63x | 6.2 | 2026-12-17T16:52:32.259146+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0470543 | 101.464 | 89.078 | +6.88% | +0.62% | 1.93x | 0.2 | 2026-12-17T16:52:32.259146+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 57.57 | 100.077 | 98.342 | +6.32% | +0.42% | 0.96x | 1.7 | 2026-12-17T16:52:32.259146+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XLM/USD | 0.120021 | 99.087 | 91.751 | +5.82% | +0.72% | 1.37x | 7.4 | 2026-12-17T16:52:32.259146+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5747 | 96.631 | 99.128 | +9.07% | +0.92% | 0.29x | 1.7 | 2026-12-17T16:52:32.259146+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LINK/USD | 7.56689 | 94.300 | 98.221 | +8.78% | +0.26% | 0.48x | 3.6 | 2026-12-17T16:52:32.259146+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03458 | 93.737 | 92.826 | +6.37% | +0.41% | 0.89x | 5.8 | 2026-12-17T16:52:32.259146+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ADA/USD | 0.129513 | 91.489 | 98.455 | +7.52% | +0.29% | 0.16x | 3.1 | 2026-12-17T16:52:32.259146+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.77045 | 89.047 | 90.970 | +5.15% | +0.37% | 0.62x | 0.1 | 2026-12-17T16:52:32.259146+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AAVE/USD | 93.32 | 88.933 | 91.546 | +8.13% | +0.33% | 0.57x | 4.3 | 2026-12-17T16:52:32.259146+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04744 | 86.650 | 79.426 | +6.85% | +0.38% | 1.53x | 2.1 | 2026-12-17T16:52:32.259146+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1474.22 | +0.48% | 2.08x |
| 2 | SUI/USD | 99.128 | 0.5747 | +0.92% | 0.29x |
| 3 | ADA/USD | 98.455 | 0.129513 | +0.29% | 0.16x |
| 4 | SOL/USD | 98.342 | 57.57 | +0.42% | 0.96x |
| 5 | LINK/USD | 98.221 | 7.56689 | +0.26% | 0.48x |
| 6 | TAO/USD | 96.916 | 161.3621 | -0.36% | 3.63x |
| 7 | NIGHT/USD | 92.826 | 0.03458 | +0.41% | 0.89x |
| 8 | XLM/USD | 91.751 | 0.120021 | +0.72% | 1.37x |
| 9 | AAVE/USD | 91.546 | 93.32 | +0.33% | 0.57x |
| 10 | XRP/USD | 90.970 | 0.77045 | +0.37% | 0.62x |
| 11 | XDG/USD | 89.078 | 0.0470543 | +0.62% | 1.93x |
| 12 | HBAR/USD | 79.426 | 0.04744 | +0.38% | 1.53x |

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

- Persisted scans: 4509; predictions: 43980; observations: 2725400.
- Matured sampled outcomes across 1/6/24/48h: 130274; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50104768343 · **Generation:** 4509 · **Legacy run:** 50104768343
**Main quote time:** 2026-12-17T16:52:41.270335+00:00 · **Legacy report time:** 2026-12-17T16:53:20.528962+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1474.22 | 113.22 | +0.48% | 2.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 161.3621 | 110.13 | -0.36% | 3.63x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0470543 | 101.46 | +0.62% | 1.93x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD | 57.57 | 100.08 | +0.42% | 0.96x | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | XLM/USD ⭐ | 0.120021 | 99.09 | +0.72% | 1.37x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | SUI/USD | 0.5747 | 96.63 | +0.92% | 0.29x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 7 | LINK/USD | 7.56689 | 94.30 | +0.26% | 0.48x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 8 | NIGHT/USD | 0.03458 | 93.74 | +0.41% | 0.89x | STRONG 77/100 | HIGH 62/100 | Watch |
| 9 | ADA/USD | 0.129513 | 91.49 | +0.29% | 0.16x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.77045 | 89.05 | +0.37% | 0.62x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 11 | AAVE/USD | 93.32 | 88.93 | +0.33% | 0.57x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 12 | HBAR/USD | 0.04744 | 86.65 | +0.38% | 1.53x | STRONG 88/100 | HIGH 60/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1477.8 | 100.00 | +0.48% | 2.08x | 50834 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.04715 | 97.65 | +0.62% | 1.93x | 9342 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.120133 | 97.19 | +0.72% | 1.37x | 9096 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, XDG/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
