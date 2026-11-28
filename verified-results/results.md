# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T20:42:42.423369+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46187547302
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** ad002c0a4ae12562dce03f1013002e881cf10fa2 (atomic ledger/results publication)
**Ledger generation:** 2204 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05225 | 71.090 | 80.275 | +4.00% | -0.65% | 0.41x | 1.9 | 2026-11-28T20:42:38.354299+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | MNT/USD | 0.3924 | 69.537 | 73.420 | +6.57% | +0.15% | 0.54x | 5.1 | 2026-11-28T20:42:38.354299+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | XMR/USD | 412.53 | 54.897 | 53.966 | +1.29% | -0.61% | 1.40x | 20.1 | 2026-11-28T20:42:38.354299+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | VVV/USD | 26.321 | 49.654 | 52.897 | +2.22% | -0.61% | 0.98x | 8.0 | 2026-11-28T20:42:38.354299+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | AKE/USD | 0.00110436 | 44.737 | 28.889 | +1.64% | +0.17% | 6.55x | 33.5 | 2026-11-28T20:42:38.354299+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | BCH/USD | 209.61 | 38.220 | 42.614 | +1.26% | +0.00% | 0.56x | 0.5 | 2026-11-28T20:42:38.354299+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | CC/USD | 0.07456 | 27.128 | 35.340 | +0.55% | -0.55% | 0.45x | 6.7 | 2026-11-28T20:42:38.354299+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 80.275 | 0.05225 | -0.65% | 0.41x |
| 2 | MNT/USD | 73.420 | 0.3924 | +0.15% | 0.54x |
| 3 | XMR/USD | 53.966 | 412.53 | -0.61% | 1.40x |
| 4 | VVV/USD | 52.897 | 26.321 | -0.61% | 0.98x |
| 5 | BCH/USD | 42.614 | 209.61 | +0.00% | 0.56x |
| 6 | CC/USD | 35.340 | 0.07456 | -0.55% | 0.45x |
| 7 | AKE/USD | 28.889 | 0.00110436 | +0.17% | 6.55x |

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

- Persisted scans: 2204; predictions: 19459; observations: 1334700.
- Matured sampled outcomes across 1/6/24/48h: 47565; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 158 (sampled only; not a success-rate estimate).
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

**Writer:** 46187547302 · **Generation:** 2204 · **Legacy run:** 46187547302
**Main quote time:** 2026-11-28T20:42:42.423369+00:00 · **Legacy report time:** 2026-11-28T20:43:21.259119+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05225 | 71.09 | -0.65% | 0.41x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 2 | MNT/USD | 0.3924 | 69.54 | +0.15% | 0.54x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 3 | XMR/USD | 412.53 | 54.90 | -0.61% | 1.40x | WEAK 37/100 | VERY_HIGH 73/100 | Watch |
| 4 | VVV/USD | 26.321 | 49.65 | -0.61% | 0.98x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 5 | AKE/USD ⭐ | 0.00110436 | 44.74 | +0.17% | 6.55x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 6 | BCH/USD | 209.61 | 38.22 | +0.00% | 0.56x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |
| 7 | CC/USD | 0.07456 | 27.13 | -0.55% | 0.45x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TEL/USD | 0.002387 | 76.37 | +2.44% | 2.00x | 1952 | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 2 | AKE/USD ⭐ | 0.00110436 | 52.72 | +0.17% | 6.55x | 5853 | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
