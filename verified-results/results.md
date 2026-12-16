# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T02:13:28.779281+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49699004531
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6e6c0abe204f89a0a0a1d3d3b01cd14683b444c5 (atomic ledger/results publication)
**Ledger generation:** 4323 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 41.29 | 73.669 | 64.299 | +1.67% | +0.49% | 1.69x | 4.8 | 2026-12-16T02:13:20.775858+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZRX/USD | 0.06734 | 71.002 | 62.808 | +8.06% | +1.30% | 1.17x | 26.8 | 2026-12-16T02:13:20.775858+00:00 | Not calibrated | MODERATE 61/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | AVAX/USD | 5.555 | 62.712 | 47.172 | +1.18% | +0.11% | 2.58x | 1.8 | 2026-12-16T02:13:20.775858+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5348 | 62.518 | 61.339 | +1.04% | +0.36% | 0.94x | 1.9 | 2026-12-16T02:13:20.775858+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.3516 | 56.893 | 59.698 | +0.88% | +0.23% | 0.60x | 3.0 | 2026-12-16T02:13:20.775858+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XBT/USD | 44508.2 | 54.773 | 59.253 | +0.61% | +0.16% | 0.47x | 0.0 | 2026-12-16T02:13:20.775858+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1383.39 | 54.393 | 56.641 | +0.31% | +0.00% | 0.77x | 1.0 | 2026-12-16T02:13:20.775858+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TAO/USD | 145.7422 | 53.038 | 57.842 | +0.92% | +0.40% | 0.32x | 7.2 | 2026-12-16T02:13:20.775858+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ZEC/USD | 622.57 | 52.836 | 57.624 | +0.90% | +0.65% | 0.20x | 7.4 | 2026-12-16T02:13:20.775858+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 55.01 | 51.964 | 56.517 | +0.35% | +0.15% | 0.47x | 1.8 | 2026-12-16T02:13:20.775858+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LINK/USD | 6.96919 | 51.830 | 57.005 | +0.67% | +0.40% | 0.28x | 3.2 | 2026-12-16T02:13:20.775858+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XLM/USD | 0.117121 | 50.614 | 50.752 | +0.45% | +0.22% | 0.87x | 3.6 | 2026-12-16T02:13:20.775858+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 64.299 | 41.29 | +0.49% | 1.69x |
| 2 | ZRX/USD | 62.808 | 0.06734 | +1.30% | 1.17x |
| 3 | SUI/USD | 61.339 | 0.5348 | +0.36% | 0.94x |
| 4 | NEAR/USD | 59.698 | 2.3516 | +0.23% | 0.60x |
| 5 | XBT/USD | 59.253 | 44508.2 | +0.16% | 0.47x |
| 6 | TAO/USD | 57.842 | 145.7422 | +0.40% | 0.32x |
| 7 | ZEC/USD | 57.624 | 622.57 | +0.65% | 0.20x |
| 8 | LINK/USD | 57.005 | 6.96919 | +0.40% | 0.28x |
| 9 | ETH/USD | 56.641 | 1383.39 | +0.00% | 0.77x |
| 10 | SOL/USD | 56.517 | 55.01 | +0.15% | 0.47x |
| 11 | XLM/USD | 50.752 | 0.117121 | +0.22% | 0.87x |
| 12 | AVAX/USD | 47.172 | 5.555 | +0.11% | 2.58x |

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

- Persisted scans: 4323; predictions: 41770; observations: 2613935.
- Matured sampled outcomes across 1/6/24/48h: 123239; gap abstentions: 38838. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49699004531 · **Generation:** 4323 · **Legacy run:** 49699004531
**Main quote time:** 2026-12-16T02:13:28.779281+00:00 · **Legacy report time:** 2026-12-16T02:13:52.798782+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 41.29 | 73.67 | +0.49% | 1.69x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 2 | ZRX/USD ⭐ | 0.06734 | 71.00 | +1.30% | 1.17x | STRONG 71/100 | EXTREME 86/100 | Do nothing |
| 3 | AVAX/USD | 5.555 | 62.71 | +0.11% | 2.58x | STRONG 76/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD | 0.5348 | 62.52 | +0.36% | 0.94x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 5 | NEAR/USD | 2.3516 | 56.89 | +0.23% | 0.60x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 6 | XBT/USD | 44508.2 | 54.77 | +0.16% | 0.47x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1383.39 | 54.39 | +0.00% | 0.77x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 8 | TAO/USD | 145.7422 | 53.04 | +0.40% | 0.32x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | ZEC/USD | 622.57 | 52.84 | +0.65% | 0.20x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 55.01 | 51.96 | +0.15% | 0.47x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | LINK/USD | 6.96919 | 51.83 | +0.40% | 0.28x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | XLM/USD | 0.117121 | 50.61 | +0.22% | 0.87x | MODERATE 55/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZRX/USD ⭐ | 0.06684 | 69.78 | +1.30% | 1.17x | 1975 | STRONG 70/100 | EXTREME 86/100 | Do nothing |
| 2 | LTC/USD ⭐ | 41.26 | 65.74 | +0.49% | 1.69x | 18103 | STRONG 88/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LTC/USD, ZRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
