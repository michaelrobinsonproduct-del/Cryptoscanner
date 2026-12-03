# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T18:48:36.489206+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47177216215
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** c0999da3d966ab8c3ed2dc0fa464293edd1d33ab (atomic ledger/results publication)
**Ledger generation:** 2896 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3889 | 123.078 | 97.050 | +7.88% | +2.21% | 3.09x | 5.9 | 2026-12-03T18:48:31.009351+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.05009 | 104.861 | 87.696 | +5.05% | +1.72% | 1.86x | 2.0 | 2026-12-03T18:48:31.009351+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PAXG/USD | 3732.57 | 90.457 | 74.277 | +2.84% | +0.24% | 5.22x | 1.3 | 2026-12-03T18:48:31.009351+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | INJ/USD | 6.126 | 84.675 | 63.423 | +1.69% | +1.25% | 3.53x | 6.5 | 2026-12-03T18:48:31.009351+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 64.98 | 82.229 | 61.306 | +1.23% | +1.51% | 2.34x | 4.6 | 2026-12-03T18:48:31.009351+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | TRUMP/USD | 0.8211 | 80.620 | 69.721 | +5.87% | -0.18% | 2.18x | 24.3 | 2026-12-03T18:48:31.009351+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XAUT/USD | 3732.6 | 74.528 | 63.022 | +2.77% | +0.24% | 2.03x | 0.3 | 2026-12-03T18:48:31.009351+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XPL/USD | 0.04629 | 63.671 | 44.533 | +1.85% | +0.83% | 10.24x | 4.3 | 2026-12-03T18:48:31.009351+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 9 | CT/USD | 0.1377 | 59.075 | 41.224 | +2.38% | +1.47% | 2.05x | 14.5 | 2026-12-03T18:48:31.009351+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Watch | WATCH |
| 10 | MORPHO/USD | 1.59644 | 52.859 | 53.755 | +3.40% | +0.97% | 0.43x | 12.5 | 2026-12-03T18:48:31.009351+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | TRIA/USD | 0.00252 | 52.848 | 50.115 | +4.74% | +0.32% | 1.11x | 27.8 | 2026-12-03T18:48:31.009351+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | SPK/USD | 0.013579 | 43.851 | 28.940 | +1.39% | +1.46% | 1.76x | 22.9 | 2026-12-03T18:48:31.009351+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.050 | 3.3889 | +2.21% | 3.09x |
| 2 | NIGHT/USD | 87.696 | 0.05009 | +1.72% | 1.86x |
| 3 | PAXG/USD | 74.277 | 3732.57 | +0.24% | 5.22x |
| 4 | TRUMP/USD | 69.721 | 0.8211 | -0.18% | 2.18x |
| 5 | INJ/USD | 63.423 | 6.126 | +1.25% | 3.53x |
| 6 | XAUT/USD | 63.022 | 3732.6 | +0.24% | 2.03x |
| 7 | HYPE/USD | 61.306 | 64.98 | +1.51% | 2.34x |
| 8 | MORPHO/USD | 53.755 | 1.59644 | +0.97% | 0.43x |
| 9 | TRIA/USD | 50.115 | 0.00252 | +0.32% | 1.11x |
| 10 | XPL/USD | 44.533 | 0.04629 | +0.83% | 10.24x |
| 11 | CT/USD | 41.224 | 0.1377 | +1.47% | 2.05x |
| 12 | SPK/USD | 28.940 | 0.013579 | +1.46% | 1.76x |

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

- Persisted scans: 2896; predictions: 26451; observations: 1756625.
- Matured sampled outcomes across 1/6/24/48h: 73152; gap abstentions: 28035. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47177216215 · **Generation:** 2896 · **Legacy run:** 47177216215
**Main quote time:** 2026-12-03T18:48:36.489206+00:00 · **Legacy report time:** 2026-12-03T18:49:25.509720+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.3889 | 123.08 | +2.21% | 3.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.05009 | 104.86 | +1.72% | 1.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PAXG/USD ⭐ | 3732.57 | 90.46 | +0.24% | 5.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | INJ/USD ⭐ | 6.126 | 84.68 | +1.25% | 3.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | HYPE/USD ⭐ | 64.98 | 82.23 | +1.51% | 2.34x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | TRUMP/USD | 0.8211 | 80.62 | -0.18% | 2.18x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 7 | XAUT/USD ⭐ | 3732.6 | 74.53 | +0.24% | 2.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | XPL/USD ⭐ | 0.04629 | 63.67 | +0.83% | 10.24x | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 9 | CT/USD ⭐ | 0.1377 | 59.08 | +1.47% | 2.05x | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 10 | MORPHO/USD | 1.59644 | 52.86 | +0.97% | 0.43x | MODERATE 51/100 | VERY_HIGH 81/100 | Watch |
| 11 | TRIA/USD ⭐ | 0.00252 | 52.85 | +0.32% | 1.11x | MODERATE 61/100 | EXTREME 86/100 | Do nothing |
| 12 | SPK/USD ⭐ | 0.013579 | 43.85 | +1.46% | 1.76x | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.3953 | 100.00 | +2.21% | 3.09x | 60991 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.05003 | 100.00 | +1.72% | 1.86x | 22417 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PAXG/USD ⭐ | 3733.06 | 92.00 | +0.24% | 5.22x | 6926 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XAUT/USD ⭐ | 3733.4 | 83.07 | +0.24% | 2.03x | 5770 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | INJ/USD ⭐ | 6.158 | 80.67 | +1.25% | 3.53x | 14375 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | TRIA/USD ⭐ | 0.00252 | 71.91 | +0.32% | 1.11x | 2910 | STRONG 71/100 | EXTREME 86/100 | Do nothing |
| 7 | HYPE/USD ⭐ | 64.91 | 66.09 | +1.51% | 2.34x | 55799 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 8 | CT/USD ⭐ | 0.1377 | 60.28 | +1.47% | 2.05x | 3111 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 9 | XPL/USD ⭐ | 0.04629 | 58.98 | +0.83% | 10.24x | 5718 | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 10 | SPK/USD ⭐ | 0.013579 | 42.65 | +1.46% | 1.76x | 2177 | MODERATE 66/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** NEAR/USD, NIGHT/USD, PAXG/USD, INJ/USD, HYPE/USD, XAUT/USD, XPL/USD, CT/USD, TRIA/USD, SPK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
