# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T12:31:24.124399+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50052190672
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4d1542fbe1c0f25eadac0c19c478e530a71a6cbf (atomic ledger/results publication)
**Ledger generation:** 4491 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1440.7 | 113.932 | 97.151 | +6.03% | +0.36% | 5.99x | 0.1 | 2026-12-17T12:31:17.353919+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ADA/USD | 0.129229 | 110.589 | 97.254 | +7.29% | -0.33% | 2.69x | 5.5 | 2026-12-17T12:31:17.353919+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1132 | 109.019 | 93.577 | +10.65% | +0.09% | 4.27x | 8.8 | 2026-12-17T12:31:17.353919+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TAO/USD | 160.543 | 102.564 | 95.647 | +6.17% | -0.14% | 1.76x | 5.1 | 2026-12-17T12:31:17.353919+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 57.01 | 96.998 | 91.094 | +5.28% | -0.16% | 1.67x | 1.8 | 2026-12-17T12:31:17.353919+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LINK/USD | 7.50252 | 92.912 | 96.979 | +7.86% | +0.42% | 0.38x | 6.0 | 2026-12-17T12:31:17.353919+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5626 | 92.568 | 98.223 | +6.78% | -0.20% | 0.53x | 3.6 | 2026-12-17T12:31:17.353919+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XRP/USD | 0.76612 | 91.148 | 86.833 | +4.56% | -0.04% | 1.45x | 0.1 | 2026-12-17T12:31:17.353919+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03428 | 90.403 | 89.875 | +5.44% | +0.88% | 0.61x | 2.9 | 2026-12-17T12:31:17.353919+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0460346 | 89.705 | 76.760 | +4.57% | +0.10% | 2.25x | 0.0 | 2026-12-17T12:31:17.353919+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XBT/USD | 45770.3 | 87.659 | 83.469 | +4.07% | +0.14% | 1.35x | 0.0 | 2026-12-17T12:31:17.353919+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XLM/USD | 0.119466 | 84.712 | 90.048 | +5.33% | +0.31% | 0.31x | 4.5 | 2026-12-17T12:31:17.353919+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 98.223 | 0.5626 | -0.20% | 0.53x |
| 2 | ADA/USD | 97.254 | 0.129229 | -0.33% | 2.69x |
| 3 | ETH/USD | 97.151 | 1440.7 | +0.36% | 5.99x |
| 4 | LINK/USD | 96.979 | 7.50252 | +0.42% | 0.38x |
| 5 | TAO/USD | 95.647 | 160.543 | -0.14% | 1.76x |
| 6 | ENA/USD | 93.577 | 0.1132 | +0.09% | 4.27x |
| 7 | SOL/USD | 91.094 | 57.01 | -0.16% | 1.67x |
| 8 | XLM/USD | 90.048 | 0.119466 | +0.31% | 0.31x |
| 9 | NIGHT/USD | 89.875 | 0.03428 | +0.88% | 0.61x |
| 10 | XRP/USD | 86.833 | 0.76612 | -0.04% | 1.45x |
| 11 | XBT/USD | 83.469 | 45770.3 | +0.14% | 1.35x |
| 12 | XDG/USD | 76.760 | 0.0460346 | +0.10% | 2.25x |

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

- Persisted scans: 4491; predictions: 43764; observations: 2714697.
- Matured sampled outcomes across 1/6/24/48h: 129267; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50052190672 · **Generation:** 4491 · **Legacy run:** 50052190672
**Main quote time:** 2026-12-17T12:31:24.124399+00:00 · **Legacy report time:** 2026-12-17T12:32:02.714578+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1440.7 | 113.93 | +0.36% | 5.99x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD | 0.129229 | 110.59 | -0.33% | 2.69x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | ENA/USD | 0.1132 | 109.02 | +0.09% | 4.27x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD | 160.543 | 102.56 | -0.14% | 1.76x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 57.01 | 97.00 | -0.16% | 1.67x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | LINK/USD | 7.50252 | 92.91 | +0.42% | 0.38x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 7 | SUI/USD | 0.5626 | 92.57 | -0.20% | 0.53x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 8 | XRP/USD | 0.76612 | 91.15 | -0.04% | 1.45x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 9 | NIGHT/USD | 0.03428 | 90.40 | +0.88% | 0.61x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD ⭐ | 0.0460346 | 89.70 | +0.10% | 2.25x | STRONG 100/100 | HIGH 55/100 | Watch |
| 11 | XBT/USD ⭐ | 45770.3 | 87.66 | +0.14% | 1.35x | STRONG 89/100 | HIGH 55/100 | Watch |
| 12 | XLM/USD | 0.119466 | 84.71 | +0.31% | 0.31x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1440.69 | 100.00 | +0.36% | 5.99x | 54382 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 45775.4 | 100.00 | +0.14% | 1.35x | 196744 | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0460353 | 99.11 | +0.10% | 2.25x | 9548 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, XDG/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
