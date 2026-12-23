# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T10:59:29.954677+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51314526905
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 409d4231e62f33ae0e4a0ea12f6f2dfaa074ee13 (atomic ledger/results publication)
**Ledger generation:** 5143 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.79229 | 62.122 | 69.866 | +6.08% | -1.20% | 0.83x | 35.9 | 2026-12-23T10:59:24.581243+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 2 | WLFI/USD | 0.00684 | 55.816 | 62.495 | +6.38% | +0.44% | 0.11x | 29.2 | 2026-12-23T10:59:24.581243+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | MON/USD | 0.00835 | 54.231 | 58.666 | +4.51% | -0.48% | 0.79x | 24.0 | 2026-12-23T10:59:24.581243+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | VVV/USD | 29.953 | 53.502 | 59.236 | +1.32% | -0.20% | 0.53x | 5.0 | 2026-12-23T10:59:24.581243+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 69.866 | 0.79229 | -1.20% | 0.83x |
| 2 | WLFI/USD | 62.495 | 0.00684 | +0.44% | 0.11x |
| 3 | VVV/USD | 59.236 | 29.953 | -0.20% | 0.53x |
| 4 | MON/USD | 58.666 | 0.00835 | -0.48% | 0.79x |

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

- Persisted scans: 5143; predictions: 49831; observations: 3106195.
- Matured sampled outcomes across 1/6/24/48h: 146497; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1042 (sampled only; not a success-rate estimate).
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

**Writer:** 51314526905 · **Generation:** 5143 · **Legacy run:** 51314526905
**Main quote time:** 2026-12-23T10:59:29.954677+00:00 · **Legacy report time:** 2026-12-23T11:00:19.574148+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.79229 | 62.12 | -1.20% | 0.83x | WEAK 31/100 | VERY_HIGH 84/100 | Do nothing |
| 2 | WLFI/USD | 0.00684 | 55.82 | +0.44% | 0.11x | MODERATE 48/100 | EXTREME 87/100 | Do nothing |
| 3 | MON/USD | 0.00835 | 54.23 | -0.48% | 0.79x | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | VVV/USD | 29.953 | 53.50 | -0.20% | 0.53x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.78902 | 82.46 | +0.69% | 1.32x | 40178 | STRONG 81/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
