# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T20:02:54.683630+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46732588229
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** e9077ead2dd7ff21322041d7021bbada9dc5aada (atomic ledger/results publication)
**Ledger generation:** 2631 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLFI/USD | 0.01438 | 79.938 | 78.653 | +9.94% | -1.77% | 2.01x | 7.0 | 2026-12-01T20:02:48.289373+00:00 | Not calibrated | STRONG 70/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | NEAR/USD | 3.2685 | 78.931 | 82.391 | +4.18% | -0.27% | 0.79x | 3.7 | 2026-12-01T20:02:48.289373+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002957 | 78.073 | 87.019 | +5.49% | -0.34% | 0.27x | 10.1 | 2026-12-01T20:02:48.289373+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | XBT/USD | 60512.3 | 77.042 | 66.447 | +1.64% | -0.16% | 2.14x | 0.0 | 2026-12-01T20:02:48.289373+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1686.94 | 69.896 | 64.842 | +1.41% | -0.11% | 1.56x | 0.1 | 2026-12-01T20:02:48.289373+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1081 | 68.957 | 76.121 | +4.14% | -0.28% | 0.42x | 9.3 | 2026-12-01T20:02:48.289373+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ZEC/USD | 866.64 | 68.773 | 72.882 | +2.80% | -0.38% | 0.78x | 3.5 | 2026-12-01T20:02:48.289373+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SOL/USD | 73.57 | 64.596 | 64.749 | +1.49% | -0.03% | 1.00x | 1.4 | 2026-12-01T20:02:48.289373+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 9 | SYRUP/USD | 0.07815 | 63.746 | 70.859 | +11.58% | +0.31% | 0.13x | 12.8 | 2026-12-01T20:02:48.289373+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | PYTH/USD | 0.04956 | 62.545 | 67.073 | +6.72% | +0.06% | 0.52x | 18.1 | 2026-12-01T20:02:48.289373+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | VVV/USD | 25.045 | 61.219 | 67.509 | +2.75% | -0.37% | 0.56x | 8.0 | 2026-12-01T20:02:48.289373+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6789 | 59.700 | 64.410 | +1.45% | -0.21% | 0.63x | 1.5 | 2026-12-01T20:02:48.289373+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 87.019 | 0.002957 | -0.34% | 0.27x |
| 2 | NEAR/USD | 82.391 | 3.2685 | -0.27% | 0.79x |
| 3 | WLFI/USD | 78.653 | 0.01438 | -1.77% | 2.01x |
| 4 | ENA/USD | 76.121 | 0.1081 | -0.28% | 0.42x |
| 5 | ZEC/USD | 72.882 | 866.64 | -0.38% | 0.78x |
| 6 | SYRUP/USD | 70.859 | 0.07815 | +0.31% | 0.13x |
| 7 | VVV/USD | 67.509 | 25.045 | -0.37% | 0.56x |
| 8 | PYTH/USD | 67.073 | 0.04956 | +0.06% | 0.52x |
| 9 | XBT/USD | 66.447 | 60512.3 | -0.16% | 2.14x |
| 10 | ETH/USD | 64.842 | 1686.94 | -0.11% | 1.56x |
| 11 | SOL/USD | 64.749 | 73.57 | -0.03% | 1.00x |
| 12 | SUI/USD | 64.410 | 0.6789 | -0.21% | 0.63x |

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

- Persisted scans: 2631; predictions: 23768; observations: 1594877.
- Matured sampled outcomes across 1/6/24/48h: 63583; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 233 (sampled only; not a success-rate estimate).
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

**Writer:** 46732588229 · **Generation:** 2631 · **Legacy run:** 46732588229
**Main quote time:** 2026-12-01T20:02:54.683630+00:00 · **Legacy report time:** 2026-12-01T20:04:05.507621+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD | 0.01438 | 79.94 | -1.77% | 2.01x | STRONG 70/100 | HIGH 65/100 | Do nothing |
| 2 | NEAR/USD | 3.2685 | 78.93 | -0.27% | 0.79x | WEAK 44/100 | HIGH 68/100 | Watch |
| 3 | PUMP/USD | 0.002957 | 78.07 | -0.34% | 0.27x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 4 | XBT/USD | 60512.3 | 77.04 | -0.16% | 2.14x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1686.94 | 69.90 | -0.11% | 1.56x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 6 | ENA/USD | 0.1081 | 68.96 | -0.28% | 0.42x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 7 | ZEC/USD | 866.64 | 68.77 | -0.38% | 0.78x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | SOL/USD | 73.57 | 64.60 | -0.03% | 1.00x | WEAK 37/100 | HIGH 68/100 | Watch |
| 9 | SYRUP/USD | 0.07815 | 63.75 | +0.31% | 0.13x | MODERATE 57/100 | VERY_HIGH 81/100 | Watch |
| 10 | PYTH/USD | 0.04956 | 62.55 | +0.06% | 0.52x | MODERATE 46/100 | EXTREME 88/100 | Do nothing |
| 11 | VVV/USD | 25.045 | 61.22 | -0.37% | 0.56x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | SUI/USD | 0.6789 | 59.70 | -0.21% | 0.63x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.094518 | 81.38 | +0.42% | 2.00x | 7369 | STRONG 96/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
