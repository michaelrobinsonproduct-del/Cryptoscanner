# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T09:56:41.586123+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51930513279
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eef6dd339472a98c64140e0dd09535631a1719b2 (atomic ledger/results publication)
**Ledger generation:** 5463 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.0915 | 77.139 | 61.196 | +3.15% | +0.24% | 2.47x | 1.1 | 2026-12-26T09:56:38.690940+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.107092 | 68.432 | 51.627 | +2.21% | +0.36% | 9.84x | 6.1 | 2026-12-26T09:56:38.690940+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.72305 | 61.073 | 57.157 | +2.52% | +0.53% | 1.13x | 8.6 | 2026-12-26T09:56:38.690940+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 4 | FUN/USD | 0.00912 | 59.859 | 62.081 | +6.05% | +0.00% | 0.78x | 22.0 | 2026-12-26T09:56:38.690940+00:00 | Not calibrated | WEAK 40/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | W/USD | 0.006452 | 23.762 | 34.376 | +1.53% | -0.94% | 0.41x | 14.0 | 2026-12-26T09:56:38.690940+00:00 | Not calibrated | WEAK 12/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 62.081 | 0.00912 | +0.00% | 0.78x |
| 2 | CC/USD | 61.196 | 0.0915 | +0.24% | 2.47x |
| 3 | DGAI/USD | 57.157 | 0.72305 | +0.53% | 1.13x |
| 4 | CAP/USD | 51.627 | 0.107092 | +0.36% | 9.84x |
| 5 | W/USD | 34.376 | 0.006452 | -0.94% | 0.41x |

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

- Persisted scans: 5463; predictions: 52972; observations: 3298998.
- Matured sampled outcomes across 1/6/24/48h: 159268; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51930513279 · **Generation:** 5463 · **Legacy run:** 51930513279
**Main quote time:** 2026-12-26T09:56:41.586123+00:00 · **Legacy report time:** 2026-12-26T09:57:11.588380+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0915 | 77.14 | +0.24% | 2.47x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.107092 | 68.43 | +0.36% | 9.84x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | DGAI/USD ⭐ | 0.72305 | 61.07 | +0.53% | 1.13x | STRONG 76/100 | HIGH 62/100 | Watch |
| 4 | FUN/USD | 0.00912 | 59.86 | +0.00% | 0.78x | WEAK 40/100 | EXTREME 86/100 | Do nothing |
| 5 | W/USD | 0.006452 | 23.76 | -0.94% | 0.41x | WEAK 12/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0916 | 75.46 | +0.24% | 2.47x | 10487 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.107234 | 67.60 | +0.36% | 9.84x | 8024 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | DGAI/USD ⭐ | 0.72319 | 62.87 | +0.53% | 1.13x | 39167 | STRONG 71/100 | HIGH 68/100 | Watch |

**Same-run overlap:** CC/USD, CAP/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
