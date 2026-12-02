# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T05:43:14.119008+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46818715082
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 8cf86ccbc9da3fdca15823265ff4f4e637be8a5b (atomic ledger/results publication)
**Ledger generation:** 2689 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PRO/USD | 0.2336 | 81.336 | 54.083 | +3.91% | +5.13% | 1.23x | 8.6 | 2026-12-02T05:43:06.050486+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 2 | LINK/USD | 8.95743 | 72.307 | 57.593 | +0.58% | -0.06% | 4.00x | 3.0 | 2026-12-02T05:43:06.050486+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XMR/USD | 401.62 | 67.766 | 68.648 | +3.46% | -0.01% | 0.92x | 21.2 | 2026-12-02T05:43:06.050486+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | LTC/USD | 43.17 | 64.931 | 55.290 | +0.82% | +0.05% | 1.94x | 2.3 | 2026-12-02T05:43:06.050486+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SUI/USD | 0.6693 | 61.936 | 54.425 | +0.30% | +0.22% | 1.64x | 3.0 | 2026-12-02T05:43:06.050486+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0594203 | 57.383 | 60.424 | +1.26% | +0.14% | 0.62x | 0.2 | 2026-12-02T05:43:06.050486+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | UNI/USD | 4.8262 | 55.244 | 39.020 | +0.30% | +0.24% | 6.09x | 4.1 | 2026-12-02T05:43:06.050486+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XBT/USD | 59951.8 | 54.016 | 58.695 | +0.53% | -0.12% | 0.59x | 0.0 | 2026-12-02T05:43:06.050486+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1670.23 | 52.905 | 58.584 | +0.52% | -0.04% | 0.45x | 0.1 | 2026-12-02T05:43:06.050486+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.289947 | 47.803 | 46.592 | +0.58% | -0.08% | 1.16x | 0.9 | 2026-12-02T05:43:06.050486+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | SPX/USD | 0.2775 | 29.634 | 26.658 | +0.36% | +0.11% | 1.24x | 14.4 | 2026-12-02T05:43:06.050486+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 68.648 | 401.62 | -0.01% | 0.92x |
| 2 | XDG/USD | 60.424 | 0.0594203 | +0.14% | 0.62x |
| 3 | XBT/USD | 58.695 | 59951.8 | -0.12% | 0.59x |
| 4 | ETH/USD | 58.584 | 1670.23 | -0.04% | 0.45x |
| 5 | LINK/USD | 57.593 | 8.95743 | -0.06% | 4.00x |
| 6 | LTC/USD | 55.290 | 43.17 | +0.05% | 1.94x |
| 7 | SUI/USD | 54.425 | 0.6693 | +0.22% | 1.64x |
| 8 | PRO/USD | 54.083 | 0.2336 | +5.13% | 1.23x |
| 9 | TRX/USD | 46.592 | 0.289947 | -0.08% | 1.16x |
| 10 | UNI/USD | 39.020 | 4.8262 | +0.24% | 6.09x |
| 11 | SPX/USD | 26.658 | 0.2775 | +0.11% | 1.24x |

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

- Persisted scans: 2689; predictions: 24375; observations: 1630315.
- Matured sampled outcomes across 1/6/24/48h: 66077; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 281 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46818715082 · **Generation:** 2689 · **Legacy run:** 46818715082
**Main quote time:** 2026-12-02T05:43:14.119008+00:00 · **Legacy report time:** 2026-12-02T05:44:06.621660+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PRO/USD ⭐ | 0.2336 | 81.34 | +5.13% | 1.23x | STRONG 86/100 | VERY_HIGH 84/100 | Watch |
| 2 | LINK/USD | 8.95743 | 72.31 | -0.06% | 4.00x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | XMR/USD | 401.62 | 67.77 | -0.01% | 0.92x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | LTC/USD | 43.17 | 64.93 | +0.05% | 1.94x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD | 0.6693 | 61.94 | +0.22% | 1.64x | STRONG 76/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD | 0.0594203 | 57.38 | +0.14% | 0.62x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | UNI/USD | 4.8262 | 55.24 | +0.24% | 6.09x | STRONG 83/100 | HIGH 55/100 | Watch |
| 8 | XBT/USD | 59951.8 | 54.02 | -0.12% | 0.59x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ETH/USD | 1670.23 | 52.91 | -0.04% | 0.45x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.289947 | 47.80 | -0.08% | 1.16x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | SPX/USD | 0.2775 | 29.63 | +0.11% | 1.24x | WEAK 35/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PRO/USD ⭐ | 0.2334 | 77.39 | +5.13% | 1.23x | 23227 | STRONG 79/100 | EXTREME 90/100 | Do nothing |
| 2 | XLM/USD | 0.123587 | 58.18 | +0.15% | 2.60x | 7023 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PRO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
