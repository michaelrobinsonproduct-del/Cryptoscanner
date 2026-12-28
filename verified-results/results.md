# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T23:02:24.791325+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52404039266
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6d638786d6df2fabee0d78f4494a1577bdc91482 (atomic ledger/results publication)
**Ledger generation:** 5722 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.397 | 76.559 | 62.119 | +4.96% | +0.14% | 2.38x | 10.0 | 2026-12-28T23:02:19.252394+00:00 | Not calibrated | STRONG 78/100 | HIGH 66/100 | Watch | WATCH |
| 2 | ZEC/USD | 803.09 | 71.776 | 57.879 | +1.01% | -0.22% | 3.90x | 8.3 | 2026-12-28T23:02:19.252394+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XCN/USD | 0.002757 | 71.381 | 64.686 | +6.12% | +1.50% | 0.92x | 21.8 | 2026-12-28T23:02:19.252394+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | JTO/USD | 0.16647 | 58.966 | 46.268 | +2.92% | -0.46% | 3.95x | 10.2 | 2026-12-28T23:02:19.252394+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10624 | 58.279 | 64.264 | +3.94% | -0.08% | 0.44x | 9.4 | 2026-12-28T23:02:19.252394+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | FARTCOIN/USD | 0.06722 | 55.894 | 47.784 | +2.45% | +0.49% | 1.56x | 10.4 | 2026-12-28T23:02:19.252394+00:00 | Not calibrated | MODERATE 68/100 | HIGH 66/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04011 | 53.471 | 58.480 | +2.37% | -0.17% | 0.59x | 2.5 | 2026-12-28T23:02:19.252394+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PUMP/USD | 0.003427 | 50.378 | 61.048 | +2.42% | -0.98% | 0.42x | 8.7 | 2026-12-28T23:02:19.252394+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | MON/USD | 0.00915 | 50.117 | 57.524 | +4.21% | +0.11% | 0.20x | 21.9 | 2026-12-28T23:02:19.252394+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | TRUMP/USD | 0.7631 | 47.547 | 59.020 | +4.26% | -0.97% | 0.34x | 6.6 | 2026-12-28T23:02:19.252394+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | DGAI/USD | 0.71757 | 42.820 | 43.863 | +0.65% | -0.09% | 0.94x | 8.5 | 2026-12-28T23:02:19.252394+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | PEARL/USD | 1.3597 | 41.697 | 42.335 | +1.16% | +0.94% | 0.47x | 3.7 | 2026-12-28T23:02:19.252394+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XCN/USD | 64.686 | 0.002757 | +1.50% | 0.92x |
| 2 | ALGO/USD | 64.264 | 0.10624 | -0.08% | 0.44x |
| 3 | RIVER/USD | 62.119 | 1.397 | +0.14% | 2.38x |
| 4 | PUMP/USD | 61.048 | 0.003427 | -0.98% | 0.42x |
| 5 | TRUMP/USD | 59.020 | 0.7631 | -0.97% | 0.34x |
| 6 | NIGHT/USD | 58.480 | 0.04011 | -0.17% | 0.59x |
| 7 | ZEC/USD | 57.879 | 803.09 | -0.22% | 3.90x |
| 8 | MON/USD | 57.524 | 0.00915 | +0.11% | 0.20x |
| 9 | FARTCOIN/USD | 47.784 | 0.06722 | +0.49% | 1.56x |
| 10 | JTO/USD | 46.268 | 0.16647 | -0.46% | 3.95x |
| 11 | DGAI/USD | 43.863 | 0.71757 | -0.09% | 0.94x |
| 12 | PEARL/USD | 42.335 | 1.3597 | +0.94% | 0.47x |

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

- Persisted scans: 5722; predictions: 54838; observations: 3455436.
- Matured sampled outcomes across 1/6/24/48h: 167374; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52404039266 · **Generation:** 5722 · **Legacy run:** 52404039266
**Main quote time:** 2026-12-28T23:02:24.791325+00:00 · **Legacy report time:** 2026-12-28T23:02:55.948947+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.397 | 76.56 | +0.14% | 2.38x | STRONG 88/100 | HIGH 66/100 | Watch |
| 2 | ZEC/USD | 803.09 | 71.78 | -0.22% | 3.90x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | XCN/USD | 0.002757 | 71.38 | +1.50% | 0.92x | MODERATE 56/100 | VERY_HIGH 79/100 | Watch |
| 4 | JTO/USD | 0.16647 | 58.97 | -0.46% | 3.95x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 5 | ALGO/USD | 0.10624 | 58.28 | -0.08% | 0.44x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | FARTCOIN/USD ⭐ | 0.06722 | 55.89 | +0.49% | 1.56x | STRONG 78/100 | HIGH 66/100 | Consider small entry |
| 7 | NIGHT/USD | 0.04011 | 53.47 | -0.17% | 0.59x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PUMP/USD | 0.003427 | 50.38 | -0.98% | 0.42x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | MON/USD | 0.00915 | 50.12 | +0.11% | 0.20x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 10 | TRUMP/USD | 0.7631 | 47.55 | -0.97% | 0.34x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | DGAI/USD | 0.71757 | 42.82 | -0.09% | 0.94x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 12 | PEARL/USD | 1.3597 | 41.70 | +0.94% | 0.47x | MODERATE 51/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 36.067 | 87.10 | +0.34% | 1.27x | 13337 | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | RIVER/USD ⭐ | 1.397 | 77.36 | +0.14% | 2.38x | 3147 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 3 | TRUST/USD | 0.09553 | 76.10 | +0.70% | 1.39x | 4644 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 4 | FARTCOIN/USD ⭐ | 0.06722 | 55.43 | +0.49% | 1.56x | 2251 | STRONG 78/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** RIVER/USD, FARTCOIN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
