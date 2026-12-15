# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T22:08:03.455140+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49658792892
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7e95ecb929fcc78248ed695b3c97597c59140aa6 (atomic ledger/results publication)
**Ledger generation:** 4300 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10029 | 109.857 | 96.507 | +10.21% | +0.29% | 2.19x | 7.0 | 2026-12-15T22:07:56.827174+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 23.459 | 96.006 | 90.555 | +9.01% | +0.33% | 1.38x | 8.1 | 2026-12-15T22:07:56.827174+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.6001 | 81.557 | 81.346 | +10.03% | -0.92% | 1.48x | 0.6 | 2026-12-15T22:07:56.827174+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 4 | HYPE/USD | 62.95 | 81.527 | 77.531 | +3.33% | -0.36% | 1.58x | 1.6 | 2026-12-15T22:07:56.827174+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DRV/USD | 0.30798 | 77.107 | 69.269 | +8.02% | -0.03% | 1.80x | 15.3 | 2026-12-15T22:07:56.827174+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | TAO/USD | 145.0314 | 68.946 | 55.483 | +0.48% | -0.31% | 6.82x | 5.8 | 2026-12-15T22:07:56.827174+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LTC/USD | 39.82 | 66.166 | 56.198 | +0.53% | -0.35% | 2.17x | 5.0 | 2026-12-15T22:07:56.827174+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | CRV/USD | 0.12278 | 65.501 | 68.050 | +5.31% | -0.02% | 0.75x | 11.4 | 2026-12-15T22:07:56.827174+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | NEAR/USD | 2.3429 | 64.396 | 68.570 | +2.06% | -0.30% | 0.73x | 1.7 | 2026-12-15T22:07:56.827174+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ETH/USD | 1398.6 | 63.753 | 62.574 | +1.09% | -0.36% | 1.30x | 0.1 | 2026-12-15T22:07:56.827174+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 11 | CC/USD | 0.07311 | 63.158 | 68.218 | +4.52% | +0.00% | 0.49x | 6.8 | 2026-12-15T22:07:56.827174+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | QNT/USD | 115.06 | 59.398 | 68.183 | +3.48% | -0.58% | 0.41x | 5.2 | 2026-12-15T22:07:56.827174+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.507 | 0.10029 | +0.29% | 2.19x |
| 2 | VVV/USD | 90.555 | 23.459 | +0.33% | 1.38x |
| 3 | PEARL/USD | 81.346 | 1.6001 | -0.92% | 1.48x |
| 4 | HYPE/USD | 77.531 | 62.95 | -0.36% | 1.58x |
| 5 | DRV/USD | 69.269 | 0.30798 | -0.03% | 1.80x |
| 6 | NEAR/USD | 68.570 | 2.3429 | -0.30% | 0.73x |
| 7 | CC/USD | 68.218 | 0.07311 | +0.00% | 0.49x |
| 8 | QNT/USD | 68.183 | 115.06 | -0.58% | 0.41x |
| 9 | CRV/USD | 68.050 | 0.12278 | -0.02% | 0.75x |
| 10 | ETH/USD | 62.574 | 1398.6 | -0.36% | 1.30x |
| 11 | LTC/USD | 56.198 | 39.82 | -0.35% | 2.17x |
| 12 | TAO/USD | 55.483 | 145.0314 | -0.31% | 6.82x |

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

- Persisted scans: 4300; predictions: 41512; observations: 2600227.
- Matured sampled outcomes across 1/6/24/48h: 122693; gap abstentions: 38483. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49658792892 · **Generation:** 4300 · **Legacy run:** 49658792892
**Main quote time:** 2026-12-15T22:08:03.455140+00:00 · **Legacy report time:** 2026-12-15T22:08:31.235495+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10029 | 109.86 | +0.29% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 23.459 | 96.01 | +0.33% | 1.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | PEARL/USD | 1.6001 | 81.56 | -0.92% | 1.48x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 4 | HYPE/USD | 62.95 | 81.53 | -0.36% | 1.58x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | DRV/USD | 0.30798 | 77.11 | -0.03% | 1.80x | MODERATE 54/100 | VERY_HIGH 72/100 | Watch |
| 6 | TAO/USD | 145.0314 | 68.95 | -0.31% | 6.82x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 7 | LTC/USD | 39.82 | 66.17 | -0.35% | 2.17x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 8 | CRV/USD | 0.12278 | 65.50 | -0.02% | 0.75x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | NEAR/USD | 2.3429 | 64.40 | -0.30% | 0.73x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 10 | ETH/USD | 1398.6 | 63.75 | -0.36% | 1.30x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 11 | CC/USD | 0.07311 | 63.16 | +0.00% | 0.49x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 12 | QNT/USD | 115.06 | 59.40 | -0.58% | 0.41x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10023 | 90.63 | +0.29% | 2.19x | 13648 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 23.459 | 84.28 | +0.33% | 1.38x | 9743 | STRONG 97/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
