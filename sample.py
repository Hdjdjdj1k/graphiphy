"""Demo code: a small invoice calculator."""

VAT_RATE = 0.15

def line_total(quantity, unit_price): return quantity * unit_price

def subtotal(items): return sum(line_total(q, p) for q, p in items)

def vat(amount): return amount * VAT_RATE

def invoice_total(items): return round(subtotal(items) + vat(subtotal(items)), 2)

if __name__ == "__main__": print(invoice_total([(2, 150.0), (1, 99.5)]))
  
