# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T23:48:23.881996+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46997344643
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 4471ce079ddf13eb69fee99e871a65c3d77b16a0 (atomic ledger/results publication)
**Ledger generation:** 2790 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00912 | 72.423 | 80.502 | +5.80% | -0.11% | 0.25x | 11.0 | 2026-12-02T23:48:17.322900+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | PONS/USD | 0.1222 | 68.423 | 66.522 | +5.62% | +1.41% | 0.49x | 8.2 | 2026-12-02T23:48:17.322900+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | FIGHT/USD | 0.02711 | 67.416 | 80.434 | +8.40% | -0.78% | 0.09x | 22.2 | 2026-12-02T23:48:17.322900+00:00 | Not calibrated | WEAK 29/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | PNUT/USD | 0.02949 | 59.716 | 65.696 | +6.62% | +0.03% | 0.39x | 20.4 | 2026-12-02T23:48:17.322900+00:00 | Not calibrated | WEAK 40/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | XAUT/USD | 3640.4 | 57.573 | 42.888 | +1.42% | -0.06% | 6.25x | 0.3 | 2026-12-02T23:48:17.322900+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 6 | SENT/USD | 0.025977 | 53.815 | 37.678 | +1.29% | +0.23% | 26.29x | 6.2 | 2026-12-02T23:48:17.322900+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 7 | TRX/USD | 0.290983 | 47.313 | 44.880 | +0.94% | -0.01% | 1.25x | 0.5 | 2026-12-02T23:48:17.322900+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.07527 | 44.976 | 34.827 | +0.35% | +0.04% | 2.00x | 6.6 | 2026-12-02T23:48:17.322900+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |
| 9 | BCH/USD | 213.72 | 34.210 | 38.659 | +0.65% | +0.37% | 0.37x | 1.4 | 2026-12-02T23:48:17.322900+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | SYRUP/USD | 0.07496 | 24.538 | 18.778 | +0.71% | +0.00% | 1.58x | 34.7 | 2026-12-02T23:48:17.322900+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 80.502 | 0.00912 | -0.11% | 0.25x |
| 2 | FIGHT/USD | 80.434 | 0.02711 | -0.78% | 0.09x |
| 3 | PONS/USD | 66.522 | 0.1222 | +1.41% | 0.49x |
| 4 | PNUT/USD | 65.696 | 0.02949 | +0.03% | 0.39x |
| 5 | TRX/USD | 44.880 | 0.290983 | -0.01% | 1.25x |
| 6 | XAUT/USD | 42.888 | 3640.4 | -0.06% | 6.25x |
| 7 | BCH/USD | 38.659 | 213.72 | +0.37% | 0.37x |
| 8 | SENT/USD | 37.678 | 0.025977 | +0.23% | 26.29x |
| 9 | CC/USD | 34.827 | 0.07527 | +0.04% | 2.00x |
| 10 | SYRUP/USD | 18.778 | 0.07496 | +0.00% | 1.58x |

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

- Persisted scans: 2790; predictions: 25535; observations: 1691989.
- Matured sampled outcomes across 1/6/24/48h: 70900; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 354 (sampled only; not a success-rate estimate).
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

**Writer:** 46997344643 · **Generation:** 2790 · **Legacy run:** 46997344643
**Main quote time:** 2026-12-02T23:48:23.881996+00:00 · **Legacy report time:** 2026-12-02T23:49:24.573845+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00912 | 72.42 | -0.11% | 0.25x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 2 | PONS/USD | 0.1222 | 68.42 | +1.41% | 0.49x | MODERATE 64/100 | VERY_HIGH 82/100 | Watch |
| 3 | FIGHT/USD | 0.02711 | 67.42 | -0.78% | 0.09x | WEAK 29/100 | EXTREME 88/100 | Do nothing |
| 4 | PNUT/USD | 0.02949 | 59.72 | +0.03% | 0.39x | WEAK 40/100 | EXTREME 94/100 | Do nothing |
| 5 | XAUT/USD | 3640.4 | 57.57 | -0.06% | 6.25x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 6 | SENT/USD ⭐ | 0.025977 | 53.82 | +0.23% | 26.29x | STRONG 92/100 | HIGH 60/100 | Consider small entry |
| 7 | TRX/USD | 0.290983 | 47.31 | -0.01% | 1.25x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 8 | CC/USD | 0.07527 | 44.98 | +0.04% | 2.00x | MODERATE 57/100 | HIGH 60/100 | Watch |
| 9 | BCH/USD | 213.72 | 34.21 | +0.37% | 0.37x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 10 | SYRUP/USD | 0.07496 | 24.54 | +0.00% | 1.58x | WEAK 37/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.025982 | 52.47 | +0.23% | 26.29x | 7228 | STRONG 91/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
