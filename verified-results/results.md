# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T05:23:04.806785+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46816276347
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 5cea8d7aecdf33dc9f0c5335d8b512d6fe5c759e (atomic ledger/results publication)
**Ledger generation:** 2687 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1671.41 | 74.557 | 59.082 | +0.59% | +0.10% | 2.52x | 0.1 | 2026-12-02T05:22:58.318117+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 399.44 | 66.069 | 68.931 | +2.90% | +0.28% | 0.57x | 12.8 | 2026-12-02T05:22:58.318117+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | LINK/USD | 8.96363 | 56.891 | 57.227 | +0.65% | -0.09% | 1.01x | 4.7 | 2026-12-02T05:22:58.318117+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PEAQ/USD | 0.02414 | 55.024 | 47.304 | +3.25% | -0.25% | 1.90x | 12.5 | 2026-12-02T05:22:58.318117+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0593003 | 54.923 | 60.149 | +1.06% | +0.01% | 0.47x | 0.1 | 2026-12-02T05:22:58.318117+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 43.18 | 54.803 | 55.515 | +0.84% | -0.09% | 0.98x | 2.3 | 2026-12-02T05:22:58.318117+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | XBT/USD | 60003.6 | 53.905 | 59.303 | +0.62% | -0.01% | 0.47x | 0.0 | 2026-12-02T05:22:58.318117+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.29032 | 39.714 | 48.056 | +0.71% | +0.03% | 0.15x | 0.0 | 2026-12-02T05:22:58.318117+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XAUT/USD | 3602.2 | 32.398 | 36.676 | +0.36% | +0.23% | 0.46x | 0.3 | 2026-12-02T05:22:58.318117+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 68.931 | 399.44 | +0.28% | 0.57x |
| 2 | XDG/USD | 60.149 | 0.0593003 | +0.01% | 0.47x |
| 3 | XBT/USD | 59.303 | 60003.6 | -0.01% | 0.47x |
| 4 | ETH/USD | 59.082 | 1671.41 | +0.10% | 2.52x |
| 5 | LINK/USD | 57.227 | 8.96363 | -0.09% | 1.01x |
| 6 | LTC/USD | 55.515 | 43.18 | -0.09% | 0.98x |
| 7 | TRX/USD | 48.056 | 0.29032 | +0.03% | 0.15x |
| 8 | PEAQ/USD | 47.304 | 0.02414 | -0.25% | 1.90x |
| 9 | XAUT/USD | 36.676 | 3602.2 | +0.23% | 0.46x |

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

- Persisted scans: 2687; predictions: 24353; observations: 1629093.
- Matured sampled outcomes across 1/6/24/48h: 65984; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 278 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46816276347 · **Generation:** 2687 · **Legacy run:** 46816276347
**Main quote time:** 2026-12-02T05:23:04.806785+00:00 · **Legacy report time:** 2026-12-02T05:24:16.564685+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1671.41 | 74.56 | +0.10% | 2.52x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD | 399.44 | 66.07 | +0.28% | 0.57x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 3 | LINK/USD | 8.96363 | 56.89 | -0.09% | 1.01x | WEAK 38/100 | HIGH 68/100 | Watch |
| 4 | PEAQ/USD | 0.02414 | 55.02 | -0.25% | 1.90x | WEAK 43/100 | VERY_HIGH 79/100 | Watch |
| 5 | XDG/USD | 0.0593003 | 54.92 | +0.01% | 0.47x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD | 43.18 | 54.80 | -0.09% | 0.98x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 7 | XBT/USD | 60003.6 | 53.90 | -0.01% | 0.47x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TRX/USD | 0.29032 | 39.71 | +0.03% | 0.15x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 9 | XAUT/USD | 3602.2 | 32.40 | +0.23% | 0.46x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD | 0.006287 | 65.59 | +1.32% | 1.83x | 4877 | STRONG 78/100 | HIGH 67/100 | Watch |
| 2 | ETH/USD ⭐ | 1670.57 | 64.69 | +0.10% | 2.52x | 46682 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
