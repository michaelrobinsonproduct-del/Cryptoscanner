# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T12:14:37.997011+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47331645404
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ee8f0ea9a18b164f49599daa13e4956be7fec24a (atomic ledger/results publication)
**Ledger generation:** 2996 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 593; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10408 | 90.006 | 94.227 | +10.76% | +0.20% | 0.48x | 11.5 | 2026-12-04T12:14:33.720465+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | STABLE/USD | 0.02415 | 83.989 | 62.694 | +11.55% | +1.26% | 5.15x | 29.0 | 2026-12-04T12:14:33.720465+00:00 | Not calibrated | STRONG 87/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | XPL/USD | 0.04601 | 53.513 | 34.787 | +0.66% | +0.75% | 3.62x | 6.5 | 2026-12-04T12:14:33.720465+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 4 | WIF/USD | 0.1368 | 50.956 | 37.587 | +1.33% | +0.36% | 2.15x | 7.3 | 2026-12-04T12:14:33.720465+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 5 | CAP/USD | 0.090606 | 33.336 | 33.912 | +0.62% | +0.76% | 0.56x | 5.8 | 2026-12-04T12:14:33.720465+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.227 | 0.10408 | +0.20% | 0.48x |
| 2 | STABLE/USD | 62.694 | 0.02415 | +1.26% | 5.15x |
| 3 | WIF/USD | 37.587 | 0.1368 | +0.36% | 2.15x |
| 4 | XPL/USD | 34.787 | 0.04601 | +0.75% | 3.62x |
| 5 | CAP/USD | 33.912 | 0.090606 | +0.76% | 0.56x |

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

- Persisted scans: 2996; predictions: 27312; observations: 1817461.
- Matured sampled outcomes across 1/6/24/48h: 75172; gap abstentions: 29862. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47331645404 · **Generation:** 2996 · **Legacy run:** 47331645404
**Main quote time:** 2026-12-04T12:14:37.997011+00:00 · **Legacy report time:** 2026-12-04T12:15:31.757818+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10408 | 90.01 | +0.20% | 0.48x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 2 | STABLE/USD | 0.02415 | 83.99 | +1.26% | 5.15x | STRONG 87/100 | VERY_HIGH 72/100 | Watch |
| 3 | XPL/USD ⭐ | 0.04601 | 53.51 | +0.75% | 3.62x | STRONG 92/100 | HIGH 60/100 | Consider small entry |
| 4 | WIF/USD ⭐ | 0.1368 | 50.96 | +0.36% | 2.15x | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 5 | CAP/USD ⭐ | 0.090606 | 33.34 | +0.76% | 0.56x | MODERATE 57/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.03435 | 55.85 | +3.15% | 2.22x | 26225 | MODERATE 68/100 | EXTREME 87/100 | Do nothing |
| 2 | XPL/USD ⭐ | 0.04609 | 46.55 | +0.59% | 1.02x | 6518 | MODERATE 68/100 | HIGH 67/100 | Watch |
| 3 | WIF/USD ⭐ | 0.1369 | 42.42 | +0.07% | 2.62x | 2122 | STRONG 71/100 | HIGH 66/100 | Watch |
| 4 | CAP/USD ⭐ | 0.090767 | 42.05 | +0.31% | 3.81x | 6873 | STRONG 76/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** XPL/USD, WIF/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
