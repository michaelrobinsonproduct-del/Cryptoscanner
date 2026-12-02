# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T19:58:19.178732+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46957327420
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** cb272888ff91368a5648f0b839c955afa953b297 (atomic ledger/results publication)
**Ledger generation:** 2770 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SPACE/USD | 0.006535 | 69.916 | 72.281 | +6.82% | +0.88% | 0.32x | 9.2 | 2026-12-02T19:58:12.365482+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 2 | MON/USD | 0.009 | 69.907 | 69.746 | +4.41% | +0.56% | 0.74x | 11.1 | 2026-12-02T19:58:12.365482+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ETH/USD | 1676.45 | 68.977 | 61.205 | +0.89% | +0.01% | 1.77x | 0.1 | 2026-12-02T19:58:12.365482+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.6713 | 67.999 | 53.818 | +0.60% | -0.16% | 3.56x | 1.5 | 2026-12-02T19:58:12.365482+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LINK/USD | 9.01719 | 52.337 | 55.642 | +1.25% | +0.04% | 0.65x | 2.0 | 2026-12-02T19:58:12.365482+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TAO/USD | 185.1535 | 52.226 | 60.687 | +1.94% | -0.16% | 0.23x | 6.5 | 2026-12-02T19:58:12.365482+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | SOL/USD | 72.74 | 51.374 | 57.503 | +0.46% | +0.14% | 0.32x | 1.4 | 2026-12-02T19:58:12.365482+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SENT/USD | 0.026439 | 50.020 | 53.077 | +3.10% | +0.35% | 0.52x | 0.4 | 2026-12-02T19:58:12.365482+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | TRX/USD | 0.291314 | 49.010 | 46.903 | +1.05% | +0.03% | 1.20x | 0.0 | 2026-12-02T19:58:12.365482+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 10 | USELESS/USD | 0.10169 | 47.235 | 60.860 | +9.97% | -0.82% | 0.05x | 43.4 | 2026-12-02T19:58:12.365482+00:00 | Not calibrated | WEAK 14/100 | EXTREME 98/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07651 | 46.087 | 48.833 | +2.00% | +0.16% | 0.65x | 1.3 | 2026-12-02T19:58:12.365482+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0588958 | 43.438 | 48.688 | +0.37% | -0.05% | 0.50x | 0.0 | 2026-12-02T19:58:12.365482+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SPACE/USD | 72.281 | 0.006535 | +0.88% | 0.32x |
| 2 | MON/USD | 69.746 | 0.009 | +0.56% | 0.74x |
| 3 | ETH/USD | 61.205 | 1676.45 | +0.01% | 1.77x |
| 4 | USELESS/USD | 60.860 | 0.10169 | -0.82% | 0.05x |
| 5 | TAO/USD | 60.687 | 185.1535 | -0.16% | 0.23x |
| 6 | SOL/USD | 57.503 | 72.74 | +0.14% | 0.32x |
| 7 | LINK/USD | 55.642 | 9.01719 | +0.04% | 0.65x |
| 8 | SUI/USD | 53.818 | 0.6713 | -0.16% | 3.56x |
| 9 | SENT/USD | 53.077 | 0.026439 | +0.35% | 0.52x |
| 10 | CC/USD | 48.833 | 0.07651 | +0.16% | 0.65x |
| 11 | XDG/USD | 48.688 | 0.0588958 | -0.05% | 0.50x |
| 12 | TRX/USD | 46.903 | 0.291314 | +0.03% | 1.20x |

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

- Persisted scans: 2770; predictions: 25306; observations: 1679789.
- Matured sampled outcomes across 1/6/24/48h: 69910; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 339 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46957327420 · **Generation:** 2770 · **Legacy run:** 46957327420
**Main quote time:** 2026-12-02T19:58:19.178732+00:00 · **Legacy report time:** 2026-12-02T19:59:11.909184+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD | 0.006535 | 69.92 | +0.88% | 0.32x | MODERATE 65/100 | VERY_HIGH 75/100 | Watch |
| 2 | MON/USD | 0.009 | 69.91 | +0.56% | 0.74x | MODERATE 60/100 | VERY_HIGH 76/100 | Watch |
| 3 | ETH/USD | 1676.45 | 68.98 | +0.01% | 1.77x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD | 0.6713 | 68.00 | -0.16% | 3.56x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | LINK/USD | 9.01719 | 52.34 | +0.04% | 0.65x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | TAO/USD | 185.1535 | 52.23 | -0.16% | 0.23x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | SOL/USD | 72.74 | 51.37 | +0.14% | 0.32x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 8 | SENT/USD | 0.026439 | 50.02 | +0.35% | 0.52x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 9 | TRX/USD | 0.291314 | 49.01 | +0.03% | 1.20x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 10 | USELESS/USD | 0.10169 | 47.23 | -0.82% | 0.05x | WEAK 14/100 | EXTREME 98/100 | Do nothing |
| 11 | CC/USD | 0.07651 | 46.09 | +0.16% | 0.65x | WEAK 43/100 | VERY_HIGH 75/100 | Watch |
| 12 | XDG/USD | 0.0588958 | 43.44 | -0.05% | 0.50x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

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
