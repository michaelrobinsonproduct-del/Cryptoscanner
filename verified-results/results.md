# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T04:39:00.174126+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46354119704
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 8c8f845e376f40c973931ab21c9666ed9d89b7db (atomic ledger/results publication)
**Ledger generation:** 2398 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 767.71 | 83.598 | 69.434 | +2.30% | -0.17% | 2.61x | 3.4 | 2026-11-30T04:38:52.393868+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 414.94 | 74.372 | 62.657 | +1.77% | +2.07% | 1.14x | 9.4 | 2026-11-30T04:38:52.393868+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SUI/USD | 0.658 | 71.576 | 56.043 | +0.37% | +0.11% | 4.52x | 3.0 | 2026-11-30T04:38:52.393868+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | QNT/USD | 138.91 | 70.249 | 50.857 | +2.11% | +0.88% | 15.48x | 5.8 | 2026-11-30T04:38:52.393868+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PEPE/USD | 3.534e-06 | 67.994 | 54.406 | +1.81% | -0.28% | 2.59x | 5.7 | 2026-11-30T04:38:52.393868+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1678.02 | 62.192 | 64.904 | +1.42% | +0.12% | 0.67x | 0.1 | 2026-11-30T04:38:52.393868+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.9905 | 58.354 | 60.950 | +1.23% | +0.01% | 0.74x | 5.4 | 2026-11-30T04:38:52.393868+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | HYPE/USD | 66.68 | 58.158 | 62.750 | +1.21% | -0.58% | 0.83x | 1.5 | 2026-11-30T04:38:52.393868+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | SOL/USD | 71.91 | 54.188 | 60.095 | +0.83% | +0.04% | 0.39x | 1.4 | 2026-11-30T04:38:52.393868+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.94377 | 54.041 | 58.911 | +0.64% | +0.11% | 0.46x | 1.2 | 2026-11-30T04:38:52.393868+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XBT/USD | 60243.5 | 52.617 | 58.372 | +0.48% | -0.02% | 0.43x | 0.0 | 2026-11-30T04:38:52.393868+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0576295 | 50.861 | 55.548 | +0.33% | -0.10% | 0.58x | 0.9 | 2026-11-30T04:38:52.393868+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 69.434 | 767.71 | -0.17% | 2.61x |
| 2 | ETH/USD | 64.904 | 1678.02 | +0.12% | 0.67x |
| 3 | HYPE/USD | 62.750 | 66.68 | -0.58% | 0.83x |
| 4 | XMR/USD | 62.657 | 414.94 | +2.07% | 1.14x |
| 5 | NEAR/USD | 60.950 | 2.9905 | +0.01% | 0.74x |
| 6 | SOL/USD | 60.095 | 71.91 | +0.04% | 0.39x |
| 7 | XRP/USD | 58.911 | 0.94377 | +0.11% | 0.46x |
| 8 | XBT/USD | 58.372 | 60243.5 | -0.02% | 0.43x |
| 9 | SUI/USD | 56.043 | 0.658 | +0.11% | 4.52x |
| 10 | XDG/USD | 55.548 | 0.0576295 | -0.10% | 0.58x |
| 11 | PEPE/USD | 54.406 | 3.534e-06 | -0.28% | 2.59x |
| 12 | QNT/USD | 50.857 | 138.91 | +0.88% | 15.48x |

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

- Persisted scans: 2398; predictions: 21125; observations: 1452796.
- Matured sampled outcomes across 1/6/24/48h: 54327; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46354119704 · **Generation:** 2398 · **Legacy run:** 46354119704
**Main quote time:** 2026-11-30T04:39:00.174126+00:00 · **Legacy report time:** 2026-11-30T04:39:42.147852+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 767.71 | 83.60 | -0.17% | 2.61x | STRONG 72/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD ⭐ | 414.94 | 74.37 | +2.07% | 1.14x | STRONG 82/100 | HIGH 62/100 | Watch |
| 3 | SUI/USD | 0.658 | 71.58 | +0.11% | 4.52x | STRONG 81/100 | HIGH 55/100 | Watch |
| 4 | QNT/USD ⭐ | 138.91 | 70.25 | +0.88% | 15.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD | 3.534e-06 | 67.99 | -0.28% | 2.59x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1678.02 | 62.19 | +0.12% | 0.67x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 7 | NEAR/USD | 2.9905 | 58.35 | +0.01% | 0.74x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 8 | HYPE/USD | 66.68 | 58.16 | -0.58% | 0.83x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | SOL/USD | 71.91 | 54.19 | +0.04% | 0.39x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.94377 | 54.04 | +0.11% | 0.46x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | XBT/USD | 60243.5 | 52.62 | -0.02% | 0.43x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XDG/USD | 0.0576295 | 50.86 | -0.10% | 0.58x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 414.94 | 69.81 | +2.07% | 1.14x | 11165 | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | QNT/USD ⭐ | 138.91 | 66.81 | +0.88% | 15.48x | 6837 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, QNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
