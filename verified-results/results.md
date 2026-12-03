# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T16:38:20.068115+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47152208546
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ab2bc33bb57d7402417072d42d8cc0511ee5628b (atomic ledger/results publication)
**Ledger generation:** 2884 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.464 | 97.582 | 97.400 | +10.27% | +0.26% | 0.89x | 5.2 | 2026-12-03T16:38:11.606290+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05179 | 94.113 | 97.344 | +8.62% | +0.41% | 0.47x | 1.9 | 2026-12-03T16:38:11.606290+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | HYPE/USD | 66.23 | 90.076 | 76.491 | +3.18% | +0.67% | 2.02x | 1.5 | 2026-12-03T16:38:11.606290+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PAXG/USD | 3727.9 | 87.490 | 73.389 | +2.72% | -0.18% | 2.62x | 1.2 | 2026-12-03T16:38:11.606290+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 5 | INJ/USD | 6.287 | 78.422 | 81.440 | +4.37% | +0.40% | 0.50x | 4.8 | 2026-12-03T16:38:11.606290+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | CT/USD | 0.144 | 77.990 | 66.427 | +7.06% | -0.69% | 3.41x | 20.8 | 2026-12-03T16:38:11.606290+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.8418 | 74.134 | 82.825 | +8.54% | -1.87% | 1.07x | 5.9 | 2026-12-03T16:38:11.606290+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 8 | SHX/USD | 0.003414 | 65.228 | 71.029 | +6.69% | -0.03% | 0.43x | 11.7 | 2026-12-03T16:38:11.606290+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | XPL/USD | 0.04788 | 63.006 | 66.998 | +5.35% | +0.04% | 0.58x | 8.3 | 2026-12-03T16:38:11.606290+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.05141 | 62.041 | 63.805 | +2.86% | +0.00% | 0.82x | 3.9 | 2026-12-03T16:38:11.606290+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.383e-06 | 57.269 | 58.516 | +0.92% | +0.09% | 0.83x | 5.9 | 2026-12-03T16:38:11.606290+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XAUT/USD | 3726.5 | 56.635 | 58.615 | +2.60% | -0.15% | 0.88x | 0.3 | 2026-12-03T16:38:11.606290+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.400 | 3.464 | +0.26% | 0.89x |
| 2 | NIGHT/USD | 97.344 | 0.05179 | +0.41% | 0.47x |
| 3 | TRUMP/USD | 82.825 | 0.8418 | -1.87% | 1.07x |
| 4 | INJ/USD | 81.440 | 6.287 | +0.40% | 0.50x |
| 5 | HYPE/USD | 76.491 | 66.23 | +0.67% | 2.02x |
| 6 | PAXG/USD | 73.389 | 3727.9 | -0.18% | 2.62x |
| 7 | SHX/USD | 71.029 | 0.003414 | -0.03% | 0.43x |
| 8 | XPL/USD | 66.998 | 0.04788 | +0.04% | 0.58x |
| 9 | CT/USD | 66.427 | 0.144 | -0.69% | 3.41x |
| 10 | HBAR/USD | 63.805 | 0.05141 | +0.00% | 0.82x |
| 11 | XAUT/USD | 58.615 | 3726.5 | -0.15% | 0.88x |
| 12 | PEPE/USD | 58.516 | 3.383e-06 | +0.09% | 0.83x |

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

- Persisted scans: 2884; predictions: 26311; observations: 1749317.
- Matured sampled outcomes across 1/6/24/48h: 72956; gap abstentions: 27711. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47152208546 · **Generation:** 2884 · **Legacy run:** 47152208546
**Main quote time:** 2026-12-03T16:38:20.068115+00:00 · **Legacy report time:** 2026-12-03T16:39:00.754362+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.464 | 97.58 | +0.26% | 0.89x | STRONG 79/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD | 0.05179 | 94.11 | +0.41% | 0.47x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 3 | HYPE/USD ⭐ | 66.23 | 90.08 | +0.67% | 2.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PAXG/USD | 3727.9 | 87.49 | -0.18% | 2.62x | STRONG 74/100 | HIGH 61/100 | Watch |
| 5 | INJ/USD | 6.287 | 78.42 | +0.40% | 0.50x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 6 | CT/USD | 0.144 | 77.99 | -0.69% | 3.41x | MODERATE 59/100 | VERY_HIGH 78/100 | Watch |
| 7 | TRUMP/USD | 0.8418 | 74.13 | -1.87% | 1.07x | MODERATE 47/100 | VERY_HIGH 72/100 | Do nothing |
| 8 | SHX/USD | 0.003414 | 65.23 | -0.03% | 0.43x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 9 | XPL/USD | 0.04788 | 63.01 | +0.04% | 0.58x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |
| 10 | HBAR/USD | 0.05141 | 62.04 | +0.00% | 0.82x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 11 | PEPE/USD | 3.383e-06 | 57.27 | +0.09% | 0.83x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 12 | XAUT/USD | 3726.5 | 56.64 | -0.15% | 0.88x | WEAK 33/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 66.17 | 89.08 | +0.67% | 2.02x | 53449 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
