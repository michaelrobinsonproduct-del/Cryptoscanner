# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T08:13:03.735461+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50756653059
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 33566f3d9a09823365b4c4deee58b18825dfd59d (atomic ledger/results publication)
**Ledger generation:** 4861 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 170.3275 | 68.225 | 53.289 | +0.59% | -0.01% | 4.62x | 4.8 | 2026-12-21T08:12:58.955440+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SKY/USD | 0.0458 | 66.363 | 47.278 | +2.74% | +0.82% | 8.66x | 6.6 | 2026-12-21T08:12:58.955440+00:00 | Not calibrated | STRONG 88/100 | HIGH 67/100 | Watch | WATCH |
| 3 | UNI/USD | 4.4711 | 62.875 | 47.148 | +1.44% | +0.15% | 4.14x | 5.1 | 2026-12-21T08:12:58.955440+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | INJ/USD | 5.085 | 55.359 | 58.627 | +3.78% | -0.35% | 0.85x | 7.9 | 2026-12-21T08:12:58.955440+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 5 | DCR/USD | 7.5 | 48.566 | 31.100 | +0.77% | +0.49% | 62.04x | 10.7 | 2026-12-21T08:12:58.955440+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 3.8131 | 22.439 | 32.344 | +1.21% | -0.28% | 0.15x | 19.2 | 2026-12-21T08:12:58.955440+00:00 | Not calibrated | WEAK 11/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | INJ/USD | 58.627 | 5.085 | -0.35% | 0.85x |
| 2 | TAO/USD | 53.289 | 170.3275 | -0.01% | 4.62x |
| 3 | SKY/USD | 47.278 | 0.0458 | +0.82% | 8.66x |
| 4 | UNI/USD | 47.148 | 4.4711 | +0.15% | 4.14x |
| 5 | PIEVERSE/USD | 32.344 | 3.8131 | -0.28% | 0.15x |
| 6 | DCR/USD | 31.100 | 7.5 | +0.49% | 62.04x |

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

- Persisted scans: 4861; predictions: 47670; observations: 2937165.
- Matured sampled outcomes across 1/6/24/48h: 140717; gap abstentions: 46991. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50756653059 · **Generation:** 4861 · **Legacy run:** 50756653059
**Main quote time:** 2026-12-21T08:13:03.735461+00:00 · **Legacy report time:** 2026-12-21T08:13:37.358583+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 170.3275 | 68.22 | -0.01% | 4.62x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 2 | SKY/USD ⭐ | 0.0458 | 66.36 | +0.82% | 8.66x | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 4.4711 | 62.88 | +0.15% | 4.14x | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | INJ/USD | 5.085 | 55.36 | -0.35% | 0.85x | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing |
| 5 | DCR/USD ⭐ | 7.5 | 48.57 | +0.49% | 62.04x | STRONG 84/100 | VERY_HIGH 73/100 | Watch |
| 6 | PIEVERSE/USD | 3.8131 | 22.44 | -0.28% | 0.15x | WEAK 11/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.0457 | 60.11 | +0.82% | 8.66x | 2241 | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 2 | UNI/USD ⭐ | 4.4577 | 56.29 | +0.15% | 4.14x | 4660 | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | DCR/USD ⭐ | 7.523 | 44.08 | +0.49% | 62.04x | 2526 | STRONG 82/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** SKY/USD, UNI/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
