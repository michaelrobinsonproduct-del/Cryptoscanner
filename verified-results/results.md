# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T16:45:17.182637+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46927638454
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** a9212ef9dd65c66ddbde7897102bf4b0a7a4a41b (atomic ledger/results publication)
**Ledger generation:** 2752 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.07744 | 70.928 | 54.309 | +3.24% | +0.32% | 3.69x | 7.7 | 2026-12-02T16:45:08.714829+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | SENT/USD | 0.027037 | 64.244 | 68.160 | +5.43% | +0.31% | 0.45x | 2.6 | 2026-12-02T16:45:08.714829+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | TAO/USD | 182.8927 | 61.865 | 51.578 | +0.69% | +0.23% | 1.92x | 5.7 | 2026-12-02T16:45:08.714829+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | QNT/USD | 147.97 | 58.687 | 58.839 | +3.19% | -0.14% | 1.05x | 5.4 | 2026-12-02T16:45:08.714829+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ETH/USD | 1669.99 | 55.987 | 58.483 | +0.50% | +0.32% | 0.59x | 0.1 | 2026-12-02T16:45:08.714829+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.08059 | 51.471 | 32.594 | +0.45% | +0.78% | 3.20x | 6.2 | 2026-12-02T16:45:08.714829+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002899 | 47.951 | 37.407 | +0.49% | +0.45% | 1.83x | 6.9 | 2026-12-02T16:45:08.714829+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TRX/USD | 0.291082 | 47.734 | 46.130 | +0.97% | -0.07% | 1.20x | 0.0 | 2026-12-02T16:45:08.714829+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.058848 | 47.459 | 49.664 | +0.29% | +0.17% | 0.70x | 2.6 | 2026-12-02T16:45:08.714829+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6698 | 47.109 | 50.377 | +0.37% | +0.37% | 0.49x | 3.0 | 2026-12-02T16:45:08.714829+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | CSPR/USD | 0.001723 | 44.225 | 40.384 | +1.67% | +0.47% | 1.15x | 4.1 | 2026-12-02T16:45:08.714829+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | PENGU/USD | 0.004466 | 43.091 | 37.125 | +0.97% | +0.68% | 1.26x | 2.2 | 2026-12-02T16:45:08.714829+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 68.160 | 0.027037 | +0.31% | 0.45x |
| 2 | QNT/USD | 58.839 | 147.97 | -0.14% | 1.05x |
| 3 | ETH/USD | 58.483 | 1669.99 | +0.32% | 0.59x |
| 4 | CC/USD | 54.309 | 0.07744 | +0.32% | 3.69x |
| 5 | TAO/USD | 51.578 | 182.8927 | +0.23% | 1.92x |
| 6 | SUI/USD | 50.377 | 0.6698 | +0.37% | 0.49x |
| 7 | XDG/USD | 49.664 | 0.058848 | +0.17% | 0.70x |
| 8 | TRX/USD | 46.130 | 0.291082 | -0.07% | 1.20x |
| 9 | CSPR/USD | 40.384 | 0.001723 | +0.47% | 1.15x |
| 10 | PUMP/USD | 37.407 | 0.002899 | +0.45% | 1.83x |
| 11 | PENGU/USD | 37.125 | 0.004466 | +0.68% | 1.26x |
| 12 | ALGO/USD | 32.594 | 0.08059 | +0.78% | 3.20x |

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

- Persisted scans: 2752; predictions: 25090; observations: 1668808.
- Matured sampled outcomes across 1/6/24/48h: 69004; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 327 (sampled only; not a success-rate estimate).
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

**Writer:** 46927638454 · **Generation:** 2752 · **Legacy run:** 46927638454
**Main quote time:** 2026-12-02T16:45:17.182637+00:00 · **Legacy report time:** 2026-12-02T16:46:30.635475+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07744 | 70.93 | +0.32% | 3.69x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | SENT/USD | 0.027037 | 64.24 | +0.31% | 0.45x | MODERATE 62/100 | VERY_HIGH 82/100 | Watch |
| 3 | TAO/USD | 182.8927 | 61.87 | +0.23% | 1.92x | STRONG 76/100 | HIGH 55/100 | Watch |
| 4 | QNT/USD | 147.97 | 58.69 | -0.14% | 1.05x | WEAK 39/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD | 1669.99 | 55.99 | +0.32% | 0.59x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 6 | ALGO/USD | 0.08059 | 51.47 | +0.78% | 3.20x | STRONG 81/100 | HIGH 60/100 | Watch |
| 7 | PUMP/USD | 0.002899 | 47.95 | +0.45% | 1.83x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 8 | TRX/USD | 0.291082 | 47.73 | -0.07% | 1.20x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | XDG/USD | 0.058848 | 47.46 | +0.17% | 0.70x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 10 | SUI/USD | 0.6698 | 47.11 | +0.37% | 0.49x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 11 | CSPR/USD | 0.001723 | 44.23 | +0.47% | 1.15x | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |
| 12 | PENGU/USD | 0.004466 | 43.09 | +0.68% | 1.26x | MODERATE 57/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07744 | 75.24 | +0.32% | 3.69x | 5104 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | BILL/USD | 0.004718 | 70.54 | +0.06% | 1.55x | 2333 | MODERATE 60/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
