# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T16:57:39.778753+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52341629714
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8bfee81cf41393fcb1851428ff11e45520a06f6e (atomic ledger/results publication)
**Ledger generation:** 5691 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 34.011 | 94.595 | 90.423 | +5.67% | +1.13% | 0.85x | 6.5 | 2026-12-28T16:57:37.211008+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 2 | MON/USD | 0.0092 | 82.706 | 58.355 | +4.78% | +1.87% | 2.71x | 21.8 | 2026-12-28T16:57:37.211008+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.4211 | 68.522 | 72.707 | +6.77% | -0.25% | 0.70x | 9.8 | 2026-12-28T16:57:37.211008+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | AKE/USD | 0.00036973 | 54.491 | 53.654 | +4.56% | +0.18% | 0.99x | 19.3 | 2026-12-28T16:57:37.211008+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10382 | 51.346 | 52.405 | +1.58% | +0.51% | 0.64x | 1.0 | 2026-12-28T16:57:37.211008+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | JTO/USD | 0.1644 | 34.771 | 35.237 | +1.64% | -0.05% | 0.98x | 14.0 | 2026-12-28T16:57:37.211008+00:00 | Not calibrated | WEAK 17/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 90.423 | 34.011 | +1.13% | 0.85x |
| 2 | RIVER/USD | 72.707 | 1.4211 | -0.25% | 0.70x |
| 3 | MON/USD | 58.355 | 0.0092 | +1.87% | 2.71x |
| 4 | AKE/USD | 53.654 | 0.00036973 | +0.18% | 0.99x |
| 5 | ALGO/USD | 52.405 | 0.10382 | +0.51% | 0.64x |
| 6 | JTO/USD | 35.237 | 0.1644 | -0.05% | 0.98x |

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

- Persisted scans: 5691; predictions: 54594; observations: 3436690.
- Matured sampled outcomes across 1/6/24/48h: 166591; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52341629714 · **Generation:** 5691 · **Legacy run:** 52341629714
**Main quote time:** 2026-12-28T16:57:39.778753+00:00 · **Legacy report time:** 2026-12-28T16:58:14.505179+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 34.011 | 94.59 | +1.13% | 0.85x | STRONG 77/100 | HIGH 62/100 | Watch |
| 2 | MON/USD ⭐ | 0.0092 | 82.71 | +1.87% | 2.71x | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 3 | RIVER/USD | 1.4211 | 68.52 | -0.25% | 0.70x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 4 | AKE/USD | 0.00036973 | 54.49 | +0.18% | 0.99x | WEAK 42/100 | VERY_HIGH 80/100 | Watch |
| 5 | ALGO/USD | 0.10382 | 51.35 | +0.51% | 0.64x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | JTO/USD | 0.1644 | 34.77 | -0.05% | 0.98x | WEAK 17/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00923 | 85.92 | +1.87% | 2.71x | 4075 | STRONG 98/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
