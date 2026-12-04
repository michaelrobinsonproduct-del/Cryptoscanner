# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T12:45:00.495570+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47336279440
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 0838c2da50bebfadfae5c478d8fca1da33d13c49 (atomic ledger/results publication)
**Ledger generation:** 2999 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03571 | 78.257 | 76.492 | +4.48% | -0.69% | 1.52x | 19.7 | 2026-12-04T12:44:53.451195+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002634 | 64.703 | 49.320 | +1.46% | +0.08% | 7.75x | 15.2 | 2026-12-04T12:44:53.451195+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.40692 | 58.772 | 42.401 | +1.27% | +0.27% | 2.58x | 11.6 | 2026-12-04T12:44:53.451195+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DCR/USD | 9.863 | 50.559 | 35.154 | +0.62% | +0.08% | 10.66x | 1.0 | 2026-12-04T12:44:53.451195+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 5 | XPL/USD | 0.04624 | 46.238 | 39.350 | +1.16% | -0.11% | 1.74x | 4.3 | 2026-12-04T12:44:53.451195+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 6 | FET/USD | 0.1185 | 42.469 | 28.314 | +0.59% | -0.17% | 4.65x | 25.3 | 2026-12-04T12:44:53.451195+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | POL/USD | 0.06848 | 38.208 | 31.012 | +0.35% | +0.26% | 1.59x | 13.1 | 2026-12-04T12:44:53.451195+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 8 | GALA/USD | 0.001344 | 27.672 | 30.843 | +1.05% | +0.75% | 0.31x | 14.9 | 2026-12-04T12:44:53.451195+00:00 | Not calibrated | WEAK 39/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | ZEREBRO/USD | 0.02062 | 19.409 | 18.624 | +0.34% | +0.10% | 1.03x | 29.1 | 2026-12-04T12:44:53.451195+00:00 | Not calibrated | WEAK 25/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 76.492 | 0.03571 | -0.69% | 1.52x |
| 2 | PUMP/USD | 49.320 | 0.002634 | +0.08% | 7.75x |
| 3 | ASTER/USD | 42.401 | 0.40692 | +0.27% | 2.58x |
| 4 | XPL/USD | 39.350 | 0.04624 | -0.11% | 1.74x |
| 5 | DCR/USD | 35.154 | 9.863 | +0.08% | 10.66x |
| 6 | POL/USD | 31.012 | 0.06848 | +0.26% | 1.59x |
| 7 | GALA/USD | 30.843 | 0.001344 | +0.75% | 0.31x |
| 8 | FET/USD | 28.314 | 0.1185 | -0.17% | 4.65x |
| 9 | ZEREBRO/USD | 18.624 | 0.02062 | +0.10% | 1.03x |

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

- Persisted scans: 2999; predictions: 27341; observations: 1819243.
- Matured sampled outcomes across 1/6/24/48h: 75218; gap abstentions: 29898. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47336279440 · **Generation:** 2999 · **Legacy run:** 47336279440
**Main quote time:** 2026-12-04T12:45:00.495570+00:00 · **Legacy report time:** 2026-12-04T12:45:53.898288+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.03571 | 78.26 | -0.69% | 1.52x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 2 | PUMP/USD | 0.002634 | 64.70 | +0.08% | 7.75x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | ASTER/USD | 0.40692 | 58.77 | +0.27% | 2.58x | STRONG 79/100 | HIGH 61/100 | Watch |
| 4 | DCR/USD | 9.863 | 50.56 | +0.08% | 10.66x | STRONG 70/100 | HIGH 67/100 | Watch |
| 5 | XPL/USD | 0.04624 | 46.24 | -0.11% | 1.74x | WEAK 43/100 | HIGH 66/100 | Watch |
| 6 | FET/USD | 0.1185 | 42.47 | -0.17% | 4.65x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 7 | POL/USD | 0.06848 | 38.21 | +0.26% | 1.59x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 8 | GALA/USD | 0.001344 | 27.67 | +0.75% | 0.31x | WEAK 39/100 | EXTREME 88/100 | Do nothing |
| 9 | ZEREBRO/USD | 0.02062 | 19.41 | +0.10% | 1.03x | WEAK 25/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.03579 | 100.00 | +3.18% | 3.10x | 26311 | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | ALGO/USD | 0.10806 | 95.90 | +1.03% | 2.95x | 44896 | STRONG 98/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
