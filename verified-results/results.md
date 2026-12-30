# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T21:00:59.991495+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52838047736
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d12af4c9261ff2bb712cbbc7c92e1c0d9a2dde1f (atomic ledger/results publication)
**Ledger generation:** 5982 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 956 | 102.055 | 99.581 | +10.54% | +0.68% | 0.91x | 0.8 | 2026-12-30T21:00:53.481993+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.5179 | 93.043 | 96.625 | +10.46% | -0.08% | 0.68x | 6.8 | 2026-12-30T21:00:53.481993+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | UNI/USD | 4.7434 | 84.569 | 88.822 | +5.10% | -0.42% | 0.78x | 3.8 | 2026-12-30T21:00:53.481993+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 4 | CC/USD | 0.09363 | 81.929 | 86.114 | +4.52% | +0.19% | 0.49x | 1.1 | 2026-12-30T21:00:53.481993+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LIGHTER/USD | 2.37 | 73.021 | 80.838 | +7.78% | -0.34% | 0.39x | 12.7 | 2026-12-30T21:00:53.481993+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | ETH/USD | 1555.41 | 70.832 | 63.726 | +1.25% | -0.23% | 1.82x | 0.1 | 2026-12-30T21:00:53.481993+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04204 | 69.736 | 71.339 | +3.01% | -0.38% | 1.03x | 9.5 | 2026-12-30T21:00:53.481993+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.1172 | 63.156 | 72.232 | +3.13% | -0.06% | 0.12x | 9.4 | 2026-12-30T21:00:53.481993+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XBT/USD | 48196.8 | 55.673 | 57.523 | +0.36% | -0.12% | 0.87x | 0.0 | 2026-12-30T21:00:53.481993+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | ENA/USD | 0.1217 | 53.932 | 64.303 | +4.20% | -0.49% | 0.21x | 8.2 | 2026-12-30T21:00:53.481993+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.4266 | 46.435 | 45.952 | +1.85% | +0.11% | 0.99x | 4.9 | 2026-12-30T21:00:53.481993+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5202 | 33.412 | 38.050 | +0.37% | -0.33% | 0.70x | 1.9 | 2026-12-30T21:00:53.481993+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 99.581 | 956 | +0.68% | 0.91x |
| 2 | NEAR/USD | 96.625 | 2.5179 | -0.08% | 0.68x |
| 3 | UNI/USD | 88.822 | 4.7434 | -0.42% | 0.78x |
| 4 | CC/USD | 86.114 | 0.09363 | +0.19% | 0.49x |
| 5 | LIGHTER/USD | 80.838 | 2.37 | -0.34% | 0.39x |
| 6 | ALGO/USD | 72.232 | 0.1172 | -0.06% | 0.12x |
| 7 | NIGHT/USD | 71.339 | 0.04204 | -0.38% | 1.03x |
| 8 | ENA/USD | 64.303 | 0.1217 | -0.49% | 0.21x |
| 9 | ETH/USD | 63.726 | 1555.41 | -0.23% | 1.82x |
| 10 | XBT/USD | 57.523 | 48196.8 | -0.12% | 0.87x |
| 11 | PEARL/USD | 45.952 | 1.4266 | +0.11% | 0.99x |
| 12 | DOT/USD | 38.050 | 0.5202 | -0.33% | 0.70x |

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

- Persisted scans: 5982; predictions: 57810; observations: 3612631.
- Matured sampled outcomes across 1/6/24/48h: 176636; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52838047736 · **Generation:** 5982 · **Legacy run:** 52838047736
**Main quote time:** 2026-12-30T21:00:59.991495+00:00 · **Legacy report time:** 2026-12-30T21:01:49.614204+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 956 | 102.05 | +0.68% | 0.91x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | NEAR/USD | 2.5179 | 93.04 | -0.08% | 0.68x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 3 | UNI/USD | 4.7434 | 84.57 | -0.42% | 0.78x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 4 | CC/USD | 0.09363 | 81.93 | +0.19% | 0.49x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 5 | LIGHTER/USD | 2.37 | 73.02 | -0.34% | 0.39x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 6 | ETH/USD | 1555.41 | 70.83 | -0.23% | 1.82x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD | 0.04204 | 69.74 | -0.38% | 1.03x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 8 | ALGO/USD | 0.1172 | 63.16 | -0.06% | 0.12x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | XBT/USD | 48196.8 | 55.67 | -0.12% | 0.87x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 10 | ENA/USD | 0.1217 | 53.93 | -0.49% | 0.21x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | PEARL/USD | 1.4266 | 46.43 | +0.11% | 0.99x | WEAK 43/100 | HIGH 67/100 | Watch |
| 12 | DOT/USD | 0.5202 | 33.41 | -0.33% | 0.70x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
