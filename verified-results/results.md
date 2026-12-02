# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T17:19:50.737530+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46932636430
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 0468120d796acd1d3807eca1884b99e16c318124 (atomic ledger/results publication)
**Ledger generation:** 2756 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BILL/USD | 0.004761 | 77.071 | 71.055 | +11.66% | +1.44% | 0.88x | 10.5 | 2026-12-02T17:19:43.562167+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 2 | USELESS/USD | 0.09712 | 69.122 | 56.312 | +5.03% | +1.08% | 1.74x | 30.9 | 2026-12-02T17:19:43.562167+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | SENT/USD | 0.026844 | 68.570 | 61.944 | +4.68% | +0.04% | 1.64x | 4.5 | 2026-12-02T17:19:43.562167+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 4 | MON/USD | 0.00894 | 64.775 | 58.925 | +3.71% | +0.11% | 1.53x | 22.4 | 2026-12-02T17:19:43.562167+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 5 | TAO/USD | 182.8264 | 63.947 | 50.769 | +0.66% | -0.36% | 4.19x | 7.2 | 2026-12-02T17:19:43.562167+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0588617 | 61.854 | 48.491 | +0.31% | -0.33% | 2.90x | 4.1 | 2026-12-02T17:19:43.562167+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PAXG/USD | 3628.99 | 57.377 | 43.261 | +1.15% | -0.18% | 13.10x | 1.1 | 2026-12-02T17:19:43.562167+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 8 | LINK/USD | 8.93684 | 57.005 | 49.444 | +0.35% | -0.36% | 1.94x | 1.7 | 2026-12-02T17:19:43.562167+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 9 | CC/USD | 0.0778 | 53.986 | 57.062 | +3.72% | +0.05% | 0.67x | 9.0 | 2026-12-02T17:19:43.562167+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | TRX/USD | 0.290945 | 51.231 | 45.876 | +0.93% | -0.10% | 1.59x | 0.9 | 2026-12-02T17:19:43.562167+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 11 | QNT/USD | 147.47 | 48.080 | 56.749 | +2.84% | -0.56% | 0.41x | 4.8 | 2026-12-02T17:19:43.562167+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TIA/USD | 0.3365 | 47.012 | 40.599 | +1.63% | -0.15% | 1.72x | 3.0 | 2026-12-02T17:19:43.562167+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | BILL/USD | 71.055 | 0.004761 | +1.44% | 0.88x |
| 2 | SENT/USD | 61.944 | 0.026844 | +0.04% | 1.64x |
| 3 | MON/USD | 58.925 | 0.00894 | +0.11% | 1.53x |
| 4 | CC/USD | 57.062 | 0.0778 | +0.05% | 0.67x |
| 5 | QNT/USD | 56.749 | 147.47 | -0.56% | 0.41x |
| 6 | USELESS/USD | 56.312 | 0.09712 | +1.08% | 1.74x |
| 7 | TAO/USD | 50.769 | 182.8264 | -0.36% | 4.19x |
| 8 | LINK/USD | 49.444 | 8.93684 | -0.36% | 1.94x |
| 9 | XDG/USD | 48.491 | 0.0588617 | -0.33% | 2.90x |
| 10 | TRX/USD | 45.876 | 0.290945 | -0.10% | 1.59x |
| 11 | PAXG/USD | 43.261 | 3628.99 | -0.18% | 13.10x |
| 12 | TIA/USD | 40.599 | 0.3365 | -0.15% | 1.72x |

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

- Persisted scans: 2756; predictions: 25138; observations: 1671249.
- Matured sampled outcomes across 1/6/24/48h: 69159; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 327 (sampled only; not a success-rate estimate).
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

**Writer:** 46932636430 · **Generation:** 2756 · **Legacy run:** 46932636430
**Main quote time:** 2026-12-02T17:19:50.737530+00:00 · **Legacy report time:** 2026-12-02T17:20:48.783269+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BILL/USD ⭐ | 0.004761 | 77.07 | +1.44% | 0.88x | STRONG 74/100 | VERY_HIGH 80/100 | Watch |
| 2 | USELESS/USD | 0.09712 | 69.12 | +1.08% | 1.74x | STRONG 70/100 | VERY_HIGH 72/100 | Watch |
| 3 | SENT/USD | 0.026844 | 68.57 | +0.04% | 1.64x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 4 | MON/USD ⭐ | 0.00894 | 64.77 | +0.11% | 1.53x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 5 | TAO/USD | 182.8264 | 63.95 | -0.36% | 4.19x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 6 | XDG/USD | 0.0588617 | 61.85 | -0.33% | 2.90x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | PAXG/USD | 3628.99 | 57.38 | -0.18% | 13.10x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 8 | LINK/USD | 8.93684 | 57.01 | -0.36% | 1.94x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 9 | CC/USD | 0.0778 | 53.99 | +0.05% | 0.67x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 10 | TRX/USD | 0.290945 | 51.23 | -0.10% | 1.59x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 11 | QNT/USD | 147.47 | 48.08 | -0.56% | 0.41x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TIA/USD | 0.3365 | 47.01 | -0.15% | 1.72x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00895 | 78.30 | +0.11% | 1.38x | 14259 | STRONG 79/100 | HIGH 61/100 | Watch |
| 2 | BILL/USD ⭐ | 0.004756 | 70.38 | +0.30% | 1.04x | 2465 | STRONG 75/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** BILL/USD, MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
