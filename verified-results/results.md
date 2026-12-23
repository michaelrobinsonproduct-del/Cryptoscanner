# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T23:59:11.126284+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51202474859
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 630110effda76f68cfb7a3e0657f88c7b226672d (atomic ledger/results publication)
**Ledger generation:** 5084 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0511591 | 107.834 | 99.990 | +7.26% | +0.50% | 1.54x | 0.0 | 2026-12-22T23:59:03.036364+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 47995.2 | 97.349 | 99.990 | +6.66% | +0.20% | 0.64x | 0.0 | 2026-12-22T23:59:03.036364+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | HYPE/USD | 68.42 | 92.628 | 89.178 | +4.99% | -0.28% | 1.48x | 1.5 | 2026-12-22T23:59:03.036364+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.15733 | 89.918 | 93.814 | +6.53% | -0.17% | 0.70x | 10.8 | 2026-12-22T23:59:03.036364+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.7472 | 78.864 | 76.149 | +6.06% | +0.25% | 1.14x | 20.8 | 2026-12-22T23:59:03.036364+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | ETH/USD | 1545.74 | 78.666 | 82.478 | +4.04% | +0.32% | 0.46x | 1.6 | 2026-12-22T23:59:03.036364+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5768 | 76.836 | 75.297 | +3.15% | +0.33% | 0.99x | 3.5 | 2026-12-22T23:59:03.036364+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 60.31 | 74.586 | 82.427 | +4.04% | -0.07% | 0.25x | 1.7 | 2026-12-22T23:59:03.036364+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ADA/USD | 0.130092 | 72.493 | 75.439 | +3.36% | +0.33% | 0.54x | 6.2 | 2026-12-22T23:59:03.036364+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.77868 | 71.614 | 77.625 | +3.32% | +0.00% | 0.40x | 1.3 | 2026-12-22T23:59:03.036364+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | MON/USD | 0.00798 | 70.943 | 76.024 | +7.40% | +0.00% | 0.49x | 12.5 | 2026-12-22T23:59:03.036364+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | QNT/USD | 124.15 | 69.806 | 80.117 | +7.33% | -0.68% | 0.31x | 9.7 | 2026-12-22T23:59:03.036364+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 99.990 | 0.0511591 | +0.50% | 1.54x |
| 2 | XBT/USD | 99.990 | 47995.2 | +0.20% | 0.64x |
| 3 | ONDO/USD | 93.814 | 0.15733 | -0.17% | 0.70x |
| 4 | HYPE/USD | 89.178 | 68.42 | -0.28% | 1.48x |
| 5 | ETH/USD | 82.478 | 1545.74 | +0.32% | 0.46x |
| 6 | SOL/USD | 82.427 | 60.31 | -0.07% | 0.25x |
| 7 | QNT/USD | 80.117 | 124.15 | -0.68% | 0.31x |
| 8 | XRP/USD | 77.625 | 0.77868 | +0.00% | 0.40x |
| 9 | DGAI/USD | 76.149 | 0.7472 | +0.25% | 1.14x |
| 10 | MON/USD | 76.024 | 0.00798 | +0.00% | 0.49x |
| 11 | ADA/USD | 75.439 | 0.130092 | +0.33% | 0.54x |
| 12 | SUI/USD | 75.297 | 0.5768 | +0.33% | 0.99x |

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

- Persisted scans: 5084; predictions: 49633; observations: 3070773.
- Matured sampled outcomes across 1/6/24/48h: 144915; gap abstentions: 49380. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1011 (sampled only; not a success-rate estimate).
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

**Writer:** 51202474859 · **Generation:** 5084 · **Legacy run:** 51202474859
**Main quote time:** 2026-12-22T23:59:11.126284+00:00 · **Legacy report time:** 2026-12-23T00:00:02.303496+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0511591 | 107.83 | +0.50% | 1.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD | 47995.2 | 97.35 | +0.20% | 0.64x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 3 | HYPE/USD | 68.42 | 92.63 | -0.28% | 1.48x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | ONDO/USD | 0.15733 | 89.92 | -0.17% | 0.70x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 5 | DGAI/USD ⭐ | 0.7472 | 78.86 | +0.25% | 1.14x | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 6 | ETH/USD | 1545.74 | 78.67 | +0.32% | 0.46x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 7 | SUI/USD | 0.5768 | 76.84 | +0.33% | 0.99x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 60.31 | 74.59 | -0.07% | 0.25x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 9 | ADA/USD | 0.130092 | 72.49 | +0.33% | 0.54x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.77868 | 71.61 | +0.00% | 0.40x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | MON/USD | 0.00798 | 70.94 | +0.00% | 0.49x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 12 | QNT/USD | 124.15 | 69.81 | -0.68% | 0.31x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0511975 | 100.00 | +0.50% | 1.54x | 10571 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD | 0.115401 | 82.83 | +0.48% | 1.24x | 7360 | STRONG 76/100 | HIGH 62/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.74627 | 79.88 | +0.29% | 1.15x | 41959 | STRONG 75/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** XDG/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
