# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T04:34:46.732523+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47478926609
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f782b06e0db5abc6b49cee1261e80fa3e2e4acdf (atomic ledger/results publication)
**Ledger generation:** 3083 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00804 | 85.987 | 68.933 | +5.10% | +1.51% | 1.95x | 12.5 | 2026-12-05T04:34:38.861176+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 22.149 | 80.818 | 69.002 | +2.45% | +2.54% | 0.91x | 6.3 | 2026-12-05T04:34:38.861176+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002284 | 79.795 | 70.014 | +3.72% | +0.74% | 1.61x | 13.1 | 2026-12-05T04:34:38.861176+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | TRUMP/USD | 0.7265 | 78.680 | 70.382 | +5.41% | +1.56% | 1.05x | 15.2 | 2026-12-05T04:34:38.861176+00:00 | Not calibrated | MODERATE 69/100 | HIGH 68/100 | Watch | WATCH |
| 5 | UNI/USD | 3.8088 | 74.060 | 68.935 | +2.42% | +0.42% | 1.30x | 6.1 | 2026-12-05T04:34:38.861176+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | RENDER/USD | 1.056 | 68.609 | 51.235 | +2.23% | +0.47% | 5.32x | 9.5 | 2026-12-05T04:34:38.861176+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5605 | 68.115 | 60.407 | +1.03% | +1.03% | 1.26x | 3.6 | 2026-12-05T04:34:38.861176+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.04482 | 68.014 | 64.371 | +1.82% | +0.52% | 1.11x | 6.7 | 2026-12-05T04:34:38.861176+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 9 | TAO/USD | 145.8411 | 66.850 | 62.801 | +1.78% | +1.13% | 0.84x | 9.4 | 2026-12-05T04:34:38.861176+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LTC/USD | 34.26 | 65.936 | 64.979 | +1.84% | +0.35% | 0.92x | 5.8 | 2026-12-05T04:34:38.861176+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ENA/USD | 0.0869 | 62.294 | 64.880 | +2.24% | +0.58% | 0.45x | 11.5 | 2026-12-05T04:34:38.861176+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XLM/USD | 0.10492 | 60.071 | 59.941 | +1.14% | +0.26% | 0.89x | 6.0 | 2026-12-05T04:34:38.861176+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 70.382 | 0.7265 | +1.56% | 1.05x |
| 2 | PUMP/USD | 70.014 | 0.002284 | +0.74% | 1.61x |
| 3 | VVV/USD | 69.002 | 22.149 | +2.54% | 0.91x |
| 4 | UNI/USD | 68.935 | 3.8088 | +0.42% | 1.30x |
| 5 | MON/USD | 68.933 | 0.00804 | +1.51% | 1.95x |
| 6 | LTC/USD | 64.979 | 34.26 | +0.35% | 0.92x |
| 7 | ENA/USD | 64.880 | 0.0869 | +0.58% | 0.45x |
| 8 | HBAR/USD | 64.371 | 0.04482 | +0.52% | 1.11x |
| 9 | TAO/USD | 62.801 | 145.8411 | +1.13% | 0.84x |
| 10 | SUI/USD | 60.407 | 0.5605 | +1.03% | 1.26x |
| 11 | XLM/USD | 59.941 | 0.10492 | +0.26% | 0.89x |
| 12 | RENDER/USD | 51.235 | 1.056 | +0.47% | 5.32x |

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

- Persisted scans: 3083; predictions: 27995; observations: 1869751.
- Matured sampled outcomes across 1/6/24/48h: 77418; gap abstentions: 30941. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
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

**Writer:** 47478926609 · **Generation:** 3083 · **Legacy run:** 47478926609
**Main quote time:** 2026-12-05T04:34:46.732523+00:00 · **Legacy report time:** 2026-12-05T04:35:09.251255+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00804 | 85.99 | +1.51% | 1.95x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 22.149 | 80.82 | +2.54% | 0.91x | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.002284 | 79.80 | +0.74% | 1.61x | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 4 | TRUMP/USD | 0.7265 | 78.68 | +1.56% | 1.05x | MODERATE 69/100 | HIGH 68/100 | Watch |
| 5 | UNI/USD | 3.8088 | 74.06 | +0.42% | 1.30x | STRONG 82/100 | HIGH 55/100 | Watch |
| 6 | RENDER/USD | 1.056 | 68.61 | +0.47% | 5.32x | STRONG 89/100 | HIGH 55/100 | Watch |
| 7 | SUI/USD | 0.5605 | 68.12 | +1.03% | 1.26x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 8 | HBAR/USD | 0.04482 | 68.01 | +0.52% | 1.11x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 9 | TAO/USD | 145.8411 | 66.85 | +1.13% | 0.84x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 10 | LTC/USD | 34.26 | 65.94 | +0.35% | 0.92x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 11 | ENA/USD | 0.0869 | 62.29 | +0.58% | 0.45x | MODERATE 56/100 | VERY_HIGH 76/100 | Watch |
| 12 | XLM/USD | 0.10492 | 60.07 | +0.26% | 0.89x | MODERATE 60/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.002284 | 84.50 | +1.15% | 1.51x | 9390 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 2 | MON/USD ⭐ | 0.00803 | 82.41 | +1.52% | 1.55x | 8502 | STRONG 86/100 | HIGH 67/100 | Consider small entry |
| 3 | SPX/USD | 0.2337 | 81.36 | +1.30% | 4.28x | 3349 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 4 | VVV/USD ⭐ | 22.146 | 72.79 | +1.39% | 1.59x | 13154 | STRONG 86/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** MON/USD, VVV/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
