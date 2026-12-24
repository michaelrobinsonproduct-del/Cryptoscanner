# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T10:54:54.605334+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51569154812
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b5c48db71549e5ee172887fac486ccebe9ef496d (atomic ledger/results publication)
**Ledger generation:** 5264 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.64 | 84.580 | 69.077 | +2.22% | +0.10% | 2.82x | 2.9 | 2026-12-24T10:54:46.991565+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 34.102 | 83.338 | 86.201 | +5.25% | +0.54% | 0.45x | 11.1 | 2026-12-24T10:54:46.991565+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ZEC/USD | 748.87 | 82.817 | 88.322 | +5.22% | +0.57% | 0.16x | 6.4 | 2026-12-24T10:54:46.991565+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | STRK/USD | 0.05782 | 80.075 | 72.058 | +5.05% | +0.33% | 1.64x | 5.2 | 2026-12-24T10:54:46.991565+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PUMP/USD | 0.003011 | 78.432 | 83.735 | +7.84% | -0.03% | 0.49x | 10.0 | 2026-12-24T10:54:46.991565+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XBT/USD | 48200 | 75.245 | 72.792 | +2.54% | +0.12% | 1.19x | 0.0 | 2026-12-24T10:54:46.991565+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1311 | 69.301 | 68.644 | +4.05% | -0.23% | 1.18x | 15.3 | 2026-12-24T10:54:46.991565+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | XDG/USD | 0.050136 | 68.620 | 60.591 | +0.80% | -0.20% | 1.90x | 0.0 | 2026-12-24T10:54:46.991565+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XRP/USD | 0.78635 | 67.645 | 65.858 | +1.56% | -0.10% | 1.23x | 0.1 | 2026-12-24T10:54:46.991565+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ETH/USD | 1565.8 | 67.098 | 73.206 | +2.71% | +0.11% | 0.34x | 1.5 | 2026-12-24T10:54:46.991565+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.259 | 66.713 | 67.714 | +2.07% | +0.08% | 0.86x | 3.5 | 2026-12-24T10:54:46.991565+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SOL/USD | 60.27 | 65.228 | 67.304 | +1.88% | +0.05% | 0.77x | 1.7 | 2026-12-24T10:54:46.991565+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 88.322 | 748.87 | +0.57% | 0.16x |
| 2 | VVV/USD | 86.201 | 34.102 | +0.54% | 0.45x |
| 3 | PUMP/USD | 83.735 | 0.003011 | -0.03% | 0.49x |
| 4 | ETH/USD | 73.206 | 1565.8 | +0.11% | 0.34x |
| 5 | XBT/USD | 72.792 | 48200 | +0.12% | 1.19x |
| 6 | STRK/USD | 72.058 | 0.05782 | +0.33% | 1.64x |
| 7 | HYPE/USD | 69.077 | 69.64 | +0.10% | 2.82x |
| 8 | ENA/USD | 68.644 | 0.1311 | -0.23% | 1.18x |
| 9 | NEAR/USD | 67.714 | 2.259 | +0.08% | 0.86x |
| 10 | SOL/USD | 67.304 | 60.27 | +0.05% | 0.77x |
| 11 | XRP/USD | 65.858 | 0.78635 | -0.10% | 1.23x |
| 12 | XDG/USD | 60.591 | 0.050136 | -0.20% | 1.90x |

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

- Persisted scans: 5264; predictions: 50910; observations: 3179005.
- Matured sampled outcomes across 1/6/24/48h: 150470; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1098 (sampled only; not a success-rate estimate).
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

**Writer:** 51569154812 · **Generation:** 5264 · **Legacy run:** 51569154812
**Main quote time:** 2026-12-24T10:54:54.605334+00:00 · **Legacy report time:** 2026-12-24T10:55:36.479182+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 69.64 | 84.58 | +0.10% | 2.82x | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD | 34.102 | 83.34 | +0.54% | 0.45x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 3 | ZEC/USD | 748.87 | 82.82 | +0.57% | 0.16x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 4 | STRK/USD | 0.05782 | 80.07 | +0.33% | 1.64x | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 5 | PUMP/USD | 0.003011 | 78.43 | -0.03% | 0.49x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 6 | XBT/USD | 48200 | 75.24 | +0.12% | 1.19x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 7 | ENA/USD | 0.1311 | 69.30 | -0.23% | 1.18x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 8 | XDG/USD | 0.050136 | 68.62 | -0.20% | 1.90x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 9 | XRP/USD | 0.78635 | 67.65 | -0.10% | 1.23x | WEAK 44/100 | HIGH 68/100 | Watch |
| 10 | ETH/USD | 1565.8 | 67.10 | +0.11% | 0.34x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 11 | NEAR/USD | 2.259 | 66.71 | +0.08% | 0.86x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 12 | SOL/USD | 60.27 | 65.23 | +0.05% | 0.77x | MODERATE 53/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03746 | 83.32 | +0.40% | 2.85x | 17981 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
