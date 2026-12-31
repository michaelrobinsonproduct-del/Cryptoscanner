# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T08:53:09.701612+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52933679876
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7c7aedfd75361bebfbc86d2410ab8bad98687a0f (atomic ledger/results publication)
**Ledger generation:** 6035 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.08088 | 104.030 | 91.316 | +9.91% | -0.46% | 2.64x | 17.4 | 2026-12-31T08:53:01.763629+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | DASH/USD | 35.93 | 97.648 | 86.018 | +5.01% | -0.67% | 3.88x | 6.7 | 2026-12-31T08:53:01.763629+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 1046.12 | 95.504 | 97.370 | +7.47% | +0.35% | 0.64x | 5.3 | 2026-12-31T08:53:01.763629+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CC/USD | 0.10476 | 90.008 | 96.178 | +7.63% | -1.56% | 1.16x | 7.6 | 2026-12-31T08:53:01.763629+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 5 | NEAR/USD | 2.6321 | 88.899 | 73.231 | +3.26% | +0.13% | 3.23x | 9.1 | 2026-12-31T08:53:01.763629+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0481146 | 82.737 | 69.666 | +2.30% | +0.02% | 2.30x | 0.5 | 2026-12-31T08:53:01.763629+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 7 | HYPE/USD | 69.53 | 80.434 | 89.826 | +5.08% | -0.24% | 0.18x | 1.4 | 2026-12-31T08:53:01.763629+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | LTC/USD | 41.64 | 77.116 | 78.394 | +3.69% | -0.05% | 0.90x | 4.8 | 2026-12-31T08:53:01.763629+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ATOM/USD | 1.0067 | 76.826 | 76.402 | +9.93% | -1.48% | 1.78x | 1.0 | 2026-12-31T08:53:01.763629+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1636.12 | 74.091 | 73.214 | +2.61% | -0.10% | 1.14x | 0.1 | 2026-12-31T08:53:01.763629+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XBT/USD | 51005.9 | 65.633 | 69.823 | +2.12% | -0.09% | 0.63x | 0.0 | 2026-12-31T08:53:01.763629+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SOL/USD | 60.83 | 62.050 | 59.745 | +0.80% | -0.08% | 1.27x | 1.6 | 2026-12-31T08:53:01.763629+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.370 | 1046.12 | +0.35% | 0.64x |
| 2 | CC/USD | 96.178 | 0.10476 | -1.56% | 1.16x |
| 3 | STRK/USD | 91.316 | 0.08088 | -0.46% | 2.64x |
| 4 | HYPE/USD | 89.826 | 69.53 | -0.24% | 0.18x |
| 5 | DASH/USD | 86.018 | 35.93 | -0.67% | 3.88x |
| 6 | LTC/USD | 78.394 | 41.64 | -0.05% | 0.90x |
| 7 | ATOM/USD | 76.402 | 1.0067 | -1.48% | 1.78x |
| 8 | NEAR/USD | 73.231 | 2.6321 | +0.13% | 3.23x |
| 9 | ETH/USD | 73.214 | 1636.12 | -0.10% | 1.14x |
| 10 | XBT/USD | 69.823 | 51005.9 | -0.09% | 0.63x |
| 11 | XDG/USD | 69.666 | 0.0481146 | +0.02% | 2.30x |
| 12 | SOL/USD | 59.745 | 60.83 | -0.08% | 1.27x |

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

- Persisted scans: 6035; predictions: 58440; observations: 3644716.
- Matured sampled outcomes across 1/6/24/48h: 179431; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1230 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52933679876 · **Generation:** 6035 · **Legacy run:** 52933679876
**Main quote time:** 2026-12-31T08:53:09.701612+00:00 · **Legacy report time:** 2026-12-31T08:53:57.450732+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.08088 | 104.03 | -0.46% | 2.64x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | DASH/USD | 35.93 | 97.65 | -0.67% | 3.88x | STRONG 79/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 1046.12 | 95.50 | +0.35% | 0.64x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 4 | CC/USD | 0.10476 | 90.01 | -1.56% | 1.16x | MODERATE 55/100 | VERY_HIGH 72/100 | Do nothing |
| 5 | NEAR/USD ⭐ | 2.6321 | 88.90 | +0.13% | 3.23x | STRONG 99/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD | 0.0481146 | 82.74 | +0.02% | 2.30x | STRONG 86/100 | HIGH 55/100 | Watch |
| 7 | HYPE/USD | 69.53 | 80.43 | -0.24% | 0.18x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 8 | LTC/USD | 41.64 | 77.12 | -0.05% | 0.90x | WEAK 44/100 | HIGH 68/100 | Watch |
| 9 | ATOM/USD | 1.0067 | 76.83 | -1.48% | 1.78x | MODERATE 58/100 | VERY_HIGH 70/100 | Do nothing |
| 10 | ETH/USD | 1636.12 | 74.09 | -0.10% | 1.14x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 11 | XBT/USD | 51005.9 | 65.63 | -0.09% | 0.63x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 12 | SOL/USD | 60.83 | 62.05 | -0.08% | 1.27x | WEAK 41/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.63 | 83.48 | +0.13% | 3.23x | 30954 | STRONG 97/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
