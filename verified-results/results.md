# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T01:12:53.582460+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46784936548
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** b60d50851e8b0ee5ba2e3ad9cc58cd91e4d98d8b (atomic ledger/results publication)
**Ledger generation:** 2662 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRX/USD | 0.28907 | 62.251 | 47.410 | +0.28% | -0.03% | 4.76x | 2.0 | 2026-12-02T01:12:48.244875+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 389.45 | 61.870 | 52.298 | +0.33% | -0.36% | 2.14x | 10.0 | 2026-12-02T01:12:48.244875+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 3 | WLFI/USD | 0.01464 | 60.333 | 50.662 | +2.88% | -1.07% | 6.46x | 13.6 | 2026-12-02T01:12:48.244875+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.8288 | 53.176 | 53.369 | +0.63% | -0.57% | 1.27x | 12.1 | 2026-12-02T01:12:48.244875+00:00 | Not calibrated | WEAK 32/100 | HIGH 67/100 | Do nothing | WATCH |
| 5 | DRV/USD | 0.42759 | 53.026 | 36.733 | +2.45% | +1.87% | 1.69x | 40.7 | 2026-12-02T01:12:48.244875+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 6 | SKY/USD | 0.05107 | 35.296 | 34.318 | +0.57% | +0.00% | 1.10x | 9.8 | 2026-12-02T01:12:48.244875+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 7 | STRK/USD | 0.02744 | 29.559 | 32.098 | +0.77% | -0.58% | 1.04x | 10.9 | 2026-12-02T01:12:48.244875+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | OP/USD | 0.07223 | 29.297 | 30.084 | +0.29% | -0.14% | 0.99x | 9.7 | 2026-12-02T01:12:48.244875+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | AKE/USD | 0.00093651 | 26.621 | 19.441 | +0.55% | -1.56% | 7.29x | 38.7 | 2026-12-02T01:12:48.244875+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | BILL/USD | 0.004288 | 22.368 | 24.456 | +0.56% | -0.23% | 0.91x | 20.9 | 2026-12-02T01:12:48.244875+00:00 | Not calibrated | WEAK 6/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 53.369 | 0.8288 | -0.57% | 1.27x |
| 2 | XMR/USD | 52.298 | 389.45 | -0.36% | 2.14x |
| 3 | WLFI/USD | 50.662 | 0.01464 | -1.07% | 6.46x |
| 4 | TRX/USD | 47.410 | 0.28907 | -0.03% | 4.76x |
| 5 | DRV/USD | 36.733 | 0.42759 | +1.87% | 1.69x |
| 6 | SKY/USD | 34.318 | 0.05107 | +0.00% | 1.10x |
| 7 | STRK/USD | 32.098 | 0.02744 | -0.58% | 1.04x |
| 8 | OP/USD | 30.084 | 0.07223 | -0.14% | 0.99x |
| 9 | BILL/USD | 24.456 | 0.004288 | -0.23% | 0.91x |
| 10 | AKE/USD | 19.441 | 0.00093651 | -1.56% | 7.29x |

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

- Persisted scans: 2662; predictions: 24111; observations: 1613818.
- Matured sampled outcomes across 1/6/24/48h: 64946; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 261 (sampled only; not a success-rate estimate).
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

**Writer:** 46784936548 · **Generation:** 2662 · **Legacy run:** 46784936548
**Main quote time:** 2026-12-02T01:12:53.582460+00:00 · **Legacy report time:** 2026-12-02T01:13:51.922544+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD | 0.28907 | 62.25 | -0.03% | 4.76x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD | 389.45 | 61.87 | -0.36% | 2.14x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 3 | WLFI/USD | 0.01464 | 60.33 | -1.07% | 6.46x | MODERATE 55/100 | VERY_HIGH 71/100 | Watch |
| 4 | TRUMP/USD | 0.8288 | 53.18 | -0.57% | 1.27x | WEAK 32/100 | HIGH 67/100 | Do nothing |
| 5 | DRV/USD ⭐ | 0.42759 | 53.03 | +1.87% | 1.69x | MODERATE 67/100 | VERY_HIGH 77/100 | Watch |
| 6 | SKY/USD | 0.05107 | 35.30 | +0.00% | 1.10x | WEAK 43/100 | HIGH 67/100 | Watch |
| 7 | STRK/USD | 0.02744 | 29.56 | -0.58% | 1.04x | WEAK 20/100 | VERY_HIGH 79/100 | Do nothing |
| 8 | OP/USD | 0.07223 | 29.30 | -0.14% | 0.99x | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | AKE/USD | 0.00093651 | 26.62 | -1.56% | 7.29x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | BILL/USD | 0.004288 | 22.37 | -0.23% | 0.91x | WEAK 6/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.42759 | 65.79 | +1.87% | 1.69x | 4123 | STRONG 83/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** DRV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
