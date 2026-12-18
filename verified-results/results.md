# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T17:03:28.042083+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50343285478
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a436291ef4244c3ebaaec3c91128404ce8481b97 (atomic ledger/results publication)
**Ledger generation:** 4603 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00873 | 90.480 | 93.753 | +9.54% | -1.59% | 1.47x | 11.5 | 2026-12-18T17:03:19.929068+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | ETH/USD | 1502.78 | 83.871 | 87.677 | +4.69% | -0.38% | 0.81x | 0.3 | 2026-12-18T17:03:19.929068+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 3 | VVV/USD | 28.26 | 82.704 | 92.055 | +8.33% | -0.19% | 0.16x | 15.9 | 2026-12-18T17:03:19.929068+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | HYPE/USD | 65.14 | 78.615 | 82.917 | +4.21% | -0.73% | 0.94x | 3.1 | 2026-12-18T17:03:19.929068+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 5 | LINK/USD | 7.78599 | 77.622 | 82.624 | +4.52% | -0.55% | 0.77x | 5.9 | 2026-12-18T17:03:19.929068+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 56.96 | 77.158 | 65.741 | +1.66% | -0.72% | 2.65x | 1.8 | 2026-12-18T17:03:19.929068+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5804 | 75.052 | 81.381 | +4.01% | -0.53% | 0.63x | 3.4 | 2026-12-18T17:03:19.929068+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.327 | 74.325 | 81.654 | +4.36% | -0.34% | 0.44x | 7.7 | 2026-12-18T17:03:19.929068+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | TAO/USD | 163.4719 | 74.083 | 72.360 | +2.74% | -0.81% | 1.58x | 3.7 | 2026-12-18T17:03:19.929068+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 10 | LTC/USD | 41.22 | 69.047 | 55.986 | +0.49% | -0.39% | 8.58x | 4.9 | 2026-12-18T17:03:19.929068+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.8e-06 | 64.349 | 53.529 | +1.33% | -0.84% | 3.40x | 2.6 | 2026-12-18T17:03:19.929068+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0471204 | 63.155 | 75.259 | +3.28% | -0.74% | 0.16x | 0.9 | 2026-12-18T17:03:19.929068+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 93.753 | 0.00873 | -1.59% | 1.47x |
| 2 | VVV/USD | 92.055 | 28.26 | -0.19% | 0.16x |
| 3 | ETH/USD | 87.677 | 1502.78 | -0.38% | 0.81x |
| 4 | HYPE/USD | 82.917 | 65.14 | -0.73% | 0.94x |
| 5 | LINK/USD | 82.624 | 7.78599 | -0.55% | 0.77x |
| 6 | NEAR/USD | 81.654 | 2.327 | -0.34% | 0.44x |
| 7 | SUI/USD | 81.381 | 0.5804 | -0.53% | 0.63x |
| 8 | XDG/USD | 75.259 | 0.0471204 | -0.74% | 0.16x |
| 9 | TAO/USD | 72.360 | 163.4719 | -0.81% | 1.58x |
| 10 | SOL/USD | 65.741 | 56.96 | -0.72% | 2.65x |
| 11 | LTC/USD | 55.986 | 41.22 | -0.39% | 8.58x |
| 12 | PEPE/USD | 53.529 | 3.8e-06 | -0.84% | 3.40x |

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

- Persisted scans: 4603; predictions: 45100; observations: 2781745.
- Matured sampled outcomes across 1/6/24/48h: 134640; gap abstentions: 41806. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50343285478 · **Generation:** 4603 · **Legacy run:** 50343285478
**Main quote time:** 2026-12-18T17:03:28.042083+00:00 · **Legacy report time:** 2026-12-18T17:04:05.716657+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00873 | 90.48 | -1.59% | 1.47x | MODERATE 60/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | ETH/USD | 1502.78 | 83.87 | -0.38% | 0.81x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 3 | VVV/USD | 28.26 | 82.70 | -0.19% | 0.16x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 4 | HYPE/USD | 65.14 | 78.61 | -0.73% | 0.94x | WEAK 44/100 | HIGH 68/100 | Watch |
| 5 | LINK/USD | 7.78599 | 77.62 | -0.55% | 0.77x | WEAK 44/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 56.96 | 77.16 | -0.72% | 2.65x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 7 | SUI/USD | 0.5804 | 75.05 | -0.53% | 0.63x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 8 | NEAR/USD | 2.327 | 74.32 | -0.34% | 0.44x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 9 | TAO/USD | 163.4719 | 74.08 | -0.81% | 1.58x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 10 | LTC/USD | 41.22 | 69.05 | -0.39% | 8.58x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 11 | PEPE/USD | 3.8e-06 | 64.35 | -0.84% | 3.40x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 12 | XDG/USD | 0.0471204 | 63.16 | -0.74% | 0.16x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.04337 | 82.78 | +0.64% | 23.61x | 3203 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
