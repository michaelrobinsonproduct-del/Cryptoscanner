# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T06:41:20.464414+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51740498971
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7e8c31083f2a359afa05d0f37ab32da1a88f82fb (atomic ledger/results publication)
**Ledger generation:** 5352 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ANTS/USD | 0.5479 | 95.362 | 75.368 | +10.31% | +1.00% | 3.28x | 5.5 | 2026-12-25T06:41:12.370981+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03857 | 85.949 | 91.845 | +6.22% | +0.39% | 0.22x | 2.6 | 2026-12-25T06:41:12.370981+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ETH/USD | 1573.07 | 75.838 | 60.648 | +0.81% | +0.04% | 4.72x | 0.1 | 2026-12-25T06:41:12.370981+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XRP/USD | 0.81812 | 75.503 | 61.022 | +0.95% | +0.08% | 2.41x | 1.2 | 2026-12-25T06:41:12.370981+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 61.75 | 63.284 | 60.597 | +0.92% | +0.16% | 1.19x | 1.6 | 2026-12-25T06:41:12.370981+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 49710.9 | 62.882 | 62.503 | +1.07% | -0.02% | 1.05x | 0.0 | 2026-12-25T06:41:12.370981+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XLM/USD | 0.120974 | 59.993 | 56.016 | +0.93% | +0.36% | 1.22x | 2.0 | 2026-12-25T06:41:12.370981+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 8 | BAT/USD | 0.06703 | 58.645 | 65.474 | +7.03% | +0.07% | 0.28x | 23.9 | 2026-12-25T06:41:12.370981+00:00 | Not calibrated | WEAK 39/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0504519 | 57.534 | 58.822 | +0.55% | +0.03% | 0.86x | 0.1 | 2026-12-25T06:41:12.370981+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 10 | BNB/USD | 468.02 | 57.311 | 41.980 | +1.00% | +0.07% | 2.97x | 1.9 | 2026-12-25T06:41:12.370981+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.92e-06 | 56.664 | 41.025 | +0.26% | +0.13% | 3.13x | 7.7 | 2026-12-25T06:41:12.370981+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ENA/USD | 0.1337 | 54.714 | 63.040 | +2.22% | -0.07% | 0.20x | 15.0 | 2026-12-25T06:41:12.370981+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 91.845 | 0.03857 | +0.39% | 0.22x |
| 2 | ANTS/USD | 75.368 | 0.5479 | +1.00% | 3.28x |
| 3 | BAT/USD | 65.474 | 0.06703 | +0.07% | 0.28x |
| 4 | ENA/USD | 63.040 | 0.1337 | -0.07% | 0.20x |
| 5 | XBT/USD | 62.503 | 49710.9 | -0.02% | 1.05x |
| 6 | XRP/USD | 61.022 | 0.81812 | +0.08% | 2.41x |
| 7 | ETH/USD | 60.648 | 1573.07 | +0.04% | 4.72x |
| 8 | SOL/USD | 60.597 | 61.75 | +0.16% | 1.19x |
| 9 | XDG/USD | 58.822 | 0.0504519 | +0.03% | 0.86x |
| 10 | XLM/USD | 56.016 | 0.120974 | +0.36% | 1.22x |
| 11 | BNB/USD | 41.980 | 468.02 | +0.07% | 2.97x |
| 12 | PEPE/USD | 41.025 | 3.92e-06 | +0.13% | 3.13x |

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

- Persisted scans: 5352; predictions: 51922; observations: 3232066.
- Matured sampled outcomes across 1/6/24/48h: 154410; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51740498971 · **Generation:** 5352 · **Legacy run:** 51740498971
**Main quote time:** 2026-12-25T06:41:20.464414+00:00 · **Legacy report time:** 2026-12-25T06:41:43.076082+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.5479 | 95.36 | +1.00% | 3.28x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | NIGHT/USD | 0.03857 | 85.95 | +0.39% | 0.22x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 3 | ETH/USD | 1573.07 | 75.84 | +0.04% | 4.72x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD ⭐ | 0.81812 | 75.50 | +0.08% | 2.41x | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD ⭐ | 61.75 | 63.28 | +0.16% | 1.19x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD | 49710.9 | 62.88 | -0.02% | 1.05x | WEAK 41/100 | HIGH 68/100 | Watch |
| 7 | XLM/USD ⭐ | 0.120974 | 59.99 | +0.36% | 1.22x | STRONG 75/100 | HIGH 62/100 | Watch |
| 8 | BAT/USD | 0.06703 | 58.64 | +0.07% | 0.28x | WEAK 39/100 | EXTREME 87/100 | Do nothing |
| 9 | XDG/USD | 0.0504519 | 57.53 | +0.03% | 0.86x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 10 | BNB/USD | 468.02 | 57.31 | +0.07% | 2.97x | STRONG 74/100 | HIGH 60/100 | Watch |
| 11 | PEPE/USD | 3.92e-06 | 56.66 | +0.13% | 3.13x | STRONG 73/100 | HIGH 55/100 | Watch |
| 12 | ENA/USD | 0.1337 | 54.71 | -0.07% | 0.20x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.5513 | 86.92 | +1.00% | 3.28x | 6641 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.81765 | 68.30 | +0.08% | 2.41x | 50957 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | XLM/USD ⭐ | 0.120964 | 61.81 | +0.36% | 1.22x | 9325 | STRONG 76/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD ⭐ | 61.78 | 61.57 | +0.16% | 1.19x | 33362 | MODERATE 66/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ANTS/USD, XRP/USD, SOL/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
