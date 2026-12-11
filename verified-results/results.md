# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T00:01:10.251351+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48676802281
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 343e3ee0edc6b541b0394d0b69c357d5a6c75895 (atomic ledger/results publication)
**Ledger generation:** 3735 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 344.48 | 47.938 | 45.016 | +0.29% | -0.11% | 1.35x | 12.2 | 2026-12-11T00:01:07.077065+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.75983 | 33.517 | 31.587 | +0.30% | +0.21% | 1.09x | 29.1 | 2026-12-11T00:01:07.077065+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | XPL/USD | 0.02361 | 24.549 | 34.724 | +0.30% | -0.93% | 0.45x | 4.2 | 2026-12-11T00:01:07.077065+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 4 | AERO/USD | 0.3298 | 24.030 | 25.518 | +0.33% | +1.45% | 0.13x | 18.2 | 2026-12-11T00:01:07.077065+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | ZRO/USD | 0.656 | 19.239 | 21.153 | +0.31% | -0.31% | 0.96x | 30.5 | 2026-12-11T00:01:07.077065+00:00 | Not calibrated | WEAK 5/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | TRUST/USD | 0.07554 | 17.638 | 25.215 | +0.95% | -0.36% | 0.42x | 33.1 | 2026-12-11T00:01:07.077065+00:00 | Not calibrated | WEAK 4/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 45.016 | 344.48 | -0.11% | 1.35x |
| 2 | XPL/USD | 34.724 | 0.02361 | -0.93% | 0.45x |
| 3 | DGAI/USD | 31.587 | 0.75983 | +0.21% | 1.09x |
| 4 | AERO/USD | 25.518 | 0.3298 | +1.45% | 0.13x |
| 5 | TRUST/USD | 25.215 | 0.07554 | -0.36% | 0.42x |
| 6 | ZRO/USD | 21.153 | 0.656 | -0.31% | 0.96x |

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

- Persisted scans: 3735; predictions: 35089; observations: 2261438.
- Matured sampled outcomes across 1/6/24/48h: 99694; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 654 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48676802281 · **Generation:** 3735 · **Legacy run:** 48676802281
**Main quote time:** 2026-12-11T00:01:10.251351+00:00 · **Legacy report time:** 2026-12-11T00:02:03.372148+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 344.48 | 47.94 | -0.11% | 1.35x | WEAK 39/100 | HIGH 67/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.75983 | 33.52 | +0.21% | 1.09x | MODERATE 52/100 | VERY_HIGH 74/100 | Watch |
| 3 | XPL/USD | 0.02361 | 24.55 | -0.93% | 0.45x | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing |
| 4 | AERO/USD | 0.3298 | 24.03 | +1.45% | 0.13x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 5 | ZRO/USD | 0.656 | 19.24 | -0.31% | 0.96x | WEAK 5/100 | EXTREME 85/100 | Do nothing |
| 6 | TRUST/USD | 0.07554 | 17.64 | -0.36% | 0.42x | WEAK 4/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.75991 | 35.16 | +0.21% | 1.09x | 39612 | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
