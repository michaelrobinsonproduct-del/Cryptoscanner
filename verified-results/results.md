# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T04:02:47.261724+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46806593747
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 86ec755213548c342c1458c8370a4b9b67648eea (atomic ledger/results publication)
**Ledger generation:** 2679 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0588954 | 69.669 | 54.528 | +0.37% | +0.12% | 2.45x | 1.5 | 2026-12-02T04:02:40.409130+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 397.04 | 60.504 | 62.307 | +2.29% | +0.79% | 0.42x | 17.4 | 2026-12-02T04:02:40.409130+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ATOM/USD | 1.1903 | 53.434 | 36.539 | +1.41% | +0.38% | 4.02x | 12.6 | 2026-12-02T04:02:40.409130+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 4 | LTC/USD | 43.15 | 51.851 | 53.434 | +0.77% | +0.21% | 0.74x | 2.3 | 2026-12-02T04:02:40.409130+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | WLFI/USD | 0.01472 | 50.472 | 53.998 | +3.44% | +0.34% | 0.48x | 13.6 | 2026-12-02T04:02:40.409130+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SKY/USD | 0.05224 | 49.137 | 50.385 | +2.88% | +0.38% | 0.68x | 9.6 | 2026-12-02T04:02:40.409130+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | W/USD | 0.009043 | 46.072 | 37.722 | +1.28% | +0.35% | 1.66x | 6.6 | 2026-12-02T04:02:40.409130+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 8 | OP/USD | 0.07239 | 40.809 | 34.657 | +0.51% | +0.64% | 1.30x | 4.1 | 2026-12-02T04:02:40.409130+00:00 | Not calibrated | MODERATE 55/100 | HIGH 60/100 | Watch | WATCH |
| 9 | TRX/USD | 0.289622 | 37.077 | 45.544 | +0.47% | +0.08% | 0.11x | 1.5 | 2026-12-02T04:02:40.409130+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | BASED/USD | 0.04399 | 35.179 | 37.443 | +1.73% | -0.09% | 0.82x | 11.4 | 2026-12-02T04:02:40.409130+00:00 | Not calibrated | WEAK 18/100 | EXTREME 86/100 | Do nothing | WATCH |
| 11 | TON/USD | 0.98 | 34.249 | 36.466 | +1.03% | +0.72% | 0.42x | 10.2 | 2026-12-02T04:02:40.409130+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | EUL/USD | 1.2237 | 9.032 | 20.192 | +0.25% | -0.92% | 0.34x | 30.9 | 2026-12-02T04:02:40.409130+00:00 | Not calibrated | WEAK 0/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 62.307 | 397.04 | +0.79% | 0.42x |
| 2 | XDG/USD | 54.528 | 0.0588954 | +0.12% | 2.45x |
| 3 | WLFI/USD | 53.998 | 0.01472 | +0.34% | 0.48x |
| 4 | LTC/USD | 53.434 | 43.15 | +0.21% | 0.74x |
| 5 | SKY/USD | 50.385 | 0.05224 | +0.38% | 0.68x |
| 6 | TRX/USD | 45.544 | 0.289622 | +0.08% | 0.11x |
| 7 | W/USD | 37.722 | 0.009043 | +0.35% | 1.66x |
| 8 | BASED/USD | 37.443 | 0.04399 | -0.09% | 0.82x |
| 9 | ATOM/USD | 36.539 | 1.1903 | +0.38% | 4.02x |
| 10 | TON/USD | 36.466 | 0.98 | +0.72% | 0.42x |
| 11 | OP/USD | 34.657 | 0.07239 | +0.64% | 1.30x |
| 12 | EUL/USD | 20.192 | 1.2237 | -0.92% | 0.34x |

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

- Persisted scans: 2679; predictions: 24260; observations: 1624205.
- Matured sampled outcomes across 1/6/24/48h: 65614; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 271 (sampled only; not a success-rate estimate).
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

**Writer:** 46806593747 · **Generation:** 2679 · **Legacy run:** 46806593747
**Main quote time:** 2026-12-02T04:02:47.261724+00:00 · **Legacy report time:** 2026-12-02T04:03:46.562072+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0588954 | 69.67 | +0.12% | 2.45x | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD | 397.04 | 60.50 | +0.79% | 0.42x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |
| 3 | ATOM/USD ⭐ | 1.1903 | 53.43 | +0.38% | 4.02x | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 4 | LTC/USD | 43.15 | 51.85 | +0.21% | 0.74x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 5 | WLFI/USD | 0.01472 | 50.47 | +0.34% | 0.48x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 6 | SKY/USD | 0.05224 | 49.14 | +0.38% | 0.68x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |
| 7 | W/USD | 0.009043 | 46.07 | +0.35% | 1.66x | MODERATE 68/100 | HIGH 60/100 | Watch |
| 8 | OP/USD | 0.07239 | 40.81 | +0.64% | 1.30x | MODERATE 55/100 | HIGH 60/100 | Watch |
| 9 | TRX/USD | 0.289622 | 37.08 | +0.08% | 0.11x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 10 | BASED/USD | 0.04399 | 35.18 | -0.09% | 0.82x | WEAK 18/100 | EXTREME 86/100 | Do nothing |
| 11 | TON/USD | 0.98 | 34.25 | +0.72% | 0.42x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |
| 12 | EUL/USD | 1.2237 | 9.03 | -0.92% | 0.34x | WEAK 0/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BERA/USD | 0.0829 | 72.66 | +0.24% | 1.23x | 2766 | MODERATE 61/100 | VERY_HIGH 79/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0589245 | 61.70 | +0.12% | 2.45x | 6616 | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD | 1664.43 | 60.02 | +0.19% | 2.39x | 46663 | STRONG 75/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 59816 | 57.26 | +0.13% | 1.32x | 154836 | MODERATE 64/100 | HIGH 55/100 | Watch |
| 5 | ATOM/USD ⭐ | 1.1903 | 48.17 | +0.38% | 4.02x | 2444 | STRONG 84/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** XDG/USD, ATOM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
