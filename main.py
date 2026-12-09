"""Write the 72-Hour Zero-Capital $500 Playbook entry.

Stdlib only and deterministic: the same 744-character playbook is
written to /output/entry.txt on every run.
"""

import os

ENTRY = (
    "H0-6 Google search 'powered by Shopify' + PageSpeed Insights: list 30 "
    "stores scoring under 50 on mobile; pain: slow product pages kill checkout. "
    "Email owners via store contact page: 'Your product page scored [X]/100 on "
    "mobile. I fix image weight, lazy-load and app bloat for $100 flat, "
    "before/after report included, pay on completion. Reply FIX and I start "
    "today.' H6-48 AI compresses images, defers scripts, removes dead apps on "
    "a duplicate theme; send PageSpeed screenshots. H48-72 publish for 5 "
    "stores, PayPal invoice $100 each on completion: 5x$100=$500. $0 spent: "
    "PageSpeed, Shopify theme editor, Gmail free. If under 5 close by H36, "
    "email 30 more slow stores; deliverable is the published theme plus a "
    "one-page report, no new apps bought."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
