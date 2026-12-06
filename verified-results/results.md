# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T05:40:56.826264+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47613734432
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5b64f0d6a3f7aa786ae683db6a58a8c71046ff98 (atomic ledger/results publication)
**Ledger generation:** 3204 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 59.92 | 78.314 | 68.349 | +2.03% | -1.01% | 6.74x | 1.7 | 2026-12-06T05:40:48.262124+00:00 | Not calibrated | MODERATE 69/100 | HIGH 65/100 | Watch | WATCH |
| 2 | ETH/USD | 1383.9 | 77.111 | 84.417 | +4.22% | -0.31% | 0.42x | 0.2 | 2026-12-06T05:40:48.262124+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | LTC/USD | 32.8 | 75.924 | 64.108 | +1.74% | -0.64% | 2.69x | 6.1 | 2026-12-06T05:40:48.262124+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 58.71 | 72.350 | 80.034 | +3.82% | -0.49% | 0.48x | 3.4 | 2026-12-06T05:40:48.262124+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XBT/USD | 43854.3 | 71.423 | 68.435 | +1.92% | -0.32% | 1.46x | 0.0 | 2026-12-06T05:40:48.262124+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.103e-06 | 69.172 | 67.087 | +3.23% | +0.06% | 1.18x | 12.9 | 2026-12-06T05:40:48.262124+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XMR/USD | 257.12 | 67.041 | 77.062 | +3.87% | -0.81% | 0.40x | 10.1 | 2026-12-06T05:40:48.262124+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | BNB/USD | 436.78 | 65.986 | 69.467 | +2.83% | -0.29% | 0.80x | 3.4 | 2026-12-06T05:40:48.262124+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0453323 | 63.027 | 68.074 | +1.89% | -0.30% | 0.65x | 0.3 | 2026-12-06T05:40:48.262124+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | DRV/USD | 0.34862 | 61.599 | 71.206 | +5.78% | -0.02% | 0.05x | 13.2 | 2026-12-06T05:40:48.262124+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | PEAQ/USD | 0.02022 | 59.681 | 66.019 | +7.15% | +0.55% | 0.09x | 19.8 | 2026-12-06T05:40:48.262124+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | TAO/USD | 146.5655 | 58.190 | 63.806 | +1.69% | -0.27% | 0.58x | 6.1 | 2026-12-06T05:40:48.262124+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 84.417 | 1383.9 | -0.31% | 0.42x |
| 2 | SOL/USD | 80.034 | 58.71 | -0.49% | 0.48x |
| 3 | XMR/USD | 77.062 | 257.12 | -0.81% | 0.40x |
| 4 | DRV/USD | 71.206 | 0.34862 | -0.02% | 0.05x |
| 5 | BNB/USD | 69.467 | 436.78 | -0.29% | 0.80x |
| 6 | XBT/USD | 68.435 | 43854.3 | -0.32% | 1.46x |
| 7 | HYPE/USD | 68.349 | 59.92 | -1.01% | 6.74x |
| 8 | XDG/USD | 68.074 | 0.0453323 | -0.30% | 0.65x |
| 9 | PEPE/USD | 67.087 | 3.103e-06 | +0.06% | 1.18x |
| 10 | PEAQ/USD | 66.019 | 0.02022 | +0.55% | 0.09x |
| 11 | LTC/USD | 64.108 | 32.8 | -0.64% | 2.69x |
| 12 | TAO/USD | 63.806 | 146.5655 | -0.27% | 0.58x |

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

- Persisted scans: 3204; predictions: 29409; observations: 1943174.
- Matured sampled outcomes across 1/6/24/48h: 82313; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 487 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47613734432 · **Generation:** 3204 · **Legacy run:** 47613734432
**Main quote time:** 2026-12-06T05:40:56.826264+00:00 · **Legacy report time:** 2026-12-06T05:41:28.005222+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 59.92 | 78.31 | -1.01% | 6.74x | MODERATE 69/100 | HIGH 65/100 | Watch |
| 2 | ETH/USD | 1383.9 | 77.11 | -0.31% | 0.42x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 3 | LTC/USD | 32.8 | 75.92 | -0.64% | 2.69x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 58.71 | 72.35 | -0.49% | 0.48x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 5 | XBT/USD | 43854.3 | 71.42 | -0.32% | 1.46x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 6 | PEPE/USD ⭐ | 3.103e-06 | 69.17 | +0.06% | 1.18x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 7 | XMR/USD | 257.12 | 67.04 | -0.81% | 0.40x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | BNB/USD | 436.78 | 65.99 | -0.29% | 0.80x | WEAK 38/100 | HIGH 68/100 | Watch |
| 9 | XDG/USD | 0.0453323 | 63.03 | -0.30% | 0.65x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 10 | DRV/USD | 0.34862 | 61.60 | -0.02% | 0.05x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | PEAQ/USD | 0.02022 | 59.68 | +0.55% | 0.09x | MODERATE 55/100 | EXTREME 88/100 | Do nothing |
| 12 | TAO/USD | 146.5655 | 58.19 | -0.27% | 0.58x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.108e-06 | 76.20 | +0.06% | 1.18x | 10215 | MODERATE 68/100 | HIGH 68/100 | Watch |

**Same-run overlap:** PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
