# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T07:53:21.881971+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46835849421
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** f084217518745a96cdcad3f5f76f6a899b649459 (atomic ledger/results publication)
**Ledger generation:** 2702 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.05951 | 78.711 | 61.276 | +1.41% | +0.49% | 4.58x | 0.6 | 2026-12-02T07:53:13.950779+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00942 | 70.542 | 75.270 | +9.28% | +0.75% | 0.15x | 21.3 | 2026-12-02T07:53:13.950779+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ETH/USD | 1672.94 | 63.815 | 59.726 | +0.68% | +0.52% | 1.15x | 0.1 | 2026-12-02T07:53:13.950779+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XBT/USD | 60023.6 | 63.132 | 59.538 | +0.65% | +0.42% | 1.15x | 0.0 | 2026-12-02T07:53:13.950779+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XMR/USD | 392.08 | 58.845 | 56.949 | +1.01% | -0.10% | 1.24x | 10.2 | 2026-12-02T07:53:13.950779+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | SOL/USD | 72.65 | 58.384 | 56.632 | +0.33% | +0.40% | 0.97x | 1.4 | 2026-12-02T07:53:13.950779+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 7 | QNT/USD | 148.93 | 55.959 | 62.038 | +3.86% | +0.69% | 0.05x | 5.4 | 2026-12-02T07:53:13.950779+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XAUT/USD | 3603.6 | 52.631 | 37.020 | +0.40% | +0.12% | 9.76x | 0.6 | 2026-12-02T07:53:13.950779+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6701 | 48.827 | 55.528 | +0.42% | +0.40% | 0.13x | 1.5 | 2026-12-02T07:53:13.950779+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.290441 | 39.428 | 47.416 | +0.75% | +0.04% | 0.18x | 0.0 | 2026-12-02T07:53:13.950779+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 567.91 | 35.775 | 38.658 | +0.41% | +0.43% | 0.50x | 2.3 | 2026-12-02T07:53:13.950779+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SPX/USD | 0.2772 | 18.857 | 25.778 | +0.25% | +0.25% | 0.18x | 14.4 | 2026-12-02T07:53:13.950779+00:00 | Not calibrated | WEAK 34/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 75.270 | 0.00942 | +0.75% | 0.15x |
| 2 | QNT/USD | 62.038 | 148.93 | +0.69% | 0.05x |
| 3 | XDG/USD | 61.276 | 0.05951 | +0.49% | 4.58x |
| 4 | ETH/USD | 59.726 | 1672.94 | +0.52% | 1.15x |
| 5 | XBT/USD | 59.538 | 60023.6 | +0.42% | 1.15x |
| 6 | XMR/USD | 56.949 | 392.08 | -0.10% | 1.24x |
| 7 | SOL/USD | 56.632 | 72.65 | +0.40% | 0.97x |
| 8 | SUI/USD | 55.528 | 0.6701 | +0.40% | 0.13x |
| 9 | TRX/USD | 47.416 | 0.290441 | +0.04% | 0.18x |
| 10 | BNB/USD | 38.658 | 567.91 | +0.43% | 0.50x |
| 11 | XAUT/USD | 37.020 | 3603.6 | +0.12% | 9.76x |
| 12 | SPX/USD | 25.778 | 0.2772 | +0.25% | 0.18x |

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

- Persisted scans: 2702; predictions: 24521; observations: 1638258.
- Matured sampled outcomes across 1/6/24/48h: 66662; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 290 (sampled only; not a success-rate estimate).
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

**Writer:** 46835849421 · **Generation:** 2702 · **Legacy run:** 46835849421
**Main quote time:** 2026-12-02T07:53:21.881971+00:00 · **Legacy report time:** 2026-12-02T07:54:15.855025+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.05951 | 78.71 | +0.49% | 4.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD | 0.00942 | 70.54 | +0.75% | 0.15x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 3 | ETH/USD ⭐ | 1672.94 | 63.82 | +0.52% | 1.15x | STRONG 77/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD ⭐ | 60023.6 | 63.13 | +0.42% | 1.15x | STRONG 77/100 | HIGH 62/100 | Watch |
| 5 | XMR/USD | 392.08 | 58.84 | -0.10% | 1.24x | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | SOL/USD | 72.65 | 58.38 | +0.40% | 0.97x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 7 | QNT/USD | 148.93 | 55.96 | +0.69% | 0.05x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | XAUT/USD | 3603.6 | 52.63 | +0.12% | 9.76x | STRONG 71/100 | HIGH 60/100 | Watch |
| 9 | SUI/USD | 0.6701 | 48.83 | +0.40% | 0.13x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.290441 | 39.43 | +0.04% | 0.18x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 567.91 | 35.77 | +0.43% | 0.50x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | SPX/USD | 0.2772 | 18.86 | +0.25% | 0.18x | WEAK 34/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0594798 | 66.94 | +0.49% | 4.58x | 6393 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1673.42 | 62.53 | +0.52% | 1.15x | 46355 | STRONG 76/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD ⭐ | 60060.4 | 62.36 | +0.42% | 1.15x | 151119 | STRONG 76/100 | HIGH 62/100 | Watch |
| 4 | PEAQ/USD | 0.024 | 59.46 | +0.46% | 1.95x | 2997 | STRONG 75/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XDG/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
