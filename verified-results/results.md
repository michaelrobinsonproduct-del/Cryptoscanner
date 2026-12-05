# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T06:14:49.458389+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47487456705
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** cc2c4e7682d2614b3590ab83693fcba883a1ded1 (atomic ledger/results publication)
**Ledger generation:** 3092 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.0893 | 96.391 | 79.188 | +5.06% | +2.06% | 1.69x | 22.4 | 2026-12-05T06:14:41.905283+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | TON/USD | 0.733 | 94.291 | 71.662 | +6.70% | +1.53% | 3.43x | 27.4 | 2026-12-05T06:14:41.905283+00:00 | Not calibrated | STRONG 92/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 22.748 | 90.483 | 80.770 | +5.22% | +3.55% | 0.20x | 21.6 | 2026-12-05T06:14:41.905283+00:00 | Not calibrated | MODERATE 65/100 | EXTREME 92/100 | Do nothing | WATCH |
| 4 | PUMP/USD | 0.0023 | 85.091 | 75.356 | +4.45% | +1.28% | 1.34x | 13.1 | 2026-12-05T06:14:41.905283+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 5 | BNB/USD | 439.69 | 82.850 | 67.961 | +2.32% | +1.12% | 1.93x | 6.6 | 2026-12-05T06:14:41.905283+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LTC/USD | 34.21 | 77.097 | 65.399 | +1.69% | +0.00% | 2.17x | 2.9 | 2026-12-05T06:14:41.905283+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 7 | CC/USD | 0.06805 | 76.297 | 73.990 | +5.42% | +0.73% | 0.87x | 11.8 | 2026-12-05T06:14:41.905283+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.7433 | 75.012 | 78.071 | +7.85% | +0.42% | 0.48x | 13.5 | 2026-12-05T06:14:41.905283+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | MON/USD | 0.00804 | 73.756 | 68.902 | +5.10% | +1.00% | 0.99x | 12.5 | 2026-12-05T06:14:41.905283+00:00 | Not calibrated | MODERATE 62/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XLM/USD | 0.10622 | 69.157 | 69.507 | +2.39% | +0.71% | 0.61x | 4.4 | 2026-12-05T06:14:41.905283+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.04497 | 68.022 | 66.772 | +2.16% | +1.06% | 0.59x | 6.7 | 2026-12-05T06:14:41.905283+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SKY/USD | 0.04244 | 67.514 | 68.888 | +6.10% | +0.62% | 0.55x | 16.5 | 2026-12-05T06:14:41.905283+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 80.770 | 22.748 | +3.55% | 0.20x |
| 2 | ENA/USD | 79.188 | 0.0893 | +2.06% | 1.69x |
| 3 | TRUMP/USD | 78.071 | 0.7433 | +0.42% | 0.48x |
| 4 | PUMP/USD | 75.356 | 0.0023 | +1.28% | 1.34x |
| 5 | CC/USD | 73.990 | 0.06805 | +0.73% | 0.87x |
| 6 | TON/USD | 71.662 | 0.733 | +1.53% | 3.43x |
| 7 | XLM/USD | 69.507 | 0.10622 | +0.71% | 0.61x |
| 8 | MON/USD | 68.902 | 0.00804 | +1.00% | 0.99x |
| 9 | SKY/USD | 68.888 | 0.04244 | +0.62% | 0.55x |
| 10 | BNB/USD | 67.961 | 439.69 | +1.12% | 1.93x |
| 11 | HBAR/USD | 66.772 | 0.04497 | +1.06% | 0.59x |
| 12 | LTC/USD | 65.399 | 34.21 | +0.00% | 2.17x |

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

- Persisted scans: 3092; predictions: 28103; observations: 1875196.
- Matured sampled outcomes across 1/6/24/48h: 77618; gap abstentions: 31052. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47487456705 · **Generation:** 3092 · **Legacy run:** 47487456705
**Main quote time:** 2026-12-05T06:14:49.458389+00:00 · **Legacy report time:** 2026-12-05T06:15:11.518802+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0893 | 96.39 | +2.06% | 1.69x | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 2 | TON/USD ⭐ | 0.733 | 94.29 | +1.53% | 3.43x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | VVV/USD | 22.748 | 90.48 | +3.55% | 0.20x | MODERATE 65/100 | EXTREME 92/100 | Do nothing |
| 4 | PUMP/USD ⭐ | 0.0023 | 85.09 | +1.28% | 1.34x | STRONG 93/100 | HIGH 61/100 | Watch |
| 5 | BNB/USD | 439.69 | 82.85 | +1.12% | 1.93x | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 6 | LTC/USD | 34.21 | 77.10 | +0.00% | 2.17x | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | CC/USD ⭐ | 0.06805 | 76.30 | +0.73% | 0.87x | STRONG 73/100 | HIGH 68/100 | Watch |
| 8 | TRUMP/USD | 0.7433 | 75.01 | +0.42% | 0.48x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 9 | MON/USD ⭐ | 0.00804 | 73.76 | +1.00% | 0.99x | STRONG 72/100 | HIGH 68/100 | Watch |
| 10 | XLM/USD | 0.10622 | 69.16 | +0.71% | 0.61x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 11 | HBAR/USD | 0.04497 | 68.02 | +1.06% | 0.59x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 12 | SKY/USD ⭐ | 0.04244 | 67.51 | +0.62% | 0.55x | MODERATE 69/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0893 | 93.24 | +1.36% | 2.04x | 10520 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.0023 | 85.95 | +0.92% | 1.19x | 9485 | STRONG 83/100 | HIGH 68/100 | Watch |
| 3 | SKY/USD ⭐ | 0.04248 | 84.38 | +1.24% | 10.43x | 5477 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.06818 | 81.73 | +1.19% | 1.25x | 8829 | STRONG 81/100 | HIGH 61/100 | Watch |
| 5 | TON/USD ⭐ | 0.732 | 80.02 | +0.41% | 1.65x | 6952 | STRONG 85/100 | HIGH 67/100 | Consider small entry |
| 6 | MON/USD ⭐ | 0.00804 | 77.83 | +0.50% | 1.16x | 8552 | STRONG 74/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** ENA/USD, TON/USD, PUMP/USD, CC/USD, MON/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
