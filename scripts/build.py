"""Build data/price-cap.csv from Ofgem's default tariff cap model in archive/ (needs openpyxl).

Reads sheets "1c Consumption adjusted levels" and "1b Historical level tables": three
payment-method blocks each, with nil and typical consumption tables for single-rate and
multi-register electricity, gas and dual fuel, one column per cap period; takes the
"Total inc VAT" rows.
"""
import csv, datetime, os
import openpyxl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")
PAYMENT = {"Other Payment Method": "direct debit and other", "Standard Credit": "standard credit", "PPM": "prepayment"}
FUEL = {"Electricity: Single-Rate Metering Arrangement": "electricity (single rate)", "Electricity: Multi-Register Metering Arrangement": "electricity (multi-register)",
        "Gas": "gas", "Dual fuel (implied)": "dual fuel"}

wb = openpyxl.load_workbook(os.path.join(A, "default-tariff-cap-level.xlsx"), read_only=True, data_only=True)
rows = [r for r in wb["1b Historical level tables"].iter_rows(values_only=True)]


def period(label):
    a, b = [s.strip() for s in label.split(" - ")]
    start = datetime.datetime.strptime(a[:3] + " " + a.split()[-1], "%b %Y").date()
    e = datetime.datetime.strptime(b[:3] + " " + b.split()[-1], "%b %Y").date()
    end = (e.replace(day=28) + datetime.timedelta(days=4)).replace(day=1) - datetime.timedelta(days=1)
    return start, end


def read(sheet):
    """{(payment, fuel, consumption, period_start): (period_end, label, value)} from one level sheet."""
    rows = [r for r in wb[sheet].iter_rows(values_only=True)]
    found, payment, fuel_row, consumption, header = {}, None, None, None, None
    for r in rows:
        label = r[1] if len(r) > 1 else None
        if label in PAYMENT:
            payment = PAYMENT[label]
        elif label in ("Nil consumption", "Typical consumption"):
            consumption, header = label.split()[0].lower(), r
        elif label == "Electricity: Single-Rate Metering Arrangement":
            fuel_row = r
        elif label == "Total inc VAT":
            starts = [j for j, name in enumerate(fuel_row) if name in FUEL] + [len(header)]
            for j, nxt in zip(starts, starts[1:]):  # each fuel's periods sit between its label column and the next
                for k in range(j + 1, nxt):
                    if header[k] is not None and isinstance(r[k], (int, float)):
                        s, e = period(header[k])
                        key = (payment, FUEL[fuel_row[j]], consumption, s.isoformat())
                        assert key not in found, key
                        found[key] = (e.isoformat(), header[k].replace("June", "Jun").replace("Sept", "Sep"), r[k])
    return found


# 1c restates every period at today's typical consumption; 1b uses the benchmark consumption in force at the time
current, at_time = read("1c Consumption adjusted levels"), read("1b Historical level tables")
assert current.keys() == at_time.keys()
out = [list(k) + [current[k][0], current[k][1], f"{current[k][2]:.2f}", f"{at_time[k][2]:.2f}"] for k in current]
out.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
with open(os.path.join(D, "price-cap.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["payment_method", "fuel", "consumption", "period_start", "period_end", "period", "cap_at_current_typical_use", "cap_at_benchmark_use_then"])
    w.writerows(out)
print(len(out), "rows")
