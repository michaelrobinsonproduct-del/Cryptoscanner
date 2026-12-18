# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T03:57:12.654044+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50220052182
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8f1735f851bcf5388feb6778f6eb9134780be805 (atomic ledger/results publication)
**Ledger generation:** 4553 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STX/USD | 0.1852 | 82.090 | 69.389 | +6.19% | +1.37% | 1.58x | 16.2 | 2026-12-18T03:57:04.268781+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.76586 | 67.445 | 59.109 | +0.60% | +0.33% | 1.67x | 0.1 | 2026-12-18T03:57:04.268781+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03576 | 65.321 | 59.391 | +2.17% | +0.03% | 1.58x | 5.6 | 2026-12-18T03:57:04.268781+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LINK/USD | 7.53298 | 60.429 | 62.020 | +1.12% | +0.20% | 0.74x | 1.7 | 2026-12-18T03:57:04.268781+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1171 | 58.642 | 60.423 | +1.39% | +0.09% | 0.78x | 8.5 | 2026-12-18T03:57:04.268781+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ADA/USD | 0.128242 | 57.076 | 59.117 | +1.01% | +0.18% | 0.71x | 5.9 | 2026-12-18T03:57:04.268781+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HBAR/USD | 0.0472 | 56.611 | 39.910 | +0.47% | +0.34% | 6.01x | 2.1 | 2026-12-18T03:57:04.268781+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5641 | 56.202 | 61.766 | +1.09% | +0.16% | 0.36x | 1.8 | 2026-12-18T03:57:04.268781+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | WLD/USD | 0.2284 | 53.830 | 59.323 | +3.21% | +0.13% | 0.38x | 13.2 | 2026-12-18T03:57:04.268781+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.2485 | 53.544 | 59.315 | +0.84% | -0.03% | 0.44x | 3.1 | 2026-12-18T03:57:04.268781+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | HYPE/USD | 62.74 | 52.529 | 56.779 | +0.37% | +0.21% | 0.47x | 1.6 | 2026-12-18T03:57:04.268781+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5804 | 51.739 | 52.472 | +1.90% | +0.16% | 0.85x | 1.7 | 2026-12-18T03:57:04.268781+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STX/USD | 69.389 | 0.1852 | +1.37% | 1.58x |
| 2 | LINK/USD | 62.020 | 7.53298 | +0.20% | 0.74x |
| 3 | SUI/USD | 61.766 | 0.5641 | +0.16% | 0.36x |
| 4 | ENA/USD | 60.423 | 0.1171 | +0.09% | 0.78x |
| 5 | NIGHT/USD | 59.391 | 0.03576 | +0.03% | 1.58x |
| 6 | WLD/USD | 59.323 | 0.2284 | +0.13% | 0.38x |
| 7 | NEAR/USD | 59.315 | 2.2485 | -0.03% | 0.44x |
| 8 | ADA/USD | 59.117 | 0.128242 | +0.18% | 0.71x |
| 9 | XRP/USD | 59.109 | 0.76586 | +0.33% | 1.67x |
| 10 | HYPE/USD | 56.779 | 62.74 | +0.21% | 0.47x |
| 11 | DOT/USD | 52.472 | 0.5804 | +0.16% | 0.85x |
| 12 | HBAR/USD | 39.910 | 0.0472 | +0.34% | 6.01x |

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

- Persisted scans: 4553; predictions: 44507; observations: 2751746.
- Matured sampled outcomes across 1/6/24/48h: 132707; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50220052182 · **Generation:** 4553 · **Legacy run:** 50220052182
**Main quote time:** 2026-12-18T03:57:12.654044+00:00 · **Legacy report time:** 2026-12-18T03:57:43.491597+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STX/USD ⭐ | 0.1852 | 82.09 | +1.37% | 1.58x | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.76586 | 67.45 | +0.33% | 1.67x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD | 0.03576 | 65.32 | +0.03% | 1.58x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 4 | LINK/USD | 7.53298 | 60.43 | +0.20% | 0.74x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 5 | ENA/USD | 0.1171 | 58.64 | +0.09% | 0.78x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 6 | ADA/USD | 0.128242 | 57.08 | +0.18% | 0.71x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | HBAR/USD | 0.0472 | 56.61 | +0.34% | 6.01x | STRONG 83/100 | HIGH 55/100 | Watch |
| 8 | SUI/USD | 0.5641 | 56.20 | +0.16% | 0.36x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | WLD/USD | 0.2284 | 53.83 | +0.13% | 0.38x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 10 | NEAR/USD | 2.2485 | 53.54 | -0.03% | 0.44x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | HYPE/USD | 62.74 | 52.53 | +0.21% | 0.47x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | DOT/USD | 0.5804 | 51.74 | +0.16% | 0.85x | MODERATE 46/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STX/USD ⭐ | 0.1851 | 77.91 | +1.37% | 1.58x | 2516 | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.76598 | 61.70 | +0.33% | 1.67x | 41335 | STRONG 86/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** STX/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
