# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T15:16:31.394612+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47665700833
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 64e22eda97d8c3933bfd96d6656dffdb121a56f6 (atomic ledger/results publication)
**Ledger generation:** 3261 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 46140 | 109.681 | 99.989 | +7.23% | +0.30% | 1.82x | 0.0 | 2026-12-06T15:16:24.868490+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0484678 | 105.789 | 99.938 | +8.94% | +0.33% | 1.42x | 0.1 | 2026-12-06T15:16:24.868490+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1429.54 | 103.520 | 99.965 | +7.66% | +0.28% | 1.21x | 0.1 | 2026-12-06T15:16:24.868490+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04555 | 101.418 | 86.088 | +5.59% | +0.07% | 4.43x | 2.2 | 2026-12-06T15:16:24.868490+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 5 | AVAX/USD | 5.637 | 101.214 | 84.702 | +5.42% | +0.30% | 2.55x | 3.5 | 2026-12-06T15:16:24.868490+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 61.44 | 98.180 | 99.186 | +8.65% | +0.54% | 0.63x | 1.6 | 2026-12-06T15:16:24.868490+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | INJ/USD | 5.404 | 95.441 | 96.294 | +10.76% | +0.43% | 0.70x | 7.4 | 2026-12-06T15:16:24.868490+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5945 | 94.657 | 95.118 | +5.97% | +0.52% | 0.69x | 3.4 | 2026-12-06T15:16:24.868490+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TAO/USD | 155.4795 | 94.540 | 91.458 | +7.88% | +0.71% | 0.95x | 17.1 | 2026-12-06T15:16:24.868490+00:00 | Not calibrated | STRONG 72/100 | HIGH 68/100 | Watch | WATCH |
| 10 | HYPE/USD | 61.91 | 90.875 | 91.287 | +5.41% | -0.45% | 1.18x | 3.2 | 2026-12-06T15:16:24.868490+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.9696 | 89.982 | 90.252 | +5.42% | +0.98% | 0.48x | 5.4 | 2026-12-06T15:16:24.868490+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 453.85 | 89.826 | 89.197 | +6.85% | +0.23% | 0.95x | 3.5 | 2026-12-06T15:16:24.868490+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46140 | +0.30% | 1.82x |
| 2 | ETH/USD | 99.965 | 1429.54 | +0.28% | 1.21x |
| 3 | XDG/USD | 99.938 | 0.0484678 | +0.33% | 1.42x |
| 4 | SOL/USD | 99.186 | 61.44 | +0.54% | 0.63x |
| 5 | INJ/USD | 96.294 | 5.404 | +0.43% | 0.70x |
| 6 | SUI/USD | 95.118 | 0.5945 | +0.52% | 0.69x |
| 7 | TAO/USD | 91.458 | 155.4795 | +0.71% | 0.95x |
| 8 | HYPE/USD | 91.287 | 61.91 | -0.45% | 1.18x |
| 9 | NEAR/USD | 90.252 | 2.9696 | +0.98% | 0.48x |
| 10 | BNB/USD | 89.197 | 453.85 | +0.23% | 0.95x |
| 11 | NIGHT/USD | 86.088 | 0.04555 | +0.07% | 4.43x |
| 12 | AVAX/USD | 84.702 | 5.637 | +0.30% | 2.55x |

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

- Persisted scans: 3261; predictions: 30093; observations: 1977773.
- Matured sampled outcomes across 1/6/24/48h: 84492; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 546 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47665700833 · **Generation:** 3261 · **Legacy run:** 47665700833
**Main quote time:** 2026-12-06T15:16:31.394612+00:00 · **Legacy report time:** 2026-12-06T15:16:57.513384+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 46140 | 109.68 | +0.30% | 1.82x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0484678 | 105.79 | +0.33% | 1.42x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1429.54 | 103.52 | +0.28% | 1.21x | STRONG 95/100 | HIGH 62/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.04555 | 101.42 | +0.07% | 4.43x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | AVAX/USD ⭐ | 5.637 | 101.21 | +0.30% | 2.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD | 61.44 | 98.18 | +0.54% | 0.63x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 7 | INJ/USD | 5.404 | 95.44 | +0.43% | 0.70x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.5945 | 94.66 | +0.52% | 0.69x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 9 | TAO/USD | 155.4795 | 94.54 | +0.71% | 0.95x | STRONG 72/100 | HIGH 68/100 | Watch |
| 10 | HYPE/USD | 61.91 | 90.87 | -0.45% | 1.18x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 11 | NEAR/USD | 2.9696 | 89.98 | +0.98% | 0.48x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 453.85 | 89.83 | +0.23% | 0.95x | STRONG 75/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1429.6 | 100.00 | +0.28% | 1.21x | 73649 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD ⭐ | 46159.9 | 100.00 | +0.30% | 1.82x | 240348 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0484971 | 100.00 | +0.33% | 1.42x | 19678 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.04555 | 99.65 | +0.07% | 4.43x | 32920 | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | AVAX/USD ⭐ | 5.641 | 92.57 | +0.30% | 2.55x | 7779 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XBT/USD, XDG/USD, ETH/USD, NIGHT/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
