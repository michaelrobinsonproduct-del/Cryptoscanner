# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T11:16:09.937960+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51775576893
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ea3993bfaff091cbacfbe9d1830cc2ef0d2c17ea (atomic ledger/results publication)
**Ledger generation:** 5371 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BAT/USD | 0.06873 | 81.722 | 66.503 | +9.74% | +0.04% | 9.77x | 23.4 | 2026-12-25T11:16:01.795395+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03869 | 79.173 | 88.509 | +6.55% | -1.93% | 1.03x | 2.6 | 2026-12-25T11:16:01.795395+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 3 | DGAI/USD | 0.69544 | 77.793 | 72.554 | +5.65% | +0.94% | 1.05x | 20.0 | 2026-12-25T11:16:01.795395+00:00 | Not calibrated | MODERATE 69/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1604.17 | 74.679 | 73.852 | +2.80% | -0.33% | 1.25x | 1.6 | 2026-12-25T11:16:01.795395+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XBT/USD | 50147.9 | 66.975 | 68.723 | +1.96% | -0.55% | 1.10x | 0.0 | 2026-12-25T11:16:01.795395+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XRP/USD | 0.82364 | 63.886 | 65.309 | +1.63% | -0.07% | 0.89x | 2.2 | 2026-12-25T11:16:01.795395+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5966 | 60.388 | 69.284 | +2.28% | -0.43% | 0.33x | 3.4 | 2026-12-25T11:16:01.795395+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SOL/USD | 62.19 | 60.073 | 65.636 | +1.63% | -0.22% | 0.56x | 1.6 | 2026-12-25T11:16:01.795395+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.2646 | 59.448 | 59.879 | +0.89% | -0.73% | 1.32x | 2.7 | 2026-12-25T11:16:01.795395+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 10 | JTO/USD | 0.18094 | 57.978 | 63.397 | +9.32% | -1.42% | 1.17x | 26.0 | 2026-12-25T11:16:01.795395+00:00 | Not calibrated | WEAK 29/100 | EXTREME 96/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0507835 | 56.100 | 61.557 | +1.21% | -0.37% | 0.64x | 3.9 | 2026-12-25T11:16:01.795395+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.08382 | 53.341 | 48.159 | +1.60% | +0.07% | 1.48x | 1.2 | 2026-12-25T11:16:01.795395+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 88.509 | 0.03869 | -1.93% | 1.03x |
| 2 | ETH/USD | 73.852 | 1604.17 | -0.33% | 1.25x |
| 3 | DGAI/USD | 72.554 | 0.69544 | +0.94% | 1.05x |
| 4 | SUI/USD | 69.284 | 0.5966 | -0.43% | 0.33x |
| 5 | XBT/USD | 68.723 | 50147.9 | -0.55% | 1.10x |
| 6 | BAT/USD | 66.503 | 0.06873 | +0.04% | 9.77x |
| 7 | SOL/USD | 65.636 | 62.19 | -0.22% | 0.56x |
| 8 | XRP/USD | 65.309 | 0.82364 | -0.07% | 0.89x |
| 9 | JTO/USD | 63.397 | 0.18094 | -1.42% | 1.17x |
| 10 | XDG/USD | 61.557 | 0.0507835 | -0.37% | 0.64x |
| 11 | NEAR/USD | 59.879 | 2.2646 | -0.73% | 1.32x |
| 12 | CC/USD | 48.159 | 0.08382 | +0.07% | 1.48x |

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

- Persisted scans: 5371; predictions: 52150; observations: 3243523.
- Matured sampled outcomes across 1/6/24/48h: 155172; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51775576893 · **Generation:** 5371 · **Legacy run:** 51775576893
**Main quote time:** 2026-12-25T11:16:09.937960+00:00 · **Legacy report time:** 2026-12-25T11:16:35.452523+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BAT/USD | 0.06873 | 81.72 | +0.04% | 9.77x | STRONG 76/100 | VERY_HIGH 72/100 | Watch |
| 2 | NIGHT/USD | 0.03869 | 79.17 | -1.93% | 1.03x | MODERATE 50/100 | VERY_HIGH 72/100 | Do nothing |
| 3 | DGAI/USD ⭐ | 0.69544 | 77.79 | +0.94% | 1.05x | STRONG 79/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1604.17 | 74.68 | -0.33% | 1.25x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD | 50147.9 | 66.98 | -0.55% | 1.10x | WEAK 43/100 | HIGH 68/100 | Watch |
| 6 | XRP/USD | 0.82364 | 63.89 | -0.07% | 0.89x | WEAK 37/100 | HIGH 68/100 | Watch |
| 7 | SUI/USD | 0.5966 | 60.39 | -0.43% | 0.33x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 8 | SOL/USD | 62.19 | 60.07 | -0.22% | 0.56x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | NEAR/USD | 2.2646 | 59.45 | -0.73% | 1.32x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 10 | JTO/USD | 0.18094 | 57.98 | -1.42% | 1.17x | WEAK 29/100 | EXTREME 96/100 | Do nothing |
| 11 | XDG/USD | 0.0507835 | 56.10 | -0.37% | 0.64x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | CC/USD | 0.08382 | 53.34 | +0.07% | 1.48x | MODERATE 62/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.69589 | 80.83 | +0.94% | 1.05x | 43402 | STRONG 80/100 | HIGH 68/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
