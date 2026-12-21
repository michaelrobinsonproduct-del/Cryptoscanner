# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T02:37:39.714042+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50714625682
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** deceb260243a966a36b870f08fef1b52b7302acf (atomic ledger/results publication)
**Ledger generation:** 4837 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 67.55 | 69.593 | 57.166 | +0.52% | -0.51% | 5.00x | 3.0 | 2026-12-21T02:37:35.631441+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STRK/USD | 0.05418 | 62.878 | 48.245 | +0.63% | -0.07% | 3.50x | 16.6 | 2026-12-21T02:37:35.631441+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.1075 | 55.703 | 57.852 | +1.14% | +0.09% | 0.74x | 10.2 | 2026-12-21T02:37:35.631441+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | DCR/USD | 7.468 | 42.134 | 29.732 | +0.34% | -0.07% | 2.27x | 6.7 | 2026-12-21T02:37:35.631441+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | MON/USD | 0.00815 | 33.490 | 37.766 | +1.49% | +0.37% | 0.39x | 12.3 | 2026-12-21T02:37:35.631441+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | TON/USD | 0.761 | 28.641 | 28.439 | +0.53% | -0.52% | 1.28x | 13.2 | 2026-12-21T02:37:35.631441+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | AKE/USD | 0.00039854 | 26.845 | 19.389 | +0.65% | -0.50% | 2.00x | 34.0 | 2026-12-21T02:37:35.631441+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 78/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 57.852 | 0.1075 | +0.09% | 0.74x |
| 2 | HYPE/USD | 57.166 | 67.55 | -0.51% | 5.00x |
| 3 | STRK/USD | 48.245 | 0.05418 | -0.07% | 3.50x |
| 4 | MON/USD | 37.766 | 0.00815 | +0.37% | 0.39x |
| 5 | DCR/USD | 29.732 | 7.468 | -0.07% | 2.27x |
| 6 | TON/USD | 28.439 | 0.761 | -0.52% | 1.28x |
| 7 | AKE/USD | 19.389 | 0.00039854 | -0.50% | 2.00x |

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

- Persisted scans: 4837; predictions: 47540; observations: 2922669.
- Matured sampled outcomes across 1/6/24/48h: 140573; gap abstentions: 46423. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50714625682 · **Generation:** 4837 · **Legacy run:** 50714625682
**Main quote time:** 2026-12-21T02:37:39.714042+00:00 · **Legacy report time:** 2026-12-21T02:38:12.674207+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 67.55 | 69.59 | -0.51% | 5.00x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD | 0.05418 | 62.88 | -0.07% | 3.50x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 3 | ALGO/USD | 0.1075 | 55.70 | +0.09% | 0.74x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 4 | DCR/USD | 7.468 | 42.13 | -0.07% | 2.27x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 5 | MON/USD | 0.00815 | 33.49 | +0.37% | 0.39x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |
| 6 | TON/USD | 0.761 | 28.64 | -0.52% | 1.28x | WEAK 19/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | AKE/USD | 0.00039854 | 26.85 | -0.50% | 2.00x | WEAK 23/100 | VERY_HIGH 78/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.1253 | 36.48 | +0.48% | 1.24x | 6261 | MODERATE 53/100 | HIGH 62/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
