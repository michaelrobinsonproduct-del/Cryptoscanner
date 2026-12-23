# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T19:30:05.632322+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51418285857
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8ad802081fe68765cd2c2ad2e4d7bfdda1c3b7d5 (atomic ledger/results publication)
**Ledger generation:** 5186 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.7 | 85.001 | 79.651 | +3.85% | -0.15% | 1.61x | 0.3 | 2026-12-23T19:29:57.053124+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1277 | 73.561 | 79.805 | +5.02% | -0.08% | 0.41x | 7.8 | 2026-12-23T19:29:57.053124+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.16095 | 55.152 | 56.408 | +2.63% | -0.19% | 0.97x | 8.7 | 2026-12-23T19:29:57.053124+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | MON/USD | 0.00821 | 52.629 | 47.895 | +2.75% | -0.48% | 1.72x | 24.3 | 2026-12-23T19:29:57.053124+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | KAS/USD | 0.02256 | 49.151 | 33.929 | +1.21% | +0.04% | 3.64x | 17.7 | 2026-12-23T19:29:57.053124+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 6 | WLD/USD | 0.2538 | 33.300 | 44.192 | +1.89% | -0.55% | 0.19x | 11.8 | 2026-12-23T19:29:57.053124+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | PUMP/USD | 0.002659 | 31.931 | 44.620 | +1.22% | -0.89% | 0.18x | 7.5 | 2026-12-23T19:29:57.053124+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XTEN/USD | 0.1702 | 15.051 | 23.711 | +1.92% | +0.18% | 0.05x | 41.3 | 2026-12-23T19:29:57.053124+00:00 | Not calibrated | WEAK 13/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 79.805 | 0.1277 | -0.08% | 0.41x |
| 2 | VVV/USD | 79.651 | 30.7 | -0.15% | 1.61x |
| 3 | ONDO/USD | 56.408 | 0.16095 | -0.19% | 0.97x |
| 4 | MON/USD | 47.895 | 0.00821 | -0.48% | 1.72x |
| 5 | PUMP/USD | 44.620 | 0.002659 | -0.89% | 0.18x |
| 6 | WLD/USD | 44.192 | 0.2538 | -0.55% | 0.19x |
| 7 | KAS/USD | 33.929 | 0.02256 | +0.04% | 3.64x |
| 8 | XTEN/USD | 23.711 | 0.1702 | +0.18% | 0.05x |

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

- Persisted scans: 5186; predictions: 50099; observations: 3132038.
- Matured sampled outcomes across 1/6/24/48h: 147735; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1070 (sampled only; not a success-rate estimate).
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

**Writer:** 51418285857 · **Generation:** 5186 · **Legacy run:** 51418285857
**Main quote time:** 2026-12-23T19:30:05.632322+00:00 · **Legacy report time:** 2026-12-23T19:31:04.454447+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 30.7 | 85.00 | -0.15% | 1.61x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 2 | ENA/USD | 0.1277 | 73.56 | -0.08% | 0.41x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 3 | ONDO/USD | 0.16095 | 55.15 | -0.19% | 0.97x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 4 | MON/USD | 0.00821 | 52.63 | -0.48% | 1.72x | WEAK 36/100 | VERY_HIGH 73/100 | Watch |
| 5 | KAS/USD | 0.02256 | 49.15 | +0.04% | 3.64x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 6 | WLD/USD | 0.2538 | 33.30 | -0.55% | 0.19x | WEAK 17/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | PUMP/USD | 0.002659 | 31.93 | -0.89% | 0.18x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XTEN/USD | 0.1702 | 15.05 | +0.18% | 0.05x | WEAK 13/100 | EXTREME 100/100 | Do nothing |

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
