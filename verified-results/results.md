# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T20:27:04.205862+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47697454713
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ff82cecef3eedd301809433c95d84badcd05a27d (atomic ledger/results publication)
**Ledger generation:** 3292 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.371 | 111.006 | 98.139 | +10.08% | -0.43% | 3.15x | 3.7 | 2026-12-06T20:26:56.482768+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LTC/USD | 34.41 | 100.458 | 97.092 | +6.73% | +0.59% | 1.04x | 5.8 | 2026-12-06T20:26:56.482768+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XBT/USD | 46678.2 | 99.946 | 99.989 | +8.48% | -0.31% | 1.15x | 0.0 | 2026-12-06T20:26:56.482768+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 4 | TAO/USD | 158.2963 | 99.605 | 97.415 | +9.83% | +0.14% | 1.15x | 5.2 | 2026-12-06T20:26:56.482768+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0491764 | 98.930 | 99.288 | +10.53% | -0.22% | 1.07x | 1.4 | 2026-12-06T20:26:56.482768+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ETH/USD | 1451.41 | 96.335 | 99.966 | +9.30% | -0.13% | 0.70x | 0.1 | 2026-12-06T20:26:56.482768+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | HYPE/USD | 62.4 | 93.164 | 97.140 | +6.25% | -0.10% | 0.65x | 3.2 | 2026-12-06T20:26:56.482768+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | QNT/USD | 120.26 | 91.709 | 92.583 | +7.61% | -0.66% | 1.24x | 9.2 | 2026-12-06T20:26:56.482768+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XRP/USD | 0.77819 | 91.591 | 93.978 | +5.58% | -0.03% | 0.78x | 0.1 | 2026-12-06T20:26:56.482768+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SOL/USD | 62.01 | 90.778 | 99.194 | +9.66% | -0.23% | 0.27x | 1.6 | 2026-12-06T20:26:56.482768+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5933 | 87.220 | 93.617 | +5.76% | +0.02% | 0.35x | 3.4 | 2026-12-06T20:26:56.482768+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 462.74 | 83.766 | 86.524 | +8.94% | -0.12% | 0.78x | 1.9 | 2026-12-06T20:26:56.482768+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46678.2 | -0.31% | 1.15x |
| 2 | ETH/USD | 99.966 | 1451.41 | -0.13% | 0.70x |
| 3 | XDG/USD | 99.288 | 0.0491764 | -0.22% | 1.07x |
| 4 | SOL/USD | 99.194 | 62.01 | -0.23% | 0.27x |
| 5 | INJ/USD | 98.139 | 5.371 | -0.43% | 3.15x |
| 6 | TAO/USD | 97.415 | 158.2963 | +0.14% | 1.15x |
| 7 | HYPE/USD | 97.140 | 62.4 | -0.10% | 0.65x |
| 8 | LTC/USD | 97.092 | 34.41 | +0.59% | 1.04x |
| 9 | XRP/USD | 93.978 | 0.77819 | -0.03% | 0.78x |
| 10 | SUI/USD | 93.617 | 0.5933 | +0.02% | 0.35x |
| 11 | QNT/USD | 92.583 | 120.26 | -0.66% | 1.24x |
| 12 | BNB/USD | 86.524 | 462.74 | -0.12% | 0.78x |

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

- Persisted scans: 3292; predictions: 30465; observations: 1996602.
- Matured sampled outcomes across 1/6/24/48h: 85738; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 583 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47697454713 · **Generation:** 3292 · **Legacy run:** 47697454713
**Main quote time:** 2026-12-06T20:27:04.205862+00:00 · **Legacy report time:** 2026-12-06T20:27:35.617446+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD | 5.371 | 111.01 | -0.43% | 3.15x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | LTC/USD ⭐ | 34.41 | 100.46 | +0.59% | 1.04x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD | 46678.2 | 99.95 | -0.31% | 1.15x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 4 | TAO/USD ⭐ | 158.2963 | 99.60 | +0.14% | 1.15x | STRONG 85/100 | HIGH 62/100 | Watch |
| 5 | XDG/USD | 0.0491764 | 98.93 | -0.22% | 1.07x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 6 | ETH/USD | 1451.41 | 96.33 | -0.13% | 0.70x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 7 | HYPE/USD | 62.4 | 93.16 | -0.10% | 0.65x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 8 | QNT/USD | 120.26 | 91.71 | -0.66% | 1.24x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 9 | XRP/USD | 0.77819 | 91.59 | -0.03% | 0.78x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 10 | SOL/USD | 62.01 | 90.78 | -0.23% | 0.27x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 11 | SUI/USD | 0.5933 | 87.22 | +0.02% | 0.35x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 462.74 | 83.77 | -0.12% | 0.78x | MODERATE 47/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 158.3787 | 87.78 | +0.14% | 1.15x | 11562 | STRONG 79/100 | HIGH 62/100 | Watch |
| 2 | LTC/USD ⭐ | 34.44 | 86.93 | +0.59% | 1.04x | 18750 | STRONG 88/100 | HIGH 62/100 | Watch |

**Same-run overlap:** LTC/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
