# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T19:21:50.675841+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53023532952
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d914d131359c4efd0a4f2e53120313077714f39e (atomic ledger/results publication)
**Ledger generation:** 6079 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1031.52 | 110.322 | 93.757 | +5.97% | +0.31% | 4.98x | 6.1 | 2026-12-31T19:21:44.963674+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 70.36 | 107.864 | 98.614 | +6.33% | +0.24% | 1.80x | 1.4 | 2026-12-31T19:21:44.963674+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PUMP/USD | 0.003625 | 81.519 | 76.099 | +4.11% | -0.22% | 1.65x | 8.3 | 2026-12-31T19:21:44.963674+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ACU/USD | 0.1108 | 76.432 | 67.261 | +5.42% | -0.09% | 1.96x | 9.0 | 2026-12-31T19:21:44.963674+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 5 | CC/USD | 0.09912 | 71.999 | 65.350 | +1.84% | -0.30% | 1.82x | 5.0 | 2026-12-31T19:21:44.963674+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 6 | STRK/USD | 0.0751 | 60.994 | 65.365 | +2.05% | -0.09% | 0.61x | 8.0 | 2026-12-31T19:21:44.963674+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ATOM/USD | 0.9523 | 55.272 | 52.047 | +3.99% | +0.18% | 1.23x | 16.8 | 2026-12-31T19:21:44.963674+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | PAXG/USD | 3554.26 | 45.750 | 50.566 | +1.35% | -0.03% | 0.53x | 2.0 | 2026-12-31T19:21:44.963674+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | QNT/USD | 113.99 | 38.737 | 44.163 | +0.56% | +0.35% | 0.28x | 7.0 | 2026-12-31T19:21:44.963674+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.614 | 70.36 | +0.24% | 1.80x |
| 2 | ZEC/USD | 93.757 | 1031.52 | +0.31% | 4.98x |
| 3 | PUMP/USD | 76.099 | 0.003625 | -0.22% | 1.65x |
| 4 | ACU/USD | 67.261 | 0.1108 | -0.09% | 1.96x |
| 5 | STRK/USD | 65.365 | 0.0751 | -0.09% | 0.61x |
| 6 | CC/USD | 65.350 | 0.09912 | -0.30% | 1.82x |
| 7 | ATOM/USD | 52.047 | 0.9523 | +0.18% | 1.23x |
| 8 | PAXG/USD | 50.566 | 3554.26 | -0.03% | 0.53x |
| 9 | QNT/USD | 44.163 | 113.99 | +0.35% | 0.28x |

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

- Persisted scans: 6079; predictions: 58949; observations: 3671341.
- Matured sampled outcomes across 1/6/24/48h: 181890; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1297 (sampled only; not a success-rate estimate).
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

**Writer:** 53023532952 · **Generation:** 6079 · **Legacy run:** 53023532952
**Main quote time:** 2026-12-31T19:21:50.675841+00:00 · **Legacy report time:** 2026-12-31T19:22:37.810869+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1031.52 | 110.32 | +0.31% | 4.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 70.36 | 107.86 | +0.24% | 1.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PUMP/USD | 0.003625 | 81.52 | -0.22% | 1.65x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 4 | ACU/USD | 0.1108 | 76.43 | -0.09% | 1.96x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 5 | CC/USD | 0.09912 | 72.00 | -0.30% | 1.82x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 6 | STRK/USD | 0.0751 | 60.99 | -0.09% | 0.61x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | ATOM/USD ⭐ | 0.9523 | 55.27 | +0.18% | 1.23x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 8 | PAXG/USD | 3554.26 | 45.75 | -0.03% | 0.53x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | QNT/USD | 113.99 | 38.74 | +0.35% | 0.28x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1031.59 | 100.00 | +0.31% | 4.98x | 52724 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 70.35 | 98.26 | +0.24% | 1.80x | 18862 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ATOM/USD ⭐ | 0.9523 | 72.81 | +0.18% | 1.23x | 2861 | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ZEC/USD, HYPE/USD, ATOM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
