# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T22:02:49.643088+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46754819235
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** c0a47f5674699fadcb58c8c981314becdd863891 (atomic ledger/results publication)
**Ledger generation:** 2643 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.096736 | 92.499 | 74.875 | +7.62% | +0.52% | 2.81x | 6.1 | 2026-12-01T22:02:43.021091+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.6773 | 78.103 | 62.734 | +1.21% | +0.07% | 3.40x | 1.5 | 2026-12-01T22:02:43.021091+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.23 | 69.381 | 75.018 | +2.95% | -0.11% | 0.49x | 1.2 | 2026-12-01T22:02:43.021091+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PYTH/USD | 0.04986 | 67.899 | 69.184 | +7.36% | +0.72% | 0.51x | 14.0 | 2026-12-01T22:02:43.021091+00:00 | Not calibrated | MODERATE 59/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | XBT/USD | 60261.7 | 61.084 | 63.500 | +1.22% | +0.12% | 0.70x | 0.0 | 2026-12-01T22:02:43.021091+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 73.11 | 60.737 | 60.303 | +0.86% | +0.07% | 1.01x | 1.4 | 2026-12-01T22:02:43.021091+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ENA/USD | 0.107 | 60.361 | 68.263 | +3.08% | +0.09% | 0.16x | 9.4 | 2026-12-01T22:02:43.021091+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XTEN/USD | 0.139 | 57.883 | 65.515 | +4.59% | -0.35% | 0.41x | 21.6 | 2026-12-01T22:02:43.021091+00:00 | Not calibrated | WEAK 24/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | XRP/USD | 0.95588 | 57.587 | 65.345 | +1.49% | +0.10% | 0.17x | 0.1 | 2026-12-01T22:02:43.021091+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1677.65 | 55.217 | 60.933 | +0.85% | +0.08% | 0.39x | 0.1 | 2026-12-01T22:02:43.021091+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XLM/USD | 0.125202 | 51.608 | 56.540 | +0.88% | +0.02% | 0.50x | 2.3 | 2026-12-01T22:02:43.021091+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 569.42 | 49.466 | 56.398 | +2.84% | +0.10% | 0.26x | 0.9 | 2026-12-01T22:02:43.021091+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 75.018 | 3.23 | -0.11% | 0.49x |
| 2 | CAP/USD | 74.875 | 0.096736 | +0.52% | 2.81x |
| 3 | PYTH/USD | 69.184 | 0.04986 | +0.72% | 0.51x |
| 4 | ENA/USD | 68.263 | 0.107 | +0.09% | 0.16x |
| 5 | XTEN/USD | 65.515 | 0.139 | -0.35% | 0.41x |
| 6 | XRP/USD | 65.345 | 0.95588 | +0.10% | 0.17x |
| 7 | XBT/USD | 63.500 | 60261.7 | +0.12% | 0.70x |
| 8 | SUI/USD | 62.734 | 0.6773 | +0.07% | 3.40x |
| 9 | ETH/USD | 60.933 | 1677.65 | +0.08% | 0.39x |
| 10 | SOL/USD | 60.303 | 73.11 | +0.07% | 1.01x |
| 11 | XLM/USD | 56.540 | 0.125202 | +0.02% | 0.50x |
| 12 | BNB/USD | 56.398 | 569.42 | +0.10% | 0.26x |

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

- Persisted scans: 2643; predictions: 23912; observations: 1602209.
- Matured sampled outcomes across 1/6/24/48h: 64116; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 254 (sampled only; not a success-rate estimate).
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

**Writer:** 46754819235 · **Generation:** 2643 · **Legacy run:** 46754819235
**Main quote time:** 2026-12-01T22:02:49.643088+00:00 · **Legacy report time:** 2026-12-01T22:03:47.678910+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.096736 | 92.50 | +0.52% | 2.81x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | SUI/USD | 0.6773 | 78.10 | +0.07% | 3.40x | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD | 3.23 | 69.38 | -0.11% | 0.49x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 4 | PYTH/USD | 0.04986 | 67.90 | +0.72% | 0.51x | MODERATE 59/100 | EXTREME 88/100 | Do nothing |
| 5 | XBT/USD | 60261.7 | 61.08 | +0.12% | 0.70x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 73.11 | 60.74 | +0.07% | 1.01x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 7 | ENA/USD | 0.107 | 60.36 | +0.09% | 0.16x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | XTEN/USD | 0.139 | 57.88 | -0.35% | 0.41x | WEAK 24/100 | EXTREME 88/100 | Do nothing |
| 9 | XRP/USD | 0.95588 | 57.59 | +0.10% | 0.17x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD | 1677.65 | 55.22 | +0.08% | 0.39x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | XLM/USD | 0.125202 | 51.61 | +0.02% | 0.50x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 569.42 | 49.47 | +0.10% | 0.26x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.096894 | 87.33 | +0.52% | 2.81x | 7582 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | WLFI/USD | 0.01476 | 78.10 | +1.10% | 1.10x | 7786 | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
