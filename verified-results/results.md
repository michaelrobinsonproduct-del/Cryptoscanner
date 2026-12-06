# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T11:07:19.839116+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47641827356
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 1dd6cdd5fdfc13a96bcd03225e476a1eb9abc347 (atomic ledger/results publication)
**Ledger generation:** 3235 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.404 | 101.790 | 89.798 | +10.76% | +1.79% | 1.30x | 20.4 | 2026-12-06T11:07:11.746536+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Watch | WATCH |
| 2 | BCH/USD | 173.1 | 100.734 | 88.582 | +9.65% | +0.16% | 2.14x | 7.5 | 2026-12-06T11:07:11.746536+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 62.39 | 98.712 | 96.217 | +6.23% | +0.21% | 1.15x | 4.8 | 2026-12-06T11:07:11.746536+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ETH/USD | 1418.84 | 98.005 | 96.087 | +6.85% | +0.59% | 0.90x | 7.8 | 2026-12-06T11:07:11.746536+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SOL/USD | 60.07 | 97.894 | 96.075 | +6.22% | +0.62% | 0.87x | 5.0 | 2026-12-06T11:07:11.746536+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 6 | TAO/USD | 152.682 | 95.754 | 96.544 | +5.94% | +0.39% | 0.73x | 0.0 | 2026-12-06T11:07:11.746536+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.202e-06 | 94.615 | 90.690 | +6.52% | +0.09% | 1.35x | 9.4 | 2026-12-06T11:07:11.746536+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5817 | 94.136 | 79.106 | +3.69% | +1.22% | 1.89x | 3.4 | 2026-12-06T11:07:11.746536+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | XBT/USD | 45274.1 | 93.116 | 90.716 | +5.22% | +0.95% | 0.76x | 1.7 | 2026-12-06T11:07:11.746536+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ARB/USD | 0.1109 | 92.449 | 80.283 | +9.48% | +1.56% | 1.44x | 27.2 | 2026-12-06T11:07:11.746536+00:00 | Not calibrated | STRONG 81/100 | HIGH 67/100 | Watch | WATCH |
| 11 | AAVE/USD | 82.12 | 90.201 | 86.075 | +7.67% | +0.68% | 1.07x | 7.3 | 2026-12-06T11:07:11.746536+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 12 | UNI/USD | 3.9302 | 90.026 | 84.940 | +4.95% | +0.15% | 1.44x | 9.4 | 2026-12-06T11:07:11.746536+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.544 | 152.682 | +0.39% | 0.73x |
| 2 | HYPE/USD | 96.217 | 62.39 | +0.21% | 1.15x |
| 3 | ETH/USD | 96.087 | 1418.84 | +0.59% | 0.90x |
| 4 | SOL/USD | 96.075 | 60.07 | +0.62% | 0.87x |
| 5 | XBT/USD | 90.716 | 45274.1 | +0.95% | 0.76x |
| 6 | PEPE/USD | 90.690 | 3.202e-06 | +0.09% | 1.35x |
| 7 | INJ/USD | 89.798 | 5.404 | +1.79% | 1.30x |
| 8 | BCH/USD | 88.582 | 173.1 | +0.16% | 2.14x |
| 9 | AAVE/USD | 86.075 | 82.12 | +0.68% | 1.07x |
| 10 | UNI/USD | 84.940 | 3.9302 | +0.15% | 1.44x |
| 11 | ARB/USD | 80.283 | 0.1109 | +1.56% | 1.44x |
| 12 | SUI/USD | 79.106 | 0.5817 | +1.22% | 1.89x |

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

- Persisted scans: 3235; predictions: 29781; observations: 1961991.
- Matured sampled outcomes across 1/6/24/48h: 83513; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 519 (sampled only; not a success-rate estimate).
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

**Writer:** 47641827356 · **Generation:** 3235 · **Legacy run:** 47641827356
**Main quote time:** 2026-12-06T11:07:19.839116+00:00 · **Legacy report time:** 2026-12-06T11:07:50.988378+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.404 | 101.79 | +1.79% | 1.30x | STRONG 95/100 | HIGH 67/100 | Watch |
| 2 | BCH/USD ⭐ | 173.1 | 100.73 | +0.16% | 2.14x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD ⭐ | 62.39 | 98.71 | +0.21% | 1.15x | STRONG 94/100 | HIGH 62/100 | Watch |
| 4 | ETH/USD | 1418.84 | 98.00 | +0.59% | 0.90x | STRONG 79/100 | HIGH 62/100 | Watch |
| 5 | SOL/USD | 60.07 | 97.89 | +0.62% | 0.87x | STRONG 79/100 | HIGH 62/100 | Watch |
| 6 | TAO/USD | 152.682 | 95.75 | +0.39% | 0.73x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEPE/USD ⭐ | 3.202e-06 | 94.61 | +0.09% | 1.35x | STRONG 92/100 | HIGH 55/100 | Watch |
| 8 | SUI/USD ⭐ | 0.5817 | 94.14 | +1.22% | 1.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | XBT/USD | 45274.1 | 93.12 | +0.95% | 0.76x | STRONG 77/100 | HIGH 62/100 | Watch |
| 10 | ARB/USD ⭐ | 0.1109 | 92.45 | +1.56% | 1.44x | STRONG 91/100 | HIGH 67/100 | Watch |
| 11 | AAVE/USD ⭐ | 82.12 | 90.20 | +0.68% | 1.07x | STRONG 90/100 | HIGH 62/100 | Watch |
| 12 | UNI/USD ⭐ | 3.9302 | 90.03 | +0.15% | 1.44x | STRONG 90/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.9379 | 97.65 | +1.55% | 3.90x | 36610 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5817 | 93.18 | +1.22% | 1.89x | 21145 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 62.37 | 91.59 | +0.21% | 1.15x | 44548 | STRONG 91/100 | HIGH 62/100 | Watch |
| 4 | INJ/USD ⭐ | 5.383 | 91.59 | +1.79% | 1.30x | 23128 | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | ARB/USD ⭐ | 0.1107 | 87.74 | +1.56% | 1.44x | 5488 | STRONG 99/100 | HIGH 55/100 | Watch |
| 6 | UNI/USD ⭐ | 3.9302 | 87.18 | +0.15% | 1.44x | 19836 | STRONG 89/100 | HIGH 55/100 | Watch |
| 7 | BCH/USD ⭐ | 172.71 | 85.40 | +0.16% | 2.14x | 8350 | STRONG 98/100 | HIGH 55/100 | Watch |
| 8 | AAVE/USD ⭐ | 82.02 | 83.98 | +0.68% | 1.07x | 8954 | STRONG 87/100 | HIGH 62/100 | Watch |
| 9 | PEPE/USD ⭐ | 3.199e-06 | 83.88 | +0.09% | 1.35x | 10110 | STRONG 82/100 | HIGH 61/100 | Watch |

**Same-run overlap:** INJ/USD, BCH/USD, HYPE/USD, PEPE/USD, SUI/USD, ARB/USD, AAVE/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
