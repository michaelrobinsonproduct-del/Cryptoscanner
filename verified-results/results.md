# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T05:26:33.294675+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46582728622
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 46afbf1030cef25e29f77c774c0a0f920e27ac8d (atomic ledger/results publication)
**Ledger generation:** 2544 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.353 | 89.159 | 96.582 | +8.11% | -0.23% | 0.37x | 6.8 | 2026-12-01T05:26:25.527793+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2656 | 76.118 | 82.355 | +4.08% | -0.59% | 0.67x | 2.5 | 2026-12-01T05:26:25.527793+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.787e-06 | 74.021 | 78.409 | +5.19% | -0.29% | 0.71x | 5.3 | 2026-12-01T05:26:25.527793+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | HYPE/USD | 69.29 | 70.697 | 67.873 | +1.94% | +0.23% | 1.17x | 1.4 | 2026-12-01T05:26:25.527793+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.09166 | 70.479 | 68.597 | +9.80% | +1.28% | 0.55x | 27.3 | 2026-12-01T05:26:25.527793+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | SOL/USD | 73.39 | 70.072 | 63.010 | +1.24% | -0.01% | 1.71x | 1.4 | 2026-12-01T05:26:25.527793+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1697.48 | 69.493 | 68.571 | +2.04% | +0.01% | 1.09x | 1.5 | 2026-12-01T05:26:25.527793+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XLM/USD | 0.12517 | 66.254 | 60.793 | +0.85% | -0.07% | 1.58x | 0.1 | 2026-12-01T05:26:25.527793+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6782 | 65.538 | 62.939 | +1.34% | -0.21% | 1.36x | 2.9 | 2026-12-01T05:26:25.527793+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ADA/USD | 0.150844 | 64.939 | 65.601 | +2.49% | +0.14% | 0.86x | 4.6 | 2026-12-01T05:26:25.527793+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.002928 | 64.399 | 77.660 | +4.46% | -1.08% | 0.21x | 6.8 | 2026-12-01T05:26:25.527793+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | XBT/USD | 60497.5 | 62.567 | 66.273 | +1.61% | +0.05% | 0.60x | 0.0 | 2026-12-01T05:26:25.527793+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.582 | 26.353 | -0.23% | 0.37x |
| 2 | NEAR/USD | 82.355 | 3.2656 | -0.59% | 0.67x |
| 3 | PEPE/USD | 78.409 | 3.787e-06 | -0.29% | 0.71x |
| 4 | PUMP/USD | 77.660 | 0.002928 | -1.08% | 0.21x |
| 5 | USELESS/USD | 68.597 | 0.09166 | +1.28% | 0.55x |
| 6 | ETH/USD | 68.571 | 1697.48 | +0.01% | 1.09x |
| 7 | HYPE/USD | 67.873 | 69.29 | +0.23% | 1.17x |
| 8 | XBT/USD | 66.273 | 60497.5 | +0.05% | 0.60x |
| 9 | ADA/USD | 65.601 | 0.150844 | +0.14% | 0.86x |
| 10 | SOL/USD | 63.010 | 73.39 | -0.01% | 1.71x |
| 11 | SUI/USD | 62.939 | 0.6782 | -0.21% | 1.36x |
| 12 | XLM/USD | 60.793 | 0.12517 | -0.07% | 1.58x |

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

- Persisted scans: 2544; predictions: 22724; observations: 1541785.
- Matured sampled outcomes across 1/6/24/48h: 59852; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46582728622 · **Generation:** 2544 · **Legacy run:** 46582728622
**Main quote time:** 2026-12-01T05:26:33.294675+00:00 · **Legacy report time:** 2026-12-01T05:27:16.166769+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 26.353 | 89.16 | -0.23% | 0.37x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 2 | NEAR/USD | 3.2656 | 76.12 | -0.59% | 0.67x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 3 | PEPE/USD | 3.787e-06 | 74.02 | -0.29% | 0.71x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 4 | HYPE/USD ⭐ | 69.29 | 70.70 | +0.23% | 1.17x | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | USELESS/USD | 0.09166 | 70.48 | +1.28% | 0.55x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 6 | SOL/USD | 73.39 | 70.07 | -0.01% | 1.71x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1697.48 | 69.49 | +0.01% | 1.09x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | XLM/USD | 0.12517 | 66.25 | -0.07% | 1.58x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 9 | SUI/USD | 0.6782 | 65.54 | -0.21% | 1.36x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 10 | ADA/USD | 0.150844 | 64.94 | +0.14% | 0.86x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 11 | PUMP/USD | 0.002928 | 64.40 | -1.08% | 0.21x | WEAK 37/100 | VERY_HIGH 80/100 | Watch |
| 12 | XBT/USD | 60497.5 | 62.57 | +0.05% | 0.60x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD | 0.05175 | 74.43 | +0.08% | 1.49x | 6801 | STRONG 72/100 | HIGH 60/100 | Watch |
| 2 | HYPE/USD ⭐ | 69.29 | 73.78 | +0.23% | 1.17x | 20438 | STRONG 82/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
