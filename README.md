# kdp-factory

Low-content KDP book factory. Bulk-generate gratitude journals, prompt
books, ESL workbooks. Publish on Amazon KDP under multiple pen names
for true passive royalties.

## Why low-content KDP works

- KDP pays $0.50-3.00 royalty per book sold ($6-15 cover price)
- A reasonable journal ranks for evergreen long-tail searches
- Average successful low-content book: 5-25 sales/mo passive
- 50-pen-name portfolio across 200 books at 5/mo avg = 1000 sales × $1.5 = $1500/mo
- Local Qwen = $0 marginal generation cost (would be $5+ per book on cloud LLMs)

## Pricing models

- **DIY operator** — $0; you keep 100% of KDP royalties
- **DFY service** — $499/mo; we generate + format 5 books/mo for the customer
- **White-label SaaS** — $99/mo for unlimited generation, customer publishes

## Run

```powershell
cd C:\openclaw-products\kdp-factory
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .

# LM Studio with Qwen running

kdp journal --title "120 Days of Gratitude" \
            --theme "gratitude" \
            --audience "anxious adults in their 30s" \
            --pages 120 \
            --out books/gratitude-120.pdf
```

## Roadmap

- [ ] PROMPT book template (themed prompt collection without lined pages)
- [ ] ESL workbook template (vocab + drills)
- [ ] Coloring book renderer (with Stable-Diffusion line art)
- [ ] Cover-design helper (Midjourney prompt + KDP cover-creator hint)
- [ ] CSV-batch mode for "generate 50 books at once"
- [ ] KDP metadata generator (title/keywords/categories)
