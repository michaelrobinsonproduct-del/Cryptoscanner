# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T00:23:15.379835+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46777886494
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** ff7b721a01f2c183d91dd47b9e43f31677c6a4e0 (atomic ledger/results publication)
**Ledger generation:** 2657 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8261 | 63.920 | 55.915 | +0.30% | +1.05% | 1.28x | 2.4 | 2026-12-02T00:23:09.255378+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 2 | DRV/USD | 0.42583 | 62.386 | 48.539 | +2.03% | +1.14% | 1.81x | 10.3 | 2026-12-02T00:23:09.255378+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 42.93 | 56.674 | 50.136 | +0.26% | +0.19% | 1.56x | 2.3 | 2026-12-02T00:23:09.255378+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 4 | WLFI/USD | 0.01444 | 53.685 | 37.151 | +1.48% | +1.69% | 1.81x | 20.8 | 2026-12-02T00:23:09.255378+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 5 | JUP/USD | 0.23904 | 48.974 | 37.651 | +0.26% | +0.10% | 2.08x | 8.4 | 2026-12-02T00:23:09.255378+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.05142 | 39.360 | 35.871 | +0.31% | +0.39% | 1.15x | 3.9 | 2026-12-02T00:23:09.255378+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 7 | LUNA/USD | 4.791e-05 | 38.080 | 36.054 | +0.84% | +0.55% | 0.93x | 2.1 | 2026-12-02T00:23:09.255378+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.05212 | 36.148 | 35.300 | +0.37% | +0.44% | 0.86x | 9.6 | 2026-12-02T00:23:09.255378+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 55.915 | 0.8261 | +1.05% | 1.28x |
| 2 | LTC/USD | 50.136 | 42.93 | +0.19% | 1.56x |
| 3 | DRV/USD | 48.539 | 0.42583 | +1.14% | 1.81x |
| 4 | JUP/USD | 37.651 | 0.23904 | +0.10% | 2.08x |
| 5 | WLFI/USD | 37.151 | 0.01444 | +1.69% | 1.81x |
| 6 | LUNA/USD | 36.054 | 4.791e-05 | +0.55% | 0.93x |
| 7 | HBAR/USD | 35.871 | 0.05142 | +0.39% | 1.15x |
| 8 | NIGHT/USD | 35.300 | 0.05212 | +0.44% | 0.86x |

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

- Persisted scans: 2657; predictions: 24062; observations: 1610763.
- Matured sampled outcomes across 1/6/24/48h: 64758; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 260 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46777886494 · **Generation:** 2657 · **Legacy run:** 46777886494
**Main quote time:** 2026-12-02T00:23:15.379835+00:00 · **Legacy report time:** 2026-12-02T00:24:21.538107+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8261 | 63.92 | +1.05% | 1.28x | STRONG 77/100 | HIGH 55/100 | Watch |
| 2 | DRV/USD ⭐ | 0.42583 | 62.39 | +1.14% | 1.81x | STRONG 81/100 | HIGH 61/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 42.93 | 56.67 | +0.19% | 1.56x | STRONG 73/100 | HIGH 55/100 | Watch |
| 4 | WLFI/USD ⭐ | 0.01444 | 53.69 | +1.69% | 1.81x | STRONG 72/100 | HIGH 67/100 | Watch |
| 5 | JUP/USD ⭐ | 0.23904 | 48.97 | +0.10% | 2.08x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | HBAR/USD ⭐ | 0.05142 | 39.36 | +0.39% | 1.15x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 7 | LUNA/USD | 4.791e-05 | 38.08 | +0.55% | 0.93x | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |
| 8 | NIGHT/USD | 0.05212 | 36.15 | +0.44% | 0.86x | MODERATE 48/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD ⭐ | 0.01453 | 59.96 | +1.69% | 1.81x | 8203 | STRONG 75/100 | HIGH 67/100 | Consider small entry |
| 2 | DRV/USD ⭐ | 0.42583 | 58.75 | +1.14% | 1.81x | 3927 | STRONG 79/100 | HIGH 61/100 | Consider small entry |
| 3 | TRUMP/USD ⭐ | 0.8283 | 53.46 | +1.05% | 1.28x | 14874 | STRONG 72/100 | HIGH 55/100 | Watch |
| 4 | LTC/USD ⭐ | 42.93 | 45.26 | +0.19% | 1.56x | 11485 | MODERATE 68/100 | HIGH 55/100 | Watch |
| 5 | VVV/USD | 24.995 | 42.27 | +0.30% | 2.22x | 7985 | STRONG 76/100 | HIGH 55/100 | Watch |
| 6 | HBAR/USD ⭐ | 0.05143 | 42.26 | +0.39% | 1.15x | 4524 | MODERATE 66/100 | HIGH 67/100 | Watch |
| 7 | JUP/USD ⭐ | 0.23876 | 34.37 | +0.10% | 2.08x | 4178 | MODERATE 67/100 | HIGH 61/100 | Watch |

**Same-run overlap:** TRUMP/USD, DRV/USD, LTC/USD, WLFI/USD, JUP/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
