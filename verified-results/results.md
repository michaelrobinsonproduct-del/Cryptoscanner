# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T11:01:16.599057+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52951722202
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 53bb01381940049680cc16cc5cf7a70e74dabb70 (atomic ledger/results publication)
**Ledger generation:** 6044 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.86 | 115.573 | 98.589 | +7.09% | +0.40% | 3.51x | 2.8 | 2026-12-31T11:01:10.504079+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.10517 | 103.448 | 90.945 | +8.06% | +1.52% | 1.49x | 18.1 | 2026-12-31T11:01:10.504079+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 1050.42 | 97.601 | 96.522 | +7.91% | -0.41% | 1.31x | 7.0 | 2026-12-31T11:01:10.504079+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.6448 | 88.134 | 74.283 | +3.75% | -0.23% | 2.91x | 14.0 | 2026-12-31T11:01:10.504079+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.00363 | 82.645 | 76.174 | +4.25% | +0.17% | 1.56x | 8.3 | 2026-12-31T11:01:10.504079+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | DASH/USD | 35.931 | 78.606 | 79.940 | +5.02% | -0.14% | 0.94x | 17.5 | 2026-12-31T11:01:10.504079+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | LTC/USD | 41.21 | 74.220 | 70.873 | +2.61% | -0.19% | 1.43x | 4.9 | 2026-12-31T11:01:10.504079+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | AERO/USD | 0.4499 | 72.459 | 70.473 | +11.11% | +0.29% | 1.05x | 17.8 | 2026-12-31T11:01:10.504079+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | LINK/USD | 7.66005 | 70.155 | 56.003 | +0.37% | -0.17% | 17.16x | 3.2 | 2026-12-31T11:01:10.504079+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0477935 | 66.882 | 65.274 | +1.62% | -0.31% | 1.32x | 0.5 | 2026-12-31T11:01:10.504079+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ETH/USD | 1630.77 | 65.030 | 70.865 | +2.27% | -0.09% | 0.46x | 0.1 | 2026-12-31T11:01:10.504079+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XBT/USD | 50810.2 | 64.745 | 67.081 | +1.73% | -0.19% | 0.86x | 0.0 | 2026-12-31T11:01:10.504079+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.589 | 70.86 | +0.40% | 3.51x |
| 2 | ZEC/USD | 96.522 | 1050.42 | -0.41% | 1.31x |
| 3 | CC/USD | 90.945 | 0.10517 | +1.52% | 1.49x |
| 4 | DASH/USD | 79.940 | 35.931 | -0.14% | 0.94x |
| 5 | PUMP/USD | 76.174 | 0.00363 | +0.17% | 1.56x |
| 6 | NEAR/USD | 74.283 | 2.6448 | -0.23% | 2.91x |
| 7 | LTC/USD | 70.873 | 41.21 | -0.19% | 1.43x |
| 8 | ETH/USD | 70.865 | 1630.77 | -0.09% | 0.46x |
| 9 | AERO/USD | 70.473 | 0.4499 | +0.29% | 1.05x |
| 10 | XBT/USD | 67.081 | 50810.2 | -0.19% | 0.86x |
| 11 | XDG/USD | 65.274 | 0.0477935 | -0.31% | 1.32x |
| 12 | LINK/USD | 56.003 | 7.66005 | -0.17% | 17.16x |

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

- Persisted scans: 6044; predictions: 58548; observations: 3650162.
- Matured sampled outcomes across 1/6/24/48h: 179956; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1244 (sampled only; not a success-rate estimate).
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

**Writer:** 52951722202 · **Generation:** 6044 · **Legacy run:** 52951722202
**Main quote time:** 2026-12-31T11:01:16.599057+00:00 · **Legacy report time:** 2026-12-31T11:02:06.797253+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.86 | 115.57 | +0.40% | 3.51x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.10517 | 103.45 | +1.52% | 1.49x | STRONG 100/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 1050.42 | 97.60 | -0.41% | 1.31x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 2.6448 | 88.13 | -0.23% | 2.91x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 5 | PUMP/USD ⭐ | 0.00363 | 82.65 | +0.17% | 1.56x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | DASH/USD | 35.931 | 78.61 | -0.14% | 0.94x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 7 | LTC/USD | 41.21 | 74.22 | -0.19% | 1.43x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | AERO/USD ⭐ | 0.4499 | 72.46 | +0.29% | 1.05x | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 9 | LINK/USD | 7.66005 | 70.15 | -0.17% | 17.16x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 10 | XDG/USD | 0.0477935 | 66.88 | -0.31% | 1.32x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 11 | ETH/USD | 1630.77 | 65.03 | -0.09% | 0.46x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 12 | XBT/USD | 50810.2 | 64.74 | -0.19% | 0.86x | WEAK 37/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.87 | 100.00 | +0.40% | 3.51x | 17648 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.10494 | 91.52 | +1.52% | 1.49x | 17538 | STRONG 96/100 | HIGH 61/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.00363 | 85.09 | +0.17% | 1.56x | 6963 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | AERO/USD ⭐ | 0.4505 | 73.72 | +0.29% | 1.05x | 3164 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** HYPE/USD, CC/USD, PUMP/USD, AERO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
