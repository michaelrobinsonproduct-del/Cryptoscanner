# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T05:55:46.154090+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51521023631
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9dc8f1093df5c4e803690456104ff037bb7dbe12 (atomic ledger/results publication)
**Ledger generation:** 5242 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47778.1 | 86.161 | 66.509 | +1.65% | +0.93% | 6.87x | 0.0 | 2026-12-24T05:55:37.601726+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 723.99 | 82.723 | 65.469 | +1.72% | +0.45% | 2.79x | 3.2 | 2026-12-24T05:55:37.601726+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 69.24 | 81.986 | 65.683 | +1.63% | +0.26% | 4.38x | 1.4 | 2026-12-24T05:55:37.601726+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1544.33 | 81.927 | 64.050 | +1.30% | +0.58% | 4.43x | 0.1 | 2026-12-24T05:55:37.601726+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XRP/USD | 0.78555 | 80.800 | 64.243 | +1.46% | +0.31% | 2.71x | 1.9 | 2026-12-24T05:55:37.601726+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 59.66 | 78.115 | 60.078 | +0.85% | +0.61% | 3.70x | 1.7 | 2026-12-24T05:55:37.601726+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XDG/USD | 0.050117 | 77.139 | 60.314 | +0.76% | +0.36% | 3.75x | 0.0 | 2026-12-24T05:55:37.601726+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ONDO/USD | 0.16547 | 71.479 | 51.386 | +2.40% | +1.02% | 5.62x | 10.3 | 2026-12-24T05:55:37.601726+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Consider small entry | WATCH |
| 9 | UNI/USD | 4.4301 | 64.545 | 46.022 | +1.65% | +0.70% | 15.72x | 2.7 | 2026-12-24T05:55:37.601726+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.2229 | 60.257 | 54.941 | +0.44% | +0.57% | 1.24x | 5.4 | 2026-12-24T05:55:37.601726+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 11 | CC/USD | 0.08171 | 57.836 | 58.589 | +3.43% | -0.23% | 1.04x | 2.5 | 2026-12-24T05:55:37.601726+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | XLM/USD | 0.115525 | 55.497 | 40.947 | +0.27% | +0.41% | 2.25x | 3.8 | 2026-12-24T05:55:37.601726+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 66.509 | 47778.1 | +0.93% | 6.87x |
| 2 | HYPE/USD | 65.683 | 69.24 | +0.26% | 4.38x |
| 3 | ZEC/USD | 65.469 | 723.99 | +0.45% | 2.79x |
| 4 | XRP/USD | 64.243 | 0.78555 | +0.31% | 2.71x |
| 5 | ETH/USD | 64.050 | 1544.33 | +0.58% | 4.43x |
| 6 | XDG/USD | 60.314 | 0.050117 | +0.36% | 3.75x |
| 7 | SOL/USD | 60.078 | 59.66 | +0.61% | 3.70x |
| 8 | CC/USD | 58.589 | 0.08171 | -0.23% | 1.04x |
| 9 | NEAR/USD | 54.941 | 2.2229 | +0.57% | 1.24x |
| 10 | ONDO/USD | 51.386 | 0.16547 | +1.02% | 5.62x |
| 11 | UNI/USD | 46.022 | 4.4301 | +0.70% | 15.72x |
| 12 | XLM/USD | 40.947 | 0.115525 | +0.41% | 2.25x |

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

- Persisted scans: 5242; predictions: 50646; observations: 3165739.
- Matured sampled outcomes across 1/6/24/48h: 149537; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51521023631 · **Generation:** 5242 · **Legacy run:** 51521023631
**Main quote time:** 2026-12-24T05:55:46.154090+00:00 · **Legacy report time:** 2026-12-24T05:56:48.721780+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47778.1 | 86.16 | +0.93% | 6.87x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 723.99 | 82.72 | +0.45% | 2.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 69.24 | 81.99 | +0.26% | 4.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1544.33 | 81.93 | +0.58% | 4.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.78555 | 80.80 | +0.31% | 2.71x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 59.66 | 78.11 | +0.61% | 3.70x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XDG/USD ⭐ | 0.050117 | 77.14 | +0.36% | 3.75x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | ONDO/USD ⭐ | 0.16547 | 71.48 | +1.02% | 5.62x | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 9 | UNI/USD | 4.4301 | 64.55 | +0.70% | 15.72x | STRONG 87/100 | HIGH 60/100 | Watch |
| 10 | NEAR/USD | 2.2229 | 60.26 | +0.57% | 1.24x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 11 | CC/USD | 0.08171 | 57.84 | -0.23% | 1.04x | WEAK 39/100 | VERY_HIGH 73/100 | Watch |
| 12 | XLM/USD | 0.115525 | 55.50 | +0.41% | 2.25x | STRONG 83/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47712.6 | 80.82 | +0.93% | 6.87x | 135462 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 723 | 76.48 | +0.45% | 2.79x | 37010 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 69.27 | 75.08 | +0.26% | 4.38x | 11436 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1542.92 | 73.98 | +0.58% | 4.43x | 42770 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.78423 | 72.68 | +0.31% | 2.71x | 20717 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XDG/USD ⭐ | 0.0500621 | 67.88 | +0.36% | 3.75x | 9882 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD ⭐ | 59.62 | 67.80 | +0.61% | 3.70x | 29814 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 8 | ONDO/USD ⭐ | 0.1652 | 65.69 | +1.02% | 5.62x | 8473 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 9 | ADA/USD | 0.128757 | 57.86 | +0.55% | 3.21x | 6142 | STRONG 84/100 | HIGH 55/100 | Watch |
| 10 | STRK/USD | 0.05603 | 54.32 | +0.43% | 1.72x | 6164 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, ZEC/USD, HYPE/USD, ETH/USD, XRP/USD, SOL/USD, XDG/USD, ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
