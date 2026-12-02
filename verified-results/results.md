# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T17:38:45.877546+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46933825627
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 5141ab9d37a12eef8463dcf917e1139a87d68442 (atomic ledger/results publication)
**Ledger generation:** 2758 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.10005 | 78.642 | 68.301 | +8.20% | +2.85% | 0.61x | 27.1 | 2026-12-02T17:38:37.522763+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | LINK/USD | 8.95633 | 67.365 | 50.967 | +0.57% | +0.28% | 5.67x | 2.8 | 2026-12-02T17:38:37.522763+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 3 | RARE/USD | 0.01111 | 62.874 | 63.385 | +7.03% | +0.73% | 0.59x | 27.2 | 2026-12-02T17:38:37.522763+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | UNI/USD | 4.8727 | 61.617 | 44.264 | +1.27% | +0.47% | 5.41x | 4.1 | 2026-12-02T17:38:37.522763+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TAO/USD | 183.202 | 61.512 | 50.578 | +0.86% | +0.29% | 1.95x | 8.0 | 2026-12-02T17:38:37.522763+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TRX/USD | 0.290858 | 60.648 | 45.626 | +0.90% | +0.00% | 3.63x | 1.0 | 2026-12-02T17:38:37.522763+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | CC/USD | 0.07752 | 57.725 | 55.713 | +3.35% | -0.33% | 1.37x | 6.5 | 2026-12-02T17:38:37.522763+00:00 | Not calibrated | MODERATE 49/100 | HIGH 66/100 | Watch | WATCH |
| 8 | SENT/USD | 0.026795 | 57.704 | 61.164 | +4.48% | -0.10% | 0.70x | 3.4 | 2026-12-02T17:38:37.522763+00:00 | Not calibrated | WEAK 34/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | XAUT/USD | 3636.8 | 57.658 | 42.093 | +1.32% | +0.11% | 4.45x | 0.3 | 2026-12-02T17:38:37.522763+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0588843 | 56.919 | 50.836 | +0.35% | +0.22% | 1.50x | 0.0 | 2026-12-02T17:38:37.522763+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6697 | 51.759 | 52.122 | +0.36% | +0.39% | 0.77x | 1.5 | 2026-12-02T17:38:37.522763+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 12 | QNT/USD | 147.1 | 46.132 | 54.901 | +2.58% | -0.07% | 0.16x | 4.8 | 2026-12-02T17:38:37.522763+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 68.301 | 0.10005 | +2.85% | 0.61x |
| 2 | RARE/USD | 63.385 | 0.01111 | +0.73% | 0.59x |
| 3 | SENT/USD | 61.164 | 0.026795 | -0.10% | 0.70x |
| 4 | CC/USD | 55.713 | 0.07752 | -0.33% | 1.37x |
| 5 | QNT/USD | 54.901 | 147.1 | -0.07% | 0.16x |
| 6 | SUI/USD | 52.122 | 0.6697 | +0.39% | 0.77x |
| 7 | LINK/USD | 50.967 | 8.95633 | +0.28% | 5.67x |
| 8 | XDG/USD | 50.836 | 0.0588843 | +0.22% | 1.50x |
| 9 | TAO/USD | 50.578 | 183.202 | +0.29% | 1.95x |
| 10 | TRX/USD | 45.626 | 0.290858 | +0.00% | 3.63x |
| 11 | UNI/USD | 44.264 | 4.8727 | +0.47% | 5.41x |
| 12 | XAUT/USD | 42.093 | 3636.8 | +0.11% | 4.45x |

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

- Persisted scans: 2758; predictions: 25162; observations: 1672469.
- Matured sampled outcomes across 1/6/24/48h: 69234; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 327 (sampled only; not a success-rate estimate).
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

**Writer:** 46933825627 · **Generation:** 2758 · **Legacy run:** 46933825627
**Main quote time:** 2026-12-02T17:38:45.877546+00:00 · **Legacy report time:** 2026-12-02T17:39:59.570792+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.10005 | 78.64 | +2.85% | 0.61x | MODERATE 59/100 | VERY_HIGH 82/100 | Watch |
| 2 | LINK/USD | 8.95633 | 67.37 | +0.28% | 5.67x | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | RARE/USD | 0.01111 | 62.87 | +0.73% | 0.59x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 4 | UNI/USD | 4.8727 | 61.62 | +0.47% | 5.41x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD | 183.202 | 61.51 | +0.29% | 1.95x | STRONG 76/100 | HIGH 55/100 | Watch |
| 6 | TRX/USD | 0.290858 | 60.65 | +0.00% | 3.63x | STRONG 75/100 | HIGH 55/100 | Watch |
| 7 | CC/USD | 0.07752 | 57.73 | -0.33% | 1.37x | MODERATE 49/100 | HIGH 66/100 | Watch |
| 8 | SENT/USD | 0.026795 | 57.70 | -0.10% | 0.70x | WEAK 34/100 | EXTREME 88/100 | Do nothing |
| 9 | XAUT/USD | 3636.8 | 57.66 | +0.11% | 4.45x | STRONG 74/100 | HIGH 60/100 | Watch |
| 10 | XDG/USD ⭐ | 0.0588843 | 56.92 | +0.22% | 1.50x | STRONG 83/100 | HIGH 55/100 | Watch |
| 11 | SUI/USD | 0.6697 | 51.76 | +0.39% | 0.77x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 12 | QNT/USD | 147.1 | 46.13 | -0.07% | 0.16x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1667.12 | 57.66 | +0.21% | 1.81x | 42289 | STRONG 74/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0588843 | 54.52 | +0.22% | 1.50x | 6061 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
