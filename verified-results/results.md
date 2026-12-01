# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T19:12:50.833020+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46723087065
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** cfd4ed0a06303e9bfe2b0bd42b374832f5bca697 (atomic ledger/results publication)
**Ledger generation:** 2626 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1099 | 105.191 | 88.364 | +5.88% | +0.37% | 5.28x | 9.1 | 2026-12-01T19:12:42.312613+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.002982 | 92.609 | 96.353 | +6.39% | +0.20% | 0.52x | 6.7 | 2026-12-01T19:12:42.312613+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | QNT/USD | 147.22 | 91.606 | 72.292 | +5.19% | +0.86% | 11.65x | 6.1 | 2026-12-01T19:12:42.312613+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 3.3063 | 87.748 | 89.936 | +5.38% | +0.12% | 0.72x | 5.4 | 2026-12-01T19:12:42.312613+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ZEC/USD | 879.46 | 85.295 | 82.415 | +4.32% | +0.44% | 1.07x | 5.7 | 2026-12-01T19:12:42.312613+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6849 | 84.669 | 69.961 | +2.35% | -0.06% | 3.19x | 2.9 | 2026-12-01T19:12:42.312613+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XBT/USD | 60774.4 | 78.584 | 69.528 | +2.08% | -0.12% | 1.97x | 0.0 | 2026-12-01T19:12:42.312613+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 8 | WLFI/USD | 0.01444 | 76.799 | 74.782 | +10.40% | +1.11% | 0.64x | 13.9 | 2026-12-01T19:12:42.312613+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | VVV/USD | 25.297 | 72.160 | 75.412 | +3.78% | +0.26% | 0.54x | 8.3 | 2026-12-01T19:12:42.312613+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.95894 | 71.307 | 67.098 | +1.81% | +0.08% | 1.38x | 1.1 | 2026-12-01T19:12:42.312613+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ADA/USD | 0.151196 | 67.497 | 68.711 | +2.73% | -0.09% | 0.93x | 3.0 | 2026-12-01T19:12:42.312613+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 12 | HYPE/USD | 69.3 | 66.115 | 67.975 | +1.96% | -0.01% | 0.82x | 1.4 | 2026-12-01T19:12:42.312613+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 96.353 | 0.002982 | +0.20% | 0.52x |
| 2 | NEAR/USD | 89.936 | 3.3063 | +0.12% | 0.72x |
| 3 | ENA/USD | 88.364 | 0.1099 | +0.37% | 5.28x |
| 4 | ZEC/USD | 82.415 | 879.46 | +0.44% | 1.07x |
| 5 | VVV/USD | 75.412 | 25.297 | +0.26% | 0.54x |
| 6 | WLFI/USD | 74.782 | 0.01444 | +1.11% | 0.64x |
| 7 | QNT/USD | 72.292 | 147.22 | +0.86% | 11.65x |
| 8 | SUI/USD | 69.961 | 0.6849 | -0.06% | 3.19x |
| 9 | XBT/USD | 69.528 | 60774.4 | -0.12% | 1.97x |
| 10 | ADA/USD | 68.711 | 0.151196 | -0.09% | 0.93x |
| 11 | HYPE/USD | 67.975 | 69.3 | -0.01% | 0.82x |
| 12 | XRP/USD | 67.098 | 0.95894 | +0.08% | 1.38x |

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

- Persisted scans: 2626; predictions: 23708; observations: 1591822.
- Matured sampled outcomes across 1/6/24/48h: 63344; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 224 (sampled only; not a success-rate estimate).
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

**Writer:** 46723087065 · **Generation:** 2626 · **Legacy run:** 46723087065
**Main quote time:** 2026-12-01T19:12:50.833020+00:00 · **Legacy report time:** 2026-12-01T19:13:56.490701+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1099 | 105.19 | +0.37% | 5.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD | 0.002982 | 92.61 | +0.20% | 0.52x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 3 | QNT/USD ⭐ | 147.22 | 91.61 | +0.86% | 11.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD | 3.3063 | 87.75 | +0.12% | 0.72x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 5 | ZEC/USD ⭐ | 879.46 | 85.30 | +0.44% | 1.07x | STRONG 88/100 | HIGH 62/100 | Watch |
| 6 | SUI/USD | 0.6849 | 84.67 | -0.06% | 3.19x | STRONG 72/100 | HIGH 61/100 | Watch |
| 7 | XBT/USD | 60774.4 | 78.58 | -0.12% | 1.97x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 8 | WLFI/USD | 0.01444 | 76.80 | +1.11% | 0.64x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 9 | VVV/USD | 25.297 | 72.16 | +0.26% | 0.54x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.95894 | 71.31 | +0.08% | 1.38x | STRONG 71/100 | HIGH 55/100 | Watch |
| 11 | ADA/USD | 0.151196 | 67.50 | -0.09% | 0.93x | WEAK 39/100 | HIGH 68/100 | Watch |
| 12 | HYPE/USD | 69.3 | 66.11 | -0.01% | 0.82x | WEAK 38/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 876.92 | 100.00 | +0.44% | 1.07x | 31790 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1095 | 92.16 | +0.37% | 5.28x | 5305 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CAP/USD | 0.09325 | 89.30 | +0.42% | 2.17x | 7153 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | QNT/USD ⭐ | 146.81 | 88.70 | +0.86% | 11.65x | 5539 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | INJ/USD | 6.299 | 82.34 | +0.27% | 4.99x | 5623 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 6 | SKY/USD | 0.05201 | 76.92 | +0.08% | 1.73x | 6690 | STRONG 73/100 | HIGH 60/100 | Watch |
| 7 | UNI/USD | 4.964 | 75.00 | +0.14% | 1.20x | 5804 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ENA/USD, QNT/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
