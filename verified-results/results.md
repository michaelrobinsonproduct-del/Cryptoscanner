# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T20:19:28.750942+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46961100520
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 294a59bc24a98e30d84fd0e96de4370883f8fae2 (atomic ledger/results publication)
**Ledger generation:** 2772 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.1938 | 82.012 | 61.404 | +1.45% | +1.12% | 5.86x | 7.5 | 2026-12-02T20:19:22.019851+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SPACE/USD | 0.006506 | 80.647 | 74.599 | +6.34% | -0.40% | 1.80x | 3.1 | 2026-12-02T20:19:22.019851+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 3 | MON/USD | 0.00898 | 63.252 | 68.014 | +4.18% | -0.78% | 0.91x | 11.1 | 2026-12-02T20:19:22.019851+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 4 | ETH/USD | 1675.62 | 55.459 | 60.855 | +0.84% | -0.04% | 0.48x | 0.1 | 2026-12-02T20:19:22.019851+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | TAO/USD | 184.507 | 54.787 | 58.940 | +1.58% | -0.23% | 0.70x | 4.5 | 2026-12-02T20:19:22.019851+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | SENT/USD | 0.026542 | 49.614 | 54.576 | +3.50% | +0.60% | 0.20x | 3.0 | 2026-12-02T20:19:22.019851+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 2.9335 | 49.254 | 56.342 | +3.35% | -0.15% | 0.37x | 17.0 | 2026-12-02T20:19:22.019851+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | LINK/USD | 9.00437 | 48.572 | 54.420 | +1.11% | -0.12% | 0.48x | 2.2 | 2026-12-02T20:19:22.019851+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | SOL/USD | 72.6 | 48.402 | 56.148 | +0.26% | -0.12% | 0.29x | 1.4 | 2026-12-02T20:19:22.019851+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PENGU/USD | 0.004463 | 48.074 | 37.316 | +0.90% | +0.11% | 2.02x | 2.2 | 2026-12-02T20:19:22.019851+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0588787 | 45.383 | 48.349 | +0.34% | -0.06% | 0.73x | 0.1 | 2026-12-02T20:19:22.019851+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PAXG/USD | 3652.67 | 41.601 | 49.053 | +1.81% | +0.13% | 0.19x | 0.4 | 2026-12-02T20:19:22.019851+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SPACE/USD | 74.599 | 0.006506 | -0.40% | 1.80x |
| 2 | MON/USD | 68.014 | 0.00898 | -0.78% | 0.91x |
| 3 | NEAR/USD | 61.404 | 3.1938 | +1.12% | 5.86x |
| 4 | ETH/USD | 60.855 | 1675.62 | -0.04% | 0.48x |
| 5 | TAO/USD | 58.940 | 184.507 | -0.23% | 0.70x |
| 6 | PIEVERSE/USD | 56.342 | 2.9335 | -0.15% | 0.37x |
| 7 | SOL/USD | 56.148 | 72.6 | -0.12% | 0.29x |
| 8 | SENT/USD | 54.576 | 0.026542 | +0.60% | 0.20x |
| 9 | LINK/USD | 54.420 | 9.00437 | -0.12% | 0.48x |
| 10 | PAXG/USD | 49.053 | 3652.67 | +0.13% | 0.19x |
| 11 | XDG/USD | 48.349 | 0.0588787 | -0.06% | 0.73x |
| 12 | PENGU/USD | 37.316 | 0.004463 | +0.11% | 2.02x |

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

- Persisted scans: 2772; predictions: 25330; observations: 1681009.
- Matured sampled outcomes across 1/6/24/48h: 70006; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 341 (sampled only; not a success-rate estimate).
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

**Writer:** 46961100520 · **Generation:** 2772 · **Legacy run:** 46961100520
**Main quote time:** 2026-12-02T20:19:28.750942+00:00 · **Legacy report time:** 2026-12-02T20:20:44.879657+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.1938 | 82.01 | +1.12% | 5.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SPACE/USD | 0.006506 | 80.65 | -0.40% | 1.80x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 3 | MON/USD ⭐ | 0.00898 | 63.25 | -0.78% | 0.91x | WEAK 42/100 | VERY_HIGH 74/100 | Watch |
| 4 | ETH/USD | 1675.62 | 55.46 | -0.04% | 0.48x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | TAO/USD ⭐ | 184.507 | 54.79 | -0.23% | 0.70x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 6 | SENT/USD | 0.026542 | 49.61 | +0.60% | 0.20x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 7 | PIEVERSE/USD | 2.9335 | 49.25 | -0.15% | 0.37x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | LINK/USD | 9.00437 | 48.57 | -0.12% | 0.48x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | SOL/USD | 72.6 | 48.40 | -0.12% | 0.29x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PENGU/USD | 0.004463 | 48.07 | +0.11% | 2.02x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 11 | XDG/USD | 0.0588787 | 45.38 | -0.06% | 0.73x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PAXG/USD | 3652.67 | 41.60 | +0.13% | 0.19x | WEAK 41/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00898 | 80.03 | +0.11% | 1.27x | 14306 | MODERATE 65/100 | HIGH 67/100 | Watch |
| 2 | NEAR/USD ⭐ | 3.1918 | 68.64 | +1.71% | 16.79x | 12692 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | QNT/USD | 146.22 | 66.83 | +0.22% | 2.75x | 6570 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD ⭐ | 184.495 | 56.47 | +0.11% | 1.49x | 5250 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, MON/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
