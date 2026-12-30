# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T14:05:03.110907+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52765058971
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6fe862b2876cbe9b5aecec63b66e066277cf1abd (atomic ledger/results publication)
**Ledger generation:** 5948 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.4692 | 103.429 | 97.161 | +8.32% | +0.32% | 1.47x | 5.7 | 2026-12-30T14:04:57.254031+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04303 | 95.575 | 90.757 | +5.44% | -0.48% | 1.72x | 4.6 | 2026-12-30T14:04:57.254031+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003522 | 95.302 | 89.263 | +7.48% | -0.06% | 1.63x | 11.4 | 2026-12-30T14:04:57.254031+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ZEC/USD | 956.39 | 94.286 | 97.437 | +10.59% | +0.08% | 0.65x | 5.1 | 2026-12-30T14:04:57.254031+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.11773 | 92.752 | 75.944 | +3.60% | +0.63% | 2.36x | 8.5 | 2026-12-30T14:04:57.254031+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ETH/USD | 1578.58 | 90.462 | 74.284 | +2.76% | +0.24% | 2.78x | 0.1 | 2026-12-30T14:04:57.254031+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | UNI/USD | 4.6963 | 78.470 | 76.568 | +4.06% | +0.14% | 1.12x | 6.0 | 2026-12-30T14:04:57.254031+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1258 | 77.442 | 79.768 | +7.71% | +0.16% | 0.69x | 8.0 | 2026-12-30T14:04:57.254031+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.75444 | 73.858 | 59.037 | +0.64% | -0.04% | 2.87x | 0.9 | 2026-12-30T14:04:57.254031+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XBT/USD | 48754.9 | 67.329 | 65.658 | +1.52% | +0.18% | 1.08x | 0.0 | 2026-12-30T14:04:57.254031+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SOL/USD | 60.36 | 65.825 | 66.684 | +1.79% | +0.08% | 0.87x | 1.7 | 2026-12-30T14:04:57.254031+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.852e-06 | 63.002 | 50.328 | +2.23% | -0.47% | 3.15x | 2.6 | 2026-12-30T14:04:57.254031+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.437 | 956.39 | +0.08% | 0.65x |
| 2 | NEAR/USD | 97.161 | 2.4692 | +0.32% | 1.47x |
| 3 | NIGHT/USD | 90.757 | 0.04303 | -0.48% | 1.72x |
| 4 | PENGU/USD | 89.263 | 0.003522 | -0.06% | 1.63x |
| 5 | ENA/USD | 79.768 | 0.1258 | +0.16% | 0.69x |
| 6 | UNI/USD | 76.568 | 4.6963 | +0.14% | 1.12x |
| 7 | ALGO/USD | 75.944 | 0.11773 | +0.63% | 2.36x |
| 8 | ETH/USD | 74.284 | 1578.58 | +0.24% | 2.78x |
| 9 | SOL/USD | 66.684 | 60.36 | +0.08% | 0.87x |
| 10 | XBT/USD | 65.658 | 48754.9 | +0.18% | 1.08x |
| 11 | XRP/USD | 59.037 | 0.75444 | -0.04% | 2.87x |
| 12 | PEPE/USD | 50.328 | 3.852e-06 | -0.47% | 3.15x |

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

- Persisted scans: 5948; predictions: 57406; observations: 3592075.
- Matured sampled outcomes across 1/6/24/48h: 175057; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52765058971 · **Generation:** 5948 · **Legacy run:** 52765058971
**Main quote time:** 2026-12-30T14:05:03.110907+00:00 · **Legacy report time:** 2026-12-30T14:05:38.198924+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.4692 | 103.43 | +0.32% | 1.47x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD | 0.04303 | 95.57 | -0.48% | 1.72x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | PENGU/USD | 0.003522 | 95.30 | -0.06% | 1.63x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 4 | ZEC/USD | 956.39 | 94.29 | +0.08% | 0.65x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 5 | ALGO/USD ⭐ | 0.11773 | 92.75 | +0.63% | 2.36x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1578.58 | 90.46 | +0.24% | 2.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | UNI/USD ⭐ | 4.6963 | 78.47 | +0.14% | 1.12x | STRONG 74/100 | HIGH 62/100 | Watch |
| 8 | ENA/USD | 0.1258 | 77.44 | +0.16% | 0.69x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.75444 | 73.86 | -0.04% | 2.87x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 10 | XBT/USD | 48754.9 | 67.33 | +0.18% | 1.08x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 11 | SOL/USD | 60.36 | 65.82 | +0.08% | 0.87x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 12 | PEPE/USD | 3.852e-06 | 63.00 | -0.47% | 3.15x | MODERATE 62/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.7123 | 96.53 | +0.15% | 2.92x | 5202 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1578.83 | 92.34 | +0.14% | 3.22x | 40125 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.11767 | 88.80 | +0.53% | 1.71x | 14891 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | PUMP/USD | 0.003531 | 88.58 | +0.77% | 6.17x | 6511 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD | 0.5625 | 80.91 | +0.14% | 2.54x | 4121 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, ETH/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
