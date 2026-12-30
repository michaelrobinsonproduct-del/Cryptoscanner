# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T14:34:54.418865+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52770306691
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 062abd83676c5c54b10a2cf20ab1fb7a0d50151e (atomic ledger/results publication)
**Ledger generation:** 5951 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 963.94 | 117.781 | 97.408 | +11.46% | +1.07% | 15.64x | 5.2 | 2026-12-30T14:34:45.641110+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 4.7822 | 115.215 | 91.335 | +5.96% | +1.78% | 6.70x | 6.1 | 2026-12-30T14:34:45.641110+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.4723 | 101.574 | 97.169 | +8.46% | +1.20% | 0.84x | 5.7 | 2026-12-30T14:34:45.641110+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ETH/USD | 1583.53 | 93.185 | 75.593 | +3.08% | +0.52% | 3.23x | 2.0 | 2026-12-30T14:34:45.641110+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | CC/USD | 0.0976 | 90.636 | 99.137 | +8.95% | -2.03% | 1.17x | 1.0 | 2026-12-30T14:34:45.641110+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 6 | PENGU/USD | 0.003525 | 89.061 | 90.350 | +7.57% | +0.14% | 0.80x | 8.5 | 2026-12-30T14:34:45.641110+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1252 | 88.358 | 76.140 | +7.19% | -0.56% | 4.48x | 16.0 | 2026-12-30T14:34:45.641110+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 8 | XBT/USD | 48849.4 | 83.402 | 67.036 | +1.72% | +0.27% | 7.23x | 0.0 | 2026-12-30T14:34:45.641110+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | LINK/USD | 7.54472 | 82.691 | 65.874 | +1.92% | +0.36% | 13.62x | 2.4 | 2026-12-30T14:34:45.641110+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | NIGHT/USD | 0.04274 | 82.079 | 86.936 | +4.73% | +0.16% | 0.43x | 2.3 | 2026-12-30T14:34:45.641110+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ALGO/USD | 0.11842 | 81.777 | 80.644 | +4.21% | +0.16% | 1.03x | 7.6 | 2026-12-30T14:34:45.641110+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 12 | HYPE/USD | 65.67 | 79.008 | 63.856 | +1.37% | +0.03% | 8.73x | 1.5 | 2026-12-30T14:34:45.641110+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.137 | 0.0976 | -2.03% | 1.17x |
| 2 | ZEC/USD | 97.408 | 963.94 | +1.07% | 15.64x |
| 3 | NEAR/USD | 97.169 | 2.4723 | +1.20% | 0.84x |
| 4 | UNI/USD | 91.335 | 4.7822 | +1.78% | 6.70x |
| 5 | PENGU/USD | 90.350 | 0.003525 | +0.14% | 0.80x |
| 6 | NIGHT/USD | 86.936 | 0.04274 | +0.16% | 0.43x |
| 7 | ALGO/USD | 80.644 | 0.11842 | +0.16% | 1.03x |
| 8 | ENA/USD | 76.140 | 0.1252 | -0.56% | 4.48x |
| 9 | ETH/USD | 75.593 | 1583.53 | +0.52% | 3.23x |
| 10 | XBT/USD | 67.036 | 48849.4 | +0.27% | 7.23x |
| 11 | LINK/USD | 65.874 | 7.54472 | +0.36% | 13.62x |
| 12 | HYPE/USD | 63.856 | 65.67 | +0.03% | 8.73x |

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

- Persisted scans: 5951; predictions: 57442; observations: 3593889.
- Matured sampled outcomes across 1/6/24/48h: 175171; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52770306691 · **Generation:** 5951 · **Legacy run:** 52770306691
**Main quote time:** 2026-12-30T14:34:54.418865+00:00 · **Legacy report time:** 2026-12-30T14:35:34.698366+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 963.94 | 117.78 | +1.07% | 15.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD | 4.7822 | 115.22 | +1.78% | 6.70x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.4723 | 101.57 | +1.20% | 0.84x | STRONG 90/100 | HIGH 62/100 | Watch |
| 4 | ETH/USD | 1583.53 | 93.18 | +0.52% | 3.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | CC/USD | 0.0976 | 90.64 | -2.03% | 1.17x | MODERATE 55/100 | VERY_HIGH 72/100 | Do nothing |
| 6 | PENGU/USD | 0.003525 | 89.06 | +0.14% | 0.80x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 7 | ENA/USD | 0.1252 | 88.36 | -0.56% | 4.48x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 8 | XBT/USD | 48849.4 | 83.40 | +0.27% | 7.23x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 9 | LINK/USD | 7.54472 | 82.69 | +0.36% | 13.62x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 10 | NIGHT/USD | 0.04274 | 82.08 | +0.16% | 0.43x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 11 | ALGO/USD ⭐ | 0.11842 | 81.78 | +0.16% | 1.03x | STRONG 76/100 | HIGH 62/100 | Watch |
| 12 | HYPE/USD | 65.67 | 79.01 | +0.03% | 8.73x | STRONG 85/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11845 | 91.14 | +0.07% | 1.27x | 15056 | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.4779 | 90.86 | +0.13% | 1.24x | 24757 | STRONG 80/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NEAR/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
