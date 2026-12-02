# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T03:12:57.596033+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46800472527
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** d8937c5ad256feec538d6da805a797612529d28f (atomic ledger/results publication)
**Ledger generation:** 2674 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 389.78 | 64.537 | 51.875 | +0.41% | -0.21% | 2.37x | 12.1 | 2026-12-02T03:12:49.331106+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 2 | TRX/USD | 0.28949 | 62.167 | 46.207 | +0.42% | +0.19% | 5.05x | 0.0 | 2026-12-02T03:12:49.331106+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XBT/USD | 59786.2 | 60.202 | 56.751 | +0.25% | +0.20% | 1.24x | 0.0 | 2026-12-02T03:12:49.331106+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0588323 | 50.364 | 55.235 | +0.26% | +0.11% | 0.46x | 0.1 | 2026-12-02T03:12:49.331106+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LTC/USD | 43.05 | 49.861 | 51.978 | +0.54% | +0.09% | 0.74x | 2.3 | 2026-12-02T03:12:49.331106+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | BASED/USD | 0.04457 | 47.760 | 46.941 | +3.08% | +0.45% | 0.86x | 11.2 | 2026-12-02T03:12:49.331106+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 2.8985 | 43.723 | 44.799 | +2.12% | -2.15% | 1.97x | 11.7 | 2026-12-02T03:12:49.331106+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | BERA/USD | 0.0818 | 43.003 | 51.254 | +3.68% | -0.37% | 0.36x | 12.1 | 2026-12-02T03:12:49.331106+00:00 | Not calibrated | WEAK 22/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | TON/USD | 0.974 | 30.259 | 32.074 | +0.41% | +0.00% | 0.82x | 10.3 | 2026-12-02T03:12:49.331106+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | WLFI/USD | 0.01461 | 29.313 | 38.235 | +2.67% | -0.47% | 0.34x | 34.2 | 2026-12-02T03:12:49.331106+00:00 | Not calibrated | WEAK 10/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 56.751 | 59786.2 | +0.20% | 1.24x |
| 2 | XDG/USD | 55.235 | 0.0588323 | +0.11% | 0.46x |
| 3 | LTC/USD | 51.978 | 43.05 | +0.09% | 0.74x |
| 4 | XMR/USD | 51.875 | 389.78 | -0.21% | 2.37x |
| 5 | BERA/USD | 51.254 | 0.0818 | -0.37% | 0.36x |
| 6 | BASED/USD | 46.941 | 0.04457 | +0.45% | 0.86x |
| 7 | TRX/USD | 46.207 | 0.28949 | +0.19% | 5.05x |
| 8 | PIEVERSE/USD | 44.799 | 2.8985 | -2.15% | 1.97x |
| 9 | WLFI/USD | 38.235 | 0.01461 | -0.47% | 0.34x |
| 10 | TON/USD | 32.074 | 0.974 | +0.00% | 0.82x |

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

- Persisted scans: 2674; predictions: 24205; observations: 1621150.
- Matured sampled outcomes across 1/6/24/48h: 65395; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 266 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46800472527 · **Generation:** 2674 · **Legacy run:** 46800472527
**Main quote time:** 2026-12-02T03:12:57.596033+00:00 · **Legacy report time:** 2026-12-02T03:13:51.040672+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 389.78 | 64.54 | -0.21% | 2.37x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 2 | TRX/USD ⭐ | 0.28949 | 62.17 | +0.19% | 5.05x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 59786.2 | 60.20 | +0.20% | 1.24x | STRONG 75/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD | 0.0588323 | 50.36 | +0.11% | 0.46x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 5 | LTC/USD | 43.05 | 49.86 | +0.09% | 0.74x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 6 | BASED/USD | 0.04457 | 47.76 | +0.45% | 0.86x | MODERATE 49/100 | VERY_HIGH 80/100 | Watch |
| 7 | PIEVERSE/USD | 2.8985 | 43.72 | -2.15% | 1.97x | WEAK 37/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | BERA/USD | 0.0818 | 43.00 | -0.37% | 0.36x | WEAK 22/100 | EXTREME 94/100 | Do nothing |
| 9 | TON/USD | 0.974 | 30.26 | +0.00% | 0.82x | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | WLFI/USD | 0.01461 | 29.31 | -0.47% | 0.34x | WEAK 10/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRX/USD ⭐ | 0.289361 | 57.23 | +0.19% | 5.05x | 5326 | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD | 8.91664 | 57.08 | +0.18% | 65.36x | 6763 | STRONG 74/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 59755.2 | 55.94 | +0.20% | 1.24x | 155582 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TRX/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
