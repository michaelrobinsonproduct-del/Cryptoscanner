# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T05:16:33.266689+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46581500060
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 9161302b04751be1d84f82e0c2fd0f24023001bf (atomic ledger/results publication)
**Ledger generation:** 2543 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.352 | 87.933 | 96.207 | +8.11% | -0.13% | 0.24x | 7.6 | 2026-12-01T05:16:25.527233+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.7881 | 86.213 | 70.512 | +5.69% | +0.14% | 3.85x | 12.7 | 2026-12-01T05:16:25.527233+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.2918 | 84.344 | 87.906 | +4.92% | +0.05% | 0.62x | 3.0 | 2026-12-01T05:16:25.527233+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0599074 | 71.741 | 62.187 | +1.05% | -0.04% | 1.97x | 0.3 | 2026-12-01T05:16:25.527233+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LINK/USD | 9.36536 | 71.408 | 66.847 | +1.80% | -0.01% | 1.46x | 1.5 | 2026-12-01T05:16:25.527233+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002947 | 71.102 | 80.830 | +5.14% | -0.27% | 0.16x | 10.2 | 2026-12-01T05:16:25.527233+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.09143 | 69.398 | 64.733 | +9.52% | +0.24% | 1.35x | 35.0 | 2026-12-01T05:16:25.527233+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 8 | ETH/USD | 1697.41 | 68.108 | 69.248 | +2.04% | -0.08% | 0.93x | 0.1 | 2026-12-01T05:16:25.527233+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ADA/USD | 0.151056 | 65.576 | 66.959 | +2.64% | -0.13% | 0.93x | 3.9 | 2026-12-01T05:16:25.527233+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.773e-06 | 61.767 | 74.231 | +4.81% | -1.42% | 0.46x | 7.9 | 2026-12-01T05:16:25.527233+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | HYPE/USD | 69.47 | 61.721 | 68.285 | +2.21% | -0.25% | 0.47x | 4.3 | 2026-12-01T05:16:25.527233+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | AUD/USD | 0.66419 | 60.661 | 45.571 | +0.46% | +0.02% | 2.71x | 1.2 | 2026-12-01T05:16:25.527233+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.207 | 26.352 | -0.13% | 0.24x |
| 2 | NEAR/USD | 87.906 | 3.2918 | +0.05% | 0.62x |
| 3 | PUMP/USD | 80.830 | 0.002947 | -0.27% | 0.16x |
| 4 | PEPE/USD | 74.231 | 3.773e-06 | -1.42% | 0.46x |
| 5 | TRUMP/USD | 70.512 | 0.7881 | +0.14% | 3.85x |
| 6 | ETH/USD | 69.248 | 1697.41 | -0.08% | 0.93x |
| 7 | HYPE/USD | 68.285 | 69.47 | -0.25% | 0.47x |
| 8 | ADA/USD | 66.959 | 0.151056 | -0.13% | 0.93x |
| 9 | LINK/USD | 66.847 | 9.36536 | -0.01% | 1.46x |
| 10 | USELESS/USD | 64.733 | 0.09143 | +0.24% | 1.35x |
| 11 | XDG/USD | 62.187 | 0.0599074 | -0.04% | 1.97x |
| 12 | AUD/USD | 45.571 | 0.66419 | +0.02% | 2.71x |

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

- Persisted scans: 2543; predictions: 22712; observations: 1541175.
- Matured sampled outcomes across 1/6/24/48h: 59820; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46581500060 · **Generation:** 2543 · **Legacy run:** 46581500060
**Main quote time:** 2026-12-01T05:16:33.266689+00:00 · **Legacy report time:** 2026-12-01T05:17:20.335505+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 26.352 | 87.93 | -0.13% | 0.24x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.7881 | 86.21 | +0.14% | 3.85x | STRONG 93/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD | 3.2918 | 84.34 | +0.05% | 0.62x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 4 | XDG/USD | 0.0599074 | 71.74 | -0.04% | 1.97x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | LINK/USD | 9.36536 | 71.41 | -0.01% | 1.46x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 6 | PUMP/USD | 0.002947 | 71.10 | -0.27% | 0.16x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 7 | USELESS/USD ⭐ | 0.09143 | 69.40 | +0.24% | 1.35x | STRONG 80/100 | HIGH 67/100 | Watch |
| 8 | ETH/USD | 1697.41 | 68.11 | -0.08% | 0.93x | WEAK 39/100 | HIGH 68/100 | Watch |
| 9 | ADA/USD | 0.151056 | 65.58 | -0.13% | 0.93x | WEAK 38/100 | HIGH 68/100 | Watch |
| 10 | PEPE/USD | 3.773e-06 | 61.77 | -1.42% | 0.46x | WEAK 36/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | HYPE/USD | 69.47 | 61.72 | -0.25% | 0.47x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | AUD/USD | 0.66419 | 60.66 | +0.02% | 2.71x | STRONG 75/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7876 | 82.66 | +0.14% | 3.85x | 5679 | STRONG 91/100 | HIGH 61/100 | Watch |
| 2 | SKY/USD | 0.05187 | 76.92 | +0.12% | 1.64x | 6817 | STRONG 73/100 | HIGH 60/100 | Watch |
| 3 | USELESS/USD ⭐ | 0.09162 | 76.45 | +0.24% | 1.35x | 3080 | STRONG 83/100 | HIGH 67/100 | Watch |

**Same-run overlap:** TRUMP/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
