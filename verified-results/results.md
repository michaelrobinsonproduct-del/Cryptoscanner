# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T10:31:21.109796+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51565073181
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d510758d270f8f6ad7d252492815e475ea234a3c (atomic ledger/results publication)
**Ledger generation:** 5262 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003026 | 87.891 | 85.444 | +8.38% | -0.98% | 1.74x | 6.6 | 2026-12-24T10:31:12.485213+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 752.88 | 85.302 | 90.952 | +5.78% | -0.53% | 0.70x | 9.0 | 2026-12-24T10:31:12.485213+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2708 | 84.383 | 69.912 | +2.60% | -0.11% | 2.52x | 6.6 | 2026-12-24T10:31:12.485213+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 33.921 | 81.818 | 83.732 | +4.69% | -0.69% | 1.16x | 8.3 | 2026-12-24T10:31:12.485213+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 5 | HYPE/USD | 69.76 | 80.484 | 70.314 | +2.39% | +0.26% | 1.89x | 2.9 | 2026-12-24T10:31:12.485213+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ENA/USD | 0.1323 | 79.892 | 79.253 | +5.00% | +0.23% | 0.95x | 7.6 | 2026-12-24T10:31:12.485213+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 48290.7 | 76.654 | 74.142 | +2.74% | -0.01% | 1.25x | 0.0 | 2026-12-24T10:31:12.485213+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1569.34 | 72.910 | 75.534 | +2.94% | -0.14% | 0.81x | 0.1 | 2026-12-24T10:31:12.485213+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ARB/USD | 0.113 | 70.425 | 70.109 | +5.21% | +0.18% | 0.94x | 8.8 | 2026-12-24T10:31:12.485213+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SOL/USD | 60.47 | 63.248 | 69.673 | +2.21% | -0.15% | 0.43x | 1.7 | 2026-12-24T10:31:12.485213+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | CC/USD | 0.08249 | 60.719 | 65.269 | +4.42% | +0.17% | 0.46x | 2.4 | 2026-12-24T10:31:12.485213+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | XRP/USD | 0.7883 | 59.588 | 67.621 | +1.81% | -0.08% | 0.24x | 0.1 | 2026-12-24T10:31:12.485213+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 90.952 | 752.88 | -0.53% | 0.70x |
| 2 | PUMP/USD | 85.444 | 0.003026 | -0.98% | 1.74x |
| 3 | VVV/USD | 83.732 | 33.921 | -0.69% | 1.16x |
| 4 | ENA/USD | 79.253 | 0.1323 | +0.23% | 0.95x |
| 5 | ETH/USD | 75.534 | 1569.34 | -0.14% | 0.81x |
| 6 | XBT/USD | 74.142 | 48290.7 | -0.01% | 1.25x |
| 7 | HYPE/USD | 70.314 | 69.76 | +0.26% | 1.89x |
| 8 | ARB/USD | 70.109 | 0.113 | +0.18% | 0.94x |
| 9 | NEAR/USD | 69.912 | 2.2708 | -0.11% | 2.52x |
| 10 | SOL/USD | 69.673 | 60.47 | -0.15% | 0.43x |
| 11 | XRP/USD | 67.621 | 0.7883 | -0.08% | 0.24x |
| 12 | CC/USD | 65.269 | 0.08249 | +0.17% | 0.46x |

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

- Persisted scans: 5262; predictions: 50886; observations: 3177799.
- Matured sampled outcomes across 1/6/24/48h: 150384; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1095 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51565073181 · **Generation:** 5262 · **Legacy run:** 51565073181
**Main quote time:** 2026-12-24T10:31:21.109796+00:00 · **Legacy report time:** 2026-12-24T10:32:18.317965+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003026 | 87.89 | -0.98% | 1.74x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 752.88 | 85.30 | -0.53% | 0.70x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 3 | NEAR/USD | 2.2708 | 84.38 | -0.11% | 2.52x | STRONG 72/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 33.921 | 81.82 | -0.69% | 1.16x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 5 | HYPE/USD ⭐ | 69.76 | 80.48 | +0.26% | 1.89x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | ENA/USD | 0.1323 | 79.89 | +0.23% | 0.95x | STRONG 70/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD | 48290.7 | 76.65 | -0.01% | 1.25x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1569.34 | 72.91 | -0.14% | 0.81x | WEAK 41/100 | HIGH 68/100 | Watch |
| 9 | ARB/USD | 0.113 | 70.42 | +0.18% | 0.94x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD | 60.47 | 63.25 | -0.15% | 0.43x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | CC/USD | 0.08249 | 60.72 | +0.17% | 0.46x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 12 | XRP/USD | 0.7883 | 59.59 | -0.08% | 0.24x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.5317 | 89.22 | +0.26% | 3.75x | 3869 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 69.66 | 80.41 | +0.26% | 1.89x | 11939 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
