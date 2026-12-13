# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T18:46:19.581147+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49148186220
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 702ee372655fe4ae1b9a6701465cb19e0bf46cca (atomic ledger/results publication)
**Ledger generation:** 4031 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 3.9827 | 90.676 | 73.242 | +5.18% | +0.49% | 6.83x | 7.8 | 2026-12-13T18:46:12.611266+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | KAS/USD | 0.02429 | 83.989 | 72.882 | +9.02% | -0.78% | 2.59x | 16.5 | 2026-12-13T18:46:12.611266+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | SOL/USD | 57.79 | 77.978 | 62.718 | +1.23% | +0.05% | 3.48x | 1.7 | 2026-12-13T18:46:12.611266+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 48056.8 | 77.026 | 61.667 | +0.95% | +0.07% | 4.93x | 0.0 | 2026-12-13T18:46:12.611266+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 61.57 | 76.636 | 79.180 | +3.85% | -0.23% | 0.86x | 3.3 | 2026-12-13T18:46:12.611266+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ZEC/USD | 726.71 | 66.389 | 66.645 | +1.78% | +0.20% | 0.88x | 1.7 | 2026-12-13T18:46:12.611266+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1479.25 | 65.585 | 65.407 | +1.49% | +0.17% | 0.93x | 0.1 | 2026-12-13T18:46:12.611266+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 8 | VVV/USD | 23.385 | 64.678 | 71.340 | +5.02% | +0.41% | 0.13x | 8.1 | 2026-12-13T18:46:12.611266+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79028 | 64.131 | 65.534 | +1.69% | +0.10% | 0.81x | 2.5 | 2026-12-13T18:46:12.611266+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.5135 | 59.216 | 64.018 | +1.63% | +0.05% | 0.50x | 4.8 | 2026-12-13T18:46:12.611266+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LTC/USD | 40 | 54.822 | 55.499 | +0.40% | -0.42% | 1.14x | 2.5 | 2026-12-13T18:46:12.611266+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XLM/USD | 0.123827 | 45.429 | 47.117 | +0.74% | +0.07% | 0.80x | 1.5 | 2026-12-13T18:46:12.611266+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 79.180 | 61.57 | -0.23% | 0.86x |
| 2 | UNI/USD | 73.242 | 3.9827 | +0.49% | 6.83x |
| 3 | KAS/USD | 72.882 | 0.02429 | -0.78% | 2.59x |
| 4 | VVV/USD | 71.340 | 23.385 | +0.41% | 0.13x |
| 5 | ZEC/USD | 66.645 | 726.71 | +0.20% | 0.88x |
| 6 | XRP/USD | 65.534 | 0.79028 | +0.10% | 0.81x |
| 7 | ETH/USD | 65.407 | 1479.25 | +0.17% | 0.93x |
| 8 | NEAR/USD | 64.018 | 2.5135 | +0.05% | 0.50x |
| 9 | SOL/USD | 62.718 | 57.79 | +0.05% | 3.48x |
| 10 | XBT/USD | 61.667 | 48056.8 | +0.07% | 4.93x |
| 11 | LTC/USD | 55.499 | 40 | -0.42% | 1.14x |
| 12 | XLM/USD | 47.117 | 0.123827 | +0.07% | 0.80x |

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

- Persisted scans: 4031; predictions: 38600; observations: 2439018.
- Matured sampled outcomes across 1/6/24/48h: 113563; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 966 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49148186220 · **Generation:** 4031 · **Legacy run:** 49148186220
**Main quote time:** 2026-12-13T18:46:19.581147+00:00 · **Legacy report time:** 2026-12-13T18:47:16.209581+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.9827 | 90.68 | +0.49% | 6.83x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | KAS/USD | 0.02429 | 83.99 | -0.78% | 2.59x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 3 | SOL/USD | 57.79 | 77.98 | +0.05% | 3.48x | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 48056.8 | 77.03 | +0.07% | 4.93x | STRONG 94/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD | 61.57 | 76.64 | -0.23% | 0.86x | WEAK 43/100 | HIGH 68/100 | Watch |
| 6 | ZEC/USD | 726.71 | 66.39 | +0.20% | 0.88x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1479.25 | 65.58 | +0.17% | 0.93x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 8 | VVV/USD | 23.385 | 64.68 | +0.41% | 0.13x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.79028 | 64.13 | +0.10% | 0.81x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 10 | NEAR/USD | 2.5135 | 59.22 | +0.05% | 0.50x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | LTC/USD | 40 | 54.82 | -0.42% | 1.14x | WEAK 37/100 | HIGH 68/100 | Watch |
| 12 | XLM/USD | 0.123827 | 45.43 | +0.07% | 0.80x | WEAK 43/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.9818 | 94.45 | +0.49% | 6.83x | 7441 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 48040.1 | 71.20 | +0.07% | 4.93x | 107284 | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | DGAI/USD | 0.85204 | 69.54 | +0.28% | 1.05x | 35899 | MODERATE 60/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** UNI/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
