# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T05:55:45.003831+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51734700257
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b4915c4107bbebf817b1536279e905add8889f3c (atomic ledger/results publication)
**Ledger generation:** 5349 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03864 | 109.082 | 92.003 | +6.42% | +0.42% | 4.23x | 5.2 | 2026-12-25T05:55:37.102108+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ANTS/USD | 0.5407 | 95.396 | 75.069 | +8.86% | +1.07% | 6.01x | 5.6 | 2026-12-25T05:55:37.102108+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 390.66 | 87.039 | 64.283 | +1.69% | +1.55% | 6.48x | 5.1 | 2026-12-25T05:55:37.102108+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 2.2729 | 76.768 | 61.813 | +1.26% | +0.26% | 2.37x | 4.0 | 2026-12-25T05:55:37.102108+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 61.62 | 74.676 | 59.108 | +0.70% | +0.11% | 2.54x | 1.6 | 2026-12-25T05:55:37.102108+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HYPE/USD | 70.69 | 72.512 | 56.967 | +0.48% | +0.37% | 2.37x | 2.8 | 2026-12-25T05:55:37.102108+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ENA/USD | 0.135 | 69.572 | 70.064 | +3.21% | -0.22% | 1.06x | 14.8 | 2026-12-25T05:55:37.102108+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | XBT/USD | 49629 | 67.556 | 61.338 | +0.91% | -0.06% | 1.65x | 0.0 | 2026-12-25T05:55:37.102108+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XRP/USD | 0.81638 | 67.041 | 59.580 | +0.73% | +0.11% | 1.69x | 1.1 | 2026-12-25T05:55:37.102108+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0504361 | 66.637 | 58.631 | +0.52% | +0.18% | 1.71x | 0.0 | 2026-12-25T05:55:37.102108+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ETH/USD | 1571.88 | 65.832 | 60.114 | +0.74% | +0.02% | 1.56x | 0.1 | 2026-12-25T05:55:37.102108+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 12 | CC/USD | 0.08494 | 57.471 | 55.824 | +2.96% | +0.31% | 1.01x | 1.2 | 2026-12-25T05:55:37.102108+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 92.003 | 0.03864 | +0.42% | 4.23x |
| 2 | ANTS/USD | 75.069 | 0.5407 | +1.07% | 6.01x |
| 3 | ENA/USD | 70.064 | 0.135 | -0.22% | 1.06x |
| 4 | XMR/USD | 64.283 | 390.66 | +1.55% | 6.48x |
| 5 | NEAR/USD | 61.813 | 2.2729 | +0.26% | 2.37x |
| 6 | XBT/USD | 61.338 | 49629 | -0.06% | 1.65x |
| 7 | ETH/USD | 60.114 | 1571.88 | +0.02% | 1.56x |
| 8 | XRP/USD | 59.580 | 0.81638 | +0.11% | 1.69x |
| 9 | SOL/USD | 59.108 | 61.62 | +0.11% | 2.54x |
| 10 | XDG/USD | 58.631 | 0.0504361 | +0.18% | 1.71x |
| 11 | HYPE/USD | 56.967 | 70.69 | +0.37% | 2.37x |
| 12 | CC/USD | 55.824 | 0.08494 | +0.31% | 1.01x |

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

- Persisted scans: 5349; predictions: 51886; observations: 3230257.
- Matured sampled outcomes across 1/6/24/48h: 154257; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51734700257 · **Generation:** 5349 · **Legacy run:** 51734700257
**Main quote time:** 2026-12-25T05:55:45.003831+00:00 · **Legacy report time:** 2026-12-25T05:56:06.943691+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03864 | 109.08 | +0.42% | 4.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ANTS/USD ⭐ | 0.5407 | 95.40 | +1.07% | 6.01x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | XMR/USD | 390.66 | 87.04 | +1.55% | 6.48x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD ⭐ | 2.2729 | 76.77 | +0.26% | 2.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 61.62 | 74.68 | +0.11% | 2.54x | STRONG 92/100 | HIGH 55/100 | Watch |
| 6 | HYPE/USD | 70.69 | 72.51 | +0.37% | 2.37x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | ENA/USD | 0.135 | 69.57 | -0.22% | 1.06x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 8 | XBT/USD | 49629 | 67.56 | -0.06% | 1.65x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 9 | XRP/USD ⭐ | 0.81638 | 67.04 | +0.11% | 1.69x | STRONG 79/100 | HIGH 55/100 | Watch |
| 10 | XDG/USD ⭐ | 0.0504361 | 66.64 | +0.18% | 1.71x | STRONG 78/100 | HIGH 55/100 | Watch |
| 11 | ETH/USD | 1571.88 | 65.83 | +0.02% | 1.56x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 12 | CC/USD ⭐ | 0.08494 | 57.47 | +0.31% | 1.01x | STRONG 74/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03864 | 100.00 | +0.42% | 4.23x | 20562 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ANTS/USD ⭐ | 0.5407 | 86.80 | +1.07% | 6.01x | 6281 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.08495 | 74.67 | +0.31% | 1.01x | 6685 | STRONG 82/100 | HIGH 67/100 | Watch |
| 4 | KAS/USD | 0.02529 | 68.74 | +0.64% | 1.34x | 2891 | MODERATE 69/100 | VERY_HIGH 72/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.2729 | 66.27 | +0.26% | 2.37x | 10365 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 61.63 | 63.90 | +0.11% | 2.54x | 33341 | STRONG 87/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD ⭐ | 0.81695 | 63.26 | +0.11% | 1.69x | 50670 | STRONG 77/100 | HIGH 55/100 | Watch |
| 8 | XDG/USD ⭐ | 0.0504361 | 61.59 | +0.18% | 1.71x | 18993 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, ANTS/USD, NEAR/USD, SOL/USD, XRP/USD, XDG/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
