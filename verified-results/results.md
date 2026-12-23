# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T12:54:45.567715+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51336308807
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 18af3ad6c02c9a8cb863b05fbe133faf4020056d (atomic ledger/results publication)
**Ledger generation:** 5153 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00857 | 69.282 | 73.653 | +7.26% | -1.95% | 1.54x | 23.4 | 2026-12-23T12:54:40.569922+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 2 | RIVER/USD | 1.2173 | 60.314 | 59.557 | +9.17% | +1.03% | 0.56x | 35.4 | 2026-12-23T12:54:40.569922+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | ONDO/USD | 0.15768 | 54.578 | 42.764 | +0.55% | +0.37% | 1.99x | 11.4 | 2026-12-23T12:54:40.569922+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | WLFI/USD | 0.0068 | 50.365 | 51.229 | +5.75% | +0.44% | 0.69x | 44.1 | 2026-12-23T12:54:40.569922+00:00 | Not calibrated | WEAK 40/100 | EXTREME 97/100 | Do nothing | WATCH |
| 5 | KAS/USD | 0.02256 | 32.986 | 37.570 | +1.21% | +0.00% | 0.54x | 13.3 | 2026-12-23T12:54:40.569922+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 73.653 | 0.00857 | -1.95% | 1.54x |
| 2 | RIVER/USD | 59.557 | 1.2173 | +1.03% | 0.56x |
| 3 | WLFI/USD | 51.229 | 0.0068 | +0.44% | 0.69x |
| 4 | ONDO/USD | 42.764 | 0.15768 | +0.37% | 1.99x |
| 5 | KAS/USD | 37.570 | 0.02256 | +0.00% | 0.54x |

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

- Persisted scans: 5153; predictions: 49877; observations: 3112205.
- Matured sampled outcomes across 1/6/24/48h: 146782; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1053 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51336308807 · **Generation:** 5153 · **Legacy run:** 51336308807
**Main quote time:** 2026-12-23T12:54:45.567715+00:00 · **Legacy report time:** 2026-12-23T12:55:42.667681+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00857 | 69.28 | -1.95% | 1.54x | MODERATE 45/100 | VERY_HIGH 77/100 | Do nothing |
| 2 | RIVER/USD | 1.2173 | 60.31 | +1.03% | 0.56x | MODERATE 45/100 | EXTREME 87/100 | Do nothing |
| 3 | ONDO/USD | 0.15768 | 54.58 | +0.37% | 1.99x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | WLFI/USD | 0.0068 | 50.37 | +0.44% | 0.69x | WEAK 40/100 | EXTREME 97/100 | Do nothing |
| 5 | KAS/USD | 0.02256 | 32.99 | +0.00% | 0.54x | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
