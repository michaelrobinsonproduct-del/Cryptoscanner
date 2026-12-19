# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T20:26:31.556445+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50534914432
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 40507ebc13e7f3c94dd8f3512aa53c8de765f5d7 (atomic ledger/results publication)
**Ledger generation:** 4714 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 176.4319 | 110.597 | 98.636 | +7.43% | -0.32% | 2.36x | 2.7 | 2026-12-19T20:26:22.557471+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1289 | 104.292 | 91.734 | +7.15% | +1.42% | 1.55x | 7.8 | 2026-12-19T20:26:22.557471+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 372.69 | 100.598 | 81.368 | +4.11% | +0.85% | 2.73x | 4.8 | 2026-12-19T20:26:22.557471+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 59.8 | 95.688 | 79.766 | +3.66% | +0.18% | 2.77x | 1.7 | 2026-12-19T20:26:22.557471+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.0383 | 91.837 | 89.288 | +6.74% | +0.26% | 1.12x | 2.6 | 2026-12-19T20:26:22.557471+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78924 | 87.423 | 72.381 | +2.49% | +0.09% | 2.46x | 0.1 | 2026-12-19T20:26:22.557471+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1546.41 | 85.648 | 69.669 | +2.10% | +0.20% | 4.94x | 0.1 | 2026-12-19T20:26:22.557471+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LTC/USD | 43.73 | 82.797 | 86.528 | +4.67% | +0.14% | 0.56x | 2.3 | 2026-12-19T20:26:22.557471+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEPE/USD | 4.135e-06 | 81.940 | 84.909 | +4.45% | -0.14% | 0.78x | 2.4 | 2026-12-19T20:26:22.557471+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XBT/USD | 46966.1 | 77.218 | 74.381 | +2.77% | +0.15% | 1.21x | 0.0 | 2026-12-19T20:26:22.557471+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0496075 | 74.540 | 73.125 | +3.59% | +0.04% | 1.12x | 0.6 | 2026-12-19T20:26:22.557471+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SUI/USD | 0.602 | 59.261 | 67.681 | +1.93% | +0.13% | 0.09x | 1.7 | 2026-12-19T20:26:22.557471+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 98.636 | 176.4319 | -0.32% | 2.36x |
| 2 | ENA/USD | 91.734 | 0.1289 | +1.42% | 1.55x |
| 3 | NIGHT/USD | 89.288 | 0.0383 | +0.26% | 1.12x |
| 4 | LTC/USD | 86.528 | 43.73 | +0.14% | 0.56x |
| 5 | PEPE/USD | 84.909 | 4.135e-06 | -0.14% | 0.78x |
| 6 | XMR/USD | 81.368 | 372.69 | +0.85% | 2.73x |
| 7 | SOL/USD | 79.766 | 59.8 | +0.18% | 2.77x |
| 8 | XBT/USD | 74.381 | 46966.1 | +0.15% | 1.21x |
| 9 | XDG/USD | 73.125 | 0.0496075 | +0.04% | 1.12x |
| 10 | XRP/USD | 72.381 | 0.78924 | +0.09% | 2.46x |
| 11 | ETH/USD | 69.669 | 1546.41 | +0.20% | 4.94x |
| 12 | SUI/USD | 67.681 | 0.602 | +0.13% | 0.09x |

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

- Persisted scans: 4714; predictions: 46432; observations: 2848539.
- Matured sampled outcomes across 1/6/24/48h: 136822; gap abstentions: 44918. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50534914432 · **Generation:** 4714 · **Legacy run:** 50534914432
**Main quote time:** 2026-12-19T20:26:31.556445+00:00 · **Legacy report time:** 2026-12-19T20:27:09.523388+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 176.4319 | 110.60 | -0.32% | 2.36x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1289 | 104.29 | +1.42% | 1.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 372.69 | 100.60 | +0.85% | 2.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 59.8 | 95.69 | +0.18% | 2.77x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.0383 | 91.84 | +0.26% | 1.12x | STRONG 91/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD ⭐ | 0.78924 | 87.42 | +0.09% | 2.46x | STRONG 99/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD ⭐ | 1546.41 | 85.65 | +0.20% | 4.94x | STRONG 98/100 | HIGH 55/100 | Watch |
| 8 | LTC/USD | 43.73 | 82.80 | +0.14% | 0.56x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEPE/USD | 4.135e-06 | 81.94 | -0.14% | 0.78x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 10 | XBT/USD ⭐ | 46966.1 | 77.22 | +0.15% | 1.21x | STRONG 74/100 | HIGH 62/100 | Watch |
| 11 | XDG/USD | 0.0496075 | 74.54 | +0.04% | 1.12x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 12 | SUI/USD | 0.602 | 59.26 | +0.13% | 0.09x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 59.82 | 100.00 | +0.18% | 2.77x | 36206 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 372.56 | 95.51 | +0.85% | 2.73x | 10803 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03823 | 90.40 | +0.26% | 1.12x | 19324 | STRONG 90/100 | HIGH 62/100 | Watch |
| 4 | ENA/USD ⭐ | 0.1287 | 88.80 | +1.42% | 1.55x | 6770 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.78926 | 86.78 | +0.09% | 2.46x | 27290 | STRONG 98/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD ⭐ | 46967.8 | 86.53 | +0.15% | 1.21x | 144757 | STRONG 78/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD ⭐ | 1546.04 | 85.37 | +0.20% | 4.94x | 48074 | STRONG 98/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ENA/USD, XMR/USD, SOL/USD, NIGHT/USD, XRP/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
