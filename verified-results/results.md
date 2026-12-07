# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T02:47:22.148592+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47737297908
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 11bf227eb0b2bfa3993334b7352493742103df22 (atomic ledger/results publication)
**Ledger generation:** 3330 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.12636 | 86.641 | 67.612 | +2.08% | +0.81% | 2.85x | 4.0 | 2026-12-07T02:47:14.282121+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1456.68 | 62.462 | 67.677 | +1.82% | -0.00% | 0.48x | 0.1 | 2026-12-07T02:47:14.282121+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | LTC/USD | 35.27 | 61.930 | 65.491 | +1.70% | -0.20% | 0.74x | 2.8 | 2026-12-07T02:47:14.282121+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XMR/USD | 302.92 | 60.551 | 63.203 | +1.57% | -0.58% | 1.03x | 5.6 | 2026-12-07T02:47:14.282121+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XBT/USD | 46922.6 | 58.622 | 63.090 | +1.16% | -0.09% | 0.60x | 0.0 | 2026-12-07T02:47:14.282121+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | PEPE/USD | 3.531e-06 | 55.973 | 56.556 | +0.63% | -0.45% | 1.17x | 5.7 | 2026-12-07T02:47:14.282121+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0494122 | 54.031 | 60.175 | +0.85% | -0.03% | 0.40x | 1.5 | 2026-12-07T02:47:14.282121+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XRP/USD | 0.7753 | 53.774 | 60.229 | +0.79% | -0.37% | 0.54x | 0.6 | 2026-12-07T02:47:14.282121+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | UNI/USD | 4.0546 | 53.432 | 54.466 | +1.25% | -0.16% | 0.98x | 4.9 | 2026-12-07T02:47:14.282121+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | SOL/USD | 61.34 | 52.122 | 55.546 | +0.31% | -0.55% | 0.93x | 3.3 | 2026-12-07T02:47:14.282121+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5904 | 49.639 | 57.841 | +0.65% | -0.22% | 0.29x | 3.4 | 2026-12-07T02:47:14.282121+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XPL/USD | 0.02376 | 49.615 | 42.896 | +1.45% | -1.66% | 6.52x | 4.2 | 2026-12-07T02:47:14.282121+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 67.677 | 1456.68 | -0.00% | 0.48x |
| 2 | ALGO/USD | 67.612 | 0.12636 | +0.81% | 2.85x |
| 3 | LTC/USD | 65.491 | 35.27 | -0.20% | 0.74x |
| 4 | XMR/USD | 63.203 | 302.92 | -0.58% | 1.03x |
| 5 | XBT/USD | 63.090 | 46922.6 | -0.09% | 0.60x |
| 6 | XRP/USD | 60.229 | 0.7753 | -0.37% | 0.54x |
| 7 | XDG/USD | 60.175 | 0.0494122 | -0.03% | 0.40x |
| 8 | SUI/USD | 57.841 | 0.5904 | -0.22% | 0.29x |
| 9 | PEPE/USD | 56.556 | 3.531e-06 | -0.45% | 1.17x |
| 10 | SOL/USD | 55.546 | 61.34 | -0.55% | 0.93x |
| 11 | UNI/USD | 54.466 | 4.0546 | -0.16% | 0.98x |
| 12 | XPL/USD | 42.896 | 0.02376 | -1.66% | 6.52x |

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

- Persisted scans: 3330; predictions: 30884; observations: 2019704.
- Matured sampled outcomes across 1/6/24/48h: 87193; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 603 (sampled only; not a success-rate estimate).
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

**Writer:** 47737297908 · **Generation:** 3330 · **Legacy run:** 47737297908
**Main quote time:** 2026-12-07T02:47:22.148592+00:00 · **Legacy report time:** 2026-12-07T02:47:48.895370+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.12636 | 86.64 | +0.81% | 2.85x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1456.68 | 62.46 | -0.00% | 0.48x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 3 | LTC/USD | 35.27 | 61.93 | -0.20% | 0.74x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 4 | XMR/USD | 302.92 | 60.55 | -0.58% | 1.03x | WEAK 40/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD | 46922.6 | 58.62 | -0.09% | 0.60x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | PEPE/USD | 3.531e-06 | 55.97 | -0.45% | 1.17x | WEAK 38/100 | HIGH 68/100 | Watch |
| 7 | XDG/USD | 0.0494122 | 54.03 | -0.03% | 0.40x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XRP/USD | 0.7753 | 53.77 | -0.37% | 0.54x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | UNI/USD | 4.0546 | 53.43 | -0.16% | 0.98x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 10 | SOL/USD | 61.34 | 52.12 | -0.55% | 0.93x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 11 | SUI/USD | 0.5904 | 49.64 | -0.22% | 0.29x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XPL/USD | 0.02376 | 49.61 | -1.66% | 6.52x | MODERATE 55/100 | VERY_HIGH 70/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.12658 | 73.95 | +0.81% | 2.85x | 29222 | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 2 | NIGHT/USD | 0.04636 | 73.59 | +0.81% | 6.36x | 23221 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
