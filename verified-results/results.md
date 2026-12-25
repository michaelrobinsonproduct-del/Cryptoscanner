# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T15:57:25.645906+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51809780901
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7cbf9dac73fe0b5e961487ad8b7263a225047762 (atomic ledger/results publication)
**Ledger generation:** 5391 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.71219 | 82.335 | 81.872 | +8.20% | +0.43% | 0.83x | 13.5 | 2026-12-25T15:57:17.309853+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ETH/USD | 1570.29 | 64.222 | 59.400 | +0.63% | +0.13% | 1.42x | 0.1 | 2026-12-25T15:57:17.309853+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03762 | 63.195 | 62.277 | +3.61% | -0.05% | 1.12x | 2.7 | 2026-12-25T15:57:17.309853+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XBT/USD | 49364.1 | 59.497 | 57.567 | +0.37% | +0.12% | 1.14x | 0.0 | 2026-12-25T15:57:17.309853+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XMR/USD | 385.75 | 54.556 | 55.303 | +0.41% | +0.40% | 0.72x | 5.2 | 2026-12-25T15:57:17.309853+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5611 | 53.285 | 38.463 | +0.38% | -0.04% | 6.27x | 1.8 | 2026-12-25T15:57:17.309853+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CRV/USD | 0.13881 | 50.605 | 49.952 | +3.21% | +0.43% | 0.85x | 10.8 | 2026-12-25T15:57:17.309853+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | CC/USD | 0.08412 | 50.498 | 51.989 | +1.96% | +0.15% | 0.77x | 1.2 | 2026-12-25T15:57:17.309853+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 9 | CTR/USD | 0.01674 | 40.017 | 31.945 | +1.45% | +0.42% | 1.60x | 18.0 | 2026-12-25T15:57:17.309853+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.927e-06 | 35.985 | 42.769 | +0.43% | +0.46% | 0.09x | 5.1 | 2026-12-25T15:57:17.309853+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | QNT/USD | 119.52 | 31.786 | 37.807 | +0.31% | +0.19% | 0.30x | 5.0 | 2026-12-25T15:57:17.309853+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | FIL/USD | 0.4476 | 29.194 | 34.896 | +1.04% | +0.00% | 0.43x | 8.9 | 2026-12-25T15:57:17.309853+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 81.872 | 0.71219 | +0.43% | 0.83x |
| 2 | NIGHT/USD | 62.277 | 0.03762 | -0.05% | 1.12x |
| 3 | ETH/USD | 59.400 | 1570.29 | +0.13% | 1.42x |
| 4 | XBT/USD | 57.567 | 49364.1 | +0.12% | 1.14x |
| 5 | XMR/USD | 55.303 | 385.75 | +0.40% | 0.72x |
| 6 | CC/USD | 51.989 | 0.08412 | +0.15% | 0.77x |
| 7 | CRV/USD | 49.952 | 0.13881 | +0.43% | 0.85x |
| 8 | PEPE/USD | 42.769 | 3.927e-06 | +0.46% | 0.09x |
| 9 | DOT/USD | 38.463 | 0.5611 | -0.04% | 6.27x |
| 10 | QNT/USD | 37.807 | 119.52 | +0.19% | 0.30x |
| 11 | FIL/USD | 34.896 | 0.4476 | +0.00% | 0.43x |
| 12 | CTR/USD | 31.945 | 0.01674 | +0.42% | 1.60x |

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

- Persisted scans: 5391; predictions: 52379; observations: 3255583.
- Matured sampled outcomes across 1/6/24/48h: 156047; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51809780901 · **Generation:** 5391 · **Legacy run:** 51809780901
**Main quote time:** 2026-12-25T15:57:25.645906+00:00 · **Legacy report time:** 2026-12-25T15:57:57.116476+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.71219 | 82.34 | +0.43% | 0.83x | MODERATE 66/100 | HIGH 68/100 | Watch |
| 2 | ETH/USD ⭐ | 1570.29 | 64.22 | +0.13% | 1.42x | STRONG 77/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD | 0.03762 | 63.19 | -0.05% | 1.12x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | XBT/USD ⭐ | 49364.1 | 59.50 | +0.12% | 1.14x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 5 | XMR/USD | 385.75 | 54.56 | +0.40% | 0.72x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | DOT/USD | 0.5611 | 53.29 | -0.04% | 6.27x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 7 | CRV/USD | 0.13881 | 50.60 | +0.43% | 0.85x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 8 | CC/USD | 0.08412 | 50.50 | +0.15% | 0.77x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 9 | CTR/USD | 0.01674 | 40.02 | +0.42% | 1.60x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 10 | PEPE/USD | 3.927e-06 | 35.99 | +0.46% | 0.09x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | QNT/USD | 119.52 | 31.79 | +0.19% | 0.30x | WEAK 36/100 | VERY_HIGH 70/100 | Watch |
| 12 | FIL/USD | 0.4476 | 29.19 | +0.00% | 0.43x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.100762 | 83.81 | +0.77% | 3.79x | 8136 | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1570.38 | 61.60 | +0.13% | 1.42x | 50962 | STRONG 76/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 49361.8 | 57.21 | +0.12% | 1.14x | 176265 | MODERATE 64/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
