# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T03:06:41.514596+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51887320968
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b9364d5c72e32120448a33010967be1d7677d287 (atomic ledger/results publication)
**Ledger generation:** 5435 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 174.8898 | 63.101 | 53.258 | +0.67% | -1.03% | 4.07x | 8.0 | 2026-12-26T03:06:36.791947+00:00 | Not calibrated | MODERATE 62/100 | HIGH 65/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.2657 | 61.736 | 46.205 | +0.39% | +0.11% | 5.00x | 4.4 | 2026-12-26T03:06:36.791947+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CAP/USD | 0.106478 | 59.299 | 47.449 | +1.62% | -0.63% | 5.66x | 4.6 | 2026-12-26T03:06:36.791947+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CC/USD | 0.09051 | 55.696 | 54.116 | +2.03% | -0.39% | 1.35x | 2.2 | 2026-12-26T03:06:36.791947+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 5 | VVV/USD | 32.57 | 51.028 | 38.560 | +0.39% | -0.50% | 2.50x | 4.3 | 2026-12-26T03:06:36.791947+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 6 | FIGHT/USD | 0.02277 | 35.945 | 41.991 | +2.66% | -0.65% | 0.72x | 17.6 | 2026-12-26T03:06:36.791947+00:00 | Not calibrated | WEAK 18/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 54.116 | 0.09051 | -0.39% | 1.35x |
| 2 | TAO/USD | 53.258 | 174.8898 | -1.03% | 4.07x |
| 3 | CAP/USD | 47.449 | 0.106478 | -0.63% | 5.66x |
| 4 | NEAR/USD | 46.205 | 2.2657 | +0.11% | 5.00x |
| 5 | FIGHT/USD | 41.991 | 0.02277 | -0.65% | 0.72x |
| 6 | VVV/USD | 38.560 | 32.57 | -0.50% | 2.50x |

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

- Persisted scans: 5435; predictions: 52856; observations: 3282115.
- Matured sampled outcomes across 1/6/24/48h: 158092; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51887320968 · **Generation:** 5435 · **Legacy run:** 51887320968
**Main quote time:** 2026-12-26T03:06:41.514596+00:00 · **Legacy report time:** 2026-12-26T03:07:06.183870+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 174.8898 | 63.10 | -1.03% | 4.07x | MODERATE 62/100 | HIGH 65/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.2657 | 61.74 | +0.11% | 5.00x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | CAP/USD | 0.106478 | 59.30 | -0.63% | 5.66x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 4 | CC/USD | 0.09051 | 55.70 | -0.39% | 1.35x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 5 | VVV/USD | 32.57 | 51.03 | -0.50% | 2.50x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 6 | FIGHT/USD | 0.02277 | 35.95 | -0.65% | 0.72x | WEAK 18/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.2637 | 50.42 | +0.11% | 5.00x | 8065 | STRONG 80/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
