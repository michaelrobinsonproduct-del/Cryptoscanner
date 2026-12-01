# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T00:41:56.687508+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46546998286
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 7329d23234655dc9e600b76adcfeda8733805705 (atomic ledger/results publication)
**Ledger generation:** 2515 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BFI/USD | 0.03 | 80.797 | 59.569 | +4.84% | +1.25% | 9.51x | 16.7 | 2026-12-01T00:41:52.003092+00:00 | Not calibrated | STRONG 90/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | SYRUP/USD | 0.07053 | 45.383 | 29.175 | +0.70% | +0.24% | 4.21x | 14.2 | 2026-12-01T00:41:52.003092+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | XTEN/USD | 0.136 | 40.038 | 48.465 | +2.33% | -1.38% | 0.85x | 36.9 | 2026-12-01T00:41:52.003092+00:00 | Not calibrated | WEAK 10/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 4 | ASTER/USD | 0.47955 | 36.633 | 34.885 | +0.53% | +0.44% | 0.96x | 5.2 | 2026-12-01T00:41:52.003092+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 5 | SPACE/USD | 0.005989 | 29.700 | 29.932 | +0.30% | +0.86% | 0.55x | 8.4 | 2026-12-01T00:41:52.003092+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | BFI/USD | 59.569 | 0.03 | +1.25% | 9.51x |
| 2 | XTEN/USD | 48.465 | 0.136 | -1.38% | 0.85x |
| 3 | ASTER/USD | 34.885 | 0.47955 | +0.44% | 0.96x |
| 4 | SPACE/USD | 29.932 | 0.005989 | +0.86% | 0.55x |
| 5 | SYRUP/USD | 29.175 | 0.07053 | +0.24% | 4.21x |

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

- Persisted scans: 2515; predictions: 22432; observations: 1524097.
- Matured sampled outcomes across 1/6/24/48h: 58820; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46546998286 · **Generation:** 2515 · **Legacy run:** 46546998286
**Main quote time:** 2026-12-01T00:41:56.687508+00:00 · **Legacy report time:** 2026-12-01T00:43:04.895993+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BFI/USD | 0.03 | 80.80 | +1.25% | 9.51x | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 2 | SYRUP/USD ⭐ | 0.07053 | 45.38 | +0.24% | 4.21x | STRONG 83/100 | VERY_HIGH 73/100 | Watch |
| 3 | XTEN/USD | 0.136 | 40.04 | -1.38% | 0.85x | WEAK 10/100 | VERY_HIGH 84/100 | Do nothing |
| 4 | ASTER/USD | 0.47955 | 36.63 | +0.44% | 0.96x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 5 | SPACE/USD | 0.005989 | 29.70 | +0.86% | 0.55x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SYRUP/USD ⭐ | 0.07053 | 37.19 | +0.24% | 4.21x | 2311 | STRONG 79/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
