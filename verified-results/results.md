# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T09:34:50.337933+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51298245819
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 83d51334350d45d173fd384270df5e6f01f8a594 (atomic ledger/results publication)
**Ledger generation:** 5136 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15854 | 64.001 | 45.248 | +1.10% | +0.75% | 17.81x | 15.2 | 2026-12-23T09:34:44.257425+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 29.834 | 58.124 | 56.506 | +0.92% | -0.50% | 1.41x | 6.7 | 2026-12-23T09:34:44.257425+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 3 | MON/USD | 0.00824 | 49.665 | 54.469 | +3.13% | +0.36% | 0.34x | 12.1 | 2026-12-23T09:34:44.257425+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | TRX/USD | 0.283682 | 34.570 | 43.261 | +0.25% | +0.04% | 0.11x | 1.2 | 2026-12-23T09:34:44.257425+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.7671 | 27.141 | 35.568 | +0.89% | +0.09% | 0.11x | 5.2 | 2026-12-23T09:34:44.257425+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 56.506 | 29.834 | -0.50% | 1.41x |
| 2 | MON/USD | 54.469 | 0.00824 | +0.36% | 0.34x |
| 3 | ONDO/USD | 45.248 | 0.15854 | +0.75% | 17.81x |
| 4 | TRX/USD | 43.261 | 0.283682 | +0.04% | 0.11x |
| 5 | TRUMP/USD | 35.568 | 0.7671 | +0.09% | 0.11x |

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

- Persisted scans: 5136; predictions: 49801; observations: 3101988.
- Matured sampled outcomes across 1/6/24/48h: 146321; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1034 (sampled only; not a success-rate estimate).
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

**Writer:** 51298245819 · **Generation:** 5136 · **Legacy run:** 51298245819
**Main quote time:** 2026-12-23T09:34:50.337933+00:00 · **Legacy report time:** 2026-12-23T09:35:46.168196+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15854 | 64.00 | +0.75% | 17.81x | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD | 29.834 | 58.12 | -0.50% | 1.41x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 3 | MON/USD | 0.00824 | 49.67 | +0.36% | 0.34x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 4 | TRX/USD | 0.283682 | 34.57 | +0.04% | 0.11x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 5 | TRUMP/USD | 0.7671 | 27.14 | +0.09% | 0.11x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15832 | 51.45 | +0.30% | 14.80x | 14548 | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 2 | VIRTUAL/USD | 0.2987 | 29.74 | +0.30% | 5.48x | 743 | STRONG 70/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
