# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T02:21:41.518314+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46560198690
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 2729e72338adcdcfb6363ba54dfbc761a729586d (atomic ledger/results publication)
**Ledger generation:** 2525 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2044 | 99.618 | 69.770 | +2.13% | +2.97% | 7.41x | 0.3 | 2026-12-01T02:21:35.083923+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.002898 | 91.191 | 66.817 | +3.39% | +1.87% | 70.26x | 10.3 | 2026-12-01T02:21:35.083923+00:00 | Not calibrated | STRONG 96/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 24.938 | 89.187 | 66.156 | +2.31% | +1.61% | 4.92x | 10.0 | 2026-12-01T02:21:35.083923+00:00 | Not calibrated | STRONG 95/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1687.45 | 84.950 | 64.287 | +1.44% | +1.13% | 13.05x | 1.6 | 2026-12-01T02:21:35.083923+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SUI/USD | 0.6756 | 82.943 | 60.218 | +0.96% | +1.54% | 5.35x | 3.0 | 2026-12-01T02:21:35.083923+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 73.44 | 82.567 | 62.812 | +1.31% | +0.95% | 2.98x | 2.7 | 2026-12-01T02:21:35.083923+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | LINK/USD | 9.31064 | 82.212 | 61.738 | +1.20% | +1.09% | 2.58x | 3.4 | 2026-12-01T02:21:35.083923+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XDG/USD | 0.0601371 | 82.029 | 61.315 | +1.44% | +1.14% | 4.45x | 7.5 | 2026-12-01T02:21:35.083923+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ADA/USD | 0.150792 | 80.722 | 60.861 | +2.46% | +0.97% | 5.57x | 10.6 | 2026-12-01T02:21:35.083923+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 10 | XRP/USD | 0.95102 | 80.204 | 60.734 | +0.97% | +0.89% | 2.97x | 2.1 | 2026-12-01T02:21:35.083923+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | XTEN/USD | 0.14 | 79.515 | 81.851 | +5.34% | -2.64% | 2.09x | 14.3 | 2026-12-01T02:21:35.083923+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 12 | XBT/USD | 60223.5 | 76.525 | 61.806 | +1.15% | +0.89% | 2.03x | 2.5 | 2026-12-01T02:21:35.083923+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XTEN/USD | 81.851 | 0.14 | -2.64% | 2.09x |
| 2 | NEAR/USD | 69.770 | 3.2044 | +2.97% | 7.41x |
| 3 | PUMP/USD | 66.817 | 0.002898 | +1.87% | 70.26x |
| 4 | VVV/USD | 66.156 | 24.938 | +1.61% | 4.92x |
| 5 | ETH/USD | 64.287 | 1687.45 | +1.13% | 13.05x |
| 6 | SOL/USD | 62.812 | 73.44 | +0.95% | 2.98x |
| 7 | XBT/USD | 61.806 | 60223.5 | +0.89% | 2.03x |
| 8 | LINK/USD | 61.738 | 9.31064 | +1.09% | 2.58x |
| 9 | XDG/USD | 61.315 | 0.0601371 | +1.14% | 4.45x |
| 10 | ADA/USD | 60.861 | 0.150792 | +0.97% | 5.57x |
| 11 | XRP/USD | 60.734 | 0.95102 | +0.89% | 2.97x |
| 12 | SUI/USD | 60.218 | 0.6756 | +1.54% | 5.35x |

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

- Persisted scans: 2525; predictions: 22496; observations: 1530196.
- Matured sampled outcomes across 1/6/24/48h: 59133; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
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

**Writer:** 46560198690 · **Generation:** 2525 · **Legacy run:** 46560198690
**Main quote time:** 2026-12-01T02:21:41.518314+00:00 · **Legacy report time:** 2026-12-01T02:22:38.636342+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2044 | 99.62 | +2.97% | 7.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002898 | 91.19 | +1.87% | 70.26x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 24.938 | 89.19 | +1.61% | 4.92x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1687.45 | 84.95 | +1.13% | 13.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.6756 | 82.94 | +1.54% | 5.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 73.44 | 82.57 | +0.95% | 2.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | LINK/USD | 9.31064 | 82.21 | +1.09% | 2.58x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 8 | XDG/USD ⭐ | 0.0601371 | 82.03 | +1.14% | 4.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | ADA/USD ⭐ | 0.150792 | 80.72 | +0.97% | 5.57x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 10 | XRP/USD | 0.95102 | 80.20 | +0.89% | 2.97x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 11 | XTEN/USD | 0.14 | 79.52 | -2.64% | 2.09x | MODERATE 65/100 | VERY_HIGH 71/100 | Do nothing |
| 12 | XBT/USD ⭐ | 60223.5 | 76.52 | +0.89% | 2.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2152 | 96.47 | +2.97% | 7.41x | 14764 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002903 | 89.44 | +1.87% | 70.26x | 5497 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 25.093 | 85.17 | +1.61% | 4.92x | 9310 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | WLFI/USD | 0.0143 | 84.68 | +2.16% | 2.28x | 2734 | STRONG 87/100 | VERY_HIGH 72/100 | Watch |
| 5 | TRUMP/USD | 0.785 | 83.03 | +3.47% | 1.41x | 4629 | STRONG 82/100 | VERY_HIGH 76/100 | Watch |
| 6 | DRV/USD | 0.43294 | 78.69 | +0.25% | 1.88x | 6566 | STRONG 74/100 | HIGH 67/100 | Watch |
| 7 | ADA/USD ⭐ | 0.15108 | 78.32 | +0.97% | 5.57x | 7737 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | SUI/USD ⭐ | 0.679 | 76.31 | +1.54% | 5.35x | 6358 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | ETH/USD ⭐ | 1690.58 | 75.49 | +1.13% | 13.05x | 48752 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | XDG/USD ⭐ | 0.0603726 | 74.62 | +1.14% | 4.45x | 7901 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | SOL/USD ⭐ | 73.46 | 73.38 | +0.95% | 2.98x | 31265 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | XBT/USD ⭐ | 60332.5 | 72.90 | +0.89% | 2.03x | 164861 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, PUMP/USD, VVV/USD, ETH/USD, SUI/USD, SOL/USD, XDG/USD, ADA/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
