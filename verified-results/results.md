# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T17:36:32.877817+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47679936170
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5203a309a09734081ee0fd9c76981da9a552fe5c (atomic ledger/results publication)
**Ledger generation:** 3275 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1443.52 | 101.532 | 99.965 | +8.71% | -0.12% | 1.22x | 0.1 | 2026-12-06T17:36:25.060092+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XBT/USD | 46680.4 | 99.882 | 99.989 | +8.49% | +0.03% | 0.97x | 0.0 | 2026-12-06T17:36:25.060092+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 3 | INJ/USD | 5.443 | 96.550 | 96.326 | +11.56% | -0.26% | 1.15x | 7.3 | 2026-12-06T17:36:25.060092+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 4 | UNI/USD | 4.0136 | 95.762 | 94.774 | +7.18% | -0.08% | 1.14x | 7.5 | 2026-12-06T17:36:25.060092+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SOL/USD | 61.94 | 93.987 | 99.193 | +9.53% | -0.16% | 0.56x | 1.6 | 2026-12-06T17:36:25.060092+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0489152 | 91.992 | 98.938 | +9.94% | +0.04% | 0.28x | 2.1 | 2026-12-06T17:36:25.060092+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HYPE/USD | 61.57 | 91.305 | 88.037 | +4.84% | +0.23% | 1.21x | 1.6 | 2026-12-06T17:36:25.060092+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04502 | 89.794 | 77.885 | +4.36% | -0.62% | 4.30x | 2.2 | 2026-12-06T17:36:25.060092+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TAO/USD | 156.529 | 88.094 | 95.366 | +8.60% | -0.27% | 0.41x | 9.3 | 2026-12-06T17:36:25.060092+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.696 | 87.549 | 88.094 | +6.53% | +0.18% | 0.86x | 5.3 | 2026-12-06T17:36:25.060092+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 11 | LTC/USD | 33.95 | 87.030 | 89.182 | +5.30% | -0.15% | 0.86x | 5.9 | 2026-12-06T17:36:25.060092+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5911 | 85.258 | 90.867 | +5.37% | -0.22% | 0.55x | 3.4 | 2026-12-06T17:36:25.060092+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46680.4 | +0.03% | 0.97x |
| 2 | ETH/USD | 99.965 | 1443.52 | -0.12% | 1.22x |
| 3 | SOL/USD | 99.193 | 61.94 | -0.16% | 0.56x |
| 4 | XDG/USD | 98.938 | 0.0489152 | +0.04% | 0.28x |
| 5 | INJ/USD | 96.326 | 5.443 | -0.26% | 1.15x |
| 6 | TAO/USD | 95.366 | 156.529 | -0.27% | 0.41x |
| 7 | UNI/USD | 94.774 | 4.0136 | -0.08% | 1.14x |
| 8 | SUI/USD | 90.867 | 0.5911 | -0.22% | 0.55x |
| 9 | LTC/USD | 89.182 | 33.95 | -0.15% | 0.86x |
| 10 | AVAX/USD | 88.094 | 5.696 | +0.18% | 0.86x |
| 11 | HYPE/USD | 88.037 | 61.57 | +0.23% | 1.21x |
| 12 | NIGHT/USD | 77.885 | 0.04502 | -0.62% | 4.30x |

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

- Persisted scans: 3275; predictions: 30261; observations: 1986271.
- Matured sampled outcomes across 1/6/24/48h: 85038; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 566 (sampled only; not a success-rate estimate).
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

**Writer:** 47679936170 · **Generation:** 3275 · **Legacy run:** 47679936170
**Main quote time:** 2026-12-06T17:36:32.877817+00:00 · **Legacy report time:** 2026-12-06T17:36:57.000762+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1443.52 | 101.53 | -0.12% | 1.22x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 2 | XBT/USD | 46680.4 | 99.88 | +0.03% | 0.97x | STRONG 70/100 | HIGH 62/100 | Watch |
| 3 | INJ/USD | 5.443 | 96.55 | -0.26% | 1.15x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 4 | UNI/USD | 4.0136 | 95.76 | -0.08% | 1.14x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 5 | SOL/USD | 61.94 | 93.99 | -0.16% | 0.56x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 6 | XDG/USD | 0.0489152 | 91.99 | +0.04% | 0.28x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 7 | HYPE/USD ⭐ | 61.57 | 91.30 | +0.23% | 1.21x | STRONG 91/100 | HIGH 62/100 | Watch |
| 8 | NIGHT/USD | 0.04502 | 89.79 | -0.62% | 4.30x | STRONG 75/100 | HIGH 61/100 | Watch |
| 9 | TAO/USD | 156.529 | 88.09 | -0.27% | 0.41x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 10 | AVAX/USD | 5.696 | 87.55 | +0.18% | 0.86x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 11 | LTC/USD | 33.95 | 87.03 | -0.15% | 0.86x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 12 | SUI/USD | 0.5911 | 85.26 | -0.22% | 0.55x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.53 | 98.28 | +0.23% | 1.21x | 31450 | STRONG 94/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
