# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T06:35:49.364060+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48941819785
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e43a25551efc0dad16b990f044c2c24af321012a (atomic ledger/results publication)
**Ledger generation:** 3874 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 745.75 | 97.963 | 81.454 | +4.02% | +0.30% | 5.38x | 3.4 | 2026-12-12T06:35:43.075942+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.585 | 77.666 | 62.752 | +1.35% | -0.02% | 4.29x | 3.4 | 2026-12-12T06:35:43.075942+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1309 | 68.852 | 72.581 | +9.54% | -1.58% | 1.42x | 7.7 | 2026-12-12T06:35:43.075942+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 4 | HYPE/USD | 60.06 | 62.394 | 57.094 | +0.42% | -0.17% | 1.61x | 1.7 | 2026-12-12T06:35:43.075942+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 47528.7 | 61.109 | 63.879 | +1.27% | -0.04% | 0.74x | 0.0 | 2026-12-12T06:35:43.075942+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | AVAX/USD | 5.896 | 59.347 | 63.633 | +3.80% | +0.03% | 0.55x | 5.1 | 2026-12-12T06:35:43.075942+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1460.83 | 56.307 | 60.778 | +0.83% | +0.06% | 0.52x | 0.1 | 2026-12-12T06:35:43.075942+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.04725 | 54.772 | 44.773 | +1.33% | -0.17% | 2.08x | 2.1 | 2026-12-12T06:35:43.075942+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 9 | SOL/USD | 57.86 | 53.933 | 61.100 | +0.99% | -0.19% | 0.38x | 1.7 | 2026-12-12T06:35:43.075942+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.663e-06 | 52.889 | 49.517 | +1.78% | -0.46% | 1.57x | 2.7 | 2026-12-12T06:35:43.075942+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LINK/USD | 7.2764 | 50.686 | 58.527 | +0.67% | +0.18% | 0.13x | 2.3 | 2026-12-12T06:35:43.075942+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0478138 | 50.398 | 55.254 | +1.13% | +0.09% | 0.47x | 1.1 | 2026-12-12T06:35:43.075942+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 81.454 | 745.75 | +0.30% | 5.38x |
| 2 | PONS/USD | 72.581 | 0.1309 | -1.58% | 1.42x |
| 3 | XBT/USD | 63.879 | 47528.7 | -0.04% | 0.74x |
| 4 | AVAX/USD | 63.633 | 5.896 | +0.03% | 0.55x |
| 5 | SUI/USD | 62.752 | 0.585 | -0.02% | 4.29x |
| 6 | SOL/USD | 61.100 | 57.86 | -0.19% | 0.38x |
| 7 | ETH/USD | 60.778 | 1460.83 | +0.06% | 0.52x |
| 8 | LINK/USD | 58.527 | 7.2764 | +0.18% | 0.13x |
| 9 | HYPE/USD | 57.094 | 60.06 | -0.17% | 1.61x |
| 10 | XDG/USD | 55.254 | 0.0478138 | +0.09% | 0.47x |
| 11 | PEPE/USD | 49.517 | 3.663e-06 | -0.46% | 1.57x |
| 12 | HBAR/USD | 44.773 | 0.04725 | -0.17% | 2.08x |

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

- Persisted scans: 3874; predictions: 36725; observations: 2344559.
- Matured sampled outcomes across 1/6/24/48h: 106097; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 782 (sampled only; not a success-rate estimate).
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

**Writer:** 48941819785 · **Generation:** 3874 · **Legacy run:** 48941819785
**Main quote time:** 2026-12-12T06:35:49.364060+00:00 · **Legacy report time:** 2026-12-12T06:36:39.413877+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 745.75 | 97.96 | +0.30% | 5.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD | 0.585 | 77.67 | -0.02% | 4.29x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | PONS/USD | 0.1309 | 68.85 | -1.58% | 1.42x | MODERATE 54/100 | VERY_HIGH 77/100 | Do nothing |
| 4 | HYPE/USD | 60.06 | 62.39 | -0.17% | 1.61x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 47528.7 | 61.11 | -0.04% | 0.74x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | AVAX/USD | 5.896 | 59.35 | +0.03% | 0.55x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1460.83 | 56.31 | +0.06% | 0.52x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | HBAR/USD | 0.04725 | 54.77 | -0.17% | 2.08x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 9 | SOL/USD | 57.86 | 53.93 | -0.19% | 0.38x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PEPE/USD | 3.663e-06 | 52.89 | -0.46% | 1.57x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 11 | LINK/USD | 7.2764 | 50.69 | +0.18% | 0.13x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0478138 | 50.40 | +0.09% | 0.47x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 746 | 99.25 | +0.30% | 5.38x | 25724 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PIEVERSE/USD | 4.7811 | 75.32 | +0.43% | 4.44x | 1912 | STRONG 88/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
