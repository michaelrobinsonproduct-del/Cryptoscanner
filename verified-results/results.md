# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T15:50:24.919875+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47537943182
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6749e5cbaf08fc83cc6374be0e4862f5d01ec5e7 (atomic ledger/results publication)
**Ledger generation:** 3140 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11688 | 90.848 | 91.871 | +11.03% | +0.15% | 0.82x | 16.3 | 2026-12-05T15:50:19.376689+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 2 | TON/USD | 0.725 | 81.466 | 72.851 | +5.53% | +0.28% | 1.72x | 13.8 | 2026-12-05T15:50:19.376689+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ASTER/USD | 0.37067 | 76.779 | 81.967 | +8.88% | +0.21% | 0.38x | 7.3 | 2026-12-05T15:50:19.376689+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XLM/USD | 0.10537 | 67.962 | 63.611 | +1.57% | -0.60% | 1.74x | 4.7 | 2026-12-05T15:50:19.376689+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CT/USD | 0.1348 | 56.993 | 58.136 | +8.62% | +0.60% | 0.59x | 37.2 | 2026-12-05T15:50:19.376689+00:00 | Not calibrated | WEAK 43/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | HBAR/USD | 0.04444 | 55.411 | 59.427 | +0.95% | -1.14% | 1.17x | 4.5 | 2026-12-05T15:50:19.376689+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | VVV/USD | 22.27 | 50.887 | 62.820 | +3.01% | -2.57% | 1.09x | 26.5 | 2026-12-05T15:50:19.376689+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 8 | AUD/USD | 0.65791 | 47.799 | 55.456 | +0.26% | +0.03% | 0.22x | 2.7 | 2026-12-05T15:50:19.376689+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | MEGA/USD | 0.03552 | 42.099 | 40.916 | +3.59% | +0.39% | 0.92x | 31.0 | 2026-12-05T15:50:19.376689+00:00 | Not calibrated | WEAK 41/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | DGAI/USD | 0.81413 | 36.447 | 39.452 | +1.33% | -0.22% | 0.81x | 27.3 | 2026-12-05T15:50:19.376689+00:00 | Not calibrated | WEAK 13/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | SKY/USD | 0.04085 | 35.164 | 43.158 | +2.12% | -0.46% | 0.43x | 14.7 | 2026-12-05T15:50:19.376689+00:00 | Not calibrated | WEAK 18/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | USELESS/USD | 0.07084 | 34.658 | 48.172 | +3.51% | -1.30% | 0.30x | 32.4 | 2026-12-05T15:50:19.376689+00:00 | Not calibrated | WEAK 12/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.871 | 0.11688 | +0.15% | 0.82x |
| 2 | ASTER/USD | 81.967 | 0.37067 | +0.21% | 0.38x |
| 3 | TON/USD | 72.851 | 0.725 | +0.28% | 1.72x |
| 4 | XLM/USD | 63.611 | 0.10537 | -0.60% | 1.74x |
| 5 | VVV/USD | 62.820 | 22.27 | -2.57% | 1.09x |
| 6 | HBAR/USD | 59.427 | 0.04444 | -1.14% | 1.17x |
| 7 | CT/USD | 58.136 | 0.1348 | +0.60% | 0.59x |
| 8 | AUD/USD | 55.456 | 0.65791 | +0.03% | 0.22x |
| 9 | USELESS/USD | 48.172 | 0.07084 | -1.30% | 0.30x |
| 10 | SKY/USD | 43.158 | 0.04085 | -0.46% | 0.43x |
| 11 | MEGA/USD | 40.916 | 0.03552 | +0.39% | 0.92x |
| 12 | DGAI/USD | 39.452 | 0.81413 | -0.22% | 0.81x |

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

- Persisted scans: 3140; predictions: 28651; observations: 1904326.
- Matured sampled outcomes across 1/6/24/48h: 79396; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 420 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47537943182 · **Generation:** 3140 · **Legacy run:** 47537943182
**Main quote time:** 2026-12-05T15:50:24.919875+00:00 · **Legacy report time:** 2026-12-05T15:50:53.640847+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11688 | 90.85 | +0.15% | 0.82x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 2 | TON/USD ⭐ | 0.725 | 81.47 | +0.28% | 1.72x | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 3 | ASTER/USD | 0.37067 | 76.78 | +0.21% | 0.38x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 4 | XLM/USD | 0.10537 | 67.96 | -0.60% | 1.74x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 5 | CT/USD | 0.1348 | 56.99 | +0.60% | 0.59x | WEAK 43/100 | EXTREME 87/100 | Do nothing |
| 6 | HBAR/USD | 0.04444 | 55.41 | -1.14% | 1.17x | WEAK 38/100 | VERY_HIGH 72/100 | Watch |
| 7 | VVV/USD | 22.27 | 50.89 | -2.57% | 1.09x | WEAK 25/100 | VERY_HIGH 84/100 | Do nothing |
| 8 | AUD/USD | 0.65791 | 47.80 | +0.03% | 0.22x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 9 | MEGA/USD | 0.03552 | 42.10 | +0.39% | 0.92x | WEAK 41/100 | EXTREME 86/100 | Do nothing |
| 10 | DGAI/USD | 0.81413 | 36.45 | -0.22% | 0.81x | WEAK 13/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | SKY/USD | 0.04085 | 35.16 | -0.46% | 0.43x | WEAK 18/100 | EXTREME 87/100 | Do nothing |
| 12 | USELESS/USD | 0.07084 | 34.66 | -1.30% | 0.30x | WEAK 12/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TON/USD ⭐ | 0.726 | 80.36 | +0.28% | 1.72x | 7701 | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 2 | FIGHT/USD | 0.02206 | 72.39 | +0.68% | 4.61x | 5131 | STRONG 76/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** TON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
