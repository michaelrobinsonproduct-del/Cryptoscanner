# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T03:22:57.835430+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47741595089
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 14933023a9f5fc32b852e36e00dc3adf10443ebf (atomic ledger/results publication)
**Ledger generation:** 3334 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SHX/USD | 0.00314 | 82.619 | 62.241 | +4.67% | +1.08% | 5.82x | 3.2 | 2026-12-07T03:22:49.755953+00:00 | Not calibrated | STRONG 96/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | LTC/USD | 35.25 | 76.006 | 65.086 | +1.64% | -0.39% | 2.29x | 2.8 | 2026-12-07T03:22:49.755953+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1466.78 | 70.001 | 72.346 | +2.52% | -0.22% | 0.88x | 0.6 | 2026-12-07T03:22:49.755953+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XMR/USD | 308.62 | 68.997 | 66.553 | +3.48% | +0.35% | 1.07x | 25.7 | 2026-12-07T03:22:49.755953+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0494986 | 66.401 | 61.945 | +1.02% | -0.35% | 1.62x | 0.4 | 2026-12-07T03:22:49.755953+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | QNT/USD | 122.35 | 64.611 | 62.052 | +1.94% | +0.25% | 1.13x | 8.2 | 2026-12-07T03:22:49.755953+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SUI/USD | 0.591 | 64.148 | 57.711 | +0.75% | -0.60% | 1.95x | 5.1 | 2026-12-07T03:22:49.755953+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.541e-06 | 61.202 | 58.555 | +0.91% | +0.34% | 1.09x | 5.7 | 2026-12-07T03:22:49.755953+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.734 | 60.839 | 48.873 | +1.34% | -0.61% | 4.88x | 5.2 | 2026-12-07T03:22:49.755953+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XBT/USD | 47002.5 | 60.476 | 64.296 | +1.33% | -0.35% | 0.79x | 0.0 | 2026-12-07T03:22:49.755953+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XRP/USD | 0.77666 | 58.154 | 61.274 | +0.97% | -0.59% | 0.98x | 1.0 | 2026-12-07T03:22:49.755953+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | NIGHT/USD | 0.04657 | 57.397 | 61.358 | +2.62% | +0.84% | 0.18x | 4.3 | 2026-12-07T03:22:49.755953+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 72.346 | 1466.78 | -0.22% | 0.88x |
| 2 | XMR/USD | 66.553 | 308.62 | +0.35% | 1.07x |
| 3 | LTC/USD | 65.086 | 35.25 | -0.39% | 2.29x |
| 4 | XBT/USD | 64.296 | 47002.5 | -0.35% | 0.79x |
| 5 | SHX/USD | 62.241 | 0.00314 | +1.08% | 5.82x |
| 6 | QNT/USD | 62.052 | 122.35 | +0.25% | 1.13x |
| 7 | XDG/USD | 61.945 | 0.0494986 | -0.35% | 1.62x |
| 8 | NIGHT/USD | 61.358 | 0.04657 | +0.84% | 0.18x |
| 9 | XRP/USD | 61.274 | 0.77666 | -0.59% | 0.98x |
| 10 | PEPE/USD | 58.555 | 3.541e-06 | +0.34% | 1.09x |
| 11 | SUI/USD | 57.711 | 0.591 | -0.60% | 1.95x |
| 12 | AVAX/USD | 48.873 | 5.734 | -0.61% | 4.88x |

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

- Persisted scans: 3334; predictions: 30932; observations: 2022136.
- Matured sampled outcomes across 1/6/24/48h: 87331; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 606 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47741595089 · **Generation:** 3334 · **Legacy run:** 47741595089
**Main quote time:** 2026-12-07T03:22:57.835430+00:00 · **Legacy report time:** 2026-12-07T03:23:31.535826+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SHX/USD ⭐ | 0.00314 | 82.62 | +1.08% | 5.82x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | LTC/USD | 35.25 | 76.01 | -0.39% | 2.29x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1466.78 | 70.00 | -0.22% | 0.88x | WEAK 40/100 | HIGH 68/100 | Watch |
| 4 | XMR/USD ⭐ | 308.62 | 69.00 | +0.35% | 1.07x | MODERATE 69/100 | VERY_HIGH 74/100 | Watch |
| 5 | XDG/USD | 0.0494986 | 66.40 | -0.35% | 1.62x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | QNT/USD ⭐ | 122.35 | 64.61 | +0.25% | 1.13x | STRONG 77/100 | HIGH 62/100 | Watch |
| 7 | SUI/USD | 0.591 | 64.15 | -0.60% | 1.95x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 8 | PEPE/USD ⭐ | 3.541e-06 | 61.20 | +0.34% | 1.09x | STRONG 76/100 | HIGH 62/100 | Watch |
| 9 | AVAX/USD | 5.734 | 60.84 | -0.61% | 4.88x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 10 | XBT/USD | 47002.5 | 60.48 | -0.35% | 0.79x | WEAK 35/100 | HIGH 68/100 | Watch |
| 11 | XRP/USD | 0.77666 | 58.15 | -0.59% | 0.98x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 12 | NIGHT/USD | 0.04657 | 57.40 | +0.84% | 0.18x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SHX/USD ⭐ | 0.00314 | 88.52 | +1.08% | 5.82x | 2395 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 308.02 | 77.72 | +0.35% | 1.07x | 13609 | STRONG 79/100 | HIGH 68/100 | Watch |
| 3 | QNT/USD ⭐ | 122.21 | 62.23 | +0.25% | 1.13x | 10340 | STRONG 76/100 | HIGH 62/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.541e-06 | 58.69 | +0.34% | 1.09x | 10761 | STRONG 74/100 | HIGH 62/100 | Watch |
| 5 | BCH/USD | 183.47 | 55.47 | +0.37% | 1.12x | 5318 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SHX/USD, XMR/USD, QNT/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
