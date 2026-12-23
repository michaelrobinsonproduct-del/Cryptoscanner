# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T12:23:57.111023+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51330570413
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 69bc8c772b7105d65fc98e9384bba81243ac3b33 (atomic ledger/results publication)
**Ledger generation:** 5150 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00852 | 94.503 | 72.971 | +6.63% | +1.31% | 4.47x | 23.5 | 2026-12-23T12:23:51.631417+00:00 | Not calibrated | STRONG 92/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | RIVER/USD | 1.1944 | 90.376 | 58.864 | +7.12% | +3.30% | 4.62x | 36.6 | 2026-12-23T12:23:51.631417+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.15803 | 64.638 | 43.763 | +0.77% | +1.17% | 8.42x | 12.0 | 2026-12-23T12:23:51.631417+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Watch | WATCH |
| 4 | KAS/USD | 0.02252 | 43.176 | 34.057 | +1.03% | +0.18% | 1.82x | 17.8 | 2026-12-23T12:23:51.631417+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 5 | WLFI/USD | 0.00681 | 29.646 | 52.248 | +5.91% | -4.50% | 0.99x | 44.1 | 2026-12-23T12:23:51.631417+00:00 | Not calibrated | WEAK 5/100 | EXTREME 99/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 72.971 | 0.00852 | +1.31% | 4.47x |
| 2 | RIVER/USD | 58.864 | 1.1944 | +3.30% | 4.62x |
| 3 | WLFI/USD | 52.248 | 0.00681 | -4.50% | 0.99x |
| 4 | ONDO/USD | 43.763 | 0.15803 | +1.17% | 8.42x |
| 5 | KAS/USD | 34.057 | 0.02252 | +0.18% | 1.82x |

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

- Persisted scans: 5150; predictions: 49861; observations: 3110402.
- Matured sampled outcomes across 1/6/24/48h: 146711; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1050 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51330570413 · **Generation:** 5150 · **Legacy run:** 51330570413
**Main quote time:** 2026-12-23T12:23:57.111023+00:00 · **Legacy report time:** 2026-12-23T12:24:41.241165+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00852 | 94.50 | +1.31% | 4.47x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | RIVER/USD ⭐ | 1.1944 | 90.38 | +3.30% | 4.62x | STRONG 95/100 | VERY_HIGH 82/100 | Watch |
| 3 | ONDO/USD ⭐ | 0.15803 | 64.64 | +1.17% | 8.42x | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 4 | KAS/USD ⭐ | 0.02252 | 43.18 | +0.18% | 1.82x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 5 | WLFI/USD | 0.00681 | 29.65 | -4.50% | 0.99x | WEAK 5/100 | EXTREME 99/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00851 | 87.75 | +1.31% | 4.47x | 6340 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | RIVER/USD ⭐ | 1.2 | 85.49 | +3.30% | 4.62x | 2424 | STRONG 98/100 | VERY_HIGH 82/100 | Watch |
| 3 | ONDO/USD ⭐ | 0.15803 | 53.74 | +1.17% | 8.42x | 13256 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | KAS/USD ⭐ | 0.02252 | 41.64 | +0.18% | 1.82x | 3052 | MODERATE 66/100 | HIGH 60/100 | Watch |

**Same-run overlap:** MON/USD, RIVER/USD, ONDO/USD, KAS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
