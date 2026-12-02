# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T05:13:10.316546+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46815031686
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** ff578e29e2a6b38c0f6763bbe9fdf249ca38de62 (atomic ledger/results publication)
**Ledger generation:** 2686 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FIGHT/USD | 0.02782 | 105.576 | 71.505 | +11.24% | +5.52% | 1.91x | 42.9 | 2026-12-02T05:13:03.447318+00:00 | Not calibrated | STRONG 80/100 | EXTREME 87/100 | Do nothing | WATCH |
| 2 | XDG/USD | 0.0593113 | 55.204 | 60.358 | +1.07% | +0.09% | 0.44x | 0.1 | 2026-12-02T05:13:03.447318+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ETH/USD | 1672.28 | 54.710 | 59.448 | +0.64% | -0.05% | 0.55x | 0.1 | 2026-12-02T05:13:03.447318+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | LTC/USD | 43.24 | 53.646 | 55.692 | +0.98% | -0.05% | 0.82x | 2.3 | 2026-12-02T05:13:03.447318+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | XBT/USD | 60072.7 | 53.553 | 60.114 | +0.73% | -0.01% | 0.35x | 0.0 | 2026-12-02T05:13:03.447318+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | XMR/USD | 396.73 | 52.308 | 57.212 | +2.21% | -0.47% | 0.75x | 26.4 | 2026-12-02T05:13:03.447318+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | SOL/USD | 72.65 | 51.289 | 56.632 | +0.33% | -0.04% | 0.49x | 1.4 | 2026-12-02T05:13:03.447318+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.6697 | 50.531 | 55.620 | +0.36% | +0.12% | 0.43x | 1.5 | 2026-12-02T05:13:03.447318+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LINK/USD | 8.95579 | 48.525 | 57.330 | +0.56% | -0.20% | 0.22x | 3.2 | 2026-12-02T05:13:03.447318+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XLM/USD | 0.123739 | 46.567 | 51.985 | +0.28% | +0.05% | 0.43x | 1.5 | 2026-12-02T05:13:03.447318+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.290344 | 38.784 | 47.417 | +0.72% | +0.05% | 0.11x | 1.5 | 2026-12-02T05:13:03.447318+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XCN/USD | 0.002961 | 23.564 | 27.244 | +0.34% | +0.61% | 0.33x | 16.9 | 2026-12-02T05:13:03.447318+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FIGHT/USD | 71.505 | 0.02782 | +5.52% | 1.91x |
| 2 | XDG/USD | 60.358 | 0.0593113 | +0.09% | 0.44x |
| 3 | XBT/USD | 60.114 | 60072.7 | -0.01% | 0.35x |
| 4 | ETH/USD | 59.448 | 1672.28 | -0.05% | 0.55x |
| 5 | LINK/USD | 57.330 | 8.95579 | -0.20% | 0.22x |
| 6 | XMR/USD | 57.212 | 396.73 | -0.47% | 0.75x |
| 7 | SOL/USD | 56.632 | 72.65 | -0.04% | 0.49x |
| 8 | LTC/USD | 55.692 | 43.24 | -0.05% | 0.82x |
| 9 | SUI/USD | 55.620 | 0.6697 | +0.12% | 0.43x |
| 10 | XLM/USD | 51.985 | 0.123739 | +0.05% | 0.43x |
| 11 | TRX/USD | 47.417 | 0.290344 | +0.05% | 0.11x |
| 12 | XCN/USD | 27.244 | 0.002961 | +0.61% | 0.33x |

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

- Persisted scans: 2686; predictions: 24344; observations: 1628482.
- Matured sampled outcomes across 1/6/24/48h: 65938; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 277 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46815031686 · **Generation:** 2686 · **Legacy run:** 46815031686
**Main quote time:** 2026-12-02T05:13:10.316546+00:00 · **Legacy report time:** 2026-12-02T05:14:23.751051+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.02782 | 105.58 | +5.52% | 1.91x | STRONG 90/100 | EXTREME 87/100 | Do nothing |
| 2 | XDG/USD | 0.0593113 | 55.20 | +0.09% | 0.44x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 3 | ETH/USD | 1672.28 | 54.71 | -0.05% | 0.55x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | LTC/USD | 43.24 | 53.65 | -0.05% | 0.82x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 5 | XBT/USD | 60072.7 | 53.55 | -0.01% | 0.35x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | XMR/USD | 396.73 | 52.31 | -0.47% | 0.75x | WEAK 21/100 | EXTREME 88/100 | Do nothing |
| 7 | SOL/USD | 72.65 | 51.29 | -0.04% | 0.49x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SUI/USD | 0.6697 | 50.53 | +0.12% | 0.43x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 9 | LINK/USD | 8.95579 | 48.52 | -0.20% | 0.22x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XLM/USD | 0.123739 | 46.57 | +0.05% | 0.43x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.290344 | 38.78 | +0.05% | 0.11x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 12 | XCN/USD | 0.002961 | 23.56 | +0.61% | 0.33x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.02772 | 92.40 | +5.52% | 1.91x | 9959 | STRONG 86/100 | EXTREME 87/100 | Do nothing |

**Same-run overlap:** FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
