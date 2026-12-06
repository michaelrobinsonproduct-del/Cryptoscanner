# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T16:57:50.422812+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47675875169
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 868183dc39f789eea2fe231b1fcf1ed062375ada (atomic ledger/results publication)
**Ledger generation:** 3271 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 12s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0492131 | 100.870 | 99.929 | +10.61% | -0.89% | 1.54x | 0.1 | 2026-12-06T16:57:38.317570+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1452.59 | 96.600 | 99.966 | +9.39% | -0.14% | 0.73x | 0.1 | 2026-12-06T16:57:38.317570+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | DRV/USD | 0.36 | 95.646 | 80.827 | +9.23% | -0.04% | 2.56x | 0.3 | 2026-12-06T16:57:38.317570+00:00 | Not calibrated | STRONG 78/100 | HIGH 66/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.9965 | 93.906 | 97.294 | +6.38% | -0.24% | 0.78x | 4.7 | 2026-12-06T16:57:38.317570+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XBT/USD | 46691.4 | 93.438 | 99.989 | +8.51% | -0.25% | 0.47x | 0.0 | 2026-12-06T16:57:38.317570+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SOL/USD | 62.39 | 91.148 | 99.199 | +10.33% | -0.94% | 0.66x | 1.6 | 2026-12-06T16:57:38.317570+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | HYPE/USD | 61.89 | 91.077 | 91.856 | +5.38% | -0.56% | 1.20x | 1.6 | 2026-12-06T16:57:38.317570+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 8 | LTC/USD | 33.98 | 90.154 | 91.307 | +5.40% | -0.88% | 1.32x | 2.9 | 2026-12-06T16:57:38.317570+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ADA/USD | 0.129683 | 89.325 | 95.263 | +6.25% | -0.59% | 0.70x | 6.9 | 2026-12-06T16:57:38.317570+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XRP/USD | 0.77865 | 88.105 | 93.836 | +5.64% | -0.53% | 0.69x | 1.3 | 2026-12-06T16:57:38.317570+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | TAO/USD | 157.9753 | 87.088 | 97.589 | +9.61% | -1.13% | 0.52x | 4.8 | 2026-12-06T16:57:38.317570+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5959 | 85.863 | 96.028 | +6.22% | -0.82% | 0.39x | 5.0 | 2026-12-06T16:57:38.317570+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46691.4 | -0.25% | 0.47x |
| 2 | ETH/USD | 99.966 | 1452.59 | -0.14% | 0.73x |
| 3 | XDG/USD | 99.929 | 0.0492131 | -0.89% | 1.54x |
| 4 | SOL/USD | 99.199 | 62.39 | -0.94% | 0.66x |
| 5 | TAO/USD | 97.589 | 157.9753 | -1.13% | 0.52x |
| 6 | NEAR/USD | 97.294 | 2.9965 | -0.24% | 0.78x |
| 7 | SUI/USD | 96.028 | 0.5959 | -0.82% | 0.39x |
| 8 | ADA/USD | 95.263 | 0.129683 | -0.59% | 0.70x |
| 9 | XRP/USD | 93.836 | 0.77865 | -0.53% | 0.69x |
| 10 | HYPE/USD | 91.856 | 61.89 | -0.56% | 1.20x |
| 11 | LTC/USD | 91.307 | 33.98 | -0.88% | 1.32x |
| 12 | DRV/USD | 80.827 | 0.36 | -0.04% | 2.56x |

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

- Persisted scans: 3271; predictions: 30213; observations: 1983843.
- Matured sampled outcomes across 1/6/24/48h: 84876; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 561 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47675875169 · **Generation:** 3271 · **Legacy run:** 47675875169
**Main quote time:** 2026-12-06T16:57:50.422812+00:00 · **Legacy report time:** 2026-12-06T16:58:22.171082+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0492131 | 100.87 | -0.89% | 1.54x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1452.59 | 96.60 | -0.14% | 0.73x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 3 | DRV/USD | 0.36 | 95.65 | -0.04% | 2.56x | STRONG 78/100 | HIGH 66/100 | Watch |
| 4 | NEAR/USD | 2.9965 | 93.91 | -0.24% | 0.78x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD | 46691.4 | 93.44 | -0.25% | 0.47x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 6 | SOL/USD | 62.39 | 91.15 | -0.94% | 0.66x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 7 | HYPE/USD | 61.89 | 91.08 | -0.56% | 1.20x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 8 | LTC/USD | 33.98 | 90.15 | -0.88% | 1.32x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | ADA/USD | 0.129683 | 89.32 | -0.59% | 0.70x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 10 | XRP/USD | 0.77865 | 88.10 | -0.53% | 0.69x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 11 | TAO/USD | 157.9753 | 87.09 | -1.13% | 0.52x | MODERATE 49/100 | VERY_HIGH 80/100 | Watch |
| 12 | SUI/USD | 0.5959 | 85.86 | -0.82% | 0.39x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
