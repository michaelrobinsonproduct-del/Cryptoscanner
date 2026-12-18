# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T07:21:44.023428+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50246423267
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d88b5bb8218d900f6ba23b712a7cb7eb937a094d (atomic ledger/results publication)
**Ledger generation:** 4567 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00849 | 88.398 | 83.779 | +6.52% | -2.08% | 22.34x | 23.6 | 2026-12-18T07:21:35.633834+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 2 | HYPE/USD | 63.91 | 85.836 | 69.895 | +2.24% | +0.19% | 20.84x | 1.6 | 2026-12-18T07:21:35.633834+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2656 | 66.596 | 65.577 | +1.61% | +0.29% | 0.96x | 1.3 | 2026-12-18T07:21:35.633834+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10276 | 66.192 | 56.396 | +0.69% | +0.02% | 1.97x | 6.8 | 2026-12-18T07:21:35.633834+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LINK/USD | 7.59166 | 62.789 | 67.685 | +1.91% | -0.02% | 0.52x | 1.4 | 2026-12-18T07:21:35.633834+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5778 | 62.432 | 46.565 | +1.44% | +0.17% | 39.17x | 1.7 | 2026-12-18T07:21:35.633834+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XDG/USD | 0.045947 | 55.346 | 57.090 | +0.71% | +0.02% | 0.81x | 1.3 | 2026-12-18T07:21:35.633834+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ADA/USD | 0.127499 | 53.393 | 51.561 | +0.43% | +0.07% | 1.15x | 4.3 | 2026-12-18T07:21:35.633834+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 9 | TAO/USD | 159.7445 | 52.570 | 55.838 | +0.40% | -0.06% | 0.70x | 3.9 | 2026-12-18T07:21:35.633834+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.07408 | 46.164 | 46.029 | +1.22% | +0.05% | 0.99x | 4.1 | 2026-12-18T07:21:35.633834+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TRX/USD | 0.280038 | 40.583 | 44.644 | +0.66% | +0.04% | 0.57x | 0.7 | 2026-12-18T07:21:35.633834+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AUD/USD | 0.64706 | 36.434 | 41.483 | +0.38% | +0.00% | 0.49x | 1.9 | 2026-12-18T07:21:35.633834+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 83.779 | 0.00849 | -2.08% | 22.34x |
| 2 | HYPE/USD | 69.895 | 63.91 | +0.19% | 20.84x |
| 3 | LINK/USD | 67.685 | 7.59166 | -0.02% | 0.52x |
| 4 | NEAR/USD | 65.577 | 2.2656 | +0.29% | 0.96x |
| 5 | XDG/USD | 57.090 | 0.045947 | +0.02% | 0.81x |
| 6 | ALGO/USD | 56.396 | 0.10276 | +0.02% | 1.97x |
| 7 | TAO/USD | 55.838 | 159.7445 | -0.06% | 0.70x |
| 8 | ADA/USD | 51.561 | 0.127499 | +0.07% | 1.15x |
| 9 | DOT/USD | 46.565 | 0.5778 | +0.17% | 39.17x |
| 10 | CC/USD | 46.029 | 0.07408 | +0.05% | 0.99x |
| 11 | TRX/USD | 44.644 | 0.280038 | +0.04% | 0.57x |
| 12 | AUD/USD | 41.483 | 0.64706 | +0.00% | 0.49x |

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

- Persisted scans: 4567; predictions: 44673; observations: 2760132.
- Matured sampled outcomes across 1/6/24/48h: 133424; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50246423267 · **Generation:** 4567 · **Legacy run:** 50246423267
**Main quote time:** 2026-12-18T07:21:44.023428+00:00 · **Legacy report time:** 2026-12-18T07:22:19.795504+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00849 | 88.40 | -2.08% | 22.34x | MODERATE 64/100 | VERY_HIGH 77/100 | Do nothing |
| 2 | HYPE/USD ⭐ | 63.91 | 85.84 | +0.19% | 20.84x | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD | 2.2656 | 66.60 | +0.29% | 0.96x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 4 | ALGO/USD | 0.10276 | 66.19 | +0.02% | 1.97x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 5 | LINK/USD | 7.59166 | 62.79 | -0.02% | 0.52x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | DOT/USD | 0.5778 | 62.43 | +0.17% | 39.17x | STRONG 76/100 | HIGH 55/100 | Watch |
| 7 | XDG/USD | 0.045947 | 55.35 | +0.02% | 0.81x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 8 | ADA/USD | 0.127499 | 53.39 | +0.07% | 1.15x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 9 | TAO/USD | 159.7445 | 52.57 | -0.06% | 0.70x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | CC/USD | 0.07408 | 46.16 | +0.05% | 0.99x | WEAK 43/100 | HIGH 62/100 | Watch |
| 11 | TRX/USD | 0.280038 | 40.58 | +0.04% | 0.57x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 12 | AUD/USD | 0.64706 | 36.43 | +0.00% | 0.49x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.91 | 84.31 | +0.19% | 20.84x | 16519 | STRONG 97/100 | HIGH 55/100 | Watch |
| 2 | GENIUS/USD | 0.2966 | 57.97 | +0.24% | 1.74x | 700 | MODERATE 69/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
