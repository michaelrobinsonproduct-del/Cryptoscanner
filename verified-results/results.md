# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T12:08:45.297805+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49535777148
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6b946a6e4e5d8a0f40338417b1bee9e2f815ff07 (atomic ledger/results publication)
**Ledger generation:** 4241 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 586; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04453 | 100.644 | 63.540 | +5.20% | +4.58% | 2.42x | 31.7 | 2026-12-15T12:08:38.949578+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.0363 | 89.280 | 85.834 | +5.49% | +0.03% | 1.33x | 5.5 | 2026-12-15T12:08:38.949578+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09655 | 86.588 | 86.866 | +6.10% | +0.41% | 0.77x | 10.3 | 2026-12-15T12:08:38.949578+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 4 | SAPIEN/USD | 0.04169 | 84.464 | 69.519 | +8.51% | +2.25% | 1.37x | 14.4 | 2026-12-15T12:08:38.949578+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1041 | 83.201 | 71.726 | +4.62% | +0.39% | 1.95x | 9.6 | 2026-12-15T12:08:38.949578+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | MON/USD | 0.00769 | 76.231 | 74.834 | +5.78% | +0.92% | 0.68x | 13.0 | 2026-12-15T12:08:38.949578+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | TAO/USD | 147.5572 | 75.731 | 67.171 | +2.23% | +0.91% | 1.40x | 6.9 | 2026-12-15T12:08:38.949578+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 8 | CC/USD | 0.07269 | 74.869 | 61.442 | +3.92% | -0.31% | 2.85x | 6.9 | 2026-12-15T12:08:38.949578+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HYPE/USD | 61.24 | 71.144 | 57.044 | +0.53% | -0.18% | 5.97x | 3.3 | 2026-12-15T12:08:38.949578+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ETH/USD | 1390.35 | 60.194 | 58.399 | +0.49% | +0.32% | 1.02x | 0.1 | 2026-12-15T12:08:38.949578+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XAUT/USD | 3682.7 | 57.697 | 42.657 | +0.98% | +0.01% | 160.84x | 0.3 | 2026-12-15T12:08:38.949578+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75121 | 55.261 | 60.408 | +0.78% | -0.00% | 0.49x | 0.1 | 2026-12-15T12:08:38.949578+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 86.866 | 0.09655 | +0.41% | 0.77x |
| 2 | NIGHT/USD | 85.834 | 0.0363 | +0.03% | 1.33x |
| 3 | MON/USD | 74.834 | 0.00769 | +0.92% | 0.68x |
| 4 | ENA/USD | 71.726 | 0.1041 | +0.39% | 1.95x |
| 5 | SAPIEN/USD | 69.519 | 0.04169 | +2.25% | 1.37x |
| 6 | TAO/USD | 67.171 | 147.5572 | +0.91% | 1.40x |
| 7 | STRK/USD | 63.540 | 0.04453 | +4.58% | 2.42x |
| 8 | CC/USD | 61.442 | 0.07269 | -0.31% | 2.85x |
| 9 | XRP/USD | 60.408 | 0.75121 | -0.00% | 0.49x |
| 10 | ETH/USD | 58.399 | 1390.35 | +0.32% | 1.02x |
| 11 | HYPE/USD | 57.044 | 61.24 | -0.18% | 5.97x |
| 12 | XAUT/USD | 42.657 | 3682.7 | +0.01% | 160.84x |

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

- Persisted scans: 4241; predictions: 40804; observations: 2565258.
- Matured sampled outcomes across 1/6/24/48h: 121589; gap abstentions: 37135. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49535777148 · **Generation:** 4241 · **Legacy run:** 49535777148
**Main quote time:** 2026-12-15T12:08:45.297805+00:00 · **Legacy report time:** 2026-12-15T12:09:16.217983+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04453 | 100.64 | +4.58% | 2.42x | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | NIGHT/USD | 0.0363 | 89.28 | +0.03% | 1.33x | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD | 0.09655 | 86.59 | +0.41% | 0.77x | MODERATE 68/100 | HIGH 68/100 | Watch |
| 4 | SAPIEN/USD ⭐ | 0.04169 | 84.46 | +2.25% | 1.37x | STRONG 92/100 | HIGH 66/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1041 | 83.20 | +0.39% | 1.95x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | MON/USD | 0.00769 | 76.23 | +0.92% | 0.68x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 7 | TAO/USD ⭐ | 147.5572 | 75.73 | +0.91% | 1.40x | STRONG 93/100 | HIGH 55/100 | Watch |
| 8 | CC/USD | 0.07269 | 74.87 | -0.31% | 2.85x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | HYPE/USD | 61.24 | 71.14 | -0.18% | 5.97x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 10 | ETH/USD | 1390.35 | 60.19 | +0.32% | 1.02x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 11 | XAUT/USD | 3682.7 | 57.70 | +0.01% | 160.84x | STRONG 74/100 | HIGH 60/100 | Watch |
| 12 | XRP/USD | 0.75121 | 55.26 | -0.00% | 0.49x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04453 | 91.47 | +4.58% | 2.42x | 7509 | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1041 | 83.48 | +0.39% | 1.95x | 4098 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | SAPIEN/USD ⭐ | 0.04184 | 79.26 | +2.25% | 1.37x | 4614 | STRONG 90/100 | HIGH 66/100 | Watch |
| 4 | PONS/USD | 0.1393 | 70.56 | +0.29% | 1.80x | 2272 | STRONG 80/100 | HIGH 67/100 | Consider small entry |
| 5 | TAO/USD ⭐ | 147.221 | 65.33 | +0.91% | 1.40x | 12187 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** STRK/USD, SAPIEN/USD, ENA/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
