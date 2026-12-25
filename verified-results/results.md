# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T07:11:15.113772+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51744379872
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f3c91f43ec2e081263147ac5292ea47a78be0632 (atomic ledger/results publication)
**Ledger generation:** 5354 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03859 | 94.707 | 91.814 | +6.28% | +0.68% | 0.95x | 2.6 | 2026-12-25T07:11:09.249277+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1334 | 77.926 | 65.163 | +1.99% | -0.45% | 7.83x | 7.5 | 2026-12-25T07:11:09.249277+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 813.07 | 75.587 | 59.183 | +0.61% | +0.28% | 3.80x | 0.1 | 2026-12-25T07:11:09.249277+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 2.2505 | 69.276 | 54.587 | +0.26% | -0.06% | 5.11x | 4.4 | 2026-12-25T07:11:09.249277+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 49760.8 | 67.574 | 63.214 | +1.17% | +0.13% | 1.37x | 0.0 | 2026-12-25T07:11:09.249277+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1575.07 | 64.885 | 61.545 | +0.94% | +0.13% | 1.27x | 0.1 | 2026-12-25T07:11:09.249277+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XMR/USD | 386.84 | 56.889 | 59.754 | +0.70% | +0.27% | 0.58x | 0.3 | 2026-12-25T07:11:09.249277+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0504747 | 56.262 | 57.991 | +0.60% | +0.22% | 0.72x | 2.4 | 2026-12-25T07:11:09.249277+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 61.79 | 55.255 | 60.245 | +0.98% | +0.23% | 0.39x | 3.2 | 2026-12-25T07:11:09.249277+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.81613 | 51.173 | 59.302 | +0.70% | -0.14% | 0.26x | 1.2 | 2026-12-25T07:11:09.249277+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | CAP/USD | 0.096741 | 50.268 | 40.179 | +0.93% | -0.98% | 3.61x | 2.8 | 2026-12-25T07:11:09.249277+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 12 | BNB/USD | 468.15 | 43.905 | 42.644 | +1.02% | +0.06% | 1.10x | 1.1 | 2026-12-25T07:11:09.249277+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 91.814 | 0.03859 | +0.68% | 0.95x |
| 2 | ENA/USD | 65.163 | 0.1334 | -0.45% | 7.83x |
| 3 | XBT/USD | 63.214 | 49760.8 | +0.13% | 1.37x |
| 4 | ETH/USD | 61.545 | 1575.07 | +0.13% | 1.27x |
| 5 | SOL/USD | 60.245 | 61.79 | +0.23% | 0.39x |
| 6 | XMR/USD | 59.754 | 386.84 | +0.27% | 0.58x |
| 7 | XRP/USD | 59.302 | 0.81613 | -0.14% | 0.26x |
| 8 | ZEC/USD | 59.183 | 813.07 | +0.28% | 3.80x |
| 9 | XDG/USD | 57.991 | 0.0504747 | +0.22% | 0.72x |
| 10 | NEAR/USD | 54.587 | 2.2505 | -0.06% | 5.11x |
| 11 | BNB/USD | 42.644 | 468.15 | +0.06% | 1.10x |
| 12 | CAP/USD | 40.179 | 0.096741 | -0.98% | 3.61x |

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

- Persisted scans: 5354; predictions: 51946; observations: 3233272.
- Matured sampled outcomes across 1/6/24/48h: 154478; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51744379872 · **Generation:** 5354 · **Legacy run:** 51744379872
**Main quote time:** 2026-12-25T07:11:15.113772+00:00 · **Legacy report time:** 2026-12-25T07:11:45.117645+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03859 | 94.71 | +0.68% | 0.95x | STRONG 77/100 | HIGH 62/100 | Watch |
| 2 | ENA/USD | 0.1334 | 77.93 | -0.45% | 7.83x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 813.07 | 75.59 | +0.28% | 3.80x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD | 2.2505 | 69.28 | -0.06% | 5.11x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD ⭐ | 49760.8 | 67.57 | +0.13% | 1.37x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD ⭐ | 1575.07 | 64.88 | +0.13% | 1.27x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 7 | XMR/USD | 386.84 | 56.89 | +0.27% | 0.58x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | XDG/USD | 0.0504747 | 56.26 | +0.22% | 0.72x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 61.79 | 55.26 | +0.23% | 0.39x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.81613 | 51.17 | -0.14% | 0.26x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | CAP/USD | 0.096741 | 50.27 | -0.98% | 3.61x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 12 | BNB/USD | 468.15 | 43.91 | +0.06% | 1.10x | MODERATE 47/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD | 0.5603 | 89.64 | +0.38% | 2.22x | 7373 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 49760.5 | 67.92 | +0.13% | 1.37x | 168879 | STRONG 79/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1574.96 | 64.53 | +0.13% | 1.27x | 53523 | MODERATE 67/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
