# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T03:03:13.501871+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46799209621
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 9a61454a66d196f71da09aa3725161b168234328 (atomic ledger/results publication)
**Ledger generation:** 2673 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 390.97 | 71.876 | 56.850 | +0.72% | +0.01% | 2.80x | 6.4 | 2026-12-02T03:03:04.888535+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 2.935 | 62.183 | 41.520 | +3.41% | +2.29% | 1.92x | 36.4 | 2026-12-02T03:03:04.888535+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | XBT/USD | 59797.7 | 57.050 | 56.886 | +0.27% | -0.37% | 1.20x | 0.0 | 2026-12-02T03:03:04.888535+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 4 | WLFI/USD | 0.01466 | 55.395 | 47.595 | +3.02% | -1.34% | 2.45x | 20.5 | 2026-12-02T03:03:04.888535+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | LTC/USD | 43.08 | 49.193 | 52.516 | +0.61% | -0.05% | 0.69x | 2.3 | 2026-12-02T03:03:04.888535+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | TRX/USD | 0.289586 | 39.306 | 46.431 | +0.45% | -0.05% | 0.31x | 0.0 | 2026-12-02T03:03:04.888535+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | BASED/USD | 0.0446 | 26.742 | 40.690 | +3.15% | -1.83% | 0.52x | 24.7 | 2026-12-02T03:03:04.888535+00:00 | Not calibrated | WEAK 8/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 56.886 | 59797.7 | -0.37% | 1.20x |
| 2 | XMR/USD | 56.850 | 390.97 | +0.01% | 2.80x |
| 3 | LTC/USD | 52.516 | 43.08 | -0.05% | 0.69x |
| 4 | WLFI/USD | 47.595 | 0.01466 | -1.34% | 2.45x |
| 5 | TRX/USD | 46.431 | 0.289586 | -0.05% | 0.31x |
| 6 | PIEVERSE/USD | 41.520 | 2.935 | +2.29% | 1.92x |
| 7 | BASED/USD | 40.690 | 0.0446 | -1.83% | 0.52x |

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

- Persisted scans: 2673; predictions: 24195; observations: 1620539.
- Matured sampled outcomes across 1/6/24/48h: 65355; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 266 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46799209621 · **Generation:** 2673 · **Legacy run:** 46799209621
**Main quote time:** 2026-12-02T03:03:13.501871+00:00 · **Legacy report time:** 2026-12-02T03:04:25.624306+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 390.97 | 71.88 | +0.01% | 2.80x | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | PIEVERSE/USD | 2.935 | 62.18 | +2.29% | 1.92x | MODERATE 61/100 | VERY_HIGH 72/100 | Watch |
| 3 | XBT/USD | 59797.7 | 57.05 | -0.37% | 1.20x | WEAK 39/100 | HIGH 68/100 | Watch |
| 4 | WLFI/USD | 0.01466 | 55.40 | -1.34% | 2.45x | MODERATE 48/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | LTC/USD | 43.08 | 49.19 | -0.05% | 0.69x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | TRX/USD | 0.289586 | 39.31 | -0.05% | 0.31x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | BASED/USD | 0.0446 | 26.74 | -1.83% | 0.52x | WEAK 8/100 | EXTREME 100/100 | Do nothing |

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
