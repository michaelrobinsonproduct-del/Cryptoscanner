# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T02:42:49.345990+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46796712564
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 708ea9de666e6113a76408a9687da8feb5ff57fe (atomic ledger/results publication)
**Ledger generation:** 2671 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLFI/USD | 0.0149 | 72.546 | 53.175 | +4.71% | +0.87% | 2.58x | 33.6 | 2026-12-02T02:42:43.021119+00:00 | Not calibrated | STRONG 81/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0589023 | 72.431 | 56.734 | +0.38% | +0.14% | 2.54x | 0.4 | 2026-12-02T02:42:43.021119+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XMR/USD | 390.29 | 71.597 | 55.748 | +0.55% | +0.17% | 4.33x | 6.1 | 2026-12-02T02:42:43.021119+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1666.83 | 70.740 | 57.152 | +0.31% | +0.12% | 2.30x | 0.1 | 2026-12-02T02:42:43.021119+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 5 | FIGHT/USD | 0.02596 | 68.564 | 53.179 | +3.80% | +0.08% | 3.51x | 42.6 | 2026-12-02T02:42:43.021119+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 6 | XBT/USD | 59982.6 | 67.791 | 59.056 | +0.58% | +0.18% | 1.79x | 0.0 | 2026-12-02T02:42:43.021119+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 7 | LTC/USD | 43.06 | 54.766 | 52.215 | +0.56% | +0.26% | 1.13x | 2.3 | 2026-12-02T02:42:43.021119+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.05217 | 51.870 | 38.498 | +0.46% | -0.33% | 8.15x | 3.8 | 2026-12-02T02:42:43.021119+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LINK/USD | 8.94054 | 50.803 | 57.600 | +0.39% | +0.12% | 0.26x | 0.3 | 2026-12-02T02:42:43.021119+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | BASED/USD | 0.04535 | 49.588 | 53.084 | +4.88% | +0.20% | 0.55x | 24.2 | 2026-12-02T02:42:43.021119+00:00 | Not calibrated | WEAK 35/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | BNB/USD | 567.44 | 44.675 | 37.537 | +0.33% | +0.03% | 1.70x | 2.8 | 2026-12-02T02:42:43.021119+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |
| 12 | CSPR/USD | 0.001728 | 38.352 | 42.007 | +1.96% | -0.43% | 0.85x | 5.2 | 2026-12-02T02:42:43.021119+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 59.056 | 59982.6 | +0.18% | 1.79x |
| 2 | LINK/USD | 57.600 | 8.94054 | +0.12% | 0.26x |
| 3 | ETH/USD | 57.152 | 1666.83 | +0.12% | 2.30x |
| 4 | XDG/USD | 56.734 | 0.0589023 | +0.14% | 2.54x |
| 5 | XMR/USD | 55.748 | 390.29 | +0.17% | 4.33x |
| 6 | FIGHT/USD | 53.179 | 0.02596 | +0.08% | 3.51x |
| 7 | WLFI/USD | 53.175 | 0.0149 | +0.87% | 2.58x |
| 8 | BASED/USD | 53.084 | 0.04535 | +0.20% | 0.55x |
| 9 | LTC/USD | 52.215 | 43.06 | +0.26% | 1.13x |
| 10 | CSPR/USD | 42.007 | 0.001728 | -0.43% | 0.85x |
| 11 | NIGHT/USD | 38.498 | 0.05217 | -0.33% | 8.15x |
| 12 | BNB/USD | 37.537 | 567.44 | +0.03% | 1.70x |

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

- Persisted scans: 2671; predictions: 24182; observations: 1619317.
- Matured sampled outcomes across 1/6/24/48h: 65270; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 265 (sampled only; not a success-rate estimate).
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

**Writer:** 46796712564 · **Generation:** 2671 · **Legacy run:** 46796712564
**Main quote time:** 2026-12-02T02:42:49.345990+00:00 · **Legacy report time:** 2026-12-02T02:43:41.649077+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD ⭐ | 0.0149 | 72.55 | +0.87% | 2.58x | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0589023 | 72.43 | +0.14% | 2.54x | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD ⭐ | 390.29 | 71.60 | +0.17% | 4.33x | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1666.83 | 70.74 | +0.12% | 2.30x | STRONG 90/100 | HIGH 55/100 | Watch |
| 5 | FIGHT/USD | 0.02596 | 68.56 | +0.08% | 3.51x | MODERATE 64/100 | VERY_HIGH 77/100 | Watch |
| 6 | XBT/USD ⭐ | 59982.6 | 67.79 | +0.18% | 1.79x | STRONG 79/100 | HIGH 55/100 | Watch |
| 7 | LTC/USD ⭐ | 43.06 | 54.77 | +0.26% | 1.13x | STRONG 72/100 | HIGH 62/100 | Watch |
| 8 | NIGHT/USD | 0.05217 | 51.87 | -0.33% | 8.15x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 9 | LINK/USD | 8.94054 | 50.80 | +0.12% | 0.26x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 10 | BASED/USD | 0.04535 | 49.59 | +0.20% | 0.55x | WEAK 35/100 | EXTREME 94/100 | Do nothing |
| 11 | BNB/USD | 567.44 | 44.68 | +0.03% | 1.70x | MODERATE 57/100 | HIGH 60/100 | Watch |
| 12 | CSPR/USD | 0.001728 | 38.35 | -0.43% | 0.85x | WEAK 24/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD ⭐ | 0.01491 | 83.19 | +0.87% | 2.58x | 8400 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 60044.8 | 63.86 | +0.18% | 1.79x | 157024 | STRONG 77/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD ⭐ | 390.55 | 61.21 | +0.17% | 4.33x | 10780 | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0590161 | 58.49 | +0.14% | 2.54x | 6937 | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD ⭐ | 1669.83 | 55.31 | +0.12% | 2.30x | 47680 | STRONG 83/100 | HIGH 55/100 | Watch |
| 6 | XLM/USD | 0.123592 | 52.59 | +0.09% | 1.34x | 6911 | MODERATE 61/100 | HIGH 55/100 | Watch |
| 7 | LTC/USD ⭐ | 43.07 | 52.32 | +0.26% | 1.13x | 11691 | STRONG 71/100 | HIGH 62/100 | Watch |

**Same-run overlap:** WLFI/USD, XDG/USD, XMR/USD, ETH/USD, XBT/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
