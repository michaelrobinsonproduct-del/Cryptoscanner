# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T22:08:16.714800+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50544996474
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c2a8a621366379f06c275965b3bbb776e0bbe237 (atomic ledger/results publication)
**Ledger generation:** 4721 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 378.84 | 97.817 | 86.308 | +5.83% | +0.76% | 1.77x | 19.0 | 2026-12-19T22:08:08.637563+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 178.354 | 89.192 | 97.309 | +8.60% | -0.54% | 0.46x | 5.4 | 2026-12-19T22:08:08.637563+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002918 | 83.194 | 82.973 | +6.38% | -0.14% | 1.09x | 3.4 | 2026-12-19T22:08:08.637563+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 4 | LTC/USD | 43.82 | 82.588 | 86.897 | +4.88% | -0.50% | 0.82x | 4.6 | 2026-12-19T22:08:08.637563+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03865 | 81.594 | 88.915 | +7.72% | -0.74% | 0.64x | 2.6 | 2026-12-19T22:08:08.637563+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | INJ/USD | 5.209 | 79.766 | 80.188 | +6.83% | -0.12% | 1.02x | 7.7 | 2026-12-19T22:08:08.637563+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SOL/USD | 60.16 | 79.139 | 84.139 | +4.28% | -0.45% | 0.72x | 1.7 | 2026-12-19T22:08:08.637563+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | PEPE/USD | 4.157e-06 | 77.880 | 86.142 | +5.00% | -0.10% | 0.22x | 7.2 | 2026-12-19T22:08:08.637563+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0499639 | 73.152 | 77.218 | +4.33% | +0.11% | 0.54x | 1.6 | 2026-12-19T22:08:08.637563+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.79347 | 70.319 | 76.227 | +3.04% | -0.31% | 0.56x | 0.1 | 2026-12-19T22:08:08.637563+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XBT/USD | 47060.1 | 69.893 | 75.821 | +2.98% | -0.59% | 0.70x | 0.0 | 2026-12-19T22:08:08.637563+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ETH/USD | 1556.18 | 64.495 | 74.185 | +2.75% | -0.62% | 0.34x | 0.1 | 2026-12-19T22:08:08.637563+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.309 | 178.354 | -0.54% | 0.46x |
| 2 | NIGHT/USD | 88.915 | 0.03865 | -0.74% | 0.64x |
| 3 | LTC/USD | 86.897 | 43.82 | -0.50% | 0.82x |
| 4 | XMR/USD | 86.308 | 378.84 | +0.76% | 1.77x |
| 5 | PEPE/USD | 86.142 | 4.157e-06 | -0.10% | 0.22x |
| 6 | SOL/USD | 84.139 | 60.16 | -0.45% | 0.72x |
| 7 | PUMP/USD | 82.973 | 0.002918 | -0.14% | 1.09x |
| 8 | INJ/USD | 80.188 | 5.209 | -0.12% | 1.02x |
| 9 | XDG/USD | 77.218 | 0.0499639 | +0.11% | 0.54x |
| 10 | XRP/USD | 76.227 | 0.79347 | -0.31% | 0.56x |
| 11 | XBT/USD | 75.821 | 47060.1 | -0.59% | 0.70x |
| 12 | ETH/USD | 74.185 | 1556.18 | -0.62% | 0.34x |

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

- Persisted scans: 4721; predictions: 46516; observations: 2852753.
- Matured sampled outcomes across 1/6/24/48h: 137038; gap abstentions: 45002. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50544996474 · **Generation:** 4721 · **Legacy run:** 50544996474
**Main quote time:** 2026-12-19T22:08:16.714800+00:00 · **Legacy report time:** 2026-12-19T22:08:50.935961+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 378.84 | 97.82 | +0.76% | 1.77x | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 2 | TAO/USD | 178.354 | 89.19 | -0.54% | 0.46x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | PUMP/USD | 0.002918 | 83.19 | -0.14% | 1.09x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 4 | LTC/USD | 43.82 | 82.59 | -0.50% | 0.82x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 5 | NIGHT/USD | 0.03865 | 81.59 | -0.74% | 0.64x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 6 | INJ/USD | 5.209 | 79.77 | -0.12% | 1.02x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 7 | SOL/USD | 60.16 | 79.14 | -0.45% | 0.72x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 8 | PEPE/USD | 4.157e-06 | 77.88 | -0.10% | 0.22x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 9 | XDG/USD | 0.0499639 | 73.15 | +0.11% | 0.54x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.79347 | 70.32 | -0.31% | 0.56x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 11 | XBT/USD | 47060.1 | 69.89 | -0.59% | 0.70x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | ETH/USD | 1556.18 | 64.49 | -0.62% | 0.34x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 378.52 | 90.36 | +0.76% | 1.77x | 11299 | STRONG 95/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
