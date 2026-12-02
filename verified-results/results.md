# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T12:43:02.268648+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46883307277
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** ba74fab8d11ad95b19257e99c88578a4326f13ed (atomic ledger/results publication)
**Ledger generation:** 2729 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00915 | 70.951 | 75.427 | +6.15% | -0.65% | 0.88x | 21.9 | 2026-12-02T12:42:53.382083+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 2 | SPACE/USD | 0.006286 | 70.492 | 49.060 | +2.75% | +1.29% | 5.91x | 3.2 | 2026-12-02T12:42:53.382083+00:00 | Not calibrated | STRONG 90/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | BILL/USD | 0.00446 | 64.162 | 56.104 | +4.60% | +0.95% | 1.33x | 13.5 | 2026-12-02T12:42:53.382083+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | QNT/USD | 149.73 | 62.489 | 65.699 | +4.41% | +0.54% | 0.41x | 8.0 | 2026-12-02T12:42:53.382083+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SUI/USD | 0.6737 | 62.276 | 58.730 | +0.96% | +0.12% | 1.30x | 1.5 | 2026-12-02T12:42:53.382083+00:00 | Not calibrated | MODERATE 56/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1680.91 | 60.577 | 63.084 | +1.16% | -0.05% | 0.77x | 0.1 | 2026-12-02T12:42:53.382083+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SENT/USD | 0.02671 | 59.121 | 57.806 | +4.15% | +1.71% | 0.27x | 4.9 | 2026-12-02T12:42:53.382083+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | XBT/USD | 59917.5 | 55.615 | 58.292 | +0.47% | -0.15% | 0.81x | 0.0 | 2026-12-02T12:42:53.382083+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | LINK/USD | 8.96853 | 55.505 | 56.740 | +0.71% | +0.00% | 0.87x | 3.1 | 2026-12-02T12:42:53.382083+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XAUT/USD | 3627.7 | 55.024 | 40.437 | +1.07% | -0.08% | 24.12x | 0.3 | 2026-12-02T12:42:53.382083+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0590885 | 49.500 | 56.174 | +0.70% | -0.12% | 0.39x | 0.3 | 2026-12-02T12:42:53.382083+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TAO/USD | 182.25 | 47.776 | 51.154 | +0.34% | +0.03% | 0.65x | 5.5 | 2026-12-02T12:42:53.382083+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 75.427 | 0.00915 | -0.65% | 0.88x |
| 2 | QNT/USD | 65.699 | 149.73 | +0.54% | 0.41x |
| 3 | ETH/USD | 63.084 | 1680.91 | -0.05% | 0.77x |
| 4 | SUI/USD | 58.730 | 0.6737 | +0.12% | 1.30x |
| 5 | XBT/USD | 58.292 | 59917.5 | -0.15% | 0.81x |
| 6 | SENT/USD | 57.806 | 0.02671 | +1.71% | 0.27x |
| 7 | LINK/USD | 56.740 | 8.96853 | +0.00% | 0.87x |
| 8 | XDG/USD | 56.174 | 0.0590885 | -0.12% | 0.39x |
| 9 | BILL/USD | 56.104 | 0.00446 | +0.95% | 1.33x |
| 10 | TAO/USD | 51.154 | 182.25 | +0.03% | 0.65x |
| 11 | SPACE/USD | 49.060 | 0.006286 | +1.29% | 5.91x |
| 12 | XAUT/USD | 40.437 | 3627.7 | -0.08% | 24.12x |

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

- Persisted scans: 2729; predictions: 24814; observations: 1654755.
- Matured sampled outcomes across 1/6/24/48h: 67919; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 311 (sampled only; not a success-rate estimate).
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

**Writer:** 46883307277 · **Generation:** 2729 · **Legacy run:** 46883307277
**Main quote time:** 2026-12-02T12:43:02.268648+00:00 · **Legacy report time:** 2026-12-02T12:43:52.504138+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00915 | 70.95 | -0.65% | 0.88x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |
| 2 | SPACE/USD ⭐ | 0.006286 | 70.49 | +1.29% | 5.91x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | BILL/USD ⭐ | 0.00446 | 64.16 | +0.95% | 1.33x | STRONG 82/100 | VERY_HIGH 73/100 | Watch |
| 4 | QNT/USD | 149.73 | 62.49 | +0.54% | 0.41x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 5 | SUI/USD ⭐ | 0.6737 | 62.28 | +0.12% | 1.30x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1680.91 | 60.58 | -0.05% | 0.77x | WEAK 35/100 | HIGH 68/100 | Watch |
| 7 | SENT/USD | 0.02671 | 59.12 | +1.71% | 0.27x | MODERATE 60/100 | VERY_HIGH 82/100 | Watch |
| 8 | XBT/USD | 59917.5 | 55.61 | -0.15% | 0.81x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | LINK/USD | 8.96853 | 55.50 | +0.00% | 0.87x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 10 | XAUT/USD | 3627.7 | 55.02 | -0.08% | 24.12x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 11 | XDG/USD | 0.0590885 | 49.50 | -0.12% | 0.39x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TAO/USD | 182.25 | 47.78 | +0.03% | 0.65x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.006286 | 76.31 | +1.29% | 5.91x | 4589 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | BILL/USD ⭐ | 0.00446 | 68.25 | +0.95% | 1.33x | 1881 | STRONG 84/100 | VERY_HIGH 73/100 | Watch |
| 3 | UNI/USD | 4.9151 | 66.54 | +0.15% | 2.26x | 4308 | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.6737 | 60.73 | +0.12% | 1.30x | 5068 | MODERATE 65/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SPACE/USD, BILL/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
