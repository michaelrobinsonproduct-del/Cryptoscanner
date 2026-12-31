# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T03:46:03.575225+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52895452614
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e2b1ea8d4c262380a9a4d8dbfd6358f13f55f564 (atomic ledger/results publication)
**Ledger generation:** 6013 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003672 | 102.882 | 84.593 | +5.46% | +0.66% | 3.72x | 10.9 | 2026-12-31T03:45:57.679142+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.6766 | 102.811 | 86.463 | +5.00% | +0.27% | 4.32x | 7.1 | 2026-12-31T03:45:57.679142+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.10649 | 98.985 | 98.121 | +9.41% | +0.73% | 0.72x | 3.8 | 2026-12-31T03:45:57.679142+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | HYPE/USD | 69.38 | 95.074 | 88.237 | +4.85% | +0.20% | 1.58x | 1.4 | 2026-12-31T03:45:57.679142+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SUI/USD | 0.5732 | 91.541 | 76.562 | +3.20% | +0.21% | 2.39x | 1.7 | 2026-12-31T03:45:57.679142+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | DASH/USD | 35.845 | 91.295 | 83.179 | +4.76% | +0.97% | 1.32x | 10.3 | 2026-12-31T03:45:57.679142+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Watch | WATCH |
| 7 | STRK/USD | 0.08189 | 84.009 | 92.053 | +11.28% | -0.01% | 0.20x | 15.9 | 2026-12-31T03:45:57.679142+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | XLM/USD | 0.11114 | 75.992 | 72.603 | +2.64% | -0.02% | 1.35x | 1.8 | 2026-12-31T03:45:57.679142+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 51011.1 | 74.194 | 69.896 | +2.13% | +0.35% | 1.25x | 0.0 | 2026-12-31T03:45:57.679142+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.003766 | 71.594 | 83.543 | +6.02% | -1.23% | 0.42x | 10.6 | 2026-12-31T03:45:57.679142+00:00 | Not calibrated | WEAK 36/100 | EXTREME 86/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1642.94 | 70.926 | 75.843 | +3.03% | +0.19% | 0.41x | 0.8 | 2026-12-31T03:45:57.679142+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.76757 | 68.990 | 64.554 | +1.46% | +0.12% | 1.38x | 1.3 | 2026-12-31T03:45:57.679142+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.121 | 0.10649 | +0.73% | 0.72x |
| 2 | STRK/USD | 92.053 | 0.08189 | -0.01% | 0.20x |
| 3 | HYPE/USD | 88.237 | 69.38 | +0.20% | 1.58x |
| 4 | NEAR/USD | 86.463 | 2.6766 | +0.27% | 4.32x |
| 5 | PUMP/USD | 84.593 | 0.003672 | +0.66% | 3.72x |
| 6 | PENGU/USD | 83.543 | 0.003766 | -1.23% | 0.42x |
| 7 | DASH/USD | 83.179 | 35.845 | +0.97% | 1.32x |
| 8 | SUI/USD | 76.562 | 0.5732 | +0.21% | 2.39x |
| 9 | ETH/USD | 75.843 | 1642.94 | +0.19% | 0.41x |
| 10 | XLM/USD | 72.603 | 0.11114 | -0.02% | 1.35x |
| 11 | XBT/USD | 69.896 | 51011.1 | +0.35% | 1.25x |
| 12 | XRP/USD | 64.554 | 0.76757 | +0.12% | 1.38x |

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

- Persisted scans: 6013; predictions: 58176; observations: 3631396.
- Matured sampled outcomes across 1/6/24/48h: 178193; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1189 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52895452614 · **Generation:** 6013 · **Legacy run:** 52895452614
**Main quote time:** 2026-12-31T03:46:03.575225+00:00 · **Legacy report time:** 2026-12-31T03:46:53.244576+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003672 | 102.88 | +0.66% | 3.72x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.6766 | 102.81 | +0.27% | 4.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD | 0.10649 | 98.98 | +0.73% | 0.72x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 4 | HYPE/USD ⭐ | 69.38 | 95.07 | +0.20% | 1.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.5732 | 91.54 | +0.21% | 2.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | DASH/USD ⭐ | 35.845 | 91.30 | +0.97% | 1.32x | STRONG 96/100 | HIGH 61/100 | Watch |
| 7 | STRK/USD | 0.08189 | 84.01 | -0.01% | 0.20x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 8 | XLM/USD | 0.11114 | 75.99 | -0.02% | 1.35x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD ⭐ | 51011.1 | 74.19 | +0.35% | 1.25x | STRONG 82/100 | HIGH 55/100 | Watch |
| 10 | PENGU/USD | 0.003766 | 71.59 | -1.23% | 0.42x | WEAK 36/100 | EXTREME 86/100 | Do nothing |
| 11 | ETH/USD | 1642.94 | 70.93 | +0.19% | 0.41x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.76757 | 68.99 | +0.12% | 1.38x | MODERATE 69/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.36 | 100.00 | +0.20% | 1.58x | 16611 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.6821 | 93.81 | +0.27% | 4.32x | 33618 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.003677 | 93.09 | +0.66% | 3.72x | 7230 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.5734 | 90.11 | +0.21% | 2.39x | 7919 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | DASH/USD ⭐ | 35.79 | 89.22 | +0.97% | 1.32x | 8780 | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD ⭐ | 50997.4 | 79.26 | +0.35% | 1.25x | 162557 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PUMP/USD, NEAR/USD, HYPE/USD, SUI/USD, DASH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
