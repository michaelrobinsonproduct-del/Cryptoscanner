# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T13:33:09.841931+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46892038711
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 243d140093e8d474846c548a72ee2ce45ad12758 (atomic ledger/results publication)
**Ledger generation:** 2734 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 150.28 | 85.496 | 69.996 | +4.80% | +0.10% | 2.51x | 4.7 | 2026-12-02T13:33:01.967150+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1679.16 | 77.144 | 62.347 | +1.05% | -0.04% | 6.11x | 0.1 | 2026-12-02T13:33:01.967150+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SPACE/USD | 0.006371 | 77.089 | 58.852 | +4.14% | +0.65% | 8.93x | 3.1 | 2026-12-02T13:33:01.967150+00:00 | Not calibrated | STRONG 94/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | LINK/USD | 8.9796 | 74.767 | 58.356 | +0.83% | +0.28% | 2.59x | 1.5 | 2026-12-02T13:33:01.967150+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | CC/USD | 0.07791 | 74.708 | 58.676 | +3.87% | +0.68% | 2.26x | 7.7 | 2026-12-02T13:33:01.967150+00:00 | Not calibrated | STRONG 92/100 | HIGH 60/100 | Consider small entry | WATCH |
| 6 | XDG/USD | 0.0592544 | 72.901 | 57.215 | +0.98% | +0.14% | 11.25x | 0.4 | 2026-12-02T13:33:01.967150+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SENT/USD | 0.027049 | 70.997 | 63.104 | +5.47% | +0.30% | 1.64x | 12.9 | 2026-12-02T13:33:01.967150+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6743 | 69.391 | 59.164 | +1.05% | +0.37% | 1.84x | 1.5 | 2026-12-02T13:33:01.967150+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TRX/USD | 0.292748 | 63.957 | 49.178 | +1.55% | -0.04% | 4.18x | 0.9 | 2026-12-02T13:33:01.967150+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 10 | RARE/USD | 0.01117 | 59.330 | 63.145 | +7.61% | +0.90% | 0.17x | 27.0 | 2026-12-02T13:33:01.967150+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.149143 | 57.976 | 50.809 | +0.61% | +0.41% | 1.51x | 4.1 | 2026-12-02T13:33:01.967150+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XBT/USD | 59887.4 | 53.427 | 57.939 | +0.42% | +0.01% | 0.54x | 0.0 | 2026-12-02T13:33:01.967150+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 69.996 | 150.28 | +0.10% | 2.51x |
| 2 | RARE/USD | 63.145 | 0.01117 | +0.90% | 0.17x |
| 3 | SENT/USD | 63.104 | 0.027049 | +0.30% | 1.64x |
| 4 | ETH/USD | 62.347 | 1679.16 | -0.04% | 6.11x |
| 5 | SUI/USD | 59.164 | 0.6743 | +0.37% | 1.84x |
| 6 | SPACE/USD | 58.852 | 0.006371 | +0.65% | 8.93x |
| 7 | CC/USD | 58.676 | 0.07791 | +0.68% | 2.26x |
| 8 | LINK/USD | 58.356 | 8.9796 | +0.28% | 2.59x |
| 9 | XBT/USD | 57.939 | 59887.4 | +0.01% | 0.54x |
| 10 | XDG/USD | 57.215 | 0.0592544 | +0.14% | 11.25x |
| 11 | ADA/USD | 50.809 | 0.149143 | +0.41% | 1.51x |
| 12 | TRX/USD | 49.178 | 0.292748 | -0.04% | 4.18x |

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

- Persisted scans: 2734; predictions: 24874; observations: 1657810.
- Matured sampled outcomes across 1/6/24/48h: 68151; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 315 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46892038711 · **Generation:** 2734 · **Legacy run:** 46892038711
**Main quote time:** 2026-12-02T13:33:09.841931+00:00 · **Legacy report time:** 2026-12-02T13:33:58.675975+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 150.28 | 85.50 | +0.10% | 2.51x | STRONG 98/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD | 1679.16 | 77.14 | -0.04% | 6.11x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | SPACE/USD ⭐ | 0.006371 | 77.09 | +0.65% | 8.93x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | LINK/USD | 8.9796 | 74.77 | +0.28% | 2.59x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | CC/USD ⭐ | 0.07791 | 74.71 | +0.68% | 2.26x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 6 | XDG/USD ⭐ | 0.0592544 | 72.90 | +0.14% | 11.25x | STRONG 91/100 | HIGH 55/100 | Watch |
| 7 | SENT/USD ⭐ | 0.027049 | 71.00 | +0.30% | 1.64x | STRONG 85/100 | VERY_HIGH 73/100 | Watch |
| 8 | SUI/USD ⭐ | 0.6743 | 69.39 | +0.37% | 1.84x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 9 | TRX/USD | 0.292748 | 63.96 | -0.04% | 4.18x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 10 | RARE/USD | 0.01117 | 59.33 | +0.90% | 0.17x | MODERATE 50/100 | EXTREME 94/100 | Do nothing |
| 11 | ADA/USD | 0.149143 | 57.98 | +0.41% | 1.51x | STRONG 74/100 | HIGH 55/100 | Watch |
| 12 | XBT/USD | 59887.4 | 53.43 | +0.01% | 0.54x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.00636 | 92.14 | +0.65% | 8.93x | 4713 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | QNT/USD ⭐ | 150.15 | 85.96 | +0.10% | 2.51x | 6192 | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | CC/USD ⭐ | 0.07791 | 83.50 | +0.68% | 2.26x | 5253 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | SENT/USD ⭐ | 0.02705 | 76.64 | +0.30% | 1.64x | 5588 | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0592544 | 69.19 | +0.14% | 11.25x | 6332 | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | MON/USD | 0.00882 | 61.38 | +0.91% | 1.28x | 12995 | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | SUI/USD ⭐ | 0.6739 | 60.93 | +0.37% | 1.84x | 4957 | STRONG 85/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** QNT/USD, SPACE/USD, CC/USD, XDG/USD, SENT/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
