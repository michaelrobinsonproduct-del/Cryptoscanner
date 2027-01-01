# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T06:01:46.918331+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53097187579
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9953f2e0ec958f93cc02e0210dde1595c374301e (atomic ledger/results publication)
**Ledger generation:** 6123 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRIFT/USD | 0.006575 | 95.593 | 67.075 | +9.93% | +2.70% | 11.49x | 18.3 | 2027-01-01T06:01:40.131289+00:00 | Not calibrated | STRONG 98/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | HYPE/USD | 70.27 | 73.402 | 57.189 | +0.41% | +0.24% | 3.25x | 1.4 | 2027-01-01T06:01:40.131289+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.04218 | 70.617 | 75.818 | +3.97% | -0.73% | 0.85x | 2.4 | 2027-01-01T06:01:40.131289+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 4 | MON/USD | 0.00905 | 63.154 | 64.036 | +4.50% | +0.44% | 0.69x | 11.0 | 2027-01-01T06:01:40.131289+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.5391 | 63.102 | 64.945 | +1.67% | +0.11% | 0.76x | 3.5 | 2027-01-01T06:01:40.131289+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 6 | VVV/USD | 35.244 | 56.290 | 62.123 | +1.46% | +0.02% | 0.41x | 5.1 | 2027-01-01T06:01:40.131289+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SKY/USD | 0.04367 | 53.251 | 51.399 | +3.36% | +0.25% | 1.06x | 6.9 | 2027-01-01T06:01:40.131289+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | XRP/USD | 0.74063 | 49.771 | 56.695 | +0.25% | -0.05% | 0.33x | 0.1 | 2027-01-01T06:01:40.131289+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XMR/USD | 399.51 | 48.178 | 52.340 | +0.99% | +0.23% | 0.47x | 1.8 | 2027-01-01T06:01:40.131289+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4087 | 39.754 | 37.642 | +0.62% | +0.13% | 1.15x | 5.7 | 2027-01-01T06:01:40.131289+00:00 | Not calibrated | MODERATE 45/100 | HIGH 67/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5245 | 32.216 | 40.591 | +0.58% | -0.21% | 0.27x | 1.9 | 2027-01-01T06:01:40.131289+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 75.818 | 0.04218 | -0.73% | 0.85x |
| 2 | DRIFT/USD | 67.075 | 0.006575 | +2.70% | 11.49x |
| 3 | NEAR/USD | 64.945 | 2.5391 | +0.11% | 0.76x |
| 4 | MON/USD | 64.036 | 0.00905 | +0.44% | 0.69x |
| 5 | VVV/USD | 62.123 | 35.244 | +0.02% | 0.41x |
| 6 | HYPE/USD | 57.189 | 70.27 | +0.24% | 3.25x |
| 7 | XRP/USD | 56.695 | 0.74063 | -0.05% | 0.33x |
| 8 | XMR/USD | 52.340 | 399.51 | +0.23% | 0.47x |
| 9 | SKY/USD | 51.399 | 0.04367 | +0.25% | 1.06x |
| 10 | DOT/USD | 40.591 | 0.5245 | -0.21% | 0.27x |
| 11 | PEARL/USD | 37.642 | 1.4087 | +0.13% | 1.15x |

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

- Persisted scans: 6123; predictions: 59367; observations: 3697981.
- Matured sampled outcomes across 1/6/24/48h: 184077; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1382 (sampled only; not a success-rate estimate).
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

**Writer:** 53097187579 · **Generation:** 6123 · **Legacy run:** 53097187579
**Main quote time:** 2027-01-01T06:01:46.918331+00:00 · **Legacy report time:** 2027-01-01T06:02:36.590652+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.006575 | 95.59 | +2.70% | 11.49x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | HYPE/USD ⭐ | 70.27 | 73.40 | +0.24% | 3.25x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD | 0.04218 | 70.62 | -0.73% | 0.85x | WEAK 40/100 | HIGH 68/100 | Watch |
| 4 | MON/USD | 0.00905 | 63.15 | +0.44% | 0.69x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 5 | NEAR/USD | 2.5391 | 63.10 | +0.11% | 0.76x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 6 | VVV/USD | 35.244 | 56.29 | +0.02% | 0.41x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 7 | SKY/USD ⭐ | 0.04367 | 53.25 | +0.25% | 1.06x | STRONG 72/100 | VERY_HIGH 74/100 | Watch |
| 8 | XRP/USD | 0.74063 | 49.77 | -0.05% | 0.33x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XMR/USD | 399.51 | 48.18 | +0.23% | 0.47x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 10 | PEARL/USD | 1.4087 | 39.75 | +0.13% | 1.15x | MODERATE 45/100 | HIGH 67/100 | Watch |
| 11 | DOT/USD | 0.5245 | 32.22 | -0.21% | 0.27x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.006641 | 86.74 | +2.70% | 11.49x | 4970 | STRONG 98/100 | VERY_HIGH 79/100 | Watch |
| 2 | HYPE/USD ⭐ | 70.34 | 64.06 | +0.24% | 3.25x | 15251 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | SKY/USD ⭐ | 0.0437 | 63.55 | +0.25% | 1.06x | 2319 | STRONG 77/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** DRIFT/USD, HYPE/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
