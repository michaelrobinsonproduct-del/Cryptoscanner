# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T08:48:34.613868+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46609729568
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** b334458062544e6ccfe31966b390cabe4fafcde4 (atomic ledger/results publication)
**Ledger generation:** 2564 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 9.35438 | 81.802 | 65.165 | +1.68% | +0.40% | 2.46x | 3.2 | 2026-12-01T08:48:26.449191+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ADA/USD | 0.150095 | 81.437 | 65.102 | +1.98% | +0.27% | 4.55x | 2.7 | 2026-12-01T08:48:26.449191+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.6782 | 80.600 | 63.676 | +1.34% | +0.38% | 3.80x | 1.5 | 2026-12-01T08:48:26.449191+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 60727.6 | 70.704 | 68.978 | +2.00% | +0.33% | 1.01x | 0.0 | 2026-12-01T08:48:26.449191+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 5 | NEAR/USD | 3.2399 | 67.810 | 75.684 | +3.26% | +0.06% | 0.18x | 4.3 | 2026-12-01T08:48:26.449191+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1697.61 | 66.815 | 69.333 | +2.05% | +0.39% | 0.55x | 0.1 | 2026-12-01T08:48:26.449191+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 73.14 | 66.198 | 60.593 | +0.90% | +0.38% | 1.37x | 1.4 | 2026-12-01T08:48:26.449191+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002904 | 65.140 | 74.477 | +3.60% | +0.07% | 0.03x | 6.9 | 2026-12-01T08:48:26.449191+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | HYPE/USD | 69.09 | 62.753 | 65.086 | +1.65% | +0.66% | 0.44x | 2.9 | 2026-12-01T08:48:26.449191+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.95169 | 61.230 | 61.600 | +1.04% | +0.23% | 0.85x | 1.4 | 2026-12-01T08:48:26.449191+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SYRUP/USD | 0.07475 | 57.692 | 65.894 | +6.72% | -0.44% | 0.40x | 22.8 | 2026-12-01T08:48:26.449191+00:00 | Not calibrated | WEAK 24/100 | EXTREME 93/100 | Do nothing | WATCH |
| 12 | BNB/USD | 562.69 | 53.753 | 47.375 | +1.62% | +0.21% | 1.53x | 2.0 | 2026-12-01T08:48:26.449191+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 75.684 | 3.2399 | +0.06% | 0.18x |
| 2 | PUMP/USD | 74.477 | 0.002904 | +0.07% | 0.03x |
| 3 | ETH/USD | 69.333 | 1697.61 | +0.39% | 0.55x |
| 4 | XBT/USD | 68.978 | 60727.6 | +0.33% | 1.01x |
| 5 | SYRUP/USD | 65.894 | 0.07475 | -0.44% | 0.40x |
| 6 | LINK/USD | 65.165 | 9.35438 | +0.40% | 2.46x |
| 7 | ADA/USD | 65.102 | 0.150095 | +0.27% | 4.55x |
| 8 | HYPE/USD | 65.086 | 69.09 | +0.66% | 0.44x |
| 9 | SUI/USD | 63.676 | 0.6782 | +0.38% | 3.80x |
| 10 | XRP/USD | 61.600 | 0.95169 | +0.23% | 0.85x |
| 11 | SOL/USD | 60.593 | 73.14 | +0.38% | 1.37x |
| 12 | BNB/USD | 47.375 | 562.69 | +0.21% | 1.53x |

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

- Persisted scans: 2564; predictions: 22964; observations: 1553984.
- Matured sampled outcomes across 1/6/24/48h: 60618; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46609729568 · **Generation:** 2564 · **Legacy run:** 46609729568
**Main quote time:** 2026-12-01T08:48:34.613868+00:00 · **Legacy report time:** 2026-12-01T08:49:36.355923+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 9.35438 | 81.80 | +0.40% | 2.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.150095 | 81.44 | +0.27% | 4.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.6782 | 80.60 | +0.38% | 3.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 60727.6 | 70.70 | +0.33% | 1.01x | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | NEAR/USD | 3.2399 | 67.81 | +0.06% | 0.18x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1697.61 | 66.81 | +0.39% | 0.55x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 73.14 | 66.20 | +0.38% | 1.37x | STRONG 78/100 | HIGH 55/100 | Watch |
| 8 | PUMP/USD | 0.002904 | 65.14 | +0.07% | 0.03x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 9 | HYPE/USD | 69.09 | 62.75 | +0.66% | 0.44x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.95169 | 61.23 | +0.23% | 0.85x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 11 | SYRUP/USD | 0.07475 | 57.69 | -0.44% | 0.40x | WEAK 24/100 | EXTREME 93/100 | Do nothing |
| 12 | BNB/USD | 562.69 | 53.75 | +0.21% | 1.53x | STRONG 72/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD | 0.05181 | 80.53 | +0.56% | 2.23x | 6861 | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 60783.9 | 78.10 | +0.33% | 1.01x | 169508 | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6782 | 74.34 | +0.38% | 3.80x | 7032 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ADA/USD ⭐ | 0.150007 | 73.61 | +0.27% | 4.55x | 8239 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | LINK/USD ⭐ | 9.35302 | 72.29 | +0.40% | 2.46x | 6117 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LINK/USD, ADA/USD, SUI/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
