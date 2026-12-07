# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T01:52:28.460495+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47731511328
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 08e5b507ab26f129ce32f03d2a613e5cfaafe890 (atomic ledger/results publication)
**Ledger generation:** 3325 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1434.64 | 49.509 | 56.893 | +0.28% | +0.10% | 0.21x | 0.1 | 2026-12-07T01:52:24.318493+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ICNT/USD | 0.2866 | 49.289 | 46.688 | +4.10% | +1.31% | 0.61x | 31.4 | 2026-12-07T01:52:24.318493+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | LTC/USD | 34.83 | 47.926 | 56.592 | +0.43% | -0.54% | 0.41x | 2.9 | 2026-12-07T01:52:24.318493+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | DCR/USD | 9.43 | 24.593 | 31.318 | +0.35% | +0.02% | 0.32x | 4.2 | 2026-12-07T01:52:24.318493+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | XPL/USD | 0.02363 | 23.127 | 34.350 | +0.90% | -1.14% | 0.45x | 12.7 | 2026-12-07T01:52:24.318493+00:00 | Not calibrated | WEAK 12/100 | EXTREME 91/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 56.893 | 1434.64 | +0.10% | 0.21x |
| 2 | LTC/USD | 56.592 | 34.83 | -0.54% | 0.41x |
| 3 | ICNT/USD | 46.688 | 0.2866 | +1.31% | 0.61x |
| 4 | XPL/USD | 34.350 | 0.02363 | -1.14% | 0.45x |
| 5 | DCR/USD | 31.318 | 9.43 | +0.02% | 0.32x |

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

- Persisted scans: 3325; predictions: 30824; observations: 2016664.
- Matured sampled outcomes across 1/6/24/48h: 86985; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 598 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47731511328 · **Generation:** 3325 · **Legacy run:** 47731511328
**Main quote time:** 2026-12-07T01:52:28.460495+00:00 · **Legacy report time:** 2026-12-07T01:53:02.232995+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1434.64 | 49.51 | +0.10% | 0.21x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 2 | ICNT/USD | 0.2866 | 49.29 | +1.31% | 0.61x | MODERATE 45/100 | EXTREME 87/100 | Do nothing |
| 3 | LTC/USD | 34.83 | 47.93 | -0.54% | 0.41x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | DCR/USD | 9.43 | 24.59 | +0.02% | 0.32x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | XPL/USD | 0.02363 | 23.13 | -1.14% | 0.45x | WEAK 12/100 | EXTREME 91/100 | Do nothing |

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
