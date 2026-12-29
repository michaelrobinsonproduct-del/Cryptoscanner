# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T12:33:27.591919+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52520801777
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c10bede234af35028054f0b55101716579323959 (atomic ledger/results publication)
**Ledger generation:** 5802 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PENGU/USD | 0.003528 | 95.000 | 69.325 | +11.26% | +2.73% | 2.20x | 19.9 | 2026-12-29T12:33:21.244804+00:00 | Not calibrated | STRONG 97/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09553 | 80.140 | 88.362 | +7.94% | -0.42% | 0.39x | 6.3 | 2026-12-29T12:33:21.244804+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2375 | 76.558 | 62.474 | +1.42% | +0.11% | 2.35x | 4.9 | 2026-12-29T12:33:21.244804+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 38.066 | 76.144 | 74.831 | +3.68% | +0.07% | 1.10x | 11.8 | 2026-12-29T12:33:21.244804+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 5 | AKE/USD | 0.00039516 | 65.778 | 64.639 | +6.29% | +1.02% | 0.61x | 22.7 | 2026-12-29T12:33:21.244804+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | ANTS/USD | 0.4987 | 63.645 | 73.473 | +9.94% | -0.68% | 0.35x | 6.0 | 2026-12-29T12:33:21.244804+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | ZEC/USD | 819.12 | 53.858 | 53.675 | +0.26% | +0.07% | 0.98x | 6.2 | 2026-12-29T12:33:21.244804+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.10882 | 48.992 | 55.545 | +2.07% | -0.43% | 0.56x | 7.3 | 2026-12-29T12:33:21.244804+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ZAMA/USD | 0.02964 | 44.679 | 44.751 | +2.42% | -0.30% | 1.15x | 6.8 | 2026-12-29T12:33:21.244804+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.286 | 33.285 | 41.877 | +0.60% | -0.16% | 0.22x | 0.5 | 2026-12-29T12:33:21.244804+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | DGAI/USD | 0.7214 | 28.369 | 28.622 | +0.46% | +0.00% | 0.97x | 35.8 | 2026-12-29T12:33:21.244804+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 88.362 | 0.09553 | -0.42% | 0.39x |
| 2 | VVV/USD | 74.831 | 38.066 | +0.07% | 1.10x |
| 3 | ANTS/USD | 73.473 | 0.4987 | -0.68% | 0.35x |
| 4 | PENGU/USD | 69.325 | 0.003528 | +2.73% | 2.20x |
| 5 | AKE/USD | 64.639 | 0.00039516 | +1.02% | 0.61x |
| 6 | NEAR/USD | 62.474 | 2.2375 | +0.11% | 2.35x |
| 7 | ALGO/USD | 55.545 | 0.10882 | -0.43% | 0.56x |
| 8 | ZEC/USD | 53.675 | 819.12 | +0.07% | 0.98x |
| 9 | ZAMA/USD | 44.751 | 0.02964 | -0.30% | 1.15x |
| 10 | TRX/USD | 41.877 | 0.286 | -0.16% | 0.22x |
| 11 | DGAI/USD | 28.622 | 0.7214 | +0.00% | 0.97x |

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

- Persisted scans: 5802; predictions: 55708; observations: 3503829.
- Matured sampled outcomes across 1/6/24/48h: 169558; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52520801777 · **Generation:** 5802 · **Legacy run:** 52520801777
**Main quote time:** 2026-12-29T12:33:27.591919+00:00 · **Legacy report time:** 2026-12-29T12:34:08.646607+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003528 | 95.00 | +2.73% | 2.20x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | CC/USD | 0.09553 | 80.14 | -0.42% | 0.39x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.2375 | 76.56 | +0.11% | 2.35x | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD ⭐ | 38.066 | 76.14 | +0.07% | 1.10x | MODERATE 68/100 | HIGH 68/100 | Watch |
| 5 | AKE/USD | 0.00039516 | 65.78 | +1.02% | 0.61x | MODERATE 53/100 | EXTREME 87/100 | Do nothing |
| 6 | ANTS/USD | 0.4987 | 63.64 | -0.68% | 0.35x | WEAK 37/100 | EXTREME 88/100 | Do nothing |
| 7 | ZEC/USD | 819.12 | 53.86 | +0.07% | 0.98x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 8 | ALGO/USD | 0.10882 | 48.99 | -0.43% | 0.56x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ZAMA/USD | 0.02964 | 44.68 | -0.30% | 1.15x | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing |
| 10 | TRX/USD | 0.286 | 33.29 | -0.16% | 0.22x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | DGAI/USD | 0.7214 | 28.37 | +0.00% | 0.97x | WEAK 19/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.00355 | 85.38 | +2.73% | 2.20x | 2988 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 38.066 | 81.71 | +0.07% | 1.10x | 17741 | STRONG 76/100 | HIGH 62/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.2425 | 70.36 | +0.11% | 2.35x | 12076 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PENGU/USD, NEAR/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
