# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T22:53:00.445331+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46763754445
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** a3ada7a269e87615ed2dca277f59633e88222732 (atomic ledger/results publication)
**Ledger generation:** 2648 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8264 | 101.321 | 96.818 | +10.82% | -1.82% | 2.36x | 6.0 | 2026-12-01T22:52:53.972918+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | NEAR/USD | 3.1903 | 75.800 | 64.901 | +1.68% | -0.82% | 3.00x | 3.8 | 2026-12-01T22:52:53.972918+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | WLFI/USD | 0.01418 | 72.693 | 78.664 | +8.41% | -1.77% | 1.29x | 7.1 | 2026-12-01T22:52:53.972918+00:00 | Not calibrated | MODERATE 46/100 | HIGH 65/100 | Do nothing | WATCH |
| 4 | XTEN/USD | 0.1441 | 69.815 | 72.095 | +8.43% | +0.98% | 0.28x | 34.6 | 2026-12-01T22:52:53.972918+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | XRP/USD | 0.94445 | 68.186 | 56.850 | +0.27% | -0.73% | 5.80x | 0.1 | 2026-12-01T22:52:53.972918+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CAP/USD | 0.094498 | 62.284 | 65.780 | +5.13% | -0.77% | 1.03x | 6.1 | 2026-12-01T22:52:53.972918+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | QNT/USD | 143.16 | 61.478 | 51.392 | +2.29% | -0.98% | 65.13x | 4.9 | 2026-12-01T22:52:53.972918+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ADA/USD | 0.147585 | 60.923 | 50.203 | +0.28% | -0.86% | 3.57x | 2.4 | 2026-12-01T22:52:53.972918+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | BNB/USD | 564.53 | 54.074 | 49.491 | +1.95% | -0.84% | 1.88x | 1.8 | 2026-12-01T22:52:53.972918+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 10 | AAVE/USD | 96.11 | 49.834 | 40.992 | +0.47% | -1.23% | 6.20x | 4.2 | 2026-12-01T22:52:53.972918+00:00 | Not calibrated | MODERATE 55/100 | HIGH 65/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.6647 | 48.534 | 37.705 | +0.73% | -0.83% | 9.00x | 3.0 | 2026-12-01T22:52:53.972918+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 12 | OP/USD | 0.07172 | 34.883 | 38.867 | +0.97% | -1.39% | 1.30x | 1.4 | 2026-12-01T22:52:53.972918+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 70/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 96.818 | 0.8264 | -1.82% | 2.36x |
| 2 | WLFI/USD | 78.664 | 0.01418 | -1.77% | 1.29x |
| 3 | XTEN/USD | 72.095 | 0.1441 | +0.98% | 0.28x |
| 4 | CAP/USD | 65.780 | 0.094498 | -0.77% | 1.03x |
| 5 | NEAR/USD | 64.901 | 3.1903 | -0.82% | 3.00x |
| 6 | XRP/USD | 56.850 | 0.94445 | -0.73% | 5.80x |
| 7 | QNT/USD | 51.392 | 143.16 | -0.98% | 65.13x |
| 8 | ADA/USD | 50.203 | 0.147585 | -0.86% | 3.57x |
| 9 | BNB/USD | 49.491 | 564.53 | -0.84% | 1.88x |
| 10 | AAVE/USD | 40.992 | 96.11 | -1.23% | 6.20x |
| 11 | OP/USD | 38.867 | 0.07172 | -1.39% | 1.30x |
| 12 | DOT/USD | 37.705 | 0.6647 | -0.83% | 9.00x |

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

- Persisted scans: 2648; predictions: 23972; observations: 1605264.
- Matured sampled outcomes across 1/6/24/48h: 64357; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 255 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46763754445 · **Generation:** 2648 · **Legacy run:** 46763754445
**Main quote time:** 2026-12-01T22:53:00.445331+00:00 · **Legacy report time:** 2026-12-01T22:54:10.933962+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD | 0.8264 | 101.32 | -1.82% | 2.36x | STRONG 80/100 | HIGH 65/100 | Do nothing |
| 2 | NEAR/USD | 3.1903 | 75.80 | -0.82% | 3.00x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | WLFI/USD | 0.01418 | 72.69 | -1.77% | 1.29x | MODERATE 46/100 | HIGH 65/100 | Do nothing |
| 4 | XTEN/USD | 0.1441 | 69.81 | +0.98% | 0.28x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 5 | XRP/USD | 0.94445 | 68.19 | -0.73% | 5.80x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | CAP/USD | 0.094498 | 62.28 | -0.77% | 1.03x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 7 | QNT/USD | 143.16 | 61.48 | -0.98% | 65.13x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | ADA/USD | 0.147585 | 60.92 | -0.86% | 3.57x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | BNB/USD | 564.53 | 54.07 | -0.84% | 1.88x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 10 | AAVE/USD | 96.11 | 49.83 | -1.23% | 6.20x | MODERATE 55/100 | HIGH 65/100 | Do nothing |
| 11 | DOT/USD | 0.6647 | 48.53 | -0.83% | 9.00x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 12 | OP/USD | 0.07172 | 34.88 | -1.39% | 1.30x | WEAK 27/100 | VERY_HIGH 70/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
