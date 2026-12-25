# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T03:10:49.258018+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51714087837
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** abd93e41b96f6b5b4d801dfa15f9b010190d66d0 (atomic ledger/results publication)
**Ledger generation:** 5337 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 390.14 | 77.945 | 63.846 | +1.56% | +0.03% | 2.40x | 4.1 | 2026-12-25T03:10:41.138380+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | HYPE/USD | 70.7 | 75.404 | 57.775 | +0.50% | +0.53% | 26.84x | 1.4 | 2026-12-25T03:10:41.138380+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.2538 | 68.224 | 55.174 | +0.41% | -0.33% | 2.47x | 5.3 | 2026-12-25T03:10:41.138380+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03748 | 66.851 | 68.371 | +3.22% | -0.40% | 1.05x | 5.3 | 2026-12-25T03:10:41.138380+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 5 | BAT/USD | 0.06668 | 59.534 | 68.225 | +6.47% | -1.17% | 0.72x | 18.0 | 2026-12-25T03:10:41.138380+00:00 | Not calibrated | WEAK 30/100 | EXTREME 91/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.08355 | 53.616 | 43.223 | +1.27% | +0.01% | 2.03x | 2.4 | 2026-12-25T03:10:41.138380+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1413 | 45.024 | 30.821 | +1.00% | -0.07% | 2.46x | 14.2 | 2026-12-25T03:10:41.138380+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | UNI/USD | 4.4804 | 34.936 | 40.774 | +0.70% | +0.13% | 0.35x | 6.0 | 2026-12-25T03:10:41.138380+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 68.371 | 0.03748 | -0.40% | 1.05x |
| 2 | BAT/USD | 68.225 | 0.06668 | -1.17% | 0.72x |
| 3 | XMR/USD | 63.846 | 390.14 | +0.03% | 2.40x |
| 4 | HYPE/USD | 57.775 | 70.7 | +0.53% | 26.84x |
| 5 | NEAR/USD | 55.174 | 2.2538 | -0.33% | 2.47x |
| 6 | CC/USD | 43.223 | 0.08355 | +0.01% | 2.03x |
| 7 | UNI/USD | 40.774 | 4.4804 | +0.13% | 0.35x |
| 8 | PONS/USD | 30.821 | 0.1413 | -0.07% | 2.46x |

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

- Persisted scans: 5337; predictions: 51749; observations: 3223021.
- Matured sampled outcomes across 1/6/24/48h: 153815; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51714087837 · **Generation:** 5337 · **Legacy run:** 51714087837
**Main quote time:** 2026-12-25T03:10:49.258018+00:00 · **Legacy report time:** 2026-12-25T03:11:14.052980+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 390.14 | 77.94 | +0.03% | 2.40x | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | HYPE/USD ⭐ | 70.7 | 75.40 | +0.53% | 26.84x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD | 2.2538 | 68.22 | -0.33% | 2.47x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | NIGHT/USD | 0.03748 | 66.85 | -0.40% | 1.05x | WEAK 43/100 | HIGH 68/100 | Watch |
| 5 | BAT/USD | 0.06668 | 59.53 | -1.17% | 0.72x | WEAK 30/100 | EXTREME 91/100 | Do nothing |
| 6 | CC/USD | 0.08355 | 53.62 | +0.01% | 2.03x | STRONG 72/100 | HIGH 60/100 | Watch |
| 7 | PONS/USD | 0.1413 | 45.02 | -0.07% | 2.46x | MODERATE 48/100 | VERY_HIGH 79/100 | Watch |
| 8 | UNI/USD | 4.4804 | 34.94 | +0.13% | 0.35x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.62 | 63.35 | +0.53% | 26.84x | 13541 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
