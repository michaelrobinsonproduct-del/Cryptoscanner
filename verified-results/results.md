# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T19:42:59.541375+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46728806639
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 1e80ed7961b20ec4960c90dc0ed1f22d72851b93 (atomic ledger/results publication)
**Ledger generation:** 2629 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002978 | 88.654 | 94.123 | +6.24% | +0.07% | 0.42x | 6.7 | 2026-12-01T19:42:50.674656+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ETH/USD | 1691 | 81.918 | 66.551 | +1.65% | +0.07% | 4.07x | 0.1 | 2026-12-01T19:42:50.674656+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.2872 | 79.094 | 85.965 | +4.77% | -0.13% | 0.38x | 4.9 | 2026-12-01T19:42:50.674656+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | SYRUP/USD | 0.07757 | 76.783 | 67.582 | +10.75% | -1.16% | 2.69x | 19.3 | 2026-12-01T19:42:50.674656+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PYTH/USD | 0.04967 | 73.137 | 71.097 | +6.96% | +0.61% | 0.90x | 10.1 | 2026-12-01T19:42:50.674656+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1092 | 71.757 | 79.231 | +5.20% | -0.27% | 0.39x | 18.3 | 2026-12-01T19:42:50.674656+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | VVV/USD | 25.285 | 71.609 | 74.862 | +3.73% | +0.40% | 0.48x | 8.7 | 2026-12-01T19:42:50.674656+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ZEC/USD | 873.23 | 69.924 | 77.391 | +3.58% | +0.15% | 0.18x | 5.4 | 2026-12-01T19:42:50.674656+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XBT/USD | 60715 | 64.507 | 68.830 | +1.98% | +0.00% | 0.57x | 0.0 | 2026-12-01T19:42:50.674656+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | HYPE/USD | 69.18 | 63.609 | 66.015 | +1.78% | -0.22% | 0.87x | 2.9 | 2026-12-01T19:42:50.674656+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SOL/USD | 73.77 | 60.612 | 66.683 | +1.77% | +0.05% | 0.37x | 1.4 | 2026-12-01T19:42:50.674656+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.9587 | 58.564 | 67.337 | +1.78% | -0.00% | 0.12x | 0.3 | 2026-12-01T19:42:50.674656+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 94.123 | 0.002978 | +0.07% | 0.42x |
| 2 | NEAR/USD | 85.965 | 3.2872 | -0.13% | 0.38x |
| 3 | ENA/USD | 79.231 | 0.1092 | -0.27% | 0.39x |
| 4 | ZEC/USD | 77.391 | 873.23 | +0.15% | 0.18x |
| 5 | VVV/USD | 74.862 | 25.285 | +0.40% | 0.48x |
| 6 | PYTH/USD | 71.097 | 0.04967 | +0.61% | 0.90x |
| 7 | XBT/USD | 68.830 | 60715 | +0.00% | 0.57x |
| 8 | SYRUP/USD | 67.582 | 0.07757 | -1.16% | 2.69x |
| 9 | XRP/USD | 67.337 | 0.9587 | -0.00% | 0.12x |
| 10 | SOL/USD | 66.683 | 73.77 | +0.05% | 0.37x |
| 11 | ETH/USD | 66.551 | 1691 | +0.07% | 4.07x |
| 12 | HYPE/USD | 66.015 | 69.18 | -0.22% | 0.87x |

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

- Persisted scans: 2629; predictions: 23744; observations: 1593655.
- Matured sampled outcomes across 1/6/24/48h: 63499; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 230 (sampled only; not a success-rate estimate).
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

**Writer:** 46728806639 · **Generation:** 2629 · **Legacy run:** 46728806639
**Main quote time:** 2026-12-01T19:42:59.541375+00:00 · **Legacy report time:** 2026-12-01T19:44:12.055520+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.002978 | 88.65 | +0.07% | 0.42x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 2 | ETH/USD ⭐ | 1691 | 81.92 | +0.07% | 4.07x | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD | 3.2872 | 79.09 | -0.13% | 0.38x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 4 | SYRUP/USD | 0.07757 | 76.78 | -1.16% | 2.69x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 5 | PYTH/USD | 0.04967 | 73.14 | +0.61% | 0.90x | MODERATE 62/100 | VERY_HIGH 80/100 | Watch |
| 6 | ENA/USD | 0.1092 | 71.76 | -0.27% | 0.39x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 7 | VVV/USD | 25.285 | 71.61 | +0.40% | 0.48x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 8 | ZEC/USD | 873.23 | 69.92 | +0.15% | 0.18x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 9 | XBT/USD | 60715 | 64.51 | +0.00% | 0.57x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 10 | HYPE/USD | 69.18 | 63.61 | -0.22% | 0.87x | WEAK 37/100 | HIGH 68/100 | Watch |
| 11 | SOL/USD | 73.77 | 60.61 | +0.05% | 0.37x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.9587 | 58.56 | -0.00% | 0.12x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD | 0.0147 | 84.36 | +0.68% | 3.26x | 7390 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1691.07 | 80.00 | +0.07% | 4.07x | 50975 | STRONG 95/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
