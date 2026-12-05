# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T10:45:30.043916+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47510496629
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** feb64bc0fd13828c7f2f42f567c0e0c377ed807d (atomic ledger/results publication)
**Ledger generation:** 3116 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.718 | 112.088 | 85.951 | +5.08% | +2.23% | 5.96x | 9.3 | 2026-12-05T10:45:22.993526+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XLM/USD | 0.106721 | 90.072 | 72.476 | +2.87% | +0.52% | 3.92x | 5.2 | 2026-12-05T10:45:22.993526+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | UNI/USD | 3.8108 | 88.255 | 68.927 | +2.48% | +0.87% | 4.39x | 6.8 | 2026-12-05T10:45:22.993526+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.75168 | 87.560 | 69.766 | +2.22% | +0.56% | 6.13x | 1.6 | 2026-12-05T10:45:22.993526+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | TRUMP/USD | 0.7415 | 84.087 | 71.897 | +7.59% | +0.53% | 1.95x | 21.6 | 2026-12-05T10:45:22.993526+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Consider small entry | WATCH |
| 6 | PUMP/USD | 0.002248 | 83.675 | 64.187 | +2.09% | +0.90% | 29.58x | 8.9 | 2026-12-05T10:45:22.993526+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | PEPE/USD | 2.806e-06 | 78.307 | 57.721 | +0.90% | +1.12% | 2.95x | 7.1 | 2026-12-05T10:45:22.993526+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | HBAR/USD | 0.04453 | 78.175 | 61.987 | +1.16% | +0.79% | 2.22x | 2.2 | 2026-12-05T10:45:22.993526+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | SUI/USD | 0.5591 | 76.333 | 58.638 | +0.78% | +0.54% | 10.42x | 3.6 | 2026-12-05T10:45:22.993526+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | BILL/USD | 0.003472 | 75.406 | 70.496 | +9.18% | -0.23% | 1.61x | 14.4 | 2026-12-05T10:45:22.993526+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.454 | 71.070 | 53.118 | +0.39% | +0.59% | 5.60x | 9.2 | 2026-12-05T10:45:22.993526+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | BNB/USD | 436.73 | 70.341 | 63.572 | +1.63% | +0.13% | 1.61x | 5.7 | 2026-12-05T10:45:22.993526+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 85.951 | 22.718 | +2.23% | 5.96x |
| 2 | XLM/USD | 72.476 | 0.106721 | +0.52% | 3.92x |
| 3 | TRUMP/USD | 71.897 | 0.7415 | +0.53% | 1.95x |
| 4 | BILL/USD | 70.496 | 0.003472 | -0.23% | 1.61x |
| 5 | XRP/USD | 69.766 | 0.75168 | +0.56% | 6.13x |
| 6 | UNI/USD | 68.927 | 3.8108 | +0.87% | 4.39x |
| 7 | PUMP/USD | 64.187 | 0.002248 | +0.90% | 29.58x |
| 8 | BNB/USD | 63.572 | 436.73 | +0.13% | 1.61x |
| 9 | HBAR/USD | 61.987 | 0.04453 | +0.79% | 2.22x |
| 10 | SUI/USD | 58.638 | 0.5591 | +0.54% | 10.42x |
| 11 | PEPE/USD | 57.721 | 2.806e-06 | +1.12% | 2.95x |
| 12 | AVAX/USD | 53.118 | 5.454 | +0.59% | 5.60x |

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

- Persisted scans: 3116; predictions: 28391; observations: 1889758.
- Matured sampled outcomes across 1/6/24/48h: 78372; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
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

**Writer:** 47510496629 · **Generation:** 3116 · **Legacy run:** 47510496629
**Main quote time:** 2026-12-05T10:45:30.043916+00:00 · **Legacy report time:** 2026-12-05T10:46:01.561049+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.718 | 112.09 | +2.23% | 5.96x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.106721 | 90.07 | +0.52% | 3.92x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 3.8108 | 88.25 | +0.87% | 4.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.75168 | 87.56 | +0.56% | 6.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | TRUMP/USD ⭐ | 0.7415 | 84.09 | +0.53% | 1.95x | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 6 | PUMP/USD | 0.002248 | 83.67 | +0.90% | 29.58x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 7 | PEPE/USD | 2.806e-06 | 78.31 | +1.12% | 2.95x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 8 | HBAR/USD | 0.04453 | 78.17 | +0.79% | 2.22x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 9 | SUI/USD | 0.5591 | 76.33 | +0.54% | 10.42x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 10 | BILL/USD | 0.003472 | 75.41 | -0.23% | 1.61x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 11 | AVAX/USD | 5.454 | 71.07 | +0.59% | 5.60x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 12 | BNB/USD ⭐ | 436.73 | 70.34 | +0.13% | 1.61x | STRONG 80/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.718 | 99.68 | +2.23% | 5.96x | 14304 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.75321 | 86.34 | +0.56% | 6.13x | 129643 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.106946 | 85.14 | +0.52% | 3.92x | 32434 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | UNI/USD ⭐ | 3.8252 | 81.96 | +0.87% | 4.39x | 26751 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | TON/USD | 0.723 | 81.90 | +1.40% | 1.45x | 6853 | STRONG 76/100 | HIGH 67/100 | Watch |
| 6 | TRUMP/USD ⭐ | 0.7437 | 80.03 | +0.53% | 1.95x | 5943 | STRONG 85/100 | HIGH 67/100 | Consider small entry |
| 7 | SENT/USD | 0.02186 | 77.78 | +0.58% | 2.37x | 5277 | STRONG 89/100 | VERY_HIGH 73/100 | Watch |
| 8 | BNB/USD ⭐ | 437.35 | 75.71 | +0.13% | 1.61x | 20670 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, XLM/USD, UNI/USD, XRP/USD, TRUMP/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
