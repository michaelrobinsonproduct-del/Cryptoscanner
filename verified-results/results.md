# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T07:50:36.160567+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52705504361
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0d4093946189615a7ef2a372f249ede42fcef263 (atomic ledger/results publication)
**Ledger generation:** 5914 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 946.74 | 116.461 | 95.562 | +9.47% | +1.18% | 7.02x | 8.9 | 2026-12-30T07:50:27.879468+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.11857 | 100.756 | 81.571 | +4.34% | +0.84% | 3.34x | 7.6 | 2026-12-30T07:50:27.879468+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.3588 | 97.881 | 74.694 | +3.48% | +1.64% | 5.10x | 9.3 | 2026-12-30T07:50:27.879468+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | STRK/USD | 0.0639 | 95.157 | 90.291 | +8.90% | +0.58% | 1.20x | 7.8 | 2026-12-30T07:50:27.879468+00:00 | Not calibrated | STRONG 83/100 | HIGH 62/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04445 | 91.833 | 91.955 | +8.92% | +0.36% | 0.81x | 6.8 | 2026-12-30T07:50:27.879468+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 6 | CC/USD | 0.0975 | 91.117 | 96.332 | +8.84% | +0.47% | 0.24x | 7.2 | 2026-12-30T07:50:27.879468+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DASH/USD | 32.095 | 86.183 | 78.742 | +9.90% | +1.18% | 1.16x | 11.8 | 2026-12-30T07:50:27.879468+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 8 | LINK/USD | 7.50939 | 73.748 | 53.558 | +1.44% | +1.04% | 74.15x | 0.2 | 2026-12-30T07:50:27.879468+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ETH/USD | 1573.36 | 72.149 | 71.906 | +2.42% | +0.42% | 0.82x | 0.1 | 2026-12-30T07:50:27.879468+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 10 | HYPE/USD | 65.12 | 68.712 | 57.906 | +0.52% | +0.22% | 1.97x | 1.5 | 2026-12-30T07:50:27.879468+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 11 | UNI/USD | 4.6213 | 67.075 | 63.836 | +2.40% | +0.63% | 1.01x | 7.1 | 2026-12-30T07:50:27.879468+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0466249 | 65.861 | 48.179 | +0.89% | +0.54% | 9.34x | 0.6 | 2026-12-30T07:50:27.879468+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 96.332 | 0.0975 | +0.47% | 0.24x |
| 2 | ZEC/USD | 95.562 | 946.74 | +1.18% | 7.02x |
| 3 | NIGHT/USD | 91.955 | 0.04445 | +0.36% | 0.81x |
| 4 | STRK/USD | 90.291 | 0.0639 | +0.58% | 1.20x |
| 5 | ALGO/USD | 81.571 | 0.11857 | +0.84% | 3.34x |
| 6 | DASH/USD | 78.742 | 32.095 | +1.18% | 1.16x |
| 7 | NEAR/USD | 74.694 | 2.3588 | +1.64% | 5.10x |
| 8 | ETH/USD | 71.906 | 1573.36 | +0.42% | 0.82x |
| 9 | UNI/USD | 63.836 | 4.6213 | +0.63% | 1.01x |
| 10 | HYPE/USD | 57.906 | 65.12 | +0.22% | 1.97x |
| 11 | LINK/USD | 53.558 | 7.50939 | +1.04% | 74.15x |
| 12 | XDG/USD | 48.179 | 0.0466249 | +0.54% | 9.34x |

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

- Persisted scans: 5914; predictions: 56998; observations: 3571534.
- Matured sampled outcomes across 1/6/24/48h: 173717; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1166 (sampled only; not a success-rate estimate).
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

**Writer:** 52705504361 · **Generation:** 5914 · **Legacy run:** 52705504361
**Main quote time:** 2026-12-30T07:50:36.160567+00:00 · **Legacy report time:** 2026-12-30T07:51:12.794665+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 946.74 | 116.46 | +1.18% | 7.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.11857 | 100.76 | +0.84% | 3.34x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.3588 | 97.88 | +1.64% | 5.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | STRK/USD ⭐ | 0.0639 | 95.16 | +0.58% | 1.20x | STRONG 93/100 | HIGH 62/100 | Watch |
| 5 | NIGHT/USD | 0.04445 | 91.83 | +0.36% | 0.81x | STRONG 76/100 | HIGH 62/100 | Watch |
| 6 | CC/USD | 0.0975 | 91.12 | +0.47% | 0.24x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 7 | DASH/USD ⭐ | 32.095 | 86.18 | +1.18% | 1.16x | STRONG 83/100 | HIGH 68/100 | Watch |
| 8 | LINK/USD | 7.50939 | 73.75 | +1.04% | 74.15x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 9 | ETH/USD | 1573.36 | 72.15 | +0.42% | 0.82x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 10 | HYPE/USD | 65.12 | 68.71 | +0.22% | 1.97x | STRONG 79/100 | HIGH 55/100 | Watch |
| 11 | UNI/USD | 4.6213 | 67.07 | +0.63% | 1.01x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 12 | XDG/USD | 0.0466249 | 65.86 | +0.54% | 9.34x | STRONG 88/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 947.43 | 99.28 | +1.18% | 7.02x | 58774 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.11841 | 95.51 | +0.84% | 3.34x | 12530 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.3591 | 94.10 | +1.64% | 5.10x | 17515 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PENGU/USD | 0.003691 | 93.06 | +1.07% | 2.91x | 11238 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | STRK/USD ⭐ | 0.06391 | 84.05 | +0.58% | 1.20x | 12379 | STRONG 82/100 | HIGH 68/100 | Watch |
| 6 | ENA/USD | 0.1221 | 83.99 | +0.74% | 5.86x | 3224 | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 7 | DASH/USD ⭐ | 32.123 | 79.96 | +1.18% | 1.16x | 2838 | STRONG 85/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, ALGO/USD, NEAR/USD, STRK/USD, DASH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
