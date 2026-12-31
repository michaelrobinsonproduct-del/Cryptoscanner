# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T01:35:08.684307+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52878340539
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 49b1a0236dd1f370d9f83de84f8783c0a28ce90f (atomic ledger/results publication)
**Ledger generation:** 6002 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04488 | 105.211 | 80.035 | +4.37% | +2.59% | 2.22x | 11.1 | 2026-12-31T01:35:00.593275+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | LINK/USD | 7.83631 | 79.246 | 70.764 | +2.68% | -1.29% | 2.49x | 6.0 | 2026-12-31T01:35:00.593275+00:00 | Not calibrated | STRONG 70/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | XDG/USD | 0.0478241 | 76.621 | 64.961 | +1.69% | -0.67% | 7.00x | 0.7 | 2026-12-31T01:35:00.593275+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DASH/USD | 35.48 | 75.860 | 76.232 | +3.70% | +1.04% | 0.44x | 9.3 | 2026-12-31T01:35:00.593275+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CC/USD | 0.09991 | 73.422 | 72.054 | +2.65% | -0.90% | 1.59x | 3.0 | 2026-12-31T01:35:00.593275+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 68.07 | 72.781 | 74.365 | +2.87% | -0.97% | 1.33x | 1.5 | 2026-12-31T01:35:00.593275+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DRV/USD | 0.33919 | 71.459 | 75.040 | +9.10% | +0.69% | 0.30x | 7.4 | 2026-12-31T01:35:00.593275+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | LTC/USD | 41.16 | 71.252 | 71.215 | +2.49% | -0.29% | 1.15x | 2.4 | 2026-12-31T01:35:00.593275+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XRP/USD | 0.76979 | 67.405 | 66.480 | +1.75% | -0.67% | 1.43x | 1.6 | 2026-12-31T01:35:00.593275+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 10 | STRK/USD | 0.07627 | 66.977 | 72.613 | +3.64% | -0.05% | 0.46x | 15.8 | 2026-12-31T01:35:00.593275+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | PENGU/USD | 0.003701 | 64.092 | 70.233 | +4.19% | +0.08% | 0.35x | 10.8 | 2026-12-31T01:35:00.593275+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | PUMP/USD | 0.003634 | 62.219 | 74.864 | +4.37% | -1.22% | 0.35x | 11.0 | 2026-12-31T01:35:00.593275+00:00 | Not calibrated | WEAK 31/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 80.035 | 0.04488 | +2.59% | 2.22x |
| 2 | DASH/USD | 76.232 | 35.48 | +1.04% | 0.44x |
| 3 | DRV/USD | 75.040 | 0.33919 | +0.69% | 0.30x |
| 4 | PUMP/USD | 74.864 | 0.003634 | -1.22% | 0.35x |
| 5 | HYPE/USD | 74.365 | 68.07 | -0.97% | 1.33x |
| 6 | STRK/USD | 72.613 | 0.07627 | -0.05% | 0.46x |
| 7 | CC/USD | 72.054 | 0.09991 | -0.90% | 1.59x |
| 8 | LTC/USD | 71.215 | 41.16 | -0.29% | 1.15x |
| 9 | LINK/USD | 70.764 | 7.83631 | -1.29% | 2.49x |
| 10 | PENGU/USD | 70.233 | 0.003701 | +0.08% | 0.35x |
| 11 | XRP/USD | 66.480 | 0.76979 | -0.67% | 1.43x |
| 12 | XDG/USD | 64.961 | 0.0478241 | -0.67% | 7.00x |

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

- Persisted scans: 6002; predictions: 58044; observations: 3624741.
- Matured sampled outcomes across 1/6/24/48h: 177687; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1181 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52878340539 · **Generation:** 6002 · **Legacy run:** 52878340539
**Main quote time:** 2026-12-31T01:35:08.684307+00:00 · **Legacy report time:** 2026-12-31T01:35:45.975096+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04488 | 105.21 | +2.59% | 2.22x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | LINK/USD | 7.83631 | 79.25 | -1.29% | 2.49x | STRONG 70/100 | HIGH 65/100 | Do nothing |
| 3 | XDG/USD | 0.0478241 | 76.62 | -0.67% | 7.00x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | DASH/USD | 35.48 | 75.86 | +1.04% | 0.44x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 5 | CC/USD | 0.09991 | 73.42 | -0.90% | 1.59x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 68.07 | 72.78 | -0.97% | 1.33x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 7 | DRV/USD | 0.33919 | 71.46 | +0.69% | 0.30x | MODERATE 66/100 | VERY_HIGH 75/100 | Watch |
| 8 | LTC/USD | 41.16 | 71.25 | -0.29% | 1.15x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 9 | XRP/USD | 0.76979 | 67.41 | -0.67% | 1.43x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 10 | STRK/USD | 0.07627 | 66.98 | -0.05% | 0.46x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | PENGU/USD | 0.003701 | 64.09 | +0.08% | 0.35x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 12 | PUMP/USD | 0.003634 | 62.22 | -1.22% | 0.35x | WEAK 31/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04456 | 93.19 | +2.59% | 2.22x | 29618 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NEAR/USD | 2.629 | 83.55 | +0.80% | 2.64x | 32698 | STRONG 92/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
