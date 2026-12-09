# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T20:54:48.218344+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48402078660
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 64e07195a25afef3dc8f43f4deaaf1ebeb001a8a (atomic ledger/results publication)
**Ledger generation:** 3588 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.73 | 99.015 | 94.442 | +5.75% | +0.84% | 1.04x | 1.6 | 2026-12-09T20:54:38.171629+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XBT/USD | 49971.8 | 98.573 | 94.627 | +5.66% | +0.41% | 1.19x | 0.0 | 2026-12-09T20:54:38.171629+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1498.67 | 92.606 | 88.713 | +4.92% | +0.59% | 1.09x | 1.5 | 2026-12-09T20:54:38.171629+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 61.74 | 85.048 | 78.352 | +3.45% | +0.80% | 1.27x | 1.6 | 2026-12-09T20:54:38.171629+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LTC/USD | 35.57 | 80.245 | 63.720 | +1.80% | +0.48% | 2.41x | 5.6 | 2026-12-09T20:54:38.171629+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.81057 | 75.602 | 74.522 | +2.80% | +0.78% | 0.72x | 0.1 | 2026-12-09T20:54:38.171629+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CAP/USD | 0.093054 | 75.457 | 75.115 | +11.60% | +0.54% | 0.76x | 15.9 | 2026-12-09T20:54:38.171629+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XMR/USD | 348.19 | 71.122 | 50.817 | +0.39% | +1.06% | 2.56x | 13.9 | 2026-12-09T20:54:38.171629+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Consider small entry | WATCH |
| 9 | XDG/USD | 0.048844 | 69.856 | 59.209 | +0.66% | +0.76% | 1.69x | 0.8 | 2026-12-09T20:54:38.171629+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ADA/USD | 0.129772 | 69.165 | 64.689 | +1.76% | +0.78% | 1.06x | 5.3 | 2026-12-09T20:54:38.171629+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PAXG/USD | 3815.05 | 68.742 | 68.142 | +2.30% | +1.24% | 0.44x | 0.7 | 2026-12-09T20:54:38.171629+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | VVV/USD | 23.838 | 67.103 | 66.938 | +3.66% | +0.86% | 0.58x | 8.8 | 2026-12-09T20:54:38.171629+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 94.627 | 49971.8 | +0.41% | 1.19x |
| 2 | HYPE/USD | 94.442 | 62.73 | +0.84% | 1.04x |
| 3 | ETH/USD | 88.713 | 1498.67 | +0.59% | 1.09x |
| 4 | SOL/USD | 78.352 | 61.74 | +0.80% | 1.27x |
| 5 | CAP/USD | 75.115 | 0.093054 | +0.54% | 0.76x |
| 6 | XRP/USD | 74.522 | 0.81057 | +0.78% | 0.72x |
| 7 | PAXG/USD | 68.142 | 3815.05 | +1.24% | 0.44x |
| 8 | VVV/USD | 66.938 | 23.838 | +0.86% | 0.58x |
| 9 | ADA/USD | 64.689 | 0.129772 | +0.78% | 1.06x |
| 10 | LTC/USD | 63.720 | 35.57 | +0.48% | 2.41x |
| 11 | XDG/USD | 59.209 | 0.048844 | +0.76% | 1.69x |
| 12 | XMR/USD | 50.817 | 348.19 | +1.06% | 2.56x |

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

- Persisted scans: 3588; predictions: 33784; observations: 2174190.
- Matured sampled outcomes across 1/6/24/48h: 94819; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48402078660 · **Generation:** 3588 · **Legacy run:** 48402078660
**Main quote time:** 2026-12-09T20:54:48.218344+00:00 · **Legacy report time:** 2026-12-09T20:55:15.066872+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 62.73 | 99.01 | +0.84% | 1.04x | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD | 49971.8 | 98.57 | +0.41% | 1.19x | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD | 1498.67 | 92.61 | +0.59% | 1.09x | STRONG 81/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD ⭐ | 61.74 | 85.05 | +0.80% | 1.27x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | LTC/USD | 35.57 | 80.24 | +0.48% | 2.41x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD ⭐ | 0.81057 | 75.60 | +0.78% | 0.72x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 7 | CAP/USD | 0.093054 | 75.46 | +0.54% | 0.76x | MODERATE 63/100 | HIGH 68/100 | Watch |
| 8 | XMR/USD | 348.19 | 71.12 | +1.06% | 2.56x | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 9 | XDG/USD | 0.048844 | 69.86 | +0.76% | 1.69x | STRONG 80/100 | HIGH 55/100 | Watch |
| 10 | ADA/USD | 0.129772 | 69.16 | +0.78% | 1.06x | STRONG 70/100 | HIGH 62/100 | Watch |
| 11 | PAXG/USD | 3815.05 | 68.74 | +1.24% | 0.44x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 12 | VVV/USD | 23.838 | 67.10 | +0.86% | 0.58x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 61.83 | 91.50 | +0.85% | 1.05x | 45368 | STRONG 91/100 | HIGH 62/100 | Watch |
| 2 | XRP/USD ⭐ | 0.81223 | 86.70 | +0.72% | 1.34x | 33419 | STRONG 98/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
