# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T18:19:15.413101+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48127822978
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 597c08b47418486bb66093c30016992d2f0bcb76 (atomic ledger/results publication)
**Ledger generation:** 3437 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 341.23 | 116.766 | 97.802 | +8.04% | +0.79% | 3.81x | 4.4 | 2026-12-08T18:19:07.070487+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.0152 | 98.315 | 71.310 | +2.99% | +2.40% | 9.28x | 9.3 | 2026-12-08T18:19:07.070487+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 60.77 | 94.472 | 72.311 | +2.83% | +1.43% | 12.08x | 4.9 | 2026-12-08T18:19:07.070487+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | AAVE/USD | 91.21 | 90.927 | 81.520 | +7.46% | +0.73% | 1.58x | 5.5 | 2026-12-08T18:19:07.070487+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 59.59 | 86.815 | 76.090 | +3.13% | +1.39% | 1.38x | 1.7 | 2026-12-08T18:19:07.070487+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.80095 | 86.685 | 66.965 | +1.80% | +0.94% | 3.27x | 1.2 | 2026-12-08T18:19:07.070487+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SOMI/USD | 0.1541 | 84.537 | 69.588 | +8.37% | +2.74% | 1.12x | 13.1 | 2026-12-08T18:19:07.070487+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | ZEC/USD | 756.11 | 80.032 | 67.359 | +2.23% | +2.91% | 0.81x | 6.5 | 2026-12-08T18:19:07.070487+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.737 | 77.235 | 56.523 | +3.05% | +1.14% | 2.55x | 7.0 | 2026-12-08T18:19:07.070487+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | PEPE/USD | 3.752e-06 | 75.763 | 76.277 | +4.51% | +1.48% | 0.21x | 5.3 | 2026-12-08T18:19:07.070487+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LTC/USD | 35.5 | 75.637 | 61.575 | +1.34% | +0.88% | 1.97x | 5.6 | 2026-12-08T18:19:07.070487+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | BILL/USD | 0.004183 | 75.040 | 69.563 | +10.87% | +0.99% | 1.05x | 14.3 | 2026-12-08T18:19:07.070487+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 97.802 | 341.23 | +0.79% | 3.81x |
| 2 | AAVE/USD | 81.520 | 91.21 | +0.73% | 1.58x |
| 3 | PEPE/USD | 76.277 | 3.752e-06 | +1.48% | 0.21x |
| 4 | HYPE/USD | 76.090 | 59.59 | +1.39% | 1.38x |
| 5 | SOL/USD | 72.311 | 60.77 | +1.43% | 12.08x |
| 6 | NEAR/USD | 71.310 | 3.0152 | +2.40% | 9.28x |
| 7 | SOMI/USD | 69.588 | 0.1541 | +2.74% | 1.12x |
| 8 | BILL/USD | 69.563 | 0.004183 | +0.99% | 1.05x |
| 9 | ZEC/USD | 67.359 | 756.11 | +2.91% | 0.81x |
| 10 | XRP/USD | 66.965 | 0.80095 | +0.94% | 3.27x |
| 11 | LTC/USD | 61.575 | 35.5 | +0.88% | 1.97x |
| 12 | AVAX/USD | 56.523 | 5.737 | +1.14% | 2.55x |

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

- Persisted scans: 3437; predictions: 32164; observations: 2084327.
- Matured sampled outcomes across 1/6/24/48h: 91759; gap abstentions: 34566. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48127822978 · **Generation:** 3437 · **Legacy run:** 48127822978
**Main quote time:** 2026-12-08T18:19:15.413101+00:00 · **Legacy report time:** 2026-12-08T18:19:40.596002+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 341.23 | 116.77 | +0.79% | 3.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 3.0152 | 98.32 | +2.40% | 9.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 60.77 | 94.47 | +1.43% | 12.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | AAVE/USD ⭐ | 91.21 | 90.93 | +0.73% | 1.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | HYPE/USD ⭐ | 59.59 | 86.81 | +1.39% | 1.38x | STRONG 98/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.80095 | 86.68 | +0.94% | 3.27x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | SOMI/USD | 0.1541 | 84.54 | +2.74% | 1.12x | STRONG 72/100 | VERY_HIGH 80/100 | Watch |
| 8 | ZEC/USD | 756.11 | 80.03 | +2.91% | 0.81x | STRONG 70/100 | HIGH 62/100 | Watch |
| 9 | AVAX/USD ⭐ | 5.737 | 77.23 | +1.14% | 2.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | PEPE/USD | 3.752e-06 | 75.76 | +1.48% | 0.21x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 11 | LTC/USD | 35.5 | 75.64 | +0.88% | 1.97x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 12 | BILL/USD ⭐ | 0.004183 | 75.04 | +0.99% | 1.05x | STRONG 78/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 341.21 | 100.00 | +0.79% | 3.81x | 11363 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 60.71 | 93.69 | +1.43% | 12.08x | 41317 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 3.0262 | 93.06 | +2.40% | 9.28x | 18548 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 59.53 | 90.67 | +1.39% | 1.38x | 14127 | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.8006 | 83.63 | +0.94% | 3.27x | 30399 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | AAVE/USD ⭐ | 91.39 | 81.90 | +0.73% | 1.58x | 4723 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | AVAX/USD ⭐ | 5.74 | 78.68 | +1.14% | 2.55x | 3229 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | APE/USD | 0.04131 | 74.08 | +0.41% | 1.28x | 8016 | MODERATE 67/100 | HIGH 66/100 | Watch |
| 9 | BILL/USD ⭐ | 0.004184 | 72.85 | +0.99% | 1.05x | 2475 | STRONG 76/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** XMR/USD, NEAR/USD, SOL/USD, AAVE/USD, HYPE/USD, XRP/USD, AVAX/USD, BILL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
