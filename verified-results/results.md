# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T17:22:32.734484+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46701805072
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 9db87c42a956c5e40e8f58e216b61cc68a589bbd (atomic ledger/results publication)
**Ledger generation:** 2615 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2673 | 99.947 | 82.275 | +4.14% | +0.53% | 5.34x | 3.4 | 2026-12-01T17:22:26.035670+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.002906 | 88.822 | 75.552 | +3.67% | +0.24% | 2.21x | 10.3 | 2026-12-01T17:22:26.035670+00:00 | Not calibrated | STRONG 94/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 24.954 | 81.609 | 64.706 | +2.38% | +0.38% | 6.40x | 8.8 | 2026-12-01T17:22:26.035670+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ENA/USD | 0.1079 | 75.091 | 72.980 | +3.95% | -0.09% | 1.26x | 9.3 | 2026-12-01T17:22:26.035670+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SKY/USD | 0.05263 | 75.063 | 72.693 | +5.62% | -0.11% | 1.29x | 5.7 | 2026-12-01T17:22:26.035670+00:00 | Not calibrated | MODERATE 48/100 | HIGH 66/100 | Watch | WATCH |
| 6 | HYPE/USD | 68.43 | 74.298 | 59.007 | +0.68% | +0.06% | 5.23x | 1.5 | 2026-12-01T17:22:26.035670+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 7 | BILL/USD | 0.004411 | 73.391 | 65.542 | +6.96% | -1.43% | 5.04x | 20.5 | 2026-12-01T17:22:26.035670+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 89/100 | Do nothing | WATCH |
| 8 | XBT/USD | 60618.3 | 62.347 | 67.693 | +1.81% | -0.02% | 0.47x | 0.0 | 2026-12-01T17:22:26.035670+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SOL/USD | 73.09 | 61.956 | 60.110 | +0.83% | +0.08% | 1.14x | 1.4 | 2026-12-01T17:22:26.035670+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6793 | 61.368 | 64.092 | +1.51% | +0.25% | 0.60x | 2.9 | 2026-12-01T17:22:26.035670+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.9506 | 59.631 | 61.421 | +0.92% | +0.04% | 0.80x | 0.1 | 2026-12-01T17:22:26.035670+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ETH/USD | 1685.02 | 59.383 | 64.034 | +1.29% | +0.04% | 0.51x | 0.1 | 2026-12-01T17:22:26.035670+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 82.275 | 3.2673 | +0.53% | 5.34x |
| 2 | PUMP/USD | 75.552 | 0.002906 | +0.24% | 2.21x |
| 3 | ENA/USD | 72.980 | 0.1079 | -0.09% | 1.26x |
| 4 | SKY/USD | 72.693 | 0.05263 | -0.11% | 1.29x |
| 5 | XBT/USD | 67.693 | 60618.3 | -0.02% | 0.47x |
| 6 | BILL/USD | 65.542 | 0.004411 | -1.43% | 5.04x |
| 7 | VVV/USD | 64.706 | 24.954 | +0.38% | 6.40x |
| 8 | SUI/USD | 64.092 | 0.6793 | +0.25% | 0.60x |
| 9 | ETH/USD | 64.034 | 1685.02 | +0.04% | 0.51x |
| 10 | XRP/USD | 61.421 | 0.9506 | +0.04% | 0.80x |
| 11 | SOL/USD | 60.110 | 73.09 | +0.08% | 1.14x |
| 12 | HYPE/USD | 59.007 | 68.43 | +0.06% | 5.23x |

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

- Persisted scans: 2615; predictions: 23576; observations: 1585101.
- Matured sampled outcomes across 1/6/24/48h: 62831; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 206 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46701805072 · **Generation:** 2615 · **Legacy run:** 46701805072
**Main quote time:** 2026-12-01T17:22:32.734484+00:00 · **Legacy report time:** 2026-12-01T17:23:30.815339+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2673 | 99.95 | +0.53% | 5.34x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002906 | 88.82 | +0.24% | 2.21x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 24.954 | 81.61 | +0.38% | 6.40x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ENA/USD | 0.1079 | 75.09 | -0.09% | 1.26x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 5 | SKY/USD | 0.05263 | 75.06 | -0.11% | 1.29x | MODERATE 48/100 | HIGH 66/100 | Watch |
| 6 | HYPE/USD | 68.43 | 74.30 | +0.06% | 5.23x | STRONG 82/100 | HIGH 55/100 | Watch |
| 7 | BILL/USD | 0.004411 | 73.39 | -1.43% | 5.04x | MODERATE 57/100 | EXTREME 89/100 | Do nothing |
| 8 | XBT/USD | 60618.3 | 62.35 | -0.02% | 0.47x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | SOL/USD | 73.09 | 61.96 | +0.08% | 1.14x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 10 | SUI/USD | 0.6793 | 61.37 | +0.25% | 0.60x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.9506 | 59.63 | +0.04% | 0.80x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 12 | ETH/USD | 1685.02 | 59.38 | +0.04% | 0.51x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2709 | 99.22 | +0.53% | 5.34x | 18888 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002906 | 87.89 | +0.24% | 2.21x | 8411 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AKE/USD | 0.00098495 | 83.21 | +1.78% | 2.13x | 6903 | STRONG 87/100 | VERY_HIGH 72/100 | Watch |
| 4 | VVV/USD ⭐ | 24.954 | 76.94 | +0.38% | 6.40x | 9114 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | UNI/USD | 4.943 | 74.63 | +0.20% | 2.46x | 5653 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, PUMP/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
