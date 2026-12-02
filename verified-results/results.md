# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T00:53:33.761368+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46782153922
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 0b2ee24c91211de1bb73e24c2850c82675077cca (atomic ledger/results publication)
**Ledger generation:** 2660 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLFI/USD | 0.01501 | 80.039 | 69.164 | +5.48% | +1.73% | 1.22x | 13.3 | 2026-12-02T00:53:26.958529+00:00 | Not calibrated | STRONG 70/100 | HIGH 68/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.8414 | 69.333 | 65.378 | +2.16% | +0.42% | 1.18x | 9.5 | 2026-12-02T00:53:26.958529+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XMR/USD | 390.19 | 66.350 | 55.185 | +0.52% | +0.45% | 1.89x | 6.9 | 2026-12-02T00:53:26.958529+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | AKE/USD | 0.0009542 | 60.256 | 41.456 | +2.45% | +0.76% | 4.01x | 21.4 | 2026-12-02T00:53:26.958529+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | TRX/USD | 0.289042 | 48.863 | 47.797 | +0.27% | +0.02% | 1.09x | 1.2 | 2026-12-02T00:53:26.958529+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 6 | LTC/USD | 42.98 | 48.529 | 49.807 | +0.37% | +0.12% | 0.81x | 4.7 | 2026-12-02T00:53:26.958529+00:00 | Not calibrated | WEAK 44/100 | HIGH 62/100 | Watch | WATCH |
| 7 | DRV/USD | 0.42709 | 46.844 | 49.114 | +2.33% | +0.41% | 0.57x | 13.3 | 2026-12-02T00:53:26.958529+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SKY/USD | 0.05101 | 43.456 | 34.759 | +0.45% | +0.16% | 1.79x | 7.8 | 2026-12-02T00:53:26.958529+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |
| 9 | BILL/USD | 0.004326 | 34.130 | 29.521 | +1.45% | +0.98% | 0.97x | 23.3 | 2026-12-02T00:53:26.958529+00:00 | Not calibrated | WEAK 37/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | STRK/USD | 0.02758 | 30.068 | 35.701 | +1.29% | +0.04% | 0.42x | 10.9 | 2026-12-02T00:53:26.958529+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | FLR/USD | 0.00488 | 25.864 | 25.732 | +0.31% | -0.14% | 1.08x | 16.4 | 2026-12-02T00:53:26.958529+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLFI/USD | 69.164 | 0.01501 | +1.73% | 1.22x |
| 2 | TRUMP/USD | 65.378 | 0.8414 | +0.42% | 1.18x |
| 3 | XMR/USD | 55.185 | 390.19 | +0.45% | 1.89x |
| 4 | LTC/USD | 49.807 | 42.98 | +0.12% | 0.81x |
| 5 | DRV/USD | 49.114 | 0.42709 | +0.41% | 0.57x |
| 6 | TRX/USD | 47.797 | 0.289042 | +0.02% | 1.09x |
| 7 | AKE/USD | 41.456 | 0.0009542 | +0.76% | 4.01x |
| 8 | STRK/USD | 35.701 | 0.02758 | +0.04% | 0.42x |
| 9 | SKY/USD | 34.759 | 0.05101 | +0.16% | 1.79x |
| 10 | BILL/USD | 29.521 | 0.004326 | +0.98% | 0.97x |
| 11 | FLR/USD | 25.732 | 0.00488 | -0.14% | 1.08x |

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

- Persisted scans: 2660; predictions: 24091; observations: 1612596.
- Matured sampled outcomes across 1/6/24/48h: 64882; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 261 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46782153922 · **Generation:** 2660 · **Legacy run:** 46782153922
**Main quote time:** 2026-12-02T00:53:33.761368+00:00 · **Legacy report time:** 2026-12-02T00:54:27.142159+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD | 0.01501 | 80.04 | +1.73% | 1.22x | STRONG 70/100 | HIGH 68/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8414 | 69.33 | +0.42% | 1.18x | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | XMR/USD ⭐ | 390.19 | 66.35 | +0.45% | 1.89x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 4 | AKE/USD ⭐ | 0.0009542 | 60.26 | +0.76% | 4.01x | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 5 | TRX/USD | 0.289042 | 48.86 | +0.02% | 1.09x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 6 | LTC/USD | 42.98 | 48.53 | +0.12% | 0.81x | WEAK 44/100 | HIGH 62/100 | Watch |
| 7 | DRV/USD | 0.42709 | 46.84 | +0.41% | 0.57x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 8 | SKY/USD ⭐ | 0.05101 | 43.46 | +0.16% | 1.79x | MODERATE 67/100 | HIGH 60/100 | Watch |
| 9 | BILL/USD | 0.004326 | 34.13 | +0.98% | 0.97x | WEAK 37/100 | EXTREME 86/100 | Do nothing |
| 10 | STRK/USD | 0.02758 | 30.07 | +0.04% | 0.42x | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | FLR/USD | 0.00488 | 25.86 | -0.14% | 1.08x | WEAK 18/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00095829 | 69.94 | +0.76% | 4.01x | 6967 | STRONG 90/100 | VERY_HIGH 72/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8425 | 66.54 | +0.42% | 1.18x | 15014 | STRONG 73/100 | HIGH 68/100 | Watch |
| 3 | XRP/USD | 0.94754 | 53.80 | +0.13% | 1.31x | 22600 | MODERATE 62/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD ⭐ | 390.85 | 51.39 | +0.45% | 1.89x | 10824 | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 5 | SKY/USD ⭐ | 0.05115 | 40.95 | +0.16% | 1.79x | 6226 | MODERATE 65/100 | HIGH 60/100 | Watch |

**Same-run overlap:** TRUMP/USD, XMR/USD, AKE/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
