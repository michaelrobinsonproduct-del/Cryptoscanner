# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T13:12:02.576910+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49293722945
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a3537f8709a664d4d14910c5ee58e3766d51e05e (atomic ledger/results publication)
**Ledger generation:** 4112 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00739 | 89.570 | 70.694 | +9.32% | +2.07% | 1.85x | 27.1 | 2026-12-14T13:11:56.395786+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 152.7081 | 79.755 | 64.444 | +2.99% | +0.06% | 3.69x | 10.0 | 2026-12-14T13:11:56.395786+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09496 | 63.276 | 51.461 | +2.16% | +0.12% | 2.12x | 8.4 | 2026-12-14T13:11:56.395786+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TIA/USD | 0.2418 | 60.511 | 47.571 | +2.76% | -0.41% | 3.09x | 8.3 | 2026-12-14T13:11:56.395786+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 5 | UNI/USD | 3.9926 | 55.735 | 43.289 | +0.93% | -0.51% | 2.77x | 4.0 | 2026-12-14T13:11:56.395786+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 6 | USELESS/USD | 0.08158 | 45.780 | 46.214 | +3.66% | +0.72% | 0.60x | 24.5 | 2026-12-14T13:11:56.395786+00:00 | Not calibrated | WEAK 43/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | TRX/USD | 0.277803 | 44.987 | 39.325 | +0.58% | -0.04% | 1.59x | 0.0 | 2026-12-14T13:11:56.395786+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 8 | STRK/USD | 0.03908 | 43.341 | 45.290 | +1.74% | +0.93% | 0.34x | 10.3 | 2026-12-14T13:11:56.395786+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1033 | 35.231 | 47.514 | +2.58% | -0.48% | 0.01x | 19.4 | 2026-12-14T13:11:56.395786+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | PIEVERSE/USD | 4.9748 | 34.880 | 42.442 | +1.89% | -0.05% | 0.27x | 7.2 | 2026-12-14T13:11:56.395786+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | HBAR/USD | 0.04748 | 34.012 | 34.394 | +0.57% | -0.06% | 0.99x | 4.2 | 2026-12-14T13:11:56.395786+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | FARTCOIN/USD | 0.05833 | 27.898 | 33.252 | +0.93% | +0.17% | 0.38x | 10.3 | 2026-12-14T13:11:56.395786+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 70.694 | 0.00739 | +2.07% | 1.85x |
| 2 | TAO/USD | 64.444 | 152.7081 | +0.06% | 3.69x |
| 3 | ALGO/USD | 51.461 | 0.09496 | +0.12% | 2.12x |
| 4 | TIA/USD | 47.571 | 0.2418 | -0.41% | 3.09x |
| 5 | ENA/USD | 47.514 | 0.1033 | -0.48% | 0.01x |
| 6 | USELESS/USD | 46.214 | 0.08158 | +0.72% | 0.60x |
| 7 | STRK/USD | 45.290 | 0.03908 | +0.93% | 0.34x |
| 8 | UNI/USD | 43.289 | 3.9926 | -0.51% | 2.77x |
| 9 | PIEVERSE/USD | 42.442 | 4.9748 | -0.05% | 0.27x |
| 10 | TRX/USD | 39.325 | 0.277803 | -0.04% | 1.59x |
| 11 | HBAR/USD | 34.394 | 0.04748 | -0.06% | 0.99x |
| 12 | FARTCOIN/USD | 33.252 | 0.05833 | +0.17% | 0.38x |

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

- Persisted scans: 4112; predictions: 39517; observations: 2487780.
- Matured sampled outcomes across 1/6/24/48h: 117238; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49293722945 · **Generation:** 4112 · **Legacy run:** 49293722945
**Main quote time:** 2026-12-14T13:12:02.576910+00:00 · **Legacy report time:** 2026-12-14T13:12:48.708756+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00739 | 89.57 | +2.07% | 1.85x | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 152.7081 | 79.75 | +0.06% | 3.69x | STRONG 90/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.09496 | 63.28 | +0.12% | 2.12x | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | TIA/USD | 0.2418 | 60.51 | -0.41% | 3.09x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 5 | UNI/USD | 3.9926 | 55.73 | -0.51% | 2.77x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 6 | USELESS/USD | 0.08158 | 45.78 | +0.72% | 0.60x | WEAK 43/100 | EXTREME 87/100 | Do nothing |
| 7 | TRX/USD | 0.277803 | 44.99 | -0.04% | 1.59x | WEAK 42/100 | HIGH 66/100 | Watch |
| 8 | STRK/USD | 0.03908 | 43.34 | +0.93% | 0.34x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 9 | ENA/USD | 0.1033 | 35.23 | -0.48% | 0.01x | WEAK 18/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | PIEVERSE/USD | 4.9748 | 34.88 | -0.05% | 0.27x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | HBAR/USD | 0.04748 | 34.01 | -0.06% | 0.99x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | FARTCOIN/USD | 0.05833 | 27.90 | +0.17% | 0.38x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00739 | 85.16 | +2.07% | 1.85x | 5198 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 152.6555 | 80.49 | +0.06% | 3.69x | 6015 | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | CAP/USD | 0.132718 | 79.40 | +1.21% | 9.02x | 5440 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.09497 | 61.60 | +0.12% | 2.12x | 4731 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** MON/USD, TAO/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
