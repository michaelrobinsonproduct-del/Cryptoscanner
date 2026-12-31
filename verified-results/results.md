# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T07:30:06.748380+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52923158531
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5ef96161498f3c51b0bb6a3f873fa10fef171813 (atomic ledger/results publication)
**Ledger generation:** 6028 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.23 | 113.455 | 97.239 | +6.14% | +0.24% | 2.76x | 1.4 | 2026-12-31T07:29:58.928994+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | DASH/USD | 36.223 | 108.717 | 92.771 | +5.87% | +0.19% | 2.70x | 6.6 | 2026-12-31T07:29:58.928994+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CC/USD | 0.10394 | 103.171 | 97.113 | +6.79% | +0.65% | 1.28x | 5.8 | 2026-12-31T07:29:58.928994+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 1041.62 | 92.380 | 96.928 | +7.01% | +0.25% | 0.42x | 6.1 | 2026-12-31T07:29:58.928994+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.64 | 91.509 | 76.365 | +3.57% | +0.66% | 2.19x | 7.2 | 2026-12-31T07:29:58.928994+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SUI/USD | 0.5694 | 88.618 | 71.767 | +2.52% | +0.37% | 3.10x | 1.8 | 2026-12-31T07:29:58.928994+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XBT/USD | 51060.6 | 78.954 | 70.590 | +2.23% | +0.44% | 1.61x | 0.0 | 2026-12-31T07:29:58.928994+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ETH/USD | 1643.53 | 78.193 | 75.950 | +3.07% | +0.36% | 1.04x | 1.1 | 2026-12-31T07:29:58.928994+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 9 | AERO/USD | 0.4352 | 74.143 | 72.245 | +7.48% | +0.53% | 0.92x | 13.8 | 2026-12-31T07:29:58.928994+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | LTC/USD | 41.45 | 73.914 | 76.278 | +3.21% | +0.10% | 0.72x | 2.4 | 2026-12-31T07:29:58.928994+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.76406 | 73.469 | 61.827 | +0.99% | +0.27% | 2.03x | 0.3 | 2026-12-31T07:29:58.928994+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | PUMP/USD | 0.003616 | 72.408 | 73.360 | +3.85% | +0.78% | 0.51x | 8.3 | 2026-12-31T07:29:58.928994+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 97.239 | 70.23 | +0.24% | 2.76x |
| 2 | CC/USD | 97.113 | 0.10394 | +0.65% | 1.28x |
| 3 | ZEC/USD | 96.928 | 1041.62 | +0.25% | 0.42x |
| 4 | DASH/USD | 92.771 | 36.223 | +0.19% | 2.70x |
| 5 | NEAR/USD | 76.365 | 2.64 | +0.66% | 2.19x |
| 6 | LTC/USD | 76.278 | 41.45 | +0.10% | 0.72x |
| 7 | ETH/USD | 75.950 | 1643.53 | +0.36% | 1.04x |
| 8 | PUMP/USD | 73.360 | 0.003616 | +0.78% | 0.51x |
| 9 | AERO/USD | 72.245 | 0.4352 | +0.53% | 0.92x |
| 10 | SUI/USD | 71.767 | 0.5694 | +0.37% | 3.10x |
| 11 | XBT/USD | 70.590 | 51060.6 | +0.44% | 1.61x |
| 12 | XRP/USD | 61.827 | 0.76406 | +0.27% | 2.03x |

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

- Persisted scans: 6028; predictions: 58356; observations: 3640483.
- Matured sampled outcomes across 1/6/24/48h: 179097; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1215 (sampled only; not a success-rate estimate).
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

**Writer:** 52923158531 · **Generation:** 6028 · **Legacy run:** 52923158531
**Main quote time:** 2026-12-31T07:30:06.748380+00:00 · **Legacy report time:** 2026-12-31T07:30:42.099220+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.23 | 113.45 | +0.24% | 2.76x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DASH/USD ⭐ | 36.223 | 108.72 | +0.19% | 2.70x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | CC/USD ⭐ | 0.10394 | 103.17 | +0.65% | 1.28x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 1041.62 | 92.38 | +0.25% | 0.42x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.64 | 91.51 | +0.66% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD ⭐ | 0.5694 | 88.62 | +0.37% | 3.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD ⭐ | 51060.6 | 78.95 | +0.44% | 1.61x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 8 | ETH/USD ⭐ | 1643.53 | 78.19 | +0.36% | 1.04x | STRONG 84/100 | HIGH 62/100 | Watch |
| 9 | AERO/USD | 0.4352 | 74.14 | +0.53% | 0.92x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 10 | LTC/USD | 41.45 | 73.91 | +0.10% | 0.72x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.76406 | 73.47 | +0.27% | 2.03x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 12 | PUMP/USD | 0.003616 | 72.41 | +0.78% | 0.51x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.25 | 100.00 | +0.63% | 2.77x | 16916 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.646 | 99.22 | +0.39% | 3.39x | 31865 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.10415 | 96.22 | +0.45% | 1.15x | 16739 | STRONG 93/100 | HIGH 62/100 | Watch |
| 4 | DASH/USD ⭐ | 36.381 | 93.75 | +0.33% | 2.94x | 8288 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1644.46 | 90.69 | +0.36% | 1.04x | 49594 | STRONG 90/100 | HIGH 62/100 | Watch |
| 6 | SUI/USD ⭐ | 0.5703 | 86.29 | +0.37% | 3.10x | 8118 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD ⭐ | 51076.9 | 82.88 | +0.44% | 1.61x | 164438 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, DASH/USD, CC/USD, NEAR/USD, SUI/USD, XBT/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
