# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T23:15:40.692882+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47224669246
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** aeced7f074cbefcd0b805b87a082d72184cc224b (atomic ledger/results publication)
**Ledger generation:** 2921 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05151 | 97.276 | 97.599 | +8.03% | -0.43% | 1.18x | 1.9 | 2026-12-03T23:15:31.959946+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.5054 | 91.161 | 99.144 | +11.58% | -0.40% | 0.40x | 1.7 | 2026-12-03T23:15:31.959946+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.5575 | 88.927 | 85.686 | +6.42% | +0.32% | 1.17x | 17.4 | 2026-12-03T23:15:31.959946+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 4 | INJ/USD | 6.351 | 86.258 | 89.062 | +5.43% | -0.17% | 0.81x | 7.9 | 2026-12-03T23:15:31.959946+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8257 | 79.736 | 84.960 | +6.46% | -0.56% | 0.76x | 3.6 | 2026-12-03T23:15:31.959946+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XAUT/USD | 3709.2 | 77.560 | 63.502 | +2.12% | -0.19% | 8.99x | 0.3 | 2026-12-03T23:15:31.959946+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 7 | MORPHO/USD | 1.62105 | 74.025 | 65.208 | +5.00% | -0.55% | 2.16x | 13.3 | 2026-12-03T23:15:31.959946+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 8 | HYPE/USD | 65.71 | 70.590 | 70.815 | +2.37% | -0.39% | 1.17x | 1.5 | 2026-12-03T23:15:31.959946+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 9 | PAXG/USD | 3712.05 | 60.874 | 70.396 | +2.28% | -0.26% | 0.18x | 1.1 | 2026-12-03T23:15:31.959946+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.88838 | 46.025 | 45.658 | +1.05% | +0.27% | 0.90x | 12.8 | 2026-12-03T23:15:31.959946+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 11 | JUP/USD | 0.23668 | 44.936 | 54.133 | +3.85% | -1.30% | 0.73x | 16.1 | 2026-12-03T23:15:31.959946+00:00 | Not calibrated | WEAK 22/100 | EXTREME 91/100 | Do nothing | WATCH |
| 12 | HBAR/USD | 0.0503 | 43.387 | 52.578 | +0.64% | -0.63% | 0.40x | 4.0 | 2026-12-03T23:15:31.959946+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 99.144 | 3.5054 | -0.40% | 0.40x |
| 2 | NIGHT/USD | 97.599 | 0.05151 | -0.43% | 1.18x |
| 3 | INJ/USD | 89.062 | 6.351 | -0.17% | 0.81x |
| 4 | PEARL/USD | 85.686 | 1.5575 | +0.32% | 1.17x |
| 5 | TRUMP/USD | 84.960 | 0.8257 | -0.56% | 0.76x |
| 6 | HYPE/USD | 70.815 | 65.71 | -0.39% | 1.17x |
| 7 | PAXG/USD | 70.396 | 3712.05 | -0.26% | 0.18x |
| 8 | MORPHO/USD | 65.208 | 1.62105 | -0.55% | 2.16x |
| 9 | XAUT/USD | 63.502 | 3709.2 | -0.19% | 8.99x |
| 10 | JUP/USD | 54.133 | 0.23668 | -1.30% | 0.73x |
| 11 | HBAR/USD | 52.578 | 0.0503 | -0.63% | 0.40x |
| 12 | DGAI/USD | 45.658 | 0.88838 | +0.27% | 0.90x |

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

- Persisted scans: 2921; predictions: 26733; observations: 1771850.
- Matured sampled outcomes across 1/6/24/48h: 73687; gap abstentions: 28623. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47224669246 · **Generation:** 2921 · **Legacy run:** 47224669246
**Main quote time:** 2026-12-03T23:15:40.692882+00:00 · **Legacy report time:** 2026-12-03T23:16:33.687650+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05151 | 97.28 | -0.43% | 1.18x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 2 | NEAR/USD | 3.5054 | 91.16 | -0.40% | 0.40x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.5575 | 88.93 | +0.32% | 1.17x | STRONG 84/100 | HIGH 68/100 | Watch |
| 4 | INJ/USD | 6.351 | 86.26 | -0.17% | 0.81x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 5 | TRUMP/USD | 0.8257 | 79.74 | -0.56% | 0.76x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 6 | XAUT/USD | 3709.2 | 77.56 | -0.19% | 8.99x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 7 | MORPHO/USD | 1.62105 | 74.02 | -0.55% | 2.16x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 8 | HYPE/USD | 65.71 | 70.59 | -0.39% | 1.17x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 9 | PAXG/USD | 3712.05 | 60.87 | -0.26% | 0.18x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | DGAI/USD | 0.88838 | 46.02 | +0.27% | 0.90x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 11 | JUP/USD | 0.23668 | 44.94 | -1.30% | 0.73x | WEAK 22/100 | EXTREME 91/100 | Do nothing |
| 12 | HBAR/USD | 0.0503 | 43.39 | -0.63% | 0.40x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.5575 | 83.26 | +0.32% | 1.17x | 19159 | STRONG 82/100 | HIGH 68/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
