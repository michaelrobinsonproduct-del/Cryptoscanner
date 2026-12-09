# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T01:54:06.175615+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48208059253
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b249be1ae6dce44bd6f9987314b8d99c3cf71d15 (atomic ledger/results publication)
**Ledger generation:** 3482 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1433.71 | 72.004 | 56.496 | +0.37% | +0.10% | 3.33x | 2.2 | 2026-12-09T01:53:58.375429+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 47724.8 | 62.830 | 61.369 | +0.91% | +0.14% | 1.07x | 0.0 | 2026-12-09T01:53:58.375429+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 59.57 | 62.321 | 57.111 | +0.42% | +0.29% | 1.38x | 1.7 | 2026-12-09T01:53:58.375429+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SOL/USD | 60.01 | 60.083 | 58.037 | +0.55% | -0.02% | 1.21x | 1.7 | 2026-12-09T01:53:58.375429+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XRP/USD | 0.79144 | 57.034 | 57.538 | +0.37% | +0.10% | 0.90x | 0.1 | 2026-12-09T01:53:58.375429+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 6 | APE/USD | 0.04216 | 55.389 | 56.494 | +4.69% | +0.29% | 0.75x | 19.0 | 2026-12-09T01:53:58.375429+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | XLM/USD | 0.121758 | 50.842 | 49.843 | +0.40% | +0.10% | 1.05x | 1.2 | 2026-12-09T01:53:58.375429+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04455 | 44.995 | 43.660 | +0.34% | -0.02% | 1.14x | 2.2 | 2026-12-09T01:53:58.375429+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | POL/USD | 0.06105 | 37.102 | 30.314 | +0.44% | +0.03% | 1.66x | 9.8 | 2026-12-09T01:53:58.375429+00:00 | Not calibrated | MODERATE 54/100 | HIGH 60/100 | Watch | WATCH |
| 10 | BNB/USD | 447.6 | 34.342 | 38.376 | +0.37% | +0.03% | 0.58x | 2.9 | 2026-12-09T01:53:58.375429+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | CRV/USD | 0.12954 | 32.622 | 37.514 | +0.53% | +0.05% | 0.49x | 10.8 | 2026-12-09T01:53:58.375429+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SENT/USD | 0.023682 | 21.951 | 29.187 | +0.27% | -0.12% | 0.34x | 6.8 | 2026-12-09T01:53:58.375429+00:00 | Not calibrated | WEAK 16/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 61.369 | 47724.8 | +0.14% | 1.07x |
| 2 | SOL/USD | 58.037 | 60.01 | -0.02% | 1.21x |
| 3 | XRP/USD | 57.538 | 0.79144 | +0.10% | 0.90x |
| 4 | HYPE/USD | 57.111 | 59.57 | +0.29% | 1.38x |
| 5 | ETH/USD | 56.496 | 1433.71 | +0.10% | 3.33x |
| 6 | APE/USD | 56.494 | 0.04216 | +0.29% | 0.75x |
| 7 | XLM/USD | 49.843 | 0.121758 | +0.10% | 1.05x |
| 8 | NIGHT/USD | 43.660 | 0.04455 | -0.02% | 1.14x |
| 9 | BNB/USD | 38.376 | 447.6 | +0.03% | 0.58x |
| 10 | CRV/USD | 37.514 | 0.12954 | +0.05% | 0.49x |
| 11 | POL/USD | 30.314 | 0.06105 | +0.03% | 1.66x |
| 12 | SENT/USD | 29.187 | 0.023682 | -0.12% | 0.34x |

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

- Persisted scans: 3482; predictions: 32668; observations: 2110964.
- Matured sampled outcomes across 1/6/24/48h: 92374; gap abstentions: 35248. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48208059253 · **Generation:** 3482 · **Legacy run:** 48208059253
**Main quote time:** 2026-12-09T01:54:06.175615+00:00 · **Legacy report time:** 2026-12-09T01:54:36.019565+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1433.71 | 72.00 | +0.10% | 3.33x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 47724.8 | 62.83 | +0.14% | 1.07x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD ⭐ | 59.57 | 62.32 | +0.29% | 1.38x | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD | 60.01 | 60.08 | -0.02% | 1.21x | WEAK 40/100 | HIGH 68/100 | Watch |
| 5 | XRP/USD | 0.79144 | 57.03 | +0.10% | 0.90x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 6 | APE/USD | 0.04216 | 55.39 | +0.29% | 0.75x | MODERATE 53/100 | VERY_HIGH 81/100 | Watch |
| 7 | XLM/USD ⭐ | 0.121758 | 50.84 | +0.10% | 1.05x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | NIGHT/USD | 0.04455 | 44.99 | -0.02% | 1.14x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 9 | POL/USD | 0.06105 | 37.10 | +0.03% | 1.66x | MODERATE 54/100 | HIGH 60/100 | Watch |
| 10 | BNB/USD | 447.6 | 34.34 | +0.03% | 0.58x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 11 | CRV/USD | 0.12954 | 32.62 | +0.05% | 0.49x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SENT/USD | 0.023682 | 21.95 | -0.12% | 0.34x | WEAK 16/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1433.43 | 63.99 | +0.10% | 3.33x | 46063 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 47667.2 | 62.16 | +0.14% | 1.07x | 134150 | MODERATE 66/100 | HIGH 62/100 | Watch |
| 3 | XDG/USD | 0.0486219 | 54.76 | +0.16% | 2.20x | 7535 | STRONG 72/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD ⭐ | 59.56 | 52.51 | +0.29% | 1.38x | 13115 | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | XLM/USD ⭐ | 0.121758 | 47.98 | +0.10% | 1.05x | 7167 | MODERATE 59/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD, XBT/USD, HYPE/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
