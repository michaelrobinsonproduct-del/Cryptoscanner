# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T22:27:13.557352+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50399986923
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6e7f272e42aa93ef01d6587e34935677a9fdde25 (atomic ledger/results publication)
**Ledger generation:** 4623 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 66.03 | 95.325 | 92.146 | +5.63% | +0.14% | 1.25x | 4.5 | 2026-12-18T22:27:05.259602+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ETH/USD | 1515 | 93.435 | 93.770 | +5.54% | -0.63% | 1.28x | 0.1 | 2026-12-18T22:27:05.259602+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5902 | 91.434 | 94.547 | +5.77% | -0.12% | 0.75x | 1.7 | 2026-12-18T22:27:05.259602+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | SOL/USD | 57.83 | 89.218 | 76.624 | +3.21% | -0.48% | 3.73x | 1.7 | 2026-12-18T22:27:05.259602+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 5 | AAVE/USD | 96.3 | 87.460 | 74.045 | +5.13% | +0.36% | 2.16x | 1.0 | 2026-12-18T22:27:05.259602+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | NEAR/USD | 2.3499 | 87.263 | 90.360 | +5.39% | -0.31% | 0.85x | 4.7 | 2026-12-18T22:27:05.259602+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 7 | VVV/USD | 28.173 | 86.571 | 96.982 | +8.00% | -2.11% | 1.01x | 6.0 | 2026-12-18T22:27:05.259602+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 8 | LINK/USD | 7.79799 | 82.514 | 85.477 | +4.68% | -0.23% | 0.82x | 4.6 | 2026-12-18T22:27:05.259602+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0479872 | 82.488 | 81.403 | +5.18% | -0.10% | 1.16x | 0.5 | 2026-12-18T22:27:05.259602+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 10 | QNT/USD | 122.69 | 82.448 | 80.587 | +6.34% | +0.56% | 0.90x | 4.1 | 2026-12-18T22:27:05.259602+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 11 | UNI/USD | 4.3594 | 81.671 | 81.755 | +9.71% | +0.55% | 0.72x | 9.4 | 2026-12-18T22:27:05.259602+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | MON/USD | 0.00884 | 80.517 | 83.565 | +10.92% | +0.11% | 0.64x | 22.6 | 2026-12-18T22:27:05.259602+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.982 | 28.173 | -2.11% | 1.01x |
| 2 | SUI/USD | 94.547 | 0.5902 | -0.12% | 0.75x |
| 3 | ETH/USD | 93.770 | 1515 | -0.63% | 1.28x |
| 4 | HYPE/USD | 92.146 | 66.03 | +0.14% | 1.25x |
| 5 | NEAR/USD | 90.360 | 2.3499 | -0.31% | 0.85x |
| 6 | LINK/USD | 85.477 | 7.79799 | -0.23% | 0.82x |
| 7 | MON/USD | 83.565 | 0.00884 | +0.11% | 0.64x |
| 8 | UNI/USD | 81.755 | 4.3594 | +0.55% | 0.72x |
| 9 | XDG/USD | 81.403 | 0.0479872 | -0.10% | 1.16x |
| 10 | QNT/USD | 80.587 | 122.69 | +0.56% | 0.90x |
| 11 | SOL/USD | 76.624 | 57.83 | -0.48% | 3.73x |
| 12 | AAVE/USD | 74.045 | 96.3 | +0.36% | 2.16x |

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

- Persisted scans: 4623; predictions: 45340; observations: 2793785.
- Matured sampled outcomes across 1/6/24/48h: 134878; gap abstentions: 42575. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50399986923 · **Generation:** 4623 · **Legacy run:** 50399986923
**Main quote time:** 2026-12-18T22:27:13.557352+00:00 · **Legacy report time:** 2026-12-18T22:27:46.670617+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 66.03 | 95.32 | +0.14% | 1.25x | STRONG 83/100 | HIGH 62/100 | Watch |
| 2 | ETH/USD | 1515 | 93.44 | -0.63% | 1.28x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 3 | SUI/USD | 0.5902 | 91.43 | -0.12% | 0.75x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 4 | SOL/USD | 57.83 | 89.22 | -0.48% | 3.73x | STRONG 75/100 | HIGH 61/100 | Watch |
| 5 | AAVE/USD ⭐ | 96.3 | 87.46 | +0.36% | 2.16x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | NEAR/USD | 2.3499 | 87.26 | -0.31% | 0.85x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 7 | VVV/USD | 28.173 | 86.57 | -2.11% | 1.01x | MODERATE 53/100 | VERY_HIGH 72/100 | Do nothing |
| 8 | LINK/USD | 7.79799 | 82.51 | -0.23% | 0.82x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 9 | XDG/USD | 0.0479872 | 82.49 | -0.10% | 1.16x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 10 | QNT/USD | 122.69 | 82.45 | +0.56% | 0.90x | STRONG 71/100 | HIGH 62/100 | Watch |
| 11 | UNI/USD | 4.3594 | 81.67 | +0.55% | 0.72x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 12 | MON/USD | 0.00884 | 80.52 | +0.11% | 0.64x | MODERATE 50/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 66.04 | 98.38 | +0.14% | 1.25x | 16322 | STRONG 84/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD | 0.03614 | 90.87 | +0.92% | 6.42x | 17338 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AAVE/USD ⭐ | 96.3 | 85.53 | +0.36% | 2.16x | 3768 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD | 164.3964 | 83.32 | +0.20% | 1.29x | 8981 | MODERATE 67/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, AAVE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
