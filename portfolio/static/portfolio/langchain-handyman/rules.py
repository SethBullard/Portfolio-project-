"""Deterministic pricing and scheduling rules; no network calls."""
from datetime import datetime, timedelta, time, timezone
from decimal import Decimal, InvalidOperation
from zoneinfo import ZoneInfo
import re

class Review(Exception):
    """Business data needs attention; do not send an unreliable quote."""

def normalize(value):
    return re.sub(r'[^a-z0-9]', '', str(value).lower())

def field(row, *aliases):
    mapped = {normalize(k): str(v).strip() for k, v in row.items()}
    return next((mapped[normalize(k)] for k in aliases if normalize(k) in mapped and mapped[normalize(k)]), '')

def amount(value):
    try:
        result = Decimal(str(value).replace('$', '').replace(',', '').strip())
        if not result.is_finite() or result < 0 or result != result.quantize(Decimal('0.01')):
            raise ValueError
        return result.quantize(Decimal('0.01'))
    except (InvalidOperation, ValueError):
        raise Review(f'Invalid price or fee: {value!r}')

def unique(rows, aliases, key):
    matches = [r for r in rows if field(r, *aliases).casefold() == key.casefold()]
    if len(matches) > 1:
        raise Review(f'Duplicate lookup key: {key}')
    return matches[0] if matches else None

def active_services(rows):
    result = []
    for row in rows:
        if field(row, 'Active').lower() in {'true', 'yes', '1', 'active', 'y'}:
            sid = field(row, 'Service ID')
            name = field(row, 'Service Name')
            if not sid or not name:
                raise Review('Active service is missing ID or name.')
            if any(r['id'].casefold() == sid.casefold() for r in result):
                raise Review(f'Duplicate active service ID: {sid}')
            result.append({'id': sid, 'name': name, 'row': row})
    if not result:
        raise Review('No active services found in Service_Prices.')
    return result

def quote(service, zip_code, urgency, travel_rows, urgency_rows):
    travel = unique(travel_rows, ('Travel rule', 'ZIP', 'ZIP Code'), zip_code)
    if travel is None:
        travel = unique(travel_rows, ('Travel rule', 'ZIP', 'ZIP Code'), 'DEFAULT')
    u = unique(urgency_rows, ('Urgency', 'Urgency level'), urgency)
    if travel is None or u is None:
        raise Review('Missing travel or urgency fee in Google Sheets.')
    base = amount(field(service['row'], 'Base Price'))
    travel_fee = amount(field(travel, 'Fee'))
    urgency_fee = amount(field(u, 'Fee'))
    return {'base': base, 'travel': travel_fee, 'urgency': urgency_fee,
            'total': base + travel_fee + urgency_fee}

def window(now, urgency):
    start, end = {'High': (0, 24), 'Medium': (0, 48), 'Low': (72, 96)}[urgency]
    utc = now.astimezone(timezone.utc)
    return ((utc + timedelta(hours=start)).astimezone(now.tzinfo),
            (utc + timedelta(hours=end)).astimezone(now.tzinfo))

def parse_preference(date, clock, tz):
    d = None; t = None
    if date:
        for fmt in ('%Y-%m-%d', '%m/%d/%Y', '%m/%d/%y'):
            try: d = datetime.strptime(date, fmt).date(); break
            except ValueError: pass
        if d is None: raise Review('Requested date format not recognized.')
    if clock:
        for fmt in ('%I:%M %p', '%I:%M:%S %p', '%I %p', '%H:%M', '%H:%M:%S'):
            try: t = datetime.strptime(clock.upper(), fmt).time(); break
            except ValueError: pass
        if t is None: raise Review('Requested time format not recognized.')
    return d, t

def slots(now, urgency, busy, duration=60, step=60, days=range(7), date='', clock=''):
    lo, hi = window(now, urgency)
    d, t = parse_preference(date, clock, now.tzinfo)
    if d and (d < lo.date() or d > hi.date()):
        raise Review('Requested date conflicts with selected urgency window.')
    if d and t:
        preference = datetime.combine(d, t, tzinfo=now.tzinfo)
        if preference < lo or preference + timedelta(minutes=duration) > hi:
            raise Review('Requested time conflicts with selected urgency window.')
    options = []
    day = lo.date()
    while day <= hi.date():
        if day.weekday() in days:
            start = datetime.combine(day, time(9), tzinfo=now.tzinfo)
            closing = datetime.combine(day, time(17), tzinfo=now.tzinfo)
            while start + timedelta(minutes=duration) <= closing:
                end = start + timedelta(minutes=duration)
                if start >= lo and start > now and end <= hi and not any(start < b and end > a for a,b in busy):
                    options.append((start, end))
                start += timedelta(minutes=step)
        day += timedelta(days=1)
    if d or t:
        options.sort(key=lambda p: (abs((p[0].date()-d).days) if d else 0,
            abs(p[0].hour*60+p[0].minute-t.hour*60-t.minute) if t else 0, p[0]))
    chosen = []
    for option in options:
        if not any(option[0] < b and option[1] > a for a,b in chosen):
            chosen.append(option)
        if len(chosen) == 3: break
    if len(chosen) < 3:
        raise Review('Fewer than three available slots within the urgency window.')
    return chosen
