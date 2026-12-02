# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T03:53:12.028900+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46805397884
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 5bd280ee1f545c7a7a061d4002a1d81c86d77ef7 (atomic ledger/results publication)
**Ledger generation:** 2678 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 393.16 | 75.531 | 61.456 | +1.29% | +0.29% | 2.26x | 5.1 | 2026-12-02T03:53:03.968421+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0589208 | 66.773 | 56.211 | +0.41% | +0.34% | 1.89x | 0.2 | 2026-12-02T03:53:03.968421+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LTC/USD | 43.14 | 52.864 | 52.187 | +0.75% | +0.30% | 0.92x | 4.6 | 2026-12-02T03:53:03.968421+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 4 | WLFI/USD | 0.01471 | 47.350 | 53.490 | +3.37% | -0.54% | 0.66x | 13.6 | 2026-12-02T03:53:03.968421+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | TRX/USD | 0.289583 | 43.001 | 46.191 | +0.45% | +0.09% | 0.64x | 0.0 | 2026-12-02T03:53:03.968421+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ATOM/USD | 1.1889 | 42.767 | 36.093 | +1.29% | +0.09% | 1.62x | 11.8 | 2026-12-02T03:53:03.968421+00:00 | Not calibrated | MODERATE 51/100 | HIGH 66/100 | Watch | WATCH |
| 7 | RE/USD | 0.21629 | 38.484 | 37.161 | +3.04% | +0.85% | 0.71x | 31.0 | 2026-12-02T03:53:03.968421+00:00 | Not calibrated | WEAK 39/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | W/USD | 0.009008 | 35.174 | 34.951 | +0.88% | +0.20% | 0.92x | 6.7 | 2026-12-02T03:53:03.968421+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 9 | BASED/USD | 0.04399 | 32.623 | 32.896 | +1.73% | -0.47% | 1.21x | 20.5 | 2026-12-02T03:53:03.968421+00:00 | Not calibrated | WEAK 16/100 | EXTREME 92/100 | Do nothing | WATCH |
| 10 | TON/USD | 0.974 | 24.213 | 32.077 | +0.41% | +0.31% | 0.06x | 10.3 | 2026-12-02T03:53:03.968421+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 61.456 | 393.16 | +0.29% | 2.26x |
| 2 | XDG/USD | 56.211 | 0.0589208 | +0.34% | 1.89x |
| 3 | WLFI/USD | 53.490 | 0.01471 | -0.54% | 0.66x |
| 4 | LTC/USD | 52.187 | 43.14 | +0.30% | 0.92x |
| 5 | TRX/USD | 46.191 | 0.289583 | +0.09% | 0.64x |
| 6 | RE/USD | 37.161 | 0.21629 | +0.85% | 0.71x |
| 7 | ATOM/USD | 36.093 | 1.1889 | +0.09% | 1.62x |
| 8 | W/USD | 34.951 | 0.009008 | +0.20% | 0.92x |
| 9 | BASED/USD | 32.896 | 0.04399 | -0.47% | 1.21x |
| 10 | TON/USD | 32.077 | 0.974 | +0.31% | 0.06x |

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

- Persisted scans: 2678; predictions: 24248; observations: 1623594.
- Matured sampled outcomes across 1/6/24/48h: 65571; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 270 (sampled only; not a success-rate estimate).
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

**Writer:** 46805397884 · **Generation:** 2678 · **Legacy run:** 46805397884
**Main quote time:** 2026-12-02T03:53:12.028900+00:00 · **Legacy report time:** 2026-12-02T03:54:25.738397+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 393.16 | 75.53 | +0.29% | 2.26x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0589208 | 66.77 | +0.34% | 1.89x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD | 43.14 | 52.86 | +0.30% | 0.92x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 4 | WLFI/USD | 0.01471 | 47.35 | -0.54% | 0.66x | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | TRX/USD | 0.289583 | 43.00 | +0.09% | 0.64x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 6 | ATOM/USD ⭐ | 1.1889 | 42.77 | +0.09% | 1.62x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 7 | RE/USD | 0.21629 | 38.48 | +0.85% | 0.71x | WEAK 39/100 | EXTREME 94/100 | Do nothing |
| 8 | W/USD | 0.009008 | 35.17 | +0.20% | 0.92x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 9 | BASED/USD | 0.04399 | 32.62 | -0.47% | 1.21x | WEAK 16/100 | EXTREME 92/100 | Do nothing |
| 10 | TON/USD | 0.974 | 24.21 | +0.31% | 0.06x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0589023 | 59.01 | +0.34% | 1.89x | 6671 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 393.14 | 58.28 | +0.29% | 2.26x | 11193 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD | 59793.9 | 57.47 | +0.29% | 1.36x | 154861 | STRONG 74/100 | HIGH 55/100 | Watch |
| 4 | ATOM/USD ⭐ | 1.1889 | 40.26 | +0.09% | 1.62x | 2433 | MODERATE 60/100 | HIGH 66/100 | Watch |

**Same-run overlap:** XMR/USD, XDG/USD, ATOM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
