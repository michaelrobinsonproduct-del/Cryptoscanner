# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T08:26:06.074659+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47498501266
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 98ee60f20872d91b190e04cd4a4c996782e770a4 (atomic ledger/results publication)
**Ledger generation:** 3103 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.06958 | 97.992 | 82.368 | +7.79% | +0.96% | 2.08x | 10.1 | 2026-12-05T08:25:57.352959+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | TON/USD | 0.73 | 91.483 | 76.972 | +6.26% | +0.69% | 2.11x | 13.8 | 2026-12-05T08:25:57.352959+00:00 | Not calibrated | STRONG 96/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ENA/USD | 0.0883 | 88.465 | 76.514 | +3.88% | +0.34% | 2.02x | 11.3 | 2026-12-05T08:25:57.352959+00:00 | Not calibrated | STRONG 94/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | BNB/USD | 443.16 | 87.760 | 74.766 | +3.13% | +0.16% | 2.22x | 4.3 | 2026-12-05T08:25:57.352959+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 5 | UNI/USD | 3.8259 | 86.624 | 72.956 | +2.88% | -0.00% | 2.37x | 4.4 | 2026-12-05T08:25:57.352959+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SKY/USD | 0.04251 | 82.231 | 72.596 | +6.28% | +0.45% | 1.74x | 11.8 | 2026-12-05T08:25:57.352959+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Consider small entry | WATCH |
| 7 | XLM/USD | 0.10671 | 77.163 | 74.746 | +2.86% | +0.39% | 1.05x | 0.6 | 2026-12-05T08:25:57.352959+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 8 | VVV/USD | 22.494 | 74.716 | 78.438 | +4.05% | +0.40% | 0.43x | 9.8 | 2026-12-05T08:25:57.352959+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | BILL/USD | 0.003486 | 73.880 | 70.472 | +9.62% | +1.43% | 0.63x | 14.4 | 2026-12-05T08:25:57.352959+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | TRUMP/USD | 0.7423 | 69.611 | 72.635 | +7.70% | +0.98% | 0.21x | 21.6 | 2026-12-05T08:25:57.352959+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5651 | 67.243 | 67.111 | +1.86% | +0.32% | 0.85x | 1.8 | 2026-12-05T08:25:57.352959+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 12 | W/USD | 0.007159 | 66.363 | 63.701 | +4.48% | +0.49% | 1.02x | 2.8 | 2026-12-05T08:25:57.352959+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 82.368 | 0.06958 | +0.96% | 2.08x |
| 2 | VVV/USD | 78.438 | 22.494 | +0.40% | 0.43x |
| 3 | TON/USD | 76.972 | 0.73 | +0.69% | 2.11x |
| 4 | ENA/USD | 76.514 | 0.0883 | +0.34% | 2.02x |
| 5 | BNB/USD | 74.766 | 443.16 | +0.16% | 2.22x |
| 6 | XLM/USD | 74.746 | 0.10671 | +0.39% | 1.05x |
| 7 | UNI/USD | 72.956 | 3.8259 | -0.00% | 2.37x |
| 8 | TRUMP/USD | 72.635 | 0.7423 | +0.98% | 0.21x |
| 9 | SKY/USD | 72.596 | 0.04251 | +0.45% | 1.74x |
| 10 | BILL/USD | 70.472 | 0.003486 | +1.43% | 0.63x |
| 11 | SUI/USD | 67.111 | 0.5651 | +0.32% | 0.85x |
| 12 | W/USD | 63.701 | 0.007159 | +0.49% | 1.02x |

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

- Persisted scans: 3103; predictions: 28235; observations: 1881867.
- Matured sampled outcomes across 1/6/24/48h: 77969; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 415 (sampled only; not a success-rate estimate).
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

**Writer:** 47498501266 · **Generation:** 3103 · **Legacy run:** 47498501266
**Main quote time:** 2026-12-05T08:26:06.074659+00:00 · **Legacy report time:** 2026-12-05T08:26:39.141074+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.06958 | 97.99 | +0.96% | 2.08x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | TON/USD ⭐ | 0.73 | 91.48 | +0.69% | 2.11x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.0883 | 88.46 | +0.34% | 2.02x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | BNB/USD ⭐ | 443.16 | 87.76 | +0.16% | 2.22x | STRONG 99/100 | HIGH 55/100 | Watch |
| 5 | UNI/USD | 3.8259 | 86.62 | -0.00% | 2.37x | STRONG 73/100 | HIGH 61/100 | Watch |
| 6 | SKY/USD ⭐ | 0.04251 | 82.23 | +0.45% | 1.74x | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 7 | XLM/USD ⭐ | 0.10671 | 77.16 | +0.39% | 1.05x | STRONG 84/100 | HIGH 62/100 | Watch |
| 8 | VVV/USD | 22.494 | 74.72 | +0.40% | 0.43x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 9 | BILL/USD | 0.003486 | 73.88 | +1.43% | 0.63x | MODERATE 62/100 | VERY_HIGH 81/100 | Watch |
| 10 | TRUMP/USD | 0.7423 | 69.61 | +0.98% | 0.21x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 11 | SUI/USD | 0.5651 | 67.24 | +0.32% | 0.85x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 12 | W/USD | 0.007159 | 66.36 | +0.49% | 1.02x | MODERATE 68/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BNB/USD ⭐ | 443.16 | 89.50 | +0.16% | 2.22x | 19424 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ENA/USD ⭐ | 0.0883 | 88.71 | +0.34% | 2.02x | 10365 | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.06955 | 84.64 | +0.96% | 2.08x | 9011 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | BAT/USD | 0.06094 | 83.76 | +0.81% | 8.65x | 3758 | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 5 | TON/USD ⭐ | 0.728 | 82.50 | +0.69% | 2.11x | 6897 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 6 | XLM/USD ⭐ | 0.106689 | 81.62 | +0.39% | 1.05x | 32393 | STRONG 86/100 | HIGH 62/100 | Watch |
| 7 | ASTER/USD | 0.35514 | 78.35 | +0.96% | 1.01x | 8289 | MODERATE 69/100 | HIGH 68/100 | Watch |
| 8 | SKY/USD ⭐ | 0.04251 | 77.03 | +0.45% | 1.74x | 5626 | STRONG 89/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** CC/USD, TON/USD, ENA/USD, BNB/USD, SKY/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
