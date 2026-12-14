# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T18:04:58.585019+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49354566933
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 67e799ddcda938c9f9f754c8c07a53216a361a30 (atomic ledger/results publication)
**Ledger generation:** 4141 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SAPIEN/USD | 0.03929 | 85.944 | 73.225 | +9.23% | -0.46% | 2.83x | 7.6 | 2026-12-14T18:04:50.410539+00:00 | Not calibrated | STRONG 73/100 | HIGH 66/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04049 | 82.911 | 69.055 | +5.42% | +1.65% | 1.56x | 14.9 | 2026-12-14T18:04:50.410539+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | MON/USD | 0.00745 | 72.392 | 72.438 | +10.21% | -0.40% | 1.20x | 26.9 | 2026-12-14T18:04:50.410539+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | FIGHT/USD | 0.04173 | 69.211 | 65.196 | +10.34% | -0.26% | 1.53x | 26.4 | 2026-12-14T18:04:50.410539+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 5 | HYPE/USD | 61.94 | 54.661 | 58.967 | +0.80% | -0.67% | 0.91x | 3.2 | 2026-12-14T18:04:50.410539+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | TRUMP/USD | 0.768 | 53.732 | 58.877 | +4.82% | -0.29% | 0.63x | 16.9 | 2026-12-14T18:04:50.410539+00:00 | Not calibrated | WEAK 27/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | TAO/USD | 149.1646 | 48.316 | 56.397 | +0.60% | -0.53% | 0.45x | 5.6 | 2026-12-14T18:04:50.410539+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ARB/USD | 0.1006 | 48.177 | 38.657 | +1.93% | -0.59% | 2.25x | 19.9 | 2026-12-14T18:04:50.410539+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1018 | 42.634 | 43.680 | +1.09% | +0.00% | 0.90x | 9.8 | 2026-12-14T18:04:50.410539+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.002429 | 33.994 | 35.119 | +0.50% | -0.04% | 0.91x | 8.2 | 2026-12-14T18:04:50.410539+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.277767 | 32.015 | 40.333 | +0.57% | -0.07% | 0.20x | 2.2 | 2026-12-14T18:04:50.410539+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XDC/USD | 0.02449 | 31.296 | 40.330 | +2.34% | -0.16% | 0.18x | 16.4 | 2026-12-14T18:04:50.410539+00:00 | Not calibrated | WEAK 16/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SAPIEN/USD | 73.225 | 0.03929 | -0.46% | 2.83x |
| 2 | MON/USD | 72.438 | 0.00745 | -0.40% | 1.20x |
| 3 | STRK/USD | 69.055 | 0.04049 | +1.65% | 1.56x |
| 4 | FIGHT/USD | 65.196 | 0.04173 | -0.26% | 1.53x |
| 5 | HYPE/USD | 58.967 | 61.94 | -0.67% | 0.91x |
| 6 | TRUMP/USD | 58.877 | 0.768 | -0.29% | 0.63x |
| 7 | TAO/USD | 56.397 | 149.1646 | -0.53% | 0.45x |
| 8 | ENA/USD | 43.680 | 0.1018 | +0.00% | 0.90x |
| 9 | TRX/USD | 40.333 | 0.277767 | -0.07% | 0.20x |
| 10 | XDC/USD | 40.330 | 0.02449 | -0.16% | 0.18x |
| 11 | ARB/USD | 38.657 | 0.1006 | -0.59% | 2.25x |
| 12 | PUMP/USD | 35.119 | 0.002429 | -0.04% | 0.91x |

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

- Persisted scans: 4141; predictions: 39864; observations: 2505237.
- Matured sampled outcomes across 1/6/24/48h: 118364; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49354566933 · **Generation:** 4141 · **Legacy run:** 49354566933
**Main quote time:** 2026-12-14T18:04:58.585019+00:00 · **Legacy report time:** 2026-12-14T18:05:20.649099+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SAPIEN/USD | 0.03929 | 85.94 | -0.46% | 2.83x | STRONG 73/100 | HIGH 66/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04049 | 82.91 | +1.65% | 1.56x | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 3 | MON/USD | 0.00745 | 72.39 | -0.40% | 1.20x | WEAK 36/100 | VERY_HIGH 80/100 | Watch |
| 4 | FIGHT/USD | 0.04173 | 69.21 | -0.26% | 1.53x | MODERATE 45/100 | VERY_HIGH 78/100 | Watch |
| 5 | HYPE/USD | 61.94 | 54.66 | -0.67% | 0.91x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 6 | TRUMP/USD | 0.768 | 53.73 | -0.29% | 0.63x | WEAK 27/100 | EXTREME 87/100 | Do nothing |
| 7 | TAO/USD | 149.1646 | 48.32 | -0.53% | 0.45x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ARB/USD | 0.1006 | 48.18 | -0.59% | 2.25x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |
| 9 | ENA/USD | 0.1018 | 42.63 | +0.00% | 0.90x | WEAK 41/100 | HIGH 62/100 | Watch |
| 10 | PUMP/USD | 0.002429 | 33.99 | -0.04% | 0.91x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | TRX/USD | 0.277767 | 32.01 | -0.07% | 0.20x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XDC/USD | 0.02449 | 31.30 | -0.16% | 0.18x | WEAK 16/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04035 | 88.80 | +1.89% | 4.25x | 4213 | STRONG 99/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
