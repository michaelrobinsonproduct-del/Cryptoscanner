# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T09:47:14.014076+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46619531919
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 5a8f2f5808bccd2c2b42ddee70debf304dc2dc1b (atomic ledger/results publication)
**Ledger generation:** 2570 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.111 | 110.699 | 96.174 | +7.12% | +0.77% | 2.07x | 7.7 | 2026-12-01T09:47:06.626861+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.002957 | 93.799 | 90.137 | +5.49% | +0.61% | 1.06x | 3.4 | 2026-12-01T09:47:06.626861+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.2992 | 91.070 | 89.107 | +5.15% | +0.38% | 1.01x | 3.9 | 2026-12-01T09:47:06.626861+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 4 | HYPE/USD | 69.78 | 90.527 | 72.207 | +2.66% | +0.66% | 3.74x | 2.9 | 2026-12-01T09:47:06.626861+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | QNT/USD | 146.56 | 85.437 | 70.335 | +4.72% | +0.02% | 3.16x | 8.2 | 2026-12-01T09:47:06.626861+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ADA/USD | 0.151442 | 75.318 | 72.502 | +2.90% | +0.39% | 1.09x | 1.6 | 2026-12-01T09:47:06.626861+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SKY/USD | 0.05249 | 73.323 | 69.356 | +5.34% | +0.46% | 1.17x | 9.5 | 2026-12-01T09:47:06.626861+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XTEN/USD | 0.1435 | 72.348 | 79.079 | +7.98% | -0.41% | 0.53x | 41.8 | 2026-12-01T09:47:06.626861+00:00 | Not calibrated | WEAK 26/100 | EXTREME 98/100 | Do nothing | WATCH |
| 9 | XRP/USD | 0.96144 | 71.684 | 69.217 | +2.08% | +0.32% | 1.09x | 0.6 | 2026-12-01T09:47:06.626861+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XBT/USD | 61158.7 | 70.136 | 74.047 | +2.72% | +0.31% | 0.45x | 0.0 | 2026-12-01T09:47:06.626861+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 73.63 | 68.366 | 65.329 | +1.57% | +0.27% | 1.17x | 1.4 | 2026-12-01T09:47:06.626861+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ETH/USD | 1708.35 | 67.434 | 73.852 | +2.70% | +0.18% | 0.27x | 0.1 | 2026-12-01T09:47:06.626861+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.174 | 26.111 | +0.77% | 2.07x |
| 2 | PUMP/USD | 90.137 | 0.002957 | +0.61% | 1.06x |
| 3 | NEAR/USD | 89.107 | 3.2992 | +0.38% | 1.01x |
| 4 | XTEN/USD | 79.079 | 0.1435 | -0.41% | 0.53x |
| 5 | XBT/USD | 74.047 | 61158.7 | +0.31% | 0.45x |
| 6 | ETH/USD | 73.852 | 1708.35 | +0.18% | 0.27x |
| 7 | ADA/USD | 72.502 | 0.151442 | +0.39% | 1.09x |
| 8 | HYPE/USD | 72.207 | 69.78 | +0.66% | 3.74x |
| 9 | QNT/USD | 70.335 | 146.56 | +0.02% | 3.16x |
| 10 | SKY/USD | 69.356 | 0.05249 | +0.46% | 1.17x |
| 11 | XRP/USD | 69.217 | 0.96144 | +0.32% | 1.09x |
| 12 | SOL/USD | 65.329 | 73.63 | +0.27% | 1.17x |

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

- Persisted scans: 2570; predictions: 23036; observations: 1557644.
- Matured sampled outcomes across 1/6/24/48h: 60863; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 197 (sampled only; not a success-rate estimate).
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

**Writer:** 46619531919 · **Generation:** 2570 · **Legacy run:** 46619531919
**Main quote time:** 2026-12-01T09:47:14.014076+00:00 · **Legacy report time:** 2026-12-01T09:48:10.294913+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.111 | 110.70 | +0.77% | 2.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002957 | 93.80 | +0.61% | 1.06x | STRONG 92/100 | HIGH 62/100 | Watch |
| 3 | NEAR/USD ⭐ | 3.2992 | 91.07 | +0.38% | 1.01x | STRONG 91/100 | HIGH 62/100 | Watch |
| 4 | HYPE/USD ⭐ | 69.78 | 90.53 | +0.66% | 3.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | QNT/USD | 146.56 | 85.44 | +0.02% | 3.16x | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | ADA/USD ⭐ | 0.151442 | 75.32 | +0.39% | 1.09x | STRONG 83/100 | HIGH 62/100 | Watch |
| 7 | SKY/USD ⭐ | 0.05249 | 73.32 | +0.46% | 1.17x | STRONG 82/100 | HIGH 62/100 | Watch |
| 8 | XTEN/USD | 0.1435 | 72.35 | -0.41% | 0.53x | WEAK 26/100 | EXTREME 98/100 | Do nothing |
| 9 | XRP/USD ⭐ | 0.96144 | 71.68 | +0.32% | 1.09x | STRONG 81/100 | HIGH 62/100 | Watch |
| 10 | XBT/USD | 61158.7 | 70.14 | +0.31% | 0.45x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD | 73.63 | 68.37 | +0.27% | 1.17x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 12 | ETH/USD | 1708.35 | 67.43 | +0.18% | 0.27x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.138 | 91.58 | +0.77% | 2.07x | 10726 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 3.3005 | 91.47 | +0.38% | 1.01x | 17894 | STRONG 91/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD ⭐ | 69.62 | 88.25 | +0.66% | 3.74x | 21674 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PUMP/USD ⭐ | 0.002956 | 87.57 | +0.61% | 1.06x | 7200 | STRONG 89/100 | HIGH 62/100 | Watch |
| 5 | SYRUP/USD | 0.07695 | 85.34 | +2.46% | 2.63x | 3434 | STRONG 93/100 | HIGH 66/100 | Consider small entry |
| 6 | ADA/USD ⭐ | 0.151536 | 77.56 | +0.39% | 1.09x | 8342 | STRONG 84/100 | HIGH 62/100 | Watch |
| 7 | XRP/USD ⭐ | 0.96109 | 76.10 | +0.32% | 1.09x | 21492 | STRONG 83/100 | HIGH 62/100 | Watch |
| 8 | SKY/USD ⭐ | 0.05249 | 76.10 | +0.46% | 1.17x | 6505 | STRONG 83/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD, PUMP/USD, NEAR/USD, HYPE/USD, ADA/USD, SKY/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
