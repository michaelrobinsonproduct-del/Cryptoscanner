# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T04:00:48.834331+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52444610244
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ba4f5118c60efdb2a699dac89c5cd57454365a8e (atomic ledger/results publication)
**Ledger generation:** 5751 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.2605 | 76.932 | 66.026 | +2.46% | -0.28% | 2.23x | 12.4 | 2026-12-29T04:00:40.049165+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 2 | AKE/USD | 0.00040007 | 74.720 | 68.328 | +7.61% | +0.84% | 1.22x | 16.6 | 2026-12-29T04:00:40.049165+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | ETH/USD | 1579.84 | 72.451 | 57.972 | +0.43% | -0.10% | 3.19x | 0.1 | 2026-12-29T04:00:40.049165+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CC/USD | 0.08994 | 68.253 | 52.919 | +1.63% | +0.07% | 6.45x | 2.2 | 2026-12-29T04:00:40.049165+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | VVV/USD | 37.382 | 66.585 | 61.546 | +1.81% | +0.78% | 1.11x | 12.3 | 2026-12-29T04:00:40.049165+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 6 | LTC/USD | 39.96 | 66.410 | 56.210 | +0.35% | -0.22% | 2.13x | 2.5 | 2026-12-29T04:00:40.049165+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 7 | UNI/USD | 4.8243 | 66.205 | 66.733 | +4.04% | -0.27% | 1.08x | 7.3 | 2026-12-29T04:00:40.049165+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 8 | KMNO/USD | 0.01921 | 60.830 | 67.897 | +9.33% | -0.62% | 0.60x | 15.6 | 2026-12-29T04:00:40.049165+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | TRAC/USD | 0.2326 | 59.745 | 64.214 | +6.02% | +0.48% | 0.32x | 17.2 | 2026-12-29T04:00:40.049165+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | TRUST/USD | 0.10301 | 57.926 | 64.614 | +8.80% | -2.05% | 1.35x | 30.1 | 2026-12-29T04:00:40.049165+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | ALGO/USD | 0.11098 | 56.174 | 66.404 | +4.10% | -0.94% | 0.45x | 10.8 | 2026-12-29T04:00:40.049165+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | TAO/USD | 178.0189 | 54.568 | 55.062 | +0.45% | -0.18% | 1.04x | 6.2 | 2026-12-29T04:00:40.049165+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | AKE/USD | 68.328 | 0.00040007 | +0.84% | 1.22x |
| 2 | KMNO/USD | 67.897 | 0.01921 | -0.62% | 0.60x |
| 3 | UNI/USD | 66.733 | 4.8243 | -0.27% | 1.08x |
| 4 | ALGO/USD | 66.404 | 0.11098 | -0.94% | 0.45x |
| 5 | NEAR/USD | 66.026 | 2.2605 | -0.28% | 2.23x |
| 6 | TRUST/USD | 64.614 | 0.10301 | -2.05% | 1.35x |
| 7 | TRAC/USD | 64.214 | 0.2326 | +0.48% | 0.32x |
| 8 | VVV/USD | 61.546 | 37.382 | +0.78% | 1.11x |
| 9 | ETH/USD | 57.972 | 1579.84 | -0.10% | 3.19x |
| 10 | LTC/USD | 56.210 | 39.96 | -0.22% | 2.13x |
| 11 | TAO/USD | 55.062 | 178.0189 | -0.18% | 1.04x |
| 12 | CC/USD | 52.919 | 0.08994 | +0.07% | 6.45x |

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

- Persisted scans: 5751; predictions: 55121; observations: 3472975.
- Matured sampled outcomes across 1/6/24/48h: 167992; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1137 (sampled only; not a success-rate estimate).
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

**Writer:** 52444610244 · **Generation:** 5751 · **Legacy run:** 52444610244
**Main quote time:** 2026-12-29T04:00:48.834331+00:00 · **Legacy report time:** 2026-12-29T04:01:22.043046+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.2605 | 76.93 | -0.28% | 2.23x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 2 | AKE/USD | 0.00040007 | 74.72 | +0.84% | 1.22x | MODERATE 67/100 | VERY_HIGH 80/100 | Watch |
| 3 | ETH/USD | 1579.84 | 72.45 | -0.10% | 3.19x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | CC/USD | 0.08994 | 68.25 | +0.07% | 6.45x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | VVV/USD ⭐ | 37.382 | 66.59 | +0.78% | 1.11x | STRONG 73/100 | HIGH 68/100 | Watch |
| 6 | LTC/USD | 39.96 | 66.41 | -0.22% | 2.13x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 7 | UNI/USD | 4.8243 | 66.20 | -0.27% | 1.08x | WEAK 43/100 | HIGH 68/100 | Watch |
| 8 | KMNO/USD | 0.01921 | 60.83 | -0.62% | 0.60x | WEAK 30/100 | EXTREME 94/100 | Do nothing |
| 9 | TRAC/USD | 0.2326 | 59.75 | +0.48% | 0.32x | MODERATE 55/100 | EXTREME 88/100 | Do nothing |
| 10 | TRUST/USD | 0.10301 | 57.93 | -2.05% | 1.35x | WEAK 39/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | ALGO/USD | 0.11098 | 56.17 | -0.94% | 0.45x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | TAO/USD | 178.0189 | 54.57 | -0.18% | 1.04x | WEAK 37/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.45 | 63.79 | +0.78% | 1.11x | 14391 | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |
| 2 | LINK/USD | 7.71487 | 60.74 | +0.10% | 2.00x | 4944 | MODERATE 65/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
