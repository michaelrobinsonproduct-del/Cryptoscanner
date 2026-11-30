# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T01:19:22.019972+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46333690572
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 0a4d2001a4c1a8cdacf05394ed45ad8f8cdc18a1 (atomic ledger/results publication)
**Ledger generation:** 2378 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 779.97 | 103.107 | 80.005 | +3.94% | +1.62% | 11.38x | 5.1 | 2026-11-30T01:19:15.226211+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 60306.3 | 68.663 | 59.105 | +0.59% | +0.10% | 1.90x | 0.0 | 2026-11-30T01:19:15.226211+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6601 | 64.882 | 58.289 | +0.69% | +0.26% | 1.53x | 3.0 | 2026-11-30T01:19:15.226211+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1664.41 | 63.583 | 59.146 | +0.60% | +0.16% | 1.37x | 0.1 | 2026-11-30T01:19:15.226211+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.943 | 62.913 | 58.018 | +0.56% | +0.18% | 1.40x | 1.8 | 2026-11-30T01:19:15.226211+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.544e-06 | 62.327 | 60.666 | +2.10% | +1.28% | 0.52x | 2.8 | 2026-11-30T01:19:15.226211+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 71.82 | 59.248 | 59.212 | +0.70% | +0.36% | 0.82x | 1.4 | 2026-11-30T01:19:15.226211+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TAO/USD | 186.3098 | 58.912 | 55.843 | +0.57% | +0.41% | 1.10x | 6.3 | 2026-11-30T01:19:15.226211+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.9976 | 58.661 | 62.973 | +1.47% | +0.49% | 0.32x | 4.7 | 2026-11-30T01:19:15.226211+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | WLD/USD | 0.2442 | 57.585 | 39.697 | +1.20% | +0.58% | 2.63x | 4.1 | 2026-11-30T01:19:15.226211+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 11 | LTC/USD | 43.73 | 54.876 | 47.250 | +0.30% | +0.11% | 1.71x | 2.3 | 2026-11-30T01:19:15.226211+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0576572 | 52.189 | 55.745 | +0.38% | +0.23% | 0.53x | 0.4 | 2026-11-30T01:19:15.226211+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 80.005 | 779.97 | +1.62% | 11.38x |
| 2 | NEAR/USD | 62.973 | 2.9976 | +0.49% | 0.32x |
| 3 | PEPE/USD | 60.666 | 3.544e-06 | +1.28% | 0.52x |
| 4 | SOL/USD | 59.212 | 71.82 | +0.36% | 0.82x |
| 5 | ETH/USD | 59.146 | 1664.41 | +0.16% | 1.37x |
| 6 | XBT/USD | 59.105 | 60306.3 | +0.10% | 1.90x |
| 7 | SUI/USD | 58.289 | 0.6601 | +0.26% | 1.53x |
| 8 | XRP/USD | 58.018 | 0.943 | +0.18% | 1.40x |
| 9 | TAO/USD | 55.843 | 186.3098 | +0.41% | 1.10x |
| 10 | XDG/USD | 55.745 | 0.0576572 | +0.23% | 0.53x |
| 11 | LTC/USD | 47.250 | 43.73 | +0.11% | 1.71x |
| 12 | WLD/USD | 39.697 | 0.2442 | +0.58% | 2.63x |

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

- Persisted scans: 2378; predictions: 20897; observations: 1440616.
- Matured sampled outcomes across 1/6/24/48h: 53518; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46333690572 · **Generation:** 2378 · **Legacy run:** 46333690572
**Main quote time:** 2026-11-30T01:19:22.019972+00:00 · **Legacy report time:** 2026-11-30T01:20:26.315803+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 779.97 | 103.11 | +1.62% | 11.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 60306.3 | 68.66 | +0.10% | 1.90x | STRONG 79/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD | 0.6601 | 64.88 | +0.26% | 1.53x | STRONG 77/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD | 1664.41 | 63.58 | +0.16% | 1.37x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.943 | 62.91 | +0.18% | 1.40x | STRONG 76/100 | HIGH 55/100 | Watch |
| 6 | PEPE/USD ⭐ | 3.544e-06 | 62.33 | +1.28% | 0.52x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD ⭐ | 71.82 | 59.25 | +0.36% | 0.82x | STRONG 70/100 | HIGH 62/100 | Watch |
| 8 | TAO/USD | 186.3098 | 58.91 | +0.41% | 1.10x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 9 | NEAR/USD ⭐ | 2.9976 | 58.66 | +0.49% | 0.32x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 10 | WLD/USD | 0.2442 | 57.58 | +0.58% | 2.63x | STRONG 84/100 | HIGH 60/100 | Watch |
| 11 | LTC/USD ⭐ | 43.73 | 54.88 | +0.11% | 1.71x | STRONG 72/100 | HIGH 55/100 | Watch |
| 12 | XDG/USD ⭐ | 0.0576572 | 52.19 | +0.23% | 0.53x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 781.39 | 97.25 | +1.83% | 2.27x | 24809 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.9983 | 78.63 | +1.12% | 4.14x | 12777 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 60308.3 | 65.11 | +0.44% | 2.18x | 143119 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD ⭐ | 3.534e-06 | 64.21 | +0.68% | 3.80x | 8185 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.94314 | 60.11 | +0.36% | 1.30x | 20893 | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD ⭐ | 71.77 | 60.03 | +0.55% | 1.40x | 38569 | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0576587 | 56.89 | +0.53% | 1.10x | 7822 | STRONG 73/100 | HIGH 62/100 | Watch |
| 8 | XTZ/USD | 0.22675 | 53.53 | +0.54% | 2.47x | 1963 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 9 | LTC/USD ⭐ | 43.73 | 51.47 | +0.32% | 2.18x | 10331 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 10 | ADA/USD | 0.144863 | 49.47 | +0.63% | 1.08x | 9337 | MODERATE 60/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, XBT/USD, XRP/USD, PEPE/USD, SOL/USD, NEAR/USD, LTC/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
