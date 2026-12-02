# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T11:23:22.938698+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46870076633
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** e4c9045440ba57c668fa4367d8f4660024ea1799 (atomic ledger/results publication)
**Ledger generation:** 2721 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FIGHT/USD | 0.02749 | 88.545 | 78.292 | +9.92% | +3.24% | 0.40x | 36.6 | 2026-12-02T11:23:15.181697+00:00 | Not calibrated | MODERATE 59/100 | EXTREME 92/100 | Do nothing | WATCH |
| 2 | PIEVERSE/USD | 3.0901 | 69.832 | 73.732 | +8.87% | -2.10% | 1.66x | 25.0 | 2026-12-02T11:23:15.181697+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 3 | SUI/USD | 0.6691 | 68.676 | 52.928 | +0.27% | +0.15% | 9.26x | 3.0 | 2026-12-02T11:23:15.181697+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | QNT/USD | 148.79 | 66.706 | 61.648 | +3.76% | +0.31% | 1.35x | 6.7 | 2026-12-02T11:23:15.181697+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TRX/USD | 0.293349 | 65.190 | 51.061 | +1.76% | -0.01% | 2.42x | 0.4 | 2026-12-02T11:23:15.181697+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XDG/USD | 0.058925 | 64.897 | 52.517 | +0.42% | +0.15% | 2.17x | 4.6 | 2026-12-02T11:23:15.181697+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 7 | MON/USD | 0.00961 | 61.709 | 77.699 | +11.48% | -2.28% | 0.54x | 20.8 | 2026-12-02T11:23:15.181697+00:00 | Not calibrated | WEAK 26/100 | EXTREME 92/100 | Do nothing | WATCH |
| 8 | LINK/USD | 8.93262 | 56.999 | 53.913 | +0.30% | +0.02% | 1.30x | 2.3 | 2026-12-02T11:23:15.181697+00:00 | Not calibrated | MODERATE 53/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1672 | 54.203 | 59.330 | +0.62% | -0.04% | 0.51x | 0.1 | 2026-12-02T11:23:15.181697+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SPX/USD | 0.2777 | 43.964 | 25.169 | +0.43% | +0.76% | 109.00x | 18.0 | 2026-12-02T11:23:15.181697+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | ICNT/USD | 0.2901 | 43.833 | 51.568 | +4.35% | +0.14% | 0.16x | 24.2 | 2026-12-02T11:23:15.181697+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3622.3 | 30.704 | 39.161 | +0.92% | +0.03% | 0.14x | 0.3 | 2026-12-02T11:23:15.181697+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FIGHT/USD | 78.292 | 0.02749 | +3.24% | 0.40x |
| 2 | MON/USD | 77.699 | 0.00961 | -2.28% | 0.54x |
| 3 | PIEVERSE/USD | 73.732 | 3.0901 | -2.10% | 1.66x |
| 4 | QNT/USD | 61.648 | 148.79 | +0.31% | 1.35x |
| 5 | ETH/USD | 59.330 | 1672 | -0.04% | 0.51x |
| 6 | LINK/USD | 53.913 | 8.93262 | +0.02% | 1.30x |
| 7 | SUI/USD | 52.928 | 0.6691 | +0.15% | 9.26x |
| 8 | XDG/USD | 52.517 | 0.058925 | +0.15% | 2.17x |
| 9 | ICNT/USD | 51.568 | 0.2901 | +0.14% | 0.16x |
| 10 | TRX/USD | 51.061 | 0.293349 | -0.01% | 2.42x |
| 11 | XAUT/USD | 39.161 | 3622.3 | +0.03% | 0.14x |
| 12 | SPX/USD | 25.169 | 0.2777 | +0.76% | 109.00x |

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

- Persisted scans: 2721; predictions: 24718; observations: 1649867.
- Matured sampled outcomes across 1/6/24/48h: 67571; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 304 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46870076633 · **Generation:** 2721 · **Legacy run:** 46870076633
**Main quote time:** 2026-12-02T11:23:22.938698+00:00 · **Legacy report time:** 2026-12-02T11:24:20.641921+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.02749 | 88.55 | +3.24% | 0.40x | MODERATE 59/100 | EXTREME 92/100 | Do nothing |
| 2 | PIEVERSE/USD | 3.0901 | 69.83 | -2.10% | 1.66x | MODERATE 45/100 | VERY_HIGH 77/100 | Do nothing |
| 3 | SUI/USD ⭐ | 0.6691 | 68.68 | +0.15% | 9.26x | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | QNT/USD ⭐ | 148.79 | 66.71 | +0.31% | 1.35x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | TRX/USD | 0.293349 | 65.19 | -0.01% | 2.42x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | XDG/USD ⭐ | 0.058925 | 64.90 | +0.15% | 2.17x | STRONG 87/100 | HIGH 55/100 | Watch |
| 7 | MON/USD | 0.00961 | 61.71 | -2.28% | 0.54x | WEAK 26/100 | EXTREME 92/100 | Do nothing |
| 8 | LINK/USD | 8.93262 | 57.00 | +0.02% | 1.30x | MODERATE 53/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD | 1672 | 54.20 | -0.04% | 0.51x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SPX/USD | 0.2777 | 43.96 | +0.76% | 109.00x | STRONG 72/100 | VERY_HIGH 73/100 | Watch |
| 11 | ICNT/USD | 0.2901 | 43.83 | +0.14% | 0.16x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 12 | XAUT/USD | 3622.3 | 30.70 | +0.03% | 0.14x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 148.99 | 76.34 | +0.31% | 1.35x | 6090 | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | SUI/USD ⭐ | 0.6691 | 56.23 | +0.15% | 9.26x | 5033 | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0589539 | 54.42 | +0.15% | 2.17x | 6565 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SUI/USD, QNT/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
