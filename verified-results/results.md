# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T00:33:14.269215+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46779335102
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 31e86ca5e7eb64fd1d13adeda5527af183b59267 (atomic ledger/results publication)
**Ledger generation:** 2658 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8342 | 70.895 | 61.011 | +1.29% | +1.29% | 1.34x | 6.0 | 2026-12-02T00:33:09.169677+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 389.44 | 69.168 | 54.849 | +0.33% | -0.14% | 2.58x | 4.9 | 2026-12-02T00:33:09.169677+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DRV/USD | 0.42549 | 60.100 | 44.613 | +1.95% | +0.80% | 2.15x | 17.2 | 2026-12-02T00:33:09.169677+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | WLFI/USD | 0.01447 | 55.516 | 45.587 | +1.69% | +0.84% | 1.57x | 6.9 | 2026-12-02T00:33:09.169677+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LTC/USD | 42.96 | 49.070 | 50.688 | +0.33% | -0.09% | 0.88x | 2.3 | 2026-12-02T00:33:09.169677+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | FLR/USD | 0.00488 | 36.711 | 24.709 | +0.31% | +0.21% | 2.10x | 18.4 | 2026-12-02T00:33:09.169677+00:00 | Not calibrated | MODERATE 68/100 | HIGH 66/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 2.8526 | 26.203 | 30.184 | +0.50% | +0.45% | 0.38x | 17.6 | 2026-12-02T00:33:09.169677+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 61.011 | 0.8342 | +1.29% | 1.34x |
| 2 | XMR/USD | 54.849 | 389.44 | -0.14% | 2.58x |
| 3 | LTC/USD | 50.688 | 42.96 | -0.09% | 0.88x |
| 4 | WLFI/USD | 45.587 | 0.01447 | +0.84% | 1.57x |
| 5 | DRV/USD | 44.613 | 0.42549 | +0.80% | 2.15x |
| 6 | PIEVERSE/USD | 30.184 | 2.8526 | +0.45% | 0.38x |
| 7 | FLR/USD | 24.709 | 0.00488 | +0.21% | 2.10x |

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

- Persisted scans: 2658; predictions: 24069; observations: 1611374.
- Matured sampled outcomes across 1/6/24/48h: 64806; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 260 (sampled only; not a success-rate estimate).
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

**Writer:** 46779335102 · **Generation:** 2658 · **Legacy run:** 46779335102
**Main quote time:** 2026-12-02T00:33:14.269215+00:00 · **Legacy report time:** 2026-12-02T00:34:25.870868+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8342 | 70.90 | +1.29% | 1.34x | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD | 389.44 | 69.17 | -0.14% | 2.58x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | DRV/USD ⭐ | 0.42549 | 60.10 | +0.80% | 2.15x | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 4 | WLFI/USD ⭐ | 0.01447 | 55.52 | +0.84% | 1.57x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 5 | LTC/USD | 42.96 | 49.07 | -0.09% | 0.88x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 6 | FLR/USD | 0.00488 | 36.71 | +0.21% | 2.10x | MODERATE 68/100 | HIGH 66/100 | Watch |
| 7 | PIEVERSE/USD | 2.8526 | 26.20 | +0.45% | 0.38x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD ⭐ | 0.01456 | 59.01 | +0.84% | 1.57x | 8268 | STRONG 75/100 | HIGH 67/100 | Consider small entry |
| 2 | DRV/USD ⭐ | 0.42549 | 58.10 | +0.80% | 2.15x | 3929 | STRONG 89/100 | HIGH 61/100 | Consider small entry |
| 3 | TRUMP/USD ⭐ | 0.8294 | 50.70 | +1.29% | 1.34x | 14939 | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | CLOUD/USD | 0.062 | 48.72 | +4.16% | 5.55x | 10985 | MODERATE 64/100 | EXTREME 99/100 | Do nothing |
| 5 | MON/USD | 0.00864 | 34.29 | +0.82% | 1.78x | 5519 | MODERATE 57/100 | HIGH 66/100 | Watch |

**Same-run overlap:** TRUMP/USD, DRV/USD, WLFI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
