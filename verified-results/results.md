# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T14:58:42.443397+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46908131955
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** e443ef554868fe1bd8fa360dfcd787d7b35fdea7 (atomic ledger/results publication)
**Ledger generation:** 2742 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SPACE/USD | 0.006611 | 98.445 | 74.948 | +8.06% | +1.70% | 2.51x | 3.0 | 2026-12-02T14:58:33.588153+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | SENT/USD | 0.027524 | 91.606 | 74.871 | +7.33% | +1.07% | 2.14x | 3.3 | 2026-12-02T14:58:33.588153+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | MON/USD | 0.00917 | 76.864 | 82.844 | +6.38% | -0.98% | 0.89x | 10.9 | 2026-12-02T14:58:33.588153+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | TAO/USD | 184.388 | 73.252 | 57.489 | +1.52% | +0.89% | 2.13x | 8.0 | 2026-12-02T14:58:33.588153+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | BILL/USD | 0.004523 | 68.994 | 68.904 | +6.07% | +0.40% | 0.81x | 8.8 | 2026-12-02T14:58:33.588153+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6757 | 65.806 | 58.536 | +1.26% | +0.58% | 1.44x | 1.5 | 2026-12-02T14:58:33.588153+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 7 | CC/USD | 0.07846 | 65.701 | 65.334 | +4.60% | +0.88% | 0.60x | 5.1 | 2026-12-02T14:58:33.588153+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | QNT/USD | 149.37 | 64.991 | 64.828 | +4.16% | +0.68% | 0.68x | 6.0 | 2026-12-02T14:58:33.588153+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PAXG/USD | 3646.05 | 63.089 | 46.227 | +1.62% | +0.37% | 2.53x | 1.8 | 2026-12-02T14:58:33.588153+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 10 | AAVE/USD | 97.81 | 59.128 | 40.522 | +0.67% | +0.72% | 2.52x | 4.1 | 2026-12-02T14:58:33.588153+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 11 | FIL/USD | 0.5415 | 58.448 | 60.779 | +4.90% | +0.95% | 0.29x | 11.1 | 2026-12-02T14:58:33.588153+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | ETH/USD | 1670.26 | 55.906 | 58.178 | +0.52% | +0.67% | 0.44x | 0.9 | 2026-12-02T14:58:33.588153+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 82.844 | 0.00917 | -0.98% | 0.89x |
| 2 | SPACE/USD | 74.948 | 0.006611 | +1.70% | 2.51x |
| 3 | SENT/USD | 74.871 | 0.027524 | +1.07% | 2.14x |
| 4 | BILL/USD | 68.904 | 0.004523 | +0.40% | 0.81x |
| 5 | CC/USD | 65.334 | 0.07846 | +0.88% | 0.60x |
| 6 | QNT/USD | 64.828 | 149.37 | +0.68% | 0.68x |
| 7 | FIL/USD | 60.779 | 0.5415 | +0.95% | 0.29x |
| 8 | SUI/USD | 58.536 | 0.6757 | +0.58% | 1.44x |
| 9 | ETH/USD | 58.178 | 1670.26 | +0.67% | 0.44x |
| 10 | TAO/USD | 57.489 | 184.388 | +0.89% | 2.13x |
| 11 | PAXG/USD | 46.227 | 3646.05 | +0.37% | 2.53x |
| 12 | AAVE/USD | 40.522 | 97.81 | +0.72% | 2.52x |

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

- Persisted scans: 2742; predictions: 24970; observations: 1662698.
- Matured sampled outcomes across 1/6/24/48h: 68554; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 323 (sampled only; not a success-rate estimate).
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

**Writer:** 46908131955 · **Generation:** 2742 · **Legacy run:** 46908131955
**Main quote time:** 2026-12-02T14:58:42.443397+00:00 · **Legacy report time:** 2026-12-02T14:59:55.251524+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.006611 | 98.45 | +1.70% | 2.51x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.027524 | 91.61 | +1.07% | 2.14x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | MON/USD | 0.00917 | 76.86 | -0.98% | 0.89x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 4 | TAO/USD | 184.388 | 73.25 | +0.89% | 2.13x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | BILL/USD | 0.004523 | 68.99 | +0.40% | 0.81x | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 6 | SUI/USD | 0.6757 | 65.81 | +0.58% | 1.44x | STRONG 78/100 | HIGH 55/100 | Watch |
| 7 | CC/USD | 0.07846 | 65.70 | +0.88% | 0.60x | MODERATE 63/100 | VERY_HIGH 75/100 | Watch |
| 8 | QNT/USD | 149.37 | 64.99 | +0.68% | 0.68x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 9 | PAXG/USD | 3646.05 | 63.09 | +0.37% | 2.53x | STRONG 87/100 | HIGH 60/100 | Watch |
| 10 | AAVE/USD | 97.81 | 59.13 | +0.72% | 2.52x | STRONG 85/100 | HIGH 55/100 | Watch |
| 11 | FIL/USD | 0.5415 | 58.45 | +0.95% | 0.29x | MODERATE 54/100 | VERY_HIGH 81/100 | Watch |
| 12 | ETH/USD | 1670.26 | 55.91 | +0.67% | 0.44x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.006612 | 90.95 | +1.70% | 2.51x | 4505 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.027423 | 78.67 | +1.07% | 2.14x | 6237 | STRONG 100/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** SPACE/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
