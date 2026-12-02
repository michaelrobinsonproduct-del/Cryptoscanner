# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T12:03:45.956937+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46876630392
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 2fea7e7fb2df18b376aad352083dcf5f874d87f3 (atomic ledger/results publication)
**Ledger generation:** 2725 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00929 | 90.150 | 82.738 | +7.77% | -0.53% | 2.01x | 10.8 | 2026-12-02T12:03:38.220474+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.03 | 78.139 | 67.753 | +6.75% | +1.23% | 1.42x | 37.8 | 2026-12-02T12:03:38.220474+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 3 | QNT/USD | 150.15 | 75.341 | 67.457 | +4.71% | +0.64% | 1.47x | 8.7 | 2026-12-02T12:03:38.220474+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LINK/USD | 8.97421 | 72.946 | 57.063 | +0.77% | +0.18% | 5.90x | 3.5 | 2026-12-02T12:03:38.220474+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XDG/USD | 0.059109 | 72.694 | 55.868 | +0.73% | +0.37% | 3.88x | 2.5 | 2026-12-02T12:03:38.220474+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | TON/USD | 1.006 | 71.725 | 50.658 | +3.71% | +1.21% | 33.16x | 19.9 | 2026-12-02T12:03:38.220474+00:00 | Not calibrated | STRONG 86/100 | HIGH 66/100 | Consider small entry | WATCH |
| 7 | TAO/USD | 182.1058 | 68.766 | 50.492 | +0.26% | +0.65% | 4.03x | 6.7 | 2026-12-02T12:03:38.220474+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1679.03 | 67.760 | 62.292 | +1.05% | +0.29% | 1.40x | 0.1 | 2026-12-02T12:03:38.220474+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CC/USD | 0.07718 | 65.443 | 53.339 | +2.89% | -0.58% | 14.45x | 3.9 | 2026-12-02T12:03:38.220474+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 10 | XMR/USD | 389.59 | 63.029 | 43.273 | +0.37% | +1.96% | 1.99x | 28.6 | 2026-12-02T12:03:38.220474+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 11 | XBT/USD | 59927.7 | 59.597 | 58.412 | +0.49% | +0.23% | 1.00x | 0.0 | 2026-12-02T12:03:38.220474+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6731 | 56.722 | 58.119 | +0.87% | +0.48% | 0.62x | 1.5 | 2026-12-02T12:03:38.220474+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 82.738 | 0.00929 | -0.53% | 2.01x |
| 2 | PIEVERSE/USD | 67.753 | 3.03 | +1.23% | 1.42x |
| 3 | QNT/USD | 67.457 | 150.15 | +0.64% | 1.47x |
| 4 | ETH/USD | 62.292 | 1679.03 | +0.29% | 1.40x |
| 5 | XBT/USD | 58.412 | 59927.7 | +0.23% | 1.00x |
| 6 | SUI/USD | 58.119 | 0.6731 | +0.48% | 0.62x |
| 7 | LINK/USD | 57.063 | 8.97421 | +0.18% | 5.90x |
| 8 | XDG/USD | 55.868 | 0.059109 | +0.37% | 3.88x |
| 9 | CC/USD | 53.339 | 0.07718 | -0.58% | 14.45x |
| 10 | TON/USD | 50.658 | 1.006 | +1.21% | 33.16x |
| 11 | TAO/USD | 50.492 | 182.1058 | +0.65% | 4.03x |
| 12 | XMR/USD | 43.273 | 389.59 | +1.96% | 1.99x |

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

- Persisted scans: 2725; predictions: 24766; observations: 1652311.
- Matured sampled outcomes across 1/6/24/48h: 67753; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 307 (sampled only; not a success-rate estimate).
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

**Writer:** 46876630392 · **Generation:** 2725 · **Legacy run:** 46876630392
**Main quote time:** 2026-12-02T12:03:45.956937+00:00 · **Legacy report time:** 2026-12-02T12:04:39.689875+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00929 | 90.15 | -0.53% | 2.01x | STRONG 70/100 | HIGH 67/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 3.03 | 78.14 | +1.23% | 1.42x | STRONG 79/100 | HIGH 67/100 | Watch |
| 3 | QNT/USD ⭐ | 150.15 | 75.34 | +0.64% | 1.47x | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | LINK/USD | 8.97421 | 72.95 | +0.18% | 5.90x | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | XDG/USD ⭐ | 0.059109 | 72.69 | +0.37% | 3.88x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | TON/USD ⭐ | 1.006 | 71.72 | +1.21% | 33.16x | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 7 | TAO/USD | 182.1058 | 68.77 | +0.65% | 4.03x | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | ETH/USD ⭐ | 1679.03 | 67.76 | +0.29% | 1.40x | STRONG 89/100 | HIGH 55/100 | Watch |
| 9 | CC/USD | 0.07718 | 65.44 | -0.58% | 14.45x | MODERATE 63/100 | HIGH 66/100 | Watch |
| 10 | XMR/USD | 389.59 | 63.03 | +1.96% | 1.99x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 11 | XBT/USD ⭐ | 59927.7 | 59.60 | +0.23% | 1.00x | STRONG 75/100 | HIGH 62/100 | Watch |
| 12 | SUI/USD | 0.6731 | 56.72 | +0.48% | 0.62x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TON/USD ⭐ | 1.01 | 84.36 | +1.21% | 33.16x | 2631 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | QNT/USD ⭐ | 150.15 | 83.43 | +0.64% | 1.47x | 6240 | STRONG 97/100 | HIGH 55/100 | Watch |
| 3 | PIEVERSE/USD ⭐ | 3.0248 | 82.38 | +1.23% | 1.42x | 4769 | STRONG 86/100 | HIGH 67/100 | Watch |
| 4 | SENT/USD | 0.02639 | 70.90 | +1.79% | 4.43x | 5083 | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.059108 | 67.85 | +0.37% | 3.88x | 6566 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1679.71 | 67.40 | +0.29% | 1.40x | 45382 | STRONG 89/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD ⭐ | 59938.4 | 58.75 | +0.23% | 1.00x | 143014 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, QNT/USD, XDG/USD, TON/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
