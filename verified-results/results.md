# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T14:38:36.402298+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49564555658
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 79e7f4a486dc677e0131471925466c5f12251640 (atomic ledger/results publication)
**Ledger generation:** 4256 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09807 | 93.373 | 97.961 | +7.77% | -0.09% | 0.59x | 4.1 | 2026-12-15T14:38:30.252701+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | INJ/USD | 4.796 | 80.916 | 65.498 | +3.74% | +0.08% | 4.53x | 6.3 | 2026-12-15T14:38:30.252701+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | QNT/USD | 115.79 | 79.453 | 73.217 | +4.14% | -0.44% | 1.84x | 6.1 | 2026-12-15T14:38:30.252701+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TAO/USD | 147.6874 | 77.517 | 66.768 | +2.32% | -0.85% | 2.66x | 9.0 | 2026-12-15T14:38:30.252701+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CC/USD | 0.07466 | 74.966 | 78.719 | +6.73% | -0.07% | 0.66x | 9.4 | 2026-12-15T14:38:30.252701+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.5345 | 69.525 | 71.739 | +5.51% | -0.03% | 0.79x | 5.9 | 2026-12-15T14:38:30.252701+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03546 | 68.321 | 68.006 | +3.05% | -0.59% | 1.32x | 5.6 | 2026-12-15T14:38:30.252701+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PONS/USD | 0.146 | 61.719 | 72.647 | +8.87% | -1.69% | 0.75x | 6.9 | 2026-12-15T14:38:30.252701+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1388.38 | 61.214 | 55.385 | +0.35% | -0.35% | 1.76x | 4.1 | 2026-12-15T14:38:30.252701+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.74869 | 57.072 | 56.439 | +0.44% | -0.54% | 1.33x | 3.3 | 2026-12-15T14:38:30.252701+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ADA/USD | 0.120961 | 56.949 | 63.630 | +2.77% | -0.84% | 0.75x | 6.7 | 2026-12-15T14:38:30.252701+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | UNI/USD | 3.8506 | 56.310 | 51.854 | +1.52% | -0.73% | 1.81x | 4.7 | 2026-12-15T14:38:30.252701+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 97.961 | 0.09807 | -0.09% | 0.59x |
| 2 | CC/USD | 78.719 | 0.07466 | -0.07% | 0.66x |
| 3 | QNT/USD | 73.217 | 115.79 | -0.44% | 1.84x |
| 4 | PONS/USD | 72.647 | 0.146 | -1.69% | 0.75x |
| 5 | PEARL/USD | 71.739 | 1.5345 | -0.03% | 0.79x |
| 6 | NIGHT/USD | 68.006 | 0.03546 | -0.59% | 1.32x |
| 7 | TAO/USD | 66.768 | 147.6874 | -0.85% | 2.66x |
| 8 | INJ/USD | 65.498 | 4.796 | +0.08% | 4.53x |
| 9 | ADA/USD | 63.630 | 0.120961 | -0.84% | 0.75x |
| 10 | XRP/USD | 56.439 | 0.74869 | -0.54% | 1.33x |
| 11 | ETH/USD | 55.385 | 1388.38 | -0.35% | 1.76x |
| 12 | UNI/USD | 51.854 | 3.8506 | -0.73% | 1.81x |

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

- Persisted scans: 4256; predictions: 40984; observations: 2574092.
- Matured sampled outcomes across 1/6/24/48h: 121757; gap abstentions: 37600. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49564555658 · **Generation:** 4256 · **Legacy run:** 49564555658
**Main quote time:** 2026-12-15T14:38:36.402298+00:00 · **Legacy report time:** 2026-12-15T14:39:07.464810+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09807 | 93.37 | -0.09% | 0.59x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 2 | INJ/USD ⭐ | 4.796 | 80.92 | +0.08% | 4.53x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | QNT/USD | 115.79 | 79.45 | -0.44% | 1.84x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | TAO/USD | 147.6874 | 77.52 | -0.85% | 2.66x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | CC/USD | 0.07466 | 74.97 | -0.07% | 0.66x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 6 | PEARL/USD | 1.5345 | 69.53 | -0.03% | 0.79x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |
| 7 | NIGHT/USD | 0.03546 | 68.32 | -0.59% | 1.32x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 8 | PONS/USD | 0.146 | 61.72 | -1.69% | 0.75x | WEAK 36/100 | VERY_HIGH 84/100 | Do nothing |
| 9 | ETH/USD | 1388.38 | 61.21 | -0.35% | 1.76x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.74869 | 57.07 | -0.54% | 1.33x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 11 | ADA/USD | 0.120961 | 56.95 | -0.84% | 0.75x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 12 | UNI/USD | 3.8506 | 56.31 | -0.73% | 1.81x | MODERATE 48/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 4.796 | 85.11 | +0.08% | 4.53x | 5846 | STRONG 98/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD | 0.04375 | 75.84 | +1.33% | 1.27x | 9024 | MODERATE 58/100 | HIGH 67/100 | Watch |

**Same-run overlap:** INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
