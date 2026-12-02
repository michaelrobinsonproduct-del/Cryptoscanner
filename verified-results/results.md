# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T23:58:31.366594+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46998795434
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 671f0739186cc50c92165a575c82ce170626a38b (atomic ledger/results publication)
**Ledger generation:** 2791 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SPACE/USD | 0.006645 | 72.171 | 72.361 | +8.61% | +1.03% | 0.47x | 9.0 | 2026-12-02T23:58:25.559238+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 2 | FIGHT/USD | 0.02707 | 66.552 | 74.753 | +8.24% | +0.15% | 0.11x | 33.4 | 2026-12-02T23:58:25.559238+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | MON/USD | 0.00904 | 63.105 | 74.478 | +4.87% | -0.87% | 0.30x | 11.1 | 2026-12-02T23:58:25.559238+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | SENT/USD | 0.026125 | 60.863 | 43.089 | +1.87% | +0.55% | 14.20x | 3.4 | 2026-12-02T23:58:25.559238+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 5 | PNUT/USD | 0.02943 | 58.718 | 67.180 | +6.40% | -0.27% | 0.29x | 17.0 | 2026-12-02T23:58:25.559238+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | PONS/USD | 0.1217 | 58.649 | 59.372 | +5.19% | -0.41% | 1.13x | 16.4 | 2026-12-02T23:58:25.559238+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | XAUT/USD | 3632 | 51.769 | 41.246 | +1.19% | -0.20% | 2.15x | 0.3 | 2026-12-02T23:58:25.559238+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 8 | TRX/USD | 0.291027 | 45.453 | 44.542 | +0.95% | +0.08% | 1.05x | 1.2 | 2026-12-02T23:58:25.559238+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 9 | CC/USD | 0.07544 | 36.349 | 35.769 | +0.57% | -0.05% | 1.08x | 8.0 | 2026-12-02T23:58:25.559238+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | PAXG/USD | 3630.96 | 35.343 | 43.652 | +1.20% | -0.17% | 0.25x | 2.0 | 2026-12-02T23:58:25.559238+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | BCH/USD | 213.25 | 31.373 | 36.868 | +0.42% | +0.23% | 0.34x | 1.9 | 2026-12-02T23:58:25.559238+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FIGHT/USD | 74.753 | 0.02707 | +0.15% | 0.11x |
| 2 | MON/USD | 74.478 | 0.00904 | -0.87% | 0.30x |
| 3 | SPACE/USD | 72.361 | 0.006645 | +1.03% | 0.47x |
| 4 | PNUT/USD | 67.180 | 0.02943 | -0.27% | 0.29x |
| 5 | PONS/USD | 59.372 | 0.1217 | -0.41% | 1.13x |
| 6 | TRX/USD | 44.542 | 0.291027 | +0.08% | 1.05x |
| 7 | PAXG/USD | 43.652 | 3630.96 | -0.17% | 0.25x |
| 8 | SENT/USD | 43.089 | 0.026125 | +0.55% | 14.20x |
| 9 | XAUT/USD | 41.246 | 3632 | -0.20% | 2.15x |
| 10 | BCH/USD | 36.868 | 213.25 | +0.23% | 0.34x |
| 11 | CC/USD | 35.769 | 0.07544 | -0.05% | 1.08x |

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

- Persisted scans: 2791; predictions: 25546; observations: 1692599.
- Matured sampled outcomes across 1/6/24/48h: 70972; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 355 (sampled only; not a success-rate estimate).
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

**Writer:** 46998795434 · **Generation:** 2791 · **Legacy run:** 46998795434
**Main quote time:** 2026-12-02T23:58:31.366594+00:00 · **Legacy report time:** 2026-12-02T23:59:37.525597+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD | 0.006645 | 72.17 | +1.03% | 0.47x | MODERATE 66/100 | VERY_HIGH 75/100 | Watch |
| 2 | FIGHT/USD | 0.02707 | 66.55 | +0.15% | 0.11x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 3 | MON/USD | 0.00904 | 63.11 | -0.87% | 0.30x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | SENT/USD ⭐ | 0.026125 | 60.86 | +0.55% | 14.20x | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 5 | PNUT/USD | 0.02943 | 58.72 | -0.27% | 0.29x | WEAK 29/100 | EXTREME 94/100 | Do nothing |
| 6 | PONS/USD | 0.1217 | 58.65 | -0.41% | 1.13x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 7 | XAUT/USD | 3632 | 51.77 | -0.20% | 2.15x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 8 | TRX/USD ⭐ | 0.291027 | 45.45 | +0.08% | 1.05x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 9 | CC/USD | 0.07544 | 36.35 | -0.05% | 1.08x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | PAXG/USD | 3630.96 | 35.34 | -0.17% | 0.25x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | BCH/USD | 213.25 | 31.37 | +0.23% | 0.34x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.026187 | 58.05 | +0.55% | 14.20x | 7240 | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 2 | TRX/USD ⭐ | 0.291091 | 51.71 | +0.08% | 1.05x | 3771 | MODERATE 61/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SENT/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
