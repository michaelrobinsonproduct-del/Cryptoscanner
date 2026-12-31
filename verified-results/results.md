# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T01:06:16.551778+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52874939876
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a9081f13896968f0c3a3ca25238f80c2e1111db0 (atomic ledger/results publication)
**Ledger generation:** 6000 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003693 | 108.293 | 83.238 | +6.06% | +2.01% | 5.79x | 19.0 | 2026-12-31T01:06:08.054318+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.5729 | 102.025 | 76.182 | +3.15% | +2.17% | 3.32x | 1.7 | 2026-12-31T01:06:08.054318+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1643.57 | 99.777 | 76.454 | +3.07% | +1.66% | 5.09x | 0.1 | 2026-12-31T01:06:08.054318+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LTC/USD | 41.24 | 98.619 | 72.612 | +2.69% | +2.20% | 16.53x | 2.4 | 2026-12-31T01:06:08.054318+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XBT/USD | 51353.5 | 95.261 | 74.695 | +2.81% | +1.53% | 2.29x | 0.0 | 2026-12-31T01:06:08.054318+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XLM/USD | 0.111257 | 92.453 | 71.517 | +2.75% | +1.50% | 2.34x | 5.5 | 2026-12-31T01:06:08.054318+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | CC/USD | 0.09985 | 90.718 | 70.118 | +2.59% | +1.66% | 2.23x | 6.0 | 2026-12-31T01:06:08.054318+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | LINK/USD | 7.88698 | 89.113 | 73.434 | +3.34% | +1.82% | 1.66x | 9.9 | 2026-12-31T01:06:08.054318+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | SOL/USD | 61.67 | 84.742 | 69.500 | +2.19% | +1.41% | 1.82x | 1.6 | 2026-12-31T01:06:08.054318+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | XRP/USD | 0.77305 | 83.418 | 69.435 | +2.18% | +1.37% | 1.71x | 1.7 | 2026-12-31T01:06:08.054318+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | HYPE/USD | 67.88 | 83.027 | 70.881 | +2.58% | +1.57% | 1.43x | 4.4 | 2026-12-31T01:06:08.054318+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.811 | 76.993 | 55.326 | +3.18% | +1.96% | 2.19x | 5.2 | 2026-12-31T01:06:08.054318+00:00 | Not calibrated | STRONG 93/100 | HIGH 60/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 83.238 | 0.003693 | +2.01% | 5.79x |
| 2 | ETH/USD | 76.454 | 1643.57 | +1.66% | 5.09x |
| 3 | SUI/USD | 76.182 | 0.5729 | +2.17% | 3.32x |
| 4 | XBT/USD | 74.695 | 51353.5 | +1.53% | 2.29x |
| 5 | LINK/USD | 73.434 | 7.88698 | +1.82% | 1.66x |
| 6 | LTC/USD | 72.612 | 41.24 | +2.20% | 16.53x |
| 7 | XLM/USD | 71.517 | 0.111257 | +1.50% | 2.34x |
| 8 | HYPE/USD | 70.881 | 67.88 | +1.57% | 1.43x |
| 9 | CC/USD | 70.118 | 0.09985 | +1.66% | 2.23x |
| 10 | SOL/USD | 69.500 | 61.67 | +1.41% | 1.82x |
| 11 | XRP/USD | 69.435 | 0.77305 | +1.37% | 1.71x |
| 12 | AVAX/USD | 55.326 | 5.811 | +1.96% | 2.19x |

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

- Persisted scans: 6000; predictions: 58020; observations: 3623531.
- Matured sampled outcomes across 1/6/24/48h: 177575; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52874939876 · **Generation:** 6000 · **Legacy run:** 52874939876
**Main quote time:** 2026-12-31T01:06:16.551778+00:00 · **Legacy report time:** 2026-12-31T01:06:59.030567+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003693 | 108.29 | +2.01% | 5.79x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5729 | 102.02 | +2.17% | 3.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1643.57 | 99.78 | +1.66% | 5.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 41.24 | 98.62 | +2.20% | 16.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 51353.5 | 95.26 | +1.53% | 2.29x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XLM/USD ⭐ | 0.111257 | 92.45 | +1.50% | 2.34x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | CC/USD | 0.09985 | 90.72 | +1.66% | 2.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | LINK/USD ⭐ | 7.88698 | 89.11 | +1.82% | 1.66x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | SOL/USD ⭐ | 61.67 | 84.74 | +1.41% | 1.82x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 10 | XRP/USD | 0.77305 | 83.42 | +1.37% | 1.71x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 11 | HYPE/USD ⭐ | 67.88 | 83.03 | +1.57% | 1.43x | STRONG 97/100 | HIGH 55/100 | Watch |
| 12 | AVAX/USD | 5.811 | 76.99 | +1.96% | 2.19x | STRONG 93/100 | HIGH 60/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1645.09 | 100.00 | +1.66% | 5.09x | 47893 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.003692 | 96.30 | +2.01% | 5.79x | 6617 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5734 | 94.93 | +2.17% | 3.32x | 7149 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 41.25 | 94.32 | +2.20% | 16.53x | 14088 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 51389.3 | 93.94 | +1.53% | 2.29x | 154082 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | LINK/USD ⭐ | 7.90313 | 90.84 | +1.82% | 1.66x | 6262 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XLM/USD ⭐ | 0.111333 | 89.81 | +1.50% | 2.34x | 20588 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | PENGU/USD | 0.003688 | 88.73 | +2.92% | 1.71x | 8997 | STRONG 84/100 | HIGH 61/100 | Consider small entry |
| 9 | DASH/USD | 35.353 | 87.21 | +0.77% | 8.07x | 8228 | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 10 | HYPE/USD ⭐ | 68.08 | 87.19 | +1.57% | 1.43x | 15043 | STRONG 99/100 | HIGH 55/100 | Watch |
| 11 | SOL/USD ⭐ | 61.71 | 83.31 | +1.41% | 1.82x | 35296 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 12 | STRK/USD | 0.07606 | 82.89 | +1.53% | 1.25x | 20000 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PUMP/USD, SUI/USD, ETH/USD, LTC/USD, XBT/USD, XLM/USD, LINK/USD, SOL/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
