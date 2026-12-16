# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T14:35:51.837297+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49820200392
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e6d94360f46c667f448789b56c40ff82dd8a1d2b (atomic ledger/results publication)
**Ledger generation:** 4391 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.02425 | 82.990 | 70.025 | +6.94% | +1.48% | 1.56x | 11.6 | 2026-12-16T14:35:45.200820+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.565e-06 | 80.310 | 64.468 | +3.12% | +0.17% | 4.28x | 2.8 | 2026-12-16T14:35:45.200820+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1001 | 79.212 | 61.206 | +3.84% | +0.60% | 2.83x | 20.0 | 2026-12-16T14:35:45.200820+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | BASED/USD | 0.05227 | 75.101 | 67.868 | +5.75% | +0.90% | 1.27x | 17.2 | 2026-12-16T14:35:45.200820+00:00 | Not calibrated | MODERATE 68/100 | HIGH 66/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.8044 | 73.903 | 73.095 | +6.12% | +0.04% | 1.06x | 9.9 | 2026-12-16T14:35:45.200820+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 6 | VVV/USD | 23.925 | 72.592 | 74.651 | +3.94% | +0.31% | 0.64x | 10.9 | 2026-12-16T14:35:45.200820+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | TAO/USD | 148.7159 | 70.819 | 70.271 | +2.98% | -0.08% | 1.10x | 11.2 | 2026-12-16T14:35:45.200820+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | XMR/USD | 353.87 | 66.437 | 62.017 | +1.31% | +0.79% | 1.04x | 4.2 | 2026-12-16T14:35:45.200820+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 9 | TRX/USD | 0.280126 | 42.007 | 42.887 | +0.50% | -0.17% | 1.00x | 0.9 | 2026-12-16T14:35:45.200820+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | POL/USD | 0.05732 | 40.642 | 37.618 | +1.16% | -0.50% | 1.55x | 7.0 | 2026-12-16T14:35:45.200820+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 11 | CC/USD | 0.07396 | 38.257 | 45.725 | +1.48% | -0.23% | 0.37x | 6.8 | 2026-12-16T14:35:45.200820+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 74.651 | 23.925 | +0.31% | 0.64x |
| 2 | TRUMP/USD | 73.095 | 0.8044 | +0.04% | 1.06x |
| 3 | TAO/USD | 70.271 | 148.7159 | -0.08% | 1.10x |
| 4 | SENT/USD | 70.025 | 0.02425 | +1.48% | 1.56x |
| 5 | BASED/USD | 67.868 | 0.05227 | +0.90% | 1.27x |
| 6 | PEPE/USD | 64.468 | 3.565e-06 | +0.17% | 4.28x |
| 7 | XMR/USD | 62.017 | 353.87 | +0.79% | 1.04x |
| 8 | ENA/USD | 61.206 | 0.1001 | +0.60% | 2.83x |
| 9 | CC/USD | 45.725 | 0.07396 | -0.23% | 0.37x |
| 10 | TRX/USD | 42.887 | 0.280126 | -0.17% | 1.00x |
| 11 | POL/USD | 37.618 | 0.05732 | -0.50% | 1.55x |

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

- Persisted scans: 4391; predictions: 42585; observations: 2654644.
- Matured sampled outcomes across 1/6/24/48h: 125177; gap abstentions: 39920. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49820200392 · **Generation:** 4391 · **Legacy run:** 49820200392
**Main quote time:** 2026-12-16T14:35:51.837297+00:00 · **Legacy report time:** 2026-12-16T14:36:23.415436+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.02425 | 82.99 | +1.48% | 1.56x | STRONG 91/100 | VERY_HIGH 73/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.565e-06 | 80.31 | +0.17% | 4.28x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1001 | 79.21 | +0.60% | 2.83x | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 4 | BASED/USD ⭐ | 0.05227 | 75.10 | +0.90% | 1.27x | STRONG 78/100 | HIGH 66/100 | Watch |
| 5 | TRUMP/USD | 0.8044 | 73.90 | +0.04% | 1.06x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 6 | VVV/USD | 23.925 | 72.59 | +0.31% | 0.64x | MODERATE 61/100 | VERY_HIGH 76/100 | Watch |
| 7 | TAO/USD | 148.7159 | 70.82 | -0.08% | 1.10x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 8 | XMR/USD ⭐ | 353.87 | 66.44 | +0.79% | 1.04x | STRONG 78/100 | HIGH 62/100 | Watch |
| 9 | TRX/USD | 0.280126 | 42.01 | -0.17% | 1.00x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 10 | POL/USD | 0.05732 | 40.64 | -0.50% | 1.55x | WEAK 40/100 | HIGH 66/100 | Watch |
| 11 | CC/USD | 0.07396 | 38.26 | -0.23% | 0.37x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.565e-06 | 85.77 | +0.17% | 4.28x | 4363 | STRONG 98/100 | HIGH 55/100 | Watch |
| 2 | ENA/USD ⭐ | 0.0999 | 83.27 | +0.60% | 2.83x | 4581 | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 3 | BASED/USD ⭐ | 0.05232 | 77.55 | +0.90% | 1.27x | 5031 | STRONG 79/100 | HIGH 66/100 | Watch |
| 4 | SENT/USD ⭐ | 0.024236 | 70.27 | +1.48% | 1.56x | 1815 | STRONG 85/100 | VERY_HIGH 73/100 | Watch |
| 5 | XMR/USD ⭐ | 353.68 | 63.92 | +0.79% | 1.04x | 10155 | STRONG 77/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SENT/USD, PEPE/USD, ENA/USD, BASED/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
