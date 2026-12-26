# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T23:40:46.870443+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52025662992
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c3e74c80a36e48e45b7885056658a085ec632500 (atomic ledger/results publication)
**Ledger generation:** 5519 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 185.7509 | 92.222 | 97.238 | +6.92% | +0.13% | 0.43x | 5.5 | 2026-12-26T23:40:41.581200+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.0385 | 59.178 | 47.875 | +1.85% | +0.84% | 1.71x | 2.6 | 2026-12-26T23:40:41.581200+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 3 | CC/USD | 0.09072 | 56.288 | 50.149 | +2.27% | -0.08% | 1.65x | 4.4 | 2026-12-26T23:40:41.581200+00:00 | Not calibrated | MODERATE 48/100 | HIGH 66/100 | Watch | WATCH |
| 4 | CAP/USD | 0.10824 | 53.200 | 58.511 | +3.30% | +0.12% | 0.41x | 0.1 | 2026-12-26T23:40:41.581200+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | UNI/USD | 4.5507 | 45.919 | 50.235 | +1.78% | +0.41% | 0.36x | 1.5 | 2026-12-26T23:40:41.581200+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1308 | 27.591 | 31.753 | +0.69% | +0.69% | 0.24x | 15.3 | 2026-12-26T23:40:41.581200+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.238 | 185.7509 | +0.13% | 0.43x |
| 2 | CAP/USD | 58.511 | 0.10824 | +0.12% | 0.41x |
| 3 | UNI/USD | 50.235 | 4.5507 | +0.41% | 0.36x |
| 4 | CC/USD | 50.149 | 0.09072 | -0.08% | 1.65x |
| 5 | NIGHT/USD | 47.875 | 0.0385 | +0.84% | 1.71x |
| 6 | ENA/USD | 31.753 | 0.1308 | +0.69% | 0.24x |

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

- Persisted scans: 5519; predictions: 53329; observations: 3332775.
- Matured sampled outcomes across 1/6/24/48h: 161300; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52025662992 · **Generation:** 5519 · **Legacy run:** 52025662992
**Main quote time:** 2026-12-26T23:40:46.870443+00:00 · **Legacy report time:** 2026-12-26T23:41:09.837034+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 185.7509 | 92.22 | +0.13% | 0.43x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.0385 | 59.18 | +0.84% | 1.71x | STRONG 85/100 | HIGH 60/100 | Consider small entry |
| 3 | CC/USD | 0.09072 | 56.29 | -0.08% | 1.65x | MODERATE 48/100 | HIGH 66/100 | Watch |
| 4 | CAP/USD | 0.10824 | 53.20 | +0.12% | 0.41x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 5 | UNI/USD | 4.5507 | 45.92 | +0.41% | 0.36x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 6 | ENA/USD | 0.1308 | 27.59 | +0.69% | 0.24x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0385 | 63.12 | +0.84% | 1.71x | 14182 | STRONG 87/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
