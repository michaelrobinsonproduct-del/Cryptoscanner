# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T04:22:52.194145+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46809035963
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 741d919dc04f5715d0ab33c940c56e40b8382e1c (atomic ledger/results publication)
**Ledger generation:** 2681 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEAQ/USD | 0.02461 | 88.811 | 65.507 | +5.26% | +1.77% | 2.44x | 4.1 | 2026-12-02T04:22:43.838639+00:00 | Not calibrated | STRONG 99/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | TRUMP/USD | 0.835 | 77.746 | 59.295 | +1.38% | +1.06% | 2.32x | 10.8 | 2026-12-02T04:22:43.838639+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1673.49 | 73.261 | 59.570 | +0.71% | +0.22% | 2.26x | 0.8 | 2026-12-02T04:22:43.838639+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LINK/USD | 8.9599 | 72.738 | 57.861 | +0.61% | +0.33% | 2.32x | 2.8 | 2026-12-02T04:22:43.838639+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XMR/USD | 397.73 | 61.995 | 67.720 | +2.46% | -0.11% | 0.48x | 9.0 | 2026-12-02T04:22:43.838639+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XDG/USD | 0.059234 | 61.208 | 59.407 | +0.94% | +0.33% | 1.01x | 0.3 | 2026-12-02T04:22:43.838639+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SUI/USD | 0.6703 | 59.460 | 54.906 | +0.45% | +0.18% | 1.37x | 3.0 | 2026-12-02T04:22:43.838639+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 8 | WLFI/USD | 0.01483 | 57.328 | 59.493 | +4.22% | -0.14% | 0.85x | 13.5 | 2026-12-02T04:22:43.838639+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | XBT/USD | 60070.6 | 55.201 | 60.089 | +0.73% | +0.16% | 0.43x | 0.0 | 2026-12-02T04:22:43.838639+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.05157 | 54.658 | 37.610 | +0.60% | +0.41% | 4.77x | 3.9 | 2026-12-02T04:22:43.838639+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 11 | SOL/USD | 72.69 | 54.550 | 56.331 | +0.39% | +0.12% | 0.76x | 2.8 | 2026-12-02T04:22:43.838639+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XLM/USD | 0.123942 | 54.376 | 53.087 | +0.45% | +0.17% | 1.04x | 1.3 | 2026-12-02T04:22:43.838639+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 67.720 | 397.73 | -0.11% | 0.48x |
| 2 | PEAQ/USD | 65.507 | 0.02461 | +1.77% | 2.44x |
| 3 | XBT/USD | 60.089 | 60070.6 | +0.16% | 0.43x |
| 4 | ETH/USD | 59.570 | 1673.49 | +0.22% | 2.26x |
| 5 | WLFI/USD | 59.493 | 0.01483 | -0.14% | 0.85x |
| 6 | XDG/USD | 59.407 | 0.059234 | +0.33% | 1.01x |
| 7 | TRUMP/USD | 59.295 | 0.835 | +1.06% | 2.32x |
| 8 | LINK/USD | 57.861 | 8.9599 | +0.33% | 2.32x |
| 9 | SOL/USD | 56.331 | 72.69 | +0.12% | 0.76x |
| 10 | SUI/USD | 54.906 | 0.6703 | +0.18% | 1.37x |
| 11 | XLM/USD | 53.087 | 0.123942 | +0.17% | 1.04x |
| 12 | HBAR/USD | 37.610 | 0.05157 | +0.41% | 4.77x |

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

- Persisted scans: 2681; predictions: 24284; observations: 1625427.
- Matured sampled outcomes across 1/6/24/48h: 65687; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 273 (sampled only; not a success-rate estimate).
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

**Writer:** 46809035963 · **Generation:** 2681 · **Legacy run:** 46809035963
**Main quote time:** 2026-12-02T04:22:52.194145+00:00 · **Legacy report time:** 2026-12-02T04:23:52.839723+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEAQ/USD ⭐ | 0.02461 | 88.81 | +1.77% | 2.44x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.835 | 77.75 | +1.06% | 2.32x | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1673.49 | 73.26 | +0.22% | 2.26x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD | 8.9599 | 72.74 | +0.33% | 2.32x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | XMR/USD | 397.73 | 61.99 | -0.11% | 0.48x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | XDG/USD ⭐ | 0.059234 | 61.21 | +0.33% | 1.01x | STRONG 76/100 | HIGH 62/100 | Watch |
| 7 | SUI/USD ⭐ | 0.6703 | 59.46 | +0.18% | 1.37x | STRONG 75/100 | HIGH 55/100 | Watch |
| 8 | WLFI/USD | 0.01483 | 57.33 | -0.14% | 0.85x | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | XBT/USD | 60070.6 | 55.20 | +0.16% | 0.43x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | HBAR/USD | 0.05157 | 54.66 | +0.41% | 4.77x | STRONG 82/100 | HIGH 60/100 | Watch |
| 11 | SOL/USD | 72.69 | 54.55 | +0.12% | 0.76x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 12 | XLM/USD | 0.123942 | 54.38 | +0.17% | 1.04x | MODERATE 52/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEAQ/USD ⭐ | 0.02461 | 79.69 | +1.77% | 2.44x | 2420 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.8364 | 64.09 | +1.06% | 2.32x | 15169 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1674.81 | 62.78 | +0.22% | 2.26x | 46755 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0592718 | 61.28 | +0.33% | 1.01x | 6651 | STRONG 76/100 | HIGH 62/100 | Watch |
| 5 | XRP/USD | 0.94935 | 56.37 | +0.09% | 1.14x | 21529 | MODERATE 53/100 | HIGH 62/100 | Watch |
| 6 | SUI/USD ⭐ | 0.6705 | 55.72 | +0.18% | 1.37x | 5208 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEAQ/USD, TRUMP/USD, ETH/USD, XDG/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
