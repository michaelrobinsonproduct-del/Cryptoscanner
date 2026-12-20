# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T19:52:53.704211+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50671353147
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 269e6a677227ed05539c11829d8745132609f94b (atomic ledger/results publication)
**Ledger generation:** 4812 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.697 | 113.092 | 97.633 | +10.93% | +0.09% | 3.60x | 4.7 | 2026-12-20T19:52:44.932848+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.1129 | 102.334 | 87.290 | +8.06% | +0.01% | 3.27x | 8.9 | 2026-12-20T19:52:44.932848+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 3.8767 | 87.493 | 74.022 | +7.82% | -0.31% | 17.61x | 9.8 | 2026-12-20T19:52:44.932848+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04068 | 73.711 | 71.213 | +4.28% | -0.46% | 1.48x | 2.5 | 2026-12-20T19:52:44.932848+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PROS/USD | 0.6618 | 66.740 | 71.502 | +10.23% | -0.17% | 0.61x | 12.1 | 2026-12-20T19:52:44.932848+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | HYPE/USD | 66.94 | 65.255 | 58.990 | +0.68% | -0.09% | 1.67x | 1.5 | 2026-12-20T19:52:44.932848+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XMR/USD | 384.21 | 61.193 | 58.215 | +1.02% | +0.00% | 1.30x | 7.8 | 2026-12-20T19:52:44.932848+00:00 | Not calibrated | MODERATE 56/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.5323 | 58.822 | 53.801 | +4.77% | +0.88% | 1.06x | 27.5 | 2026-12-20T19:52:44.932848+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | ADA/USD | 0.133909 | 56.665 | 41.265 | +0.26% | +0.08% | 5.74x | 6.3 | 2026-12-20T19:52:44.932848+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LTC/USD | 44.06 | 50.737 | 53.031 | +0.55% | -0.23% | 0.88x | 2.3 | 2026-12-20T19:52:44.932848+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | LUNA/USD | 3.88e-05 | 36.223 | 45.147 | +3.11% | -0.49% | 0.35x | 15.5 | 2026-12-20T19:52:44.932848+00:00 | Not calibrated | WEAK 18/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | VET/USD | 0.004623 | 29.741 | 34.400 | +1.34% | +0.57% | 0.25x | 15.1 | 2026-12-20T19:52:44.932848+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 97.633 | 31.697 | +0.09% | 3.60x |
| 2 | ALGO/USD | 87.290 | 0.1129 | +0.01% | 3.27x |
| 3 | PIEVERSE/USD | 74.022 | 3.8767 | -0.31% | 17.61x |
| 4 | PROS/USD | 71.502 | 0.6618 | -0.17% | 0.61x |
| 5 | NIGHT/USD | 71.213 | 0.04068 | -0.46% | 1.48x |
| 6 | HYPE/USD | 58.990 | 66.94 | -0.09% | 1.67x |
| 7 | XMR/USD | 58.215 | 384.21 | +0.00% | 1.30x |
| 8 | PEARL/USD | 53.801 | 1.5323 | +0.88% | 1.06x |
| 9 | LTC/USD | 53.031 | 44.06 | -0.23% | 0.88x |
| 10 | LUNA/USD | 45.147 | 3.88e-05 | -0.49% | 0.35x |
| 11 | ADA/USD | 41.265 | 0.133909 | +0.08% | 5.74x |
| 12 | VET/USD | 34.400 | 0.004623 | +0.57% | 0.25x |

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

- Persisted scans: 4812; predictions: 47337; observations: 2907582.
- Matured sampled outcomes across 1/6/24/48h: 139823; gap abstentions: 46026. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50671353147 · **Generation:** 4812 · **Legacy run:** 50671353147
**Main quote time:** 2026-12-20T19:52:53.704211+00:00 · **Legacy report time:** 2026-12-20T19:53:25.999982+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.697 | 113.09 | +0.09% | 3.60x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD | 0.1129 | 102.33 | +0.01% | 3.27x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | PIEVERSE/USD | 3.8767 | 87.49 | -0.31% | 17.61x | STRONG 74/100 | HIGH 66/100 | Watch |
| 4 | NIGHT/USD | 0.04068 | 73.71 | -0.46% | 1.48x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | PROS/USD | 0.6618 | 66.74 | -0.17% | 0.61x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 6 | HYPE/USD | 66.94 | 65.25 | -0.09% | 1.67x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 7 | XMR/USD | 384.21 | 61.19 | +0.00% | 1.30x | MODERATE 56/100 | HIGH 55/100 | Watch |
| 8 | PEARL/USD ⭐ | 1.5323 | 58.82 | +0.88% | 1.06x | MODERATE 64/100 | VERY_HIGH 79/100 | Watch |
| 9 | ADA/USD | 0.133909 | 56.66 | +0.08% | 5.74x | STRONG 73/100 | HIGH 55/100 | Watch |
| 10 | LTC/USD | 44.06 | 50.74 | -0.23% | 0.88x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 11 | LUNA/USD | 3.88e-05 | 36.22 | -0.49% | 0.35x | WEAK 18/100 | EXTREME 94/100 | Do nothing |
| 12 | VET/USD | 0.004623 | 29.74 | +0.57% | 0.25x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.697 | 95.66 | +0.09% | 3.60x | 14241 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PEARL/USD ⭐ | 1.5341 | 75.37 | +0.88% | 1.06x | 5112 | STRONG 73/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** VVV/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
