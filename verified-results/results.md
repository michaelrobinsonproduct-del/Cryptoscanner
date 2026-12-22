# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T11:03:31.947284+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51040244832
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7d9c45464e954132571b737077f8deffc378117e (atomic ledger/results publication)
**Ledger generation:** 5008 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 578; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10241 | 91.967 | 92.364 | +6.25% | +0.30% | 0.81x | 12.7 | 2026-12-22T11:03:23.694122+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15706 | 90.551 | 95.638 | +6.35% | -0.47% | 0.73x | 7.6 | 2026-12-22T11:03:23.694122+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | WLD/USD | 0.2633 | 81.222 | 75.672 | +10.12% | +2.43% | 0.34x | 15.2 | 2026-12-22T11:03:23.694122+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | LTC/USD | 42.35 | 77.607 | 60.475 | +1.66% | +0.43% | 4.35x | 2.4 | 2026-12-22T11:03:23.694122+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 66.07 | 77.022 | 63.910 | +1.38% | -0.38% | 3.98x | 1.5 | 2026-12-22T11:03:23.694122+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | GEN/USD | 0.03229 | 76.144 | 74.318 | +5.59% | +1.53% | 0.42x | 3.1 | 2026-12-22T11:03:23.694122+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XBT/USD | 45572.2 | 70.857 | 63.925 | +1.28% | +0.02% | 1.68x | 0.0 | 2026-12-22T11:03:23.694122+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TRX/USD | 0.278949 | 65.331 | 50.439 | +0.54% | -0.02% | 2.67x | 1.4 | 2026-12-22T11:03:23.694122+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0480142 | 62.773 | 46.715 | +0.67% | +0.21% | 2.86x | 0.1 | 2026-12-22T11:03:23.694122+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 10 | CC/USD | 0.08368 | 61.969 | 62.731 | +4.26% | +0.00% | 0.92x | 9.6 | 2026-12-22T11:03:23.694122+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ZEC/USD | 619.4 | 61.965 | 63.929 | +1.67% | +0.19% | 0.71x | 5.5 | 2026-12-22T11:03:23.694122+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DGAI/USD | 0.73121 | 61.162 | 59.613 | +3.79% | +0.70% | 0.81x | 21.2 | 2026-12-22T11:03:23.694122+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 95.638 | 0.15706 | -0.47% | 0.73x |
| 2 | ALGO/USD | 92.364 | 0.10241 | +0.30% | 0.81x |
| 3 | WLD/USD | 75.672 | 0.2633 | +2.43% | 0.34x |
| 4 | GEN/USD | 74.318 | 0.03229 | +1.53% | 0.42x |
| 5 | ZEC/USD | 63.929 | 619.4 | +0.19% | 0.71x |
| 6 | XBT/USD | 63.925 | 45572.2 | +0.02% | 1.68x |
| 7 | HYPE/USD | 63.910 | 66.07 | -0.38% | 3.98x |
| 8 | CC/USD | 62.731 | 0.08368 | +0.00% | 0.92x |
| 9 | LTC/USD | 60.475 | 42.35 | +0.43% | 4.35x |
| 10 | DGAI/USD | 59.613 | 0.73121 | +0.70% | 0.81x |
| 11 | TRX/USD | 50.439 | 0.278949 | -0.02% | 2.67x |
| 12 | XDG/USD | 46.715 | 0.0480142 | +0.21% | 2.86x |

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

- Persisted scans: 5008; predictions: 48751; observations: 3025829.
- Matured sampled outcomes across 1/6/24/48h: 142790; gap abstentions: 48823. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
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

**Writer:** 51040244832 · **Generation:** 5008 · **Legacy run:** 51040244832
**Main quote time:** 2026-12-22T11:03:31.947284+00:00 · **Legacy report time:** 2026-12-22T11:04:10.174972+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10241 | 91.97 | +0.30% | 0.81x | STRONG 71/100 | HIGH 68/100 | Watch |
| 2 | ONDO/USD | 0.15706 | 90.55 | -0.47% | 0.73x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | WLD/USD | 0.2633 | 81.22 | +2.43% | 0.34x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 4 | LTC/USD ⭐ | 42.35 | 77.61 | +0.43% | 4.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | HYPE/USD | 66.07 | 77.02 | -0.38% | 3.98x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | GEN/USD | 0.03229 | 76.14 | +1.53% | 0.42x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 7 | XBT/USD | 45572.2 | 70.86 | +0.02% | 1.68x | STRONG 70/100 | HIGH 55/100 | Watch |
| 8 | TRX/USD | 0.278949 | 65.33 | -0.02% | 2.67x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 9 | XDG/USD | 0.0480142 | 62.77 | +0.21% | 2.86x | STRONG 86/100 | HIGH 55/100 | Watch |
| 10 | CC/USD | 0.08368 | 61.97 | +0.00% | 0.92x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 11 | ZEC/USD | 619.4 | 61.96 | +0.19% | 0.71x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 12 | DGAI/USD | 0.73121 | 61.16 | +0.70% | 0.81x | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.31 | 67.58 | +0.43% | 4.35x | 12126 | STRONG 99/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
