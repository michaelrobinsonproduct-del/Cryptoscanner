# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T22:12:53.727055+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46756728111
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** a9c4ff136a0a79d0ebc2ecf1bb15843a175780c0 (atomic ledger/results publication)
**Ledger generation:** 2644 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XTEN/USD | 0.143 | 74.546 | 78.962 | +7.60% | +0.56% | 0.28x | 21.0 | 2026-12-01T22:12:45.668026+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | SUI/USD | 0.6752 | 74.427 | 60.536 | +0.90% | -0.22% | 9.04x | 1.5 | 2026-12-01T22:12:45.668026+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1066 | 73.724 | 65.529 | +2.70% | +0.00% | 1.82x | 9.4 | 2026-12-01T22:12:45.668026+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CAP/USD | 0.096109 | 69.724 | 76.456 | +6.92% | -0.56% | 0.61x | 2.9 | 2026-12-01T22:12:45.668026+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | BILL/USD | 0.004515 | 68.677 | 66.049 | +9.48% | -2.27% | 2.40x | 19.9 | 2026-12-01T22:12:45.668026+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 6 | NEAR/USD | 3.2155 | 65.700 | 71.626 | +2.49% | -0.42% | 0.62x | 1.6 | 2026-12-01T22:12:45.668026+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | PYTH/USD | 0.04994 | 65.697 | 70.203 | +7.54% | +0.24% | 0.43x | 12.0 | 2026-12-01T22:12:45.668026+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | XBT/USD | 60228.8 | 56.310 | 63.114 | +1.16% | -0.13% | 0.39x | 0.0 | 2026-12-01T22:12:45.668026+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XRP/USD | 0.9542 | 55.764 | 64.096 | +1.31% | -0.26% | 0.29x | 0.1 | 2026-12-01T22:12:45.668026+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1675.94 | 54.944 | 60.213 | +0.75% | -0.10% | 0.52x | 0.1 | 2026-12-01T22:12:45.668026+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SOL/USD | 73.02 | 53.306 | 59.433 | +0.73% | -0.21% | 0.49x | 1.4 | 2026-12-01T22:12:45.668026+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XLM/USD | 0.124943 | 52.117 | 56.038 | +0.67% | -0.09% | 0.65x | 0.1 | 2026-12-01T22:12:45.668026+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XTEN/USD | 78.962 | 0.143 | +0.56% | 0.28x |
| 2 | CAP/USD | 76.456 | 0.096109 | -0.56% | 0.61x |
| 3 | NEAR/USD | 71.626 | 3.2155 | -0.42% | 0.62x |
| 4 | PYTH/USD | 70.203 | 0.04994 | +0.24% | 0.43x |
| 5 | BILL/USD | 66.049 | 0.004515 | -2.27% | 2.40x |
| 6 | ENA/USD | 65.529 | 0.1066 | +0.00% | 1.82x |
| 7 | XRP/USD | 64.096 | 0.9542 | -0.26% | 0.29x |
| 8 | XBT/USD | 63.114 | 60228.8 | -0.13% | 0.39x |
| 9 | SUI/USD | 60.536 | 0.6752 | -0.22% | 9.04x |
| 10 | ETH/USD | 60.213 | 1675.94 | -0.10% | 0.52x |
| 11 | SOL/USD | 59.433 | 73.02 | -0.21% | 0.49x |
| 12 | XLM/USD | 56.038 | 0.124943 | -0.09% | 0.65x |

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

- Persisted scans: 2644; predictions: 23924; observations: 1602820.
- Matured sampled outcomes across 1/6/24/48h: 64161; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 255 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46756728111 · **Generation:** 2644 · **Legacy run:** 46756728111
**Main quote time:** 2026-12-01T22:12:53.727055+00:00 · **Legacy report time:** 2026-12-01T22:13:55.722377+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD | 0.143 | 74.55 | +0.56% | 0.28x | MODERATE 57/100 | VERY_HIGH 82/100 | Watch |
| 2 | SUI/USD | 0.6752 | 74.43 | -0.22% | 9.04x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | ENA/USD | 0.1066 | 73.72 | +0.00% | 1.82x | STRONG 72/100 | HIGH 55/100 | Watch |
| 4 | CAP/USD | 0.096109 | 69.72 | -0.56% | 0.61x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 5 | BILL/USD | 0.004515 | 68.68 | -2.27% | 2.40x | MODERATE 59/100 | VERY_HIGH 83/100 | Do nothing |
| 6 | NEAR/USD | 3.2155 | 65.70 | -0.42% | 0.62x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 7 | PYTH/USD | 0.04994 | 65.70 | +0.24% | 0.43x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 8 | XBT/USD | 60228.8 | 56.31 | -0.13% | 0.39x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XRP/USD | 0.9542 | 55.76 | -0.26% | 0.29x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ETH/USD | 1675.94 | 54.94 | -0.10% | 0.52x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SOL/USD | 73.02 | 53.31 | -0.21% | 0.49x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XLM/USD | 0.124943 | 52.12 | -0.09% | 0.65x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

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
