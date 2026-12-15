# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T20:34:04.840877+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49640065153
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 74b7d5daa80a3edca19ef455e3af558fe8d0a255 (atomic ledger/results publication)
**Ledger generation:** 4291 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10048 | 95.883 | 96.010 | +10.42% | -0.64% | 1.31x | 8.0 | 2026-12-15T20:33:56.111843+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 22.947 | 92.046 | 90.239 | +6.63% | +0.53% | 0.92x | 8.3 | 2026-12-15T20:33:56.111843+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 3 | FARTCOIN/USD | 0.05793 | 85.045 | 78.391 | +6.27% | -0.14% | 1.73x | 8.6 | 2026-12-15T20:33:56.111843+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CC/USD | 0.07282 | 81.962 | 67.923 | +4.10% | -0.19% | 2.65x | 1.4 | 2026-12-15T20:33:56.111843+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 63.77 | 79.205 | 86.964 | +4.68% | +0.09% | 0.18x | 1.6 | 2026-12-15T20:33:56.111843+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 40.55 | 78.756 | 69.143 | +2.37% | -0.37% | 2.15x | 4.9 | 2026-12-15T20:33:56.111843+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CRV/USD | 0.12413 | 78.504 | 76.806 | +6.47% | +0.86% | 0.74x | 9.7 | 2026-12-15T20:33:56.111843+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | ETH/USD | 1405.7 | 77.154 | 66.166 | +1.60% | +0.08% | 2.06x | 0.1 | 2026-12-15T20:33:56.111843+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 9 | STRK/USD | 0.04468 | 73.584 | 72.286 | +5.55% | +0.11% | 1.07x | 22.4 | 2026-12-15T20:33:56.111843+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.3777 | 71.844 | 77.722 | +3.58% | +0.11% | 0.36x | 4.6 | 2026-12-15T20:33:56.111843+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LINK/USD | 7.12723 | 68.562 | 74.525 | +3.45% | +0.35% | 0.23x | 9.2 | 2026-12-15T20:33:56.111843+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75342 | 61.472 | 62.484 | +1.08% | +0.02% | 0.89x | 0.1 | 2026-12-15T20:33:56.111843+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.010 | 0.10048 | -0.64% | 1.31x |
| 2 | VVV/USD | 90.239 | 22.947 | +0.53% | 0.92x |
| 3 | HYPE/USD | 86.964 | 63.77 | +0.09% | 0.18x |
| 4 | FARTCOIN/USD | 78.391 | 0.05793 | -0.14% | 1.73x |
| 5 | NEAR/USD | 77.722 | 2.3777 | +0.11% | 0.36x |
| 6 | CRV/USD | 76.806 | 0.12413 | +0.86% | 0.74x |
| 7 | LINK/USD | 74.525 | 7.12723 | +0.35% | 0.23x |
| 8 | STRK/USD | 72.286 | 0.04468 | +0.11% | 1.07x |
| 9 | LTC/USD | 69.143 | 40.55 | -0.37% | 2.15x |
| 10 | CC/USD | 67.923 | 0.07282 | -0.19% | 2.65x |
| 11 | ETH/USD | 66.166 | 1405.7 | +0.08% | 2.06x |
| 12 | XRP/USD | 62.484 | 0.75342 | +0.02% | 0.89x |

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

- Persisted scans: 4291; predictions: 41404; observations: 2594875.
- Matured sampled outcomes across 1/6/24/48h: 122477; gap abstentions: 38349. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49640065153 · **Generation:** 4291 · **Legacy run:** 49640065153
**Main quote time:** 2026-12-15T20:34:04.840877+00:00 · **Legacy report time:** 2026-12-15T20:34:33.166181+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10048 | 95.88 | -0.64% | 1.31x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 22.947 | 92.05 | +0.53% | 0.92x | STRONG 76/100 | HIGH 62/100 | Watch |
| 3 | FARTCOIN/USD | 0.05793 | 85.05 | -0.14% | 1.73x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | CC/USD | 0.07282 | 81.96 | -0.19% | 2.65x | STRONG 71/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 63.77 | 79.21 | +0.09% | 0.18x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD | 40.55 | 78.76 | -0.37% | 2.15x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 7 | CRV/USD | 0.12413 | 78.50 | +0.86% | 0.74x | MODERATE 69/100 | VERY_HIGH 75/100 | Watch |
| 8 | ETH/USD | 1405.7 | 77.15 | +0.08% | 2.06x | STRONG 84/100 | HIGH 55/100 | Watch |
| 9 | STRK/USD ⭐ | 0.04468 | 73.58 | +0.11% | 1.07x | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |
| 10 | NEAR/USD | 2.3777 | 71.84 | +0.11% | 0.36x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | LINK/USD | 7.12723 | 68.56 | +0.35% | 0.23x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.75342 | 61.47 | +0.02% | 0.89x | MODERATE 51/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD | 0.121518 | 80.38 | +0.24% | 1.85x | 7495 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.04481 | 79.44 | +0.11% | 1.07x | 9943 | MODERATE 65/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
