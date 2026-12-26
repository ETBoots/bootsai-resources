# Tools

Small utilities for one task, such as a printable text checklist or a script that formats notes you already have on your own computer.

Nothing in this folder should require a client file to be uploaded to a third-party server. If a tool needs a file, it should run locally and say so in the first paragraph of its instructions.

## Field notes redactor

[field-notes-redactor/](field-notes-redactor/) runs on your own computer. It replaces dollar amounts, phone numbers, email addresses, Social Security numbers, EINs, street addresses, and names you list with numbered placeholders. It does not use the network. Read the output yourself before you paste it into any AI tool.

## Quantity calculator

[quantity-calculator/](quantity-calculator/) runs on your own computer. It turns a rectangular cut or fill in feet into bank cubic yards, applies the swell and shrink factors you type, and counts truck loads. It can read one area from the command line or several areas from a CSV. It does not use the network. The output is arithmetic only. A person still checks measurements, soil factors, and truck capacities.

## Bid and markup sheet

[bid-cost-sheet/](bid-cost-sheet/) runs on your own computer. It turns a CSV of job line items into an itemized bid summary with category subtotals, overhead, markup, contingency, and tax on rows you mark taxable. It does not use the network. The output is arithmetic only. A person still checks quantities, unit costs, exclusions, and local tax rules.

The [30-day quick-start playbook](../playbooks/contractor-ai-quickstart.md) is still the place to start if you are new to this.
