# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T11:03:29.795100+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46866724847
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 9313bf1fa1b819ee4ba51ff13f45b8a6d4bc709e (atomic ledger/results publication)
**Ledger generation:** 2719 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00954 | 71.007 | 72.173 | +10.67% | +1.17% | 0.30x | 31.5 | 2026-12-02T11:03:23.253168+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ETH/USD | 1665.82 | 54.654 | 56.727 | +0.25% | -0.01% | 0.80x | 0.1 | 2026-12-02T11:03:23.253168+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 3 | XAUT/USD | 3620.7 | 53.885 | 38.843 | +0.87% | +0.01% | 3.36x | 0.3 | 2026-12-02T11:03:23.253168+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 4 | QNT/USD | 148.28 | 51.957 | 58.151 | +3.40% | +0.10% | 0.33x | 8.8 | 2026-12-02T11:03:23.253168+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TRX/USD | 0.293528 | 47.525 | 49.916 | +1.82% | +0.13% | 0.70x | 4.1 | 2026-12-02T11:03:23.253168+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0588674 | 45.916 | 52.255 | +0.32% | +0.12% | 0.31x | 4.0 | 2026-12-02T11:03:23.253168+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SENT/USD | 0.025884 | 30.089 | 33.459 | +0.93% | -0.27% | 0.80x | 8.1 | 2026-12-02T11:03:23.253168+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | TON/USD | 0.974 | 18.373 | 26.752 | +0.41% | -0.20% | 0.26x | 20.5 | 2026-12-02T11:03:23.253168+00:00 | Not calibrated | WEAK 4/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 72.173 | 0.00954 | +1.17% | 0.30x |
| 2 | QNT/USD | 58.151 | 148.28 | +0.10% | 0.33x |
| 3 | ETH/USD | 56.727 | 1665.82 | -0.01% | 0.80x |
| 4 | XDG/USD | 52.255 | 0.0588674 | +0.12% | 0.31x |
| 5 | TRX/USD | 49.916 | 0.293528 | +0.13% | 0.70x |
| 6 | XAUT/USD | 38.843 | 3620.7 | +0.01% | 3.36x |
| 7 | SENT/USD | 33.459 | 0.025884 | -0.27% | 0.80x |
| 8 | TON/USD | 26.752 | 0.974 | -0.20% | 0.26x |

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

- Persisted scans: 2719; predictions: 24694; observations: 1648645.
- Matured sampled outcomes across 1/6/24/48h: 67475; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 303 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46866724847 · **Generation:** 2719 · **Legacy run:** 46866724847
**Main quote time:** 2026-12-02T11:03:29.795100+00:00 · **Legacy report time:** 2026-12-02T11:04:42.421096+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00954 | 71.01 | +1.17% | 0.30x | MODERATE 56/100 | VERY_HIGH 82/100 | Watch |
| 2 | ETH/USD | 1665.82 | 54.65 | -0.01% | 0.80x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 3 | XAUT/USD | 3620.7 | 53.88 | +0.01% | 3.36x | STRONG 72/100 | HIGH 60/100 | Watch |
| 4 | QNT/USD | 148.28 | 51.96 | +0.10% | 0.33x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 5 | TRX/USD | 0.293528 | 47.53 | +0.13% | 0.70x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 6 | XDG/USD | 0.0588674 | 45.92 | +0.12% | 0.31x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 7 | SENT/USD | 0.025884 | 30.09 | -0.27% | 0.80x | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | TON/USD | 0.974 | 18.37 | -0.20% | 0.26x | WEAK 4/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD | 8.91984 | 43.99 | +0.09% | 1.21x | 6292 | MODERATE 47/100 | HIGH 62/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
