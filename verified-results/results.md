# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T01:50:27.370822+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51485129701
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 50b4cd6b0e61c090f6434383d9683f5c370fd7a2 (atomic ledger/results publication)
**Ledger generation:** 5220 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1528.55 | 53.300 | 56.771 | +0.26% | -0.04% | 0.67x | 0.1 | 2026-12-24T01:50:23.559218+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 2 | AAVE/USD | 92.48 | 53.285 | 37.581 | +0.28% | +0.14% | 4.72x | 4.3 | 2026-12-24T01:50:23.559218+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 3 | VVV/USD | 32.548 | 49.089 | 50.046 | +0.46% | -0.21% | 1.01x | 0.3 | 2026-12-24T01:50:23.559218+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4461 | 40.766 | 40.989 | +0.97% | +0.21% | 0.87x | 4.2 | 2026-12-24T01:50:23.559218+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.902e-06 | 34.673 | 42.399 | +0.44% | +0.05% | 0.20x | 2.6 | 2026-12-24T01:50:23.559218+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LINK/USD | 7.74302 | 32.590 | 39.929 | +0.42% | +0.18% | 0.18x | 3.5 | 2026-12-24T01:50:23.559218+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 56.771 | 1528.55 | -0.04% | 0.67x |
| 2 | VVV/USD | 50.046 | 32.548 | -0.21% | 1.01x |
| 3 | PEPE/USD | 42.399 | 3.902e-06 | +0.05% | 0.20x |
| 4 | PEARL/USD | 40.989 | 1.4461 | +0.21% | 0.87x |
| 5 | LINK/USD | 39.929 | 7.74302 | +0.18% | 0.18x |
| 6 | AAVE/USD | 37.581 | 92.48 | +0.14% | 4.72x |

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

- Persisted scans: 5220; predictions: 50407; observations: 3152486.
- Matured sampled outcomes across 1/6/24/48h: 148850; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1076 (sampled only; not a success-rate estimate).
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

**Writer:** 51485129701 · **Generation:** 5220 · **Legacy run:** 51485129701
**Main quote time:** 2026-12-24T01:50:27.370822+00:00 · **Legacy report time:** 2026-12-24T01:51:21.887580+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1528.55 | 53.30 | -0.04% | 0.67x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 2 | AAVE/USD ⭐ | 92.48 | 53.28 | +0.14% | 4.72x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD | 32.548 | 49.09 | -0.21% | 1.01x | WEAK 35/100 | HIGH 68/100 | Watch |
| 4 | PEARL/USD | 1.4461 | 40.77 | +0.21% | 0.87x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 5 | PEPE/USD | 3.902e-06 | 34.67 | +0.05% | 0.20x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 6 | LINK/USD | 7.74302 | 32.59 | +0.18% | 0.18x | WEAK 36/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GBP/USD | 1.27694 | 54.31 | +0.12% | 1.14x | 25350 | MODERATE 52/100 | HIGH 62/100 | Watch |
| 2 | LTC/USD | 42.32 | 45.84 | +0.38% | 1.18x | 11920 | MODERATE 58/100 | HIGH 62/100 | Watch |
| 3 | AUD/USD | 0.651 | 41.65 | +0.07% | 1.19x | 4229 | MODERATE 46/100 | HIGH 62/100 | Watch |
| 4 | AAVE/USD ⭐ | 92.4 | 41.60 | +0.14% | 4.72x | 3701 | STRONG 76/100 | HIGH 55/100 | Watch |
| 5 | ONDO/USD | 0.16244 | 39.35 | +0.14% | 2.30x | 8244 | MODERATE 65/100 | HIGH 55/100 | Watch |

**Same-run overlap:** AAVE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
