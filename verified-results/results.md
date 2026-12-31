# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T19:06:00.317671+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53021398604
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cf7fda6017768ae6352da0e13833eeafee773dde (atomic ledger/results publication)
**Ledger generation:** 6078 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1025.86 | 106.112 | 89.570 | +5.39% | +0.31% | 3.40x | 6.3 | 2026-12-31T19:05:52.951062+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 69.75 | 98.167 | 92.156 | +5.41% | +0.14% | 1.53x | 1.4 | 2026-12-31T19:05:52.951062+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ACU/USD | 0.1104 | 73.338 | 64.588 | +5.04% | -1.25% | 5.12x | 9.1 | 2026-12-31T19:05:52.951062+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 4 | STRK/USD | 0.07488 | 71.852 | 61.929 | +1.75% | -1.02% | 4.97x | 10.7 | 2026-12-31T19:05:52.951062+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003622 | 71.841 | 74.107 | +4.02% | +0.39% | 0.58x | 11.0 | 2026-12-31T19:05:52.951062+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | CC/USD | 0.09952 | 64.658 | 70.248 | +2.25% | +0.39% | 0.24x | 1.0 | 2026-12-31T19:05:52.951062+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ATOM/USD | 0.9506 | 53.648 | 52.797 | +3.80% | -0.15% | 1.16x | 12.6 | 2026-12-31T19:05:52.951062+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | PAXG/USD | 3555.27 | 48.874 | 50.936 | +1.38% | +0.07% | 0.76x | 1.5 | 2026-12-31T19:05:52.951062+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |
| 9 | FIGHT/USD | 0.01757 | 47.687 | 49.430 | +4.15% | +0.57% | 0.54x | 22.9 | 2026-12-31T19:05:52.951062+00:00 | Not calibrated | WEAK 44/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | GRASS/USD | 0.3344 | 42.530 | 34.799 | +1.33% | +0.15% | 1.70x | 18.0 | 2026-12-31T19:05:52.951062+00:00 | Not calibrated | MODERATE 51/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 92.156 | 69.75 | +0.14% | 1.53x |
| 2 | ZEC/USD | 89.570 | 1025.86 | +0.31% | 3.40x |
| 3 | PUMP/USD | 74.107 | 0.003622 | +0.39% | 0.58x |
| 4 | CC/USD | 70.248 | 0.09952 | +0.39% | 0.24x |
| 5 | ACU/USD | 64.588 | 0.1104 | -1.25% | 5.12x |
| 6 | STRK/USD | 61.929 | 0.07488 | -1.02% | 4.97x |
| 7 | ATOM/USD | 52.797 | 0.9506 | -0.15% | 1.16x |
| 8 | PAXG/USD | 50.936 | 3555.27 | +0.07% | 0.76x |
| 9 | FIGHT/USD | 49.430 | 0.01757 | +0.57% | 0.54x |
| 10 | GRASS/USD | 34.799 | 0.3344 | +0.15% | 1.70x |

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

- Persisted scans: 6078; predictions: 58940; observations: 3670736.
- Matured sampled outcomes across 1/6/24/48h: 181830; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1295 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53021398604 · **Generation:** 6078 · **Legacy run:** 53021398604
**Main quote time:** 2026-12-31T19:06:00.317671+00:00 · **Legacy report time:** 2026-12-31T19:06:33.307941+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1025.86 | 106.11 | +0.31% | 3.40x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 69.75 | 98.17 | +0.14% | 1.53x | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | ACU/USD | 0.1104 | 73.34 | -1.25% | 5.12x | MODERATE 67/100 | VERY_HIGH 70/100 | Do nothing |
| 4 | STRK/USD | 0.07488 | 71.85 | -1.02% | 4.97x | MODERATE 61/100 | VERY_HIGH 71/100 | Watch |
| 5 | PUMP/USD | 0.003622 | 71.84 | +0.39% | 0.58x | MODERATE 61/100 | VERY_HIGH 76/100 | Watch |
| 6 | CC/USD | 0.09952 | 64.66 | +0.39% | 0.24x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 7 | ATOM/USD | 0.9506 | 53.65 | -0.15% | 1.16x | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing |
| 8 | PAXG/USD | 3555.27 | 48.87 | +0.07% | 0.76x | WEAK 44/100 | HIGH 62/100 | Watch |
| 9 | FIGHT/USD | 0.01757 | 47.69 | +0.57% | 0.54x | WEAK 44/100 | EXTREME 87/100 | Do nothing |
| 10 | GRASS/USD | 0.3344 | 42.53 | +0.15% | 1.70x | MODERATE 51/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.84 | 96.82 | +0.14% | 1.53x | 18968 | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD ⭐ | 1025.16 | 94.67 | +0.31% | 3.40x | 52240 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
